# Dataset manifest: real data (every row needs approval, rule S4)

Nothing below has been downloaded. Each row stays **PENDING** until the project owner approves it. Record a checksum and the access date when it is fetched. Raw files go in `data/raw/`, which is gitignored and kept separate from the code (rule S5).

| # | Item | Source | Size | License / terms | Purpose | Status |
|---|---|---|---|---|---|---|
| D1 | NAC DTM index shapefile (180° domain) | LROC RDR site, `SHAPEFILE_NAC_DTMS` (https://data.lroc.im-ldi.com/lroc/view_rdr/SHAPEFILE_NAC_DTMS) | 4.23 MB zip (stated on the page) | NASA PDS data are public; confirm the PDS image policy on the page | Authoritative list of every NAC DTM, with footprints and URLs. Used to pick tiles without guessing product IDs. | PENDING |
| D2 | 10–20 NAC DTM products (DTM GeoTIFF + orthoimages + README each) | PDS LROC node, data set `LRO-L-LROC-5-RDR-V1.0`, directories `NAC_DTM_<site>` | Per-tile size will be listed from D1 before any download; expect tens to hundreds of MB each | Public PDS | Real image + DEM pairs. Each product's orthoimages come from its stereo pair. | PENDING (needs D1 first) |
| D3 | Extra NAC EDR/CDR images of the same sites at other sun angles (repeat coverage) | PDS LROC node / ODE | Listed per image before download | Public PDS | Real low-sun images for the **oracle** calibration and to measure the sim-to-real gap | PENDING |
| D4 | Ghilardi & Furfaro (Sensors 2023) hazard dataset | URL given in the paper (CyVerse data store) | Unknown; check first | Paper is CC BY; **dataset license not yet confirmed** | Optional external comparison on simulated low-light images | PENDING |

## Tile-selection rules (applied to D1, written before looking at any results)
- Pick at least 3 terrain classes: mare, highland, and south-polar (latitude below −80°).
- Prefer sites with NAC repeat coverage at sun elevation ≤ 10° **and** ≥ 20°.
- Choose spatially separate sites (no overlapping footprints) so splits can be done by site.
- Choose the final split assignment by a seeded random draw. Record it in `PREREGISTRATION.md` before modeling (rule S7).

## Sources for this manifest
- ODE help for the LROC NAC DTM SDR (directory naming `NAC_DTM_*`, data set ID): https://ode.rsl.wustl.edu/moon/pagehelp/Content/Missions_Instruments/LRO/LROC/SDR/SDNDTM.htm
- LROC PDS archive: https://lroc.im-ldi.com/data
- NAC DTM shapefile page: https://data.lroc.im-ldi.com/lroc/view_rdr/SHAPEFILE_NAC_DTMS
