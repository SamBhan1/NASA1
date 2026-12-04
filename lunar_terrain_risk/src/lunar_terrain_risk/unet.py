"""Small U-Net that maps an orbital image (+ known sun geometry) to per-patch hazard scores.

It is added as *one more model* inside the existing protocol: same terrain
splits, same training regimes, same calibration methods and guarantees. It sees
only the image and sun geometry, never the DEM. Training budget and model
selection are fixed in advance; selection uses held-out *train* terrains at
source sun angles only, so no test or low-sun observed data is touched.
"""

from __future__ import annotations

import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F


def _block(cin: int, cout: int) -> nn.Sequential:
    return nn.Sequential(
        nn.Conv2d(cin, cout, 3, padding=1), nn.BatchNorm2d(cout), nn.ReLU(inplace=True),
        nn.Conv2d(cout, cout, 3, padding=1), nn.BatchNorm2d(cout), nn.ReLU(inplace=True),
    )


class UNet(nn.Module):
    def __init__(self, in_ch: int = 4, base: int = 16):
        super().__init__()
        self.e1, self.e2, self.e3 = _block(in_ch, base), _block(base, 2 * base), _block(2 * base, 4 * base)
        self.u2 = nn.ConvTranspose2d(4 * base, 2 * base, 2, stride=2)
        self.d2 = _block(4 * base, 2 * base)
        self.u1 = nn.ConvTranspose2d(2 * base, base, 2, stride=2)
        self.d1 = _block(2 * base, base)
        self.out = nn.Conv2d(base, 1, 1)

    def forward(self, x):
        e1 = self.e1(x)
        e2 = self.e2(F.max_pool2d(e1, 2))
        e3 = self.e3(F.max_pool2d(e2, 2))
        d2 = self.d2(torch.cat([self.u2(e3), e2], 1))
        d1 = self.d1(torch.cat([self.u1(d2), e1], 1))
        return self.out(d1)  # per-pixel logits


def make_input(img: np.ndarray, az_deg: float, el_deg: float) -> np.ndarray:
    """Channels: image, sin(elevation), sin(azimuth), cos(azimuth) (constant maps)."""
    h, w = img.shape
    az, el = np.radians(az_deg), np.radians(el_deg)
    c = [img.astype(np.float32)] + [np.full((h, w), v, np.float32) for v in (np.sin(el), np.sin(az), np.cos(az))]
    return np.stack(c)


def patch_logits(model: UNet, x: torch.Tensor, patch: int) -> torch.Tensor:
    return F.avg_pool2d(model(x), patch).squeeze(1)  # (B, H/patch, W/patch)


def train_unet(train_x: np.ndarray, train_y: np.ndarray, val_x: np.ndarray, val_y: np.ndarray, patch: int,
               seed: int, steps: int = 300, eval_every: int = 25, crop: int = 128, batch: int = 16,
               lr: float = 2e-3) -> tuple[UNet, dict]:
    """train_x: (N, C, H, W) float32; train_y: (N, H/patch, W/patch) {0,1}.

    Fixed budget of ``steps`` optimizer steps on random patch-aligned crops.
    Keeps the checkpoint with the lowest validation BCE (validation = held-out
    train terrains at source sun angles). Nothing is tuned on test data.
    """
    torch.manual_seed(seed)
    rng = np.random.default_rng(seed)
    model = UNet(in_ch=train_x.shape[1])
    opt = torch.optim.Adam(model.parameters(), lr=lr)
    sched = torch.optim.lr_scheduler.CosineAnnealingLR(opt, T_max=steps)
    n, _, h, w = train_x.shape
    gp = crop // patch
    vx, vy = torch.from_numpy(val_x), torch.from_numpy(val_y).float()
    best, best_state, hist = np.inf, None, []
    for step in range(1, steps + 1):
        model.train()
        b = rng.integers(0, n, size=batch)
        r0 = rng.integers(0, h // patch - gp + 1, size=batch)
        c0 = rng.integers(0, w // patch - gp + 1, size=batch)
        xb = np.stack([train_x[i, :, r * patch:(r + gp) * patch, c * patch:(c + gp) * patch] for i, r, c in zip(b, r0, c0)])
        yb = np.stack([train_y[i, r:r + gp, c:c + gp] for i, r, c in zip(b, r0, c0)])
        loss = F.binary_cross_entropy_with_logits(patch_logits(model, torch.from_numpy(xb), patch),
                                                  torch.from_numpy(yb).float())
        opt.zero_grad()
        loss.backward()
        opt.step()
        sched.step()
        if step % eval_every == 0 or step == steps:
            model.eval()
            with torch.no_grad():
                total = sum(F.binary_cross_entropy_with_logits(
                    patch_logits(model, vx[s:s + 32], patch), vy[s:s + 32], reduction="sum").item()
                    for s in range(0, len(vx), 32))
                vl = total / vy.numel()
            hist.append((step, vl))
            if vl < best:
                best, best_state = vl, {k: v.clone() for k, v in model.state_dict().items()}
    model.load_state_dict(best_state)
    model.eval()
    return model, {"val_bce": [v for _, v in hist], "best_step": int(min(hist, key=lambda x: x[1])[0])}


@torch.no_grad()
def predict_patch_probs(model: UNet, x: np.ndarray, patch: int, batch: int = 32) -> np.ndarray:
    out = [torch.sigmoid(patch_logits(model, torch.from_numpy(x[s:s + batch]), patch)).numpy()
           for s in range(0, len(x), batch)]
    return np.concatenate(out).reshape(len(x), -1)  # row-major patch order, matches patch_idx
