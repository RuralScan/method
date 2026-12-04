# EPM and mEPM: acquired source and Haiti inspection

29 November 2026 inspection; summary publication authorized by Pete on 4 December 2026 as part of the accumulated-work pull request. Source-data redistribution remains prohibited. This note supersedes the mEPM access/coverage hold in the [26 November comparison](2026-11-26-erosion-options-haiti.md), not its scientific cautions. No T1/BIND record, runtime rule or approved erosion threshold changes.

## Decision

Pete requested retention of these limitations on 29 November 2026. They are linked from the classification guide and binding status; no threshold or source-substitution decision is added.

Both downloaded maps contain valid values over **95.74%** of the pinned Haiti boundary; **4.26% remains unassessed**. All valid area maps to the existing **High** category under the candidate source-bin aggregation. These maps therefore provide no within-Haiti differentiation using the four approved classes. Retain as coarse model comparison, not an automatic replacement of the existing erosion binding.

## Access, preservation and provenance

ESDAC granted the approved request. The access page states expiry on **11 December 2026**. EPM and mEPM archives were acquired 27 November Colombia time (28 November UTC), before expiry. Complete ZIP CRC checks passed; original ZIPs, TIFFs, README, licence, paper and acquisition records are preserved privately outside Git and shared storage. Terms allow use including commercial use, require attribution and prohibit passing source data to third parties. No raster, subset, request detail or access credential is included here. Further team delivery must respect those restrictions.

