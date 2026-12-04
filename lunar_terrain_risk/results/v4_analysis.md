# v4 analysis (SYNTHETIC, pre-declared readings)

## Regression check: v4_base vs v3

- rows matched: 4400 of 4400 (v4) / 4400 (v3 feature models)
- max |delta| pooled_fs: 0.00e+00
- max |delta| pooled_yield: 0.00e+00
- max |delta| auroc: 0.00e+00

## v4_base (observed = lunar-Lambert l 0.6)

Low sun (5°+10° pooled), terrain CRC, mean terrain false-safe with terrain-bootstrap 95% CI (target ≤ 0.05; M1 limit 0.07).

| regime      | model                | calibration     |   n_terrains |   fs_mean |   fs_lo |   fs_hi |   yield_mean |   yield_lo |   yield_hi |
|:------------|:---------------------|:----------------|-------------:|----------:|--------:|--------:|-------------:|-----------:|-----------:|
| augmented   | gbt_ctx              | oracle_crc      |          118 |     0.027 |   0.023 |   0.031 |        0.22  |      0.195 |      0.244 |
| augmented   | gbt_ctx              | rendered_crc    |          118 |     0.025 |   0.022 |   0.029 |        0.211 |      0.188 |      0.235 |
| augmented   | gbt_ctx              | rendered_ll_crc |          118 |     0.029 |   0.025 |   0.034 |        0.233 |      0.208 |      0.258 |
| augmented   | logistic             | oracle_crc      |          118 |     0.027 |   0.021 |   0.034 |        0.169 |      0.134 |      0.203 |
| augmented   | logistic             | rendered_crc    |          118 |     0.018 |   0.014 |   0.023 |        0.131 |      0.101 |      0.161 |
| augmented   | logistic             | rendered_ll_crc |          118 |     0.03  |   0.024 |   0.037 |        0.182 |      0.148 |      0.219 |
| augmented   | mlp_ctx              | oracle_crc      |          118 |     0.024 |   0.02  |   0.027 |        0.225 |      0.199 |      0.252 |
| augmented   | mlp_ctx              | rendered_crc    |          118 |     0.032 |   0.028 |   0.037 |        0.268 |      0.242 |      0.297 |
| augmented   | mlp_ctx              | rendered_ll_crc |          118 |     0.035 |   0.031 |   0.04  |        0.279 |      0.251 |      0.309 |
| augmented   | shadow_gradient_rule | oracle_crc      |          118 |     0.027 |   0.022 |   0.032 |        0.085 |      0.069 |      0.102 |
| augmented   | shadow_gradient_rule | rendered_crc    |          118 |     0.048 |   0.041 |   0.056 |        0.111 |      0.092 |      0.131 |
| augmented   | shadow_gradient_rule | rendered_ll_crc |          118 |     0.037 |   0.031 |   0.044 |        0.081 |      0.065 |      0.098 |
| source_only | gbt_ctx              | oracle_crc      |          118 |     0.027 |   0.022 |   0.033 |        0.082 |      0.066 |      0.097 |
| source_only | gbt_ctx              | rendered_crc    |          118 |     0.034 |   0.028 |   0.041 |        0.114 |      0.096 |      0.134 |
| source_only | gbt_ctx              | rendered_ll_crc |          118 |     0.02  |   0.016 |   0.024 |        0.067 |      0.054 |      0.081 |
| source_only | logistic             | oracle_crc      |          118 |     0.024 |   0.022 |   0.027 |        0.006 |      0.005 |      0.007 |
| source_only | logistic             | rendered_crc    |          118 |     0.015 |   0.013 |   0.017 |        0.003 |      0.002 |      0.004 |
| source_only | logistic             | rendered_ll_crc |          118 |     0.017 |   0.015 |   0.02  |        0.003 |      0.002 |      0.004 |
| source_only | mlp_ctx              | oracle_crc      |          118 |     0.026 |   0.023 |   0.03  |        0.155 |      0.134 |      0.176 |
| source_only | mlp_ctx              | rendered_crc    |          118 |     0.039 |   0.034 |   0.043 |        0.211 |      0.187 |      0.235 |
| source_only | mlp_ctx              | rendered_ll_crc |          118 |     0.025 |   0.022 |   0.029 |        0.16  |      0.14  |      0.183 |
| source_only | shadow_gradient_rule | oracle_crc      |          118 |     0.027 |   0.022 |   0.032 |        0.085 |      0.069 |      0.102 |
| source_only | shadow_gradient_rule | rendered_crc    |          118 |     0.049 |   0.042 |   0.057 |        0.111 |      0.093 |      0.13  |
| source_only | shadow_gradient_rule | rendered_ll_crc |          118 |     0.039 |   0.033 |   0.046 |        0.081 |      0.064 |      0.097 |

**M1**

| calibration     |   cells |   cells_holding |   worst_fs |
|:----------------|--------:|----------------:|-----------:|
| oracle_crc      |       8 |               8 |  0.0272353 |
| rendered_crc    |       8 |               8 |  0.0492468 |
| rendered_ll_crc |       8 |               8 |  0.0392147 |

**M2** (all elevations, rendered calibration, CRC)