Public documentation: [ESDAC catalogue](https://esdac.jrc.ec.europa.eu/content/erosion-potential-method-epm), [producer README, pages 1–2](https://esdac.jrc.ec.europa.eu/public_path/shared_folder/dataset/93/README.pdf), and [Bezak et al., CATENA 234 (2024), 107596](https://doi.org/10.1016/j.catena.2023.107596). The DOI title was checked against Crossref and the paper. Source HTTP modification dates are 8 January 2024; those are file timestamps, not observation dates or a declared dataset version.

| Original archive | Bytes | SHA-256 |
|---|---:|---|
| EPM-Figure3a.zip | 7,110,852 | `5f5376536b7cfd50848c49c494746b5cf089e1775f4405b655c99f21c1fde698` |
| mEPM-Figure3b.zip | 8,458,280 | `14868f597a47ea6d009f53e7277b044508be6b7af212930a2ea41995c0ea20b1` |

## Native encoding and approved classes

Both TIFFs: EPSG:4326, 43,200 columns × 21,600 rows, approximately 30 arc seconds (0.0083333333 degrees), one UInt8 band, scale 1, offset 0. Native **nodata is 0**, not the lowest erosion class. Global value histograms contain only codes 0–6. Tiny differences in the two geotransform origins are preserved; no alignment or resampling was imposed.

| Native code | Producer interval (t/ha/year) | Candidate display class |
|---|---|---|
| 1 | 0–1 | Very little |
| 2 | 1–3 | Low |
| 3 | 3–5 | Medium |
| 4 | 5–10 | High |
| 5 | 10–20 | High |
| 6 | >20 | High |
| 0 or undocumented code | Nodata / unknown | Not assessed |

These are class codes: never apply numerical erosion thresholds directly to values 1–6. The approved continuous thresholds remain 0–1, >1–3, >3–5 and >5 t/ha/year. Producer intervals do not establish treatment of exactly 1, 3 or 5, so the lookup preserves source bins without claiming exact endpoint equivalence. Raw continuous rates cannot be recovered. No candidate lookup is activated in the runtime.

## Haiti result

Area is measured from native raster-cell intersections with the [pinned LSIB Haiti diagnostic boundary](haiti-diagnostic-inputs-20261126/README.md), projected to equal-area EPSG:6933. There is no interpolation. Boundary area: **27,116.83 km²**. This is a reproducible country diagnostic, not a country-endorsed boundary, cropland-only assessment or NbS opportunity-space footprint. Coastal simplification and boundary choice affect results.

| Source category | EPM area (km²) | mEPM area (km²) |
|---|---:|---:|
| Codes 1–3 (Very little / Low / Medium) | 0.00 | 0.00 |
| Code 4 (5–10) | 0.00 | 728.35 |
| Code 5 (10–20) | 0.95 | 4,329.07 |
| Code 6 (>20) | 25,960.72 | 20,904.25 |
| Valid area, all candidate High | **25,961.67** | **25,961.67** |
| Nodata, not assessed | **1,155.16** | **1,155.16** |
| Valid percentage of boundary | **95.74%** | **95.74%** |

Each raster intersects 34,869 cells with positive boundary area; 1,826 are nodata. No undocumented valid code occurs in Haiti. Counts include partial cells and are not multiplied by a nominal square-kilometre cell size. Approximately 0.0001 km² area-partition residual is numerical geometry bookkeeping, recorded separately rather than assigned to nodata or a class. All mapped valid erosion codes are High; this does not prove high erosion at every real site or turn missing cells into low-risk areas.

## Effective support, time and accuracy

The paper's section 3.1, Figure 3 and printed page 5 describe catchment-averaged erosion results using HDMA catchments. Distributed filenames reference Figure 3a/b. Treat these products conservatively as **catchment context**, despite their approximately 1 km grid. TIFF tags do not provide catchment identifiers or independently verify the exact rasterization lineage. Do not interpret cell boundaries as independent local erosion measurements. The authors also explicitly advise against using these global results at small spatial scales without in-situ calibration (Discussion, printed page 9).

Table 5 combines inputs from different periods, including WorldClim 1970–2000 and maximum daily precipitation from 2015–2020. These are static annualized model outputs, not annual observations or current 2026 conditions. EPM/mEPM include processes beyond RUSLE sheet/rill loss; numerical class compatibility does not make model quantities interchangeable. Reported sediment-yield validation at 116 catchments concerns net export, not direct Haiti validation of gross-erosion pixels. No Haiti-specific accuracy estimate is established.

## Supplementary Z coefficient

The complete supplementary archive was acquired and CRC/SHA-256 checked on 29 November, before access expiry: **697,445,032 bytes**, SHA-256 `5968f2898c995baa8fe21c68be87d2e7af85eec124206a63cb187d01a6b04f7a`. The failed partial download and reconstruction chunks were removed after verification. The original complete archive and extracted TIFF remain private.

The Float32 TIFF uses the same nominal 30-arc-second grid and EPSG:4326, scale 1, offset 0, with **nodata −99999**. Native-cell inspection finds **79.03% valid coverage** of the pinned Haiti boundary: 21,429.79 km² valid and 5,687.04 km² unassessed. Valid coefficients range from **0 to 2.5533**; zero is a valid stored coefficient over 681.97 km², not nodata. This mask differs from the classified erosion maps and must be retained independently. No cause for the difference is established.

Z is dimensionless, not tonnes/ha/year. Do not apply the four erosion-rate classes, use it to fill erosion-map gaps, or treat it as a substitute continuous erosion rate. `inspect_zfactor.py` and `zfactor-inspection.json` preserve the separate private audit.

## Remaining holds and scope

The Option 2 Zheng/Miao MAT still lacks verified georeferencing, units/scale and mask semantics; its Haiti coverage remains unknown. EPM/mEPM access is resolved, while source-bin endpoints, effective support, fitness for the intended erosion variable and delivery restrictions remain explicit. The supplementary Z factor is a model coefficient, not t/ha/year; it cannot use the four erosion-rate classes.

[Infrastructure remains in scope](../infrastructure/README.md): roads, power lines, buildings, schools and health facilities, with national-source replacement gaps retained. The [school/health audit](../infrastructure/2026-11-27-haiti-facility-coverage.md) records coverage and unresolved duplicate candidates. These erosion maps do not establish infrastructure exposure, damage, sediment connectivity or avoided loss. KBA access awaits provider review; climate-hazard selection awaits Brayden.

## Local reproduction

Private sibling directory `epm-access-20261127` contains source files, sanitized acquisition metadata, hashes, `crosswalk.json`, `inspect_haiti.py` and `inspection.json`. The directory date records initial acquisition; this follow-up report is dated 29 November. Run from the method checkout:

```sh
uv run --with rasterio==1.5.2 --with shapely==2.1.2 --with pyproj==3.7.2 python ../epm-access-20261127/inspect_haiti.py priority/research/haiti-diagnostic-inputs-20261126/boundary.json ../epm-access-20261127/inspection.json
```

Original licensed data are deliberately unavailable in Git. This bounded inspection does not register dataset contents as SRC/EV evidence or bypass formal dataset intake. Only this summary and hold updates are included in the authorized pull request; the restricted source data and private replay files remain outside Git.