| gap > 0   |   False |   True |
|:----------|--------:|-------:|
| False     |      29 |      0 |
| True      |      36 |     15 |

Largest share of repeats where a CRC threshold certified nothing: 0.00

## v4_mismatch (observed l 0.35, albedo 0.20, noise 0.04)

Low sun (5°+10° pooled), terrain CRC, mean terrain false-safe with terrain-bootstrap 95% CI (target ≤ 0.05; M1 limit 0.07).

| regime      | model                | calibration     |   n_terrains |   fs_mean |   fs_lo |   fs_hi |   yield_mean |   yield_lo |   yield_hi |
|:------------|:---------------------|:----------------|-------------:|----------:|--------:|--------:|-------------:|-----------:|-----------:|
| augmented   | gbt_ctx              | oracle_crc      |          118 |     0.027 |   0.023 |   0.031 |        0.198 |      0.173 |      0.224 |
| augmented   | gbt_ctx              | rendered_crc    |          118 |     0.018 |   0.015 |   0.021 |        0.125 |      0.108 |      0.143 |
| augmented   | gbt_ctx              | rendered_ll_crc |          118 |     0.022 |   0.018 |   0.026 |        0.15  |      0.13  |      0.17  |
| augmented   | logistic             | oracle_crc      |          118 |     0.027 |   0.021 |   0.034 |        0.171 |      0.134 |      0.205 |
| augmented   | logistic             | rendered_crc    |          118 |     0.018 |   0.013 |   0.022 |        0.122 |      0.093 |      0.152 |
| augmented   | logistic             | rendered_ll_crc |          118 |     0.032 |   0.025 |   0.039 |        0.179 |      0.144 |      0.217 |
| augmented   | mlp_ctx              | oracle_crc      |          118 |     0.025 |   0.021 |   0.029 |        0.186 |      0.162 |      0.21  |
| augmented   | mlp_ctx              | rendered_crc    |          118 |     0.05  |   0.043 |   0.056 |        0.267 |      0.238 |      0.298 |
| augmented   | mlp_ctx              | rendered_ll_crc |          118 |     0.057 |   0.05  |   0.064 |        0.283 |      0.253 |      0.314 |
| augmented   | shadow_gradient_rule | oracle_crc      |          118 |     0.027 |   0.022 |   0.032 |        0.086 |      0.071 |      0.101 |
| augmented   | shadow_gradient_rule | rendered_crc    |          118 |     0.048 |   0.041 |   0.056 |        0.086 |      0.07  |      0.103 |
| augmented   | shadow_gradient_rule | rendered_ll_crc |          118 |     0.039 |   0.033 |   0.045 |        0.058 |      0.046 |      0.072 |
| source_only | gbt_ctx              | oracle_crc      |          118 |     0.026 |   0.021 |   0.032 |        0.076 |      0.062 |      0.091 |
| source_only | gbt_ctx              | rendered_crc    |          118 |     0.028 |   0.022 |   0.034 |        0.087 |      0.071 |      0.103 |
| source_only | gbt_ctx              | rendered_ll_crc |          118 |     0.017 |   0.013 |   0.021 |        0.051 |      0.04  |      0.064 |
| source_only | logistic             | oracle_crc      |          118 |     0.026 |   0.023 |   0.029 |        0.055 |      0.048 |      0.064 |
| source_only | logistic             | rendered_crc    |          118 |     0.011 |   0.009 |   0.012 |        0.037 |      0.031 |      0.042 |
| source_only | logistic             | rendered_ll_crc |          118 |     0.012 |   0.01  |   0.014 |        0.039 |      0.033 |      0.044 |
| source_only | mlp_ctx              | oracle_crc      |          118 |     0.025 |   0.021 |   0.03  |        0.132 |      0.114 |      0.149 |
| source_only | mlp_ctx              | rendered_crc    |          118 |     0.053 |   0.046 |   0.06  |        0.211 |      0.187 |      0.235 |
| source_only | mlp_ctx              | rendered_ll_crc |          118 |     0.038 |   0.032 |   0.044 |        0.168 |      0.146 |      0.19  |
| source_only | shadow_gradient_rule | oracle_crc      |          118 |     0.027 |   0.023 |   0.032 |        0.086 |      0.071 |      0.102 |
| source_only | shadow_gradient_rule | rendered_crc    |          118 |     0.043 |   0.036 |   0.049 |        0.085 |      0.069 |      0.101 |
| source_only | shadow_gradient_rule | rendered_ll_crc |          118 |     0.034 |   0.028 |   0.04  |        0.057 |      0.045 |      0.07  |

**M1**

| calibration     |   cells |   cells_holding |   worst_fs |
|:----------------|--------:|----------------:|-----------:|
| oracle_crc      |       8 |               8 |  0.0270917 |
| rendered_crc    |       8 |               8 |  0.0528563 |
| rendered_ll_crc |       8 |               8 |  0.0567519 |

**M2** (all elevations, rendered calibration, CRC)

| gap > 0   |   False |   True |
|:----------|--------:|-------:|
| False     |      32 |      1 |
| True      |      36 |     11 |

Largest share of repeats where a CRC threshold certified nothing: 0.00
