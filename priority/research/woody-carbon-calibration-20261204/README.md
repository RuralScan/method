# Woody-carbon numerical calibration audit

This audit supports the [completed numerical proposal](../2026-12-04-woody-carbon-numerical-calibration.md) and implements the earlier [4 December classification-method proposal](../2026-12-04-woody-carbon-classification.md). Source: the pinned ESA CCI v7 **NetCDF** 1 km 2010–2020 change product. Numerical interpretation and settings were approved by Pete on 4 December 2026: [approval record](approval-20261204.json), [approved class table](approved_classes.csv). This does not constitute an accepted runtime release or independent field validation. Original configuration, summary and proposed CSV retain their historical proposal status.

## Reproduce

Download the public source to an external cache, or reuse a previously verified copy:

```sh
python3 acquire.py --out /tmp/woody-carbon-source
uv run --with netCDF4 --with numpy python calibrate.py \
  --source /tmp/woody-carbon-source/ESACCI-BIOMASS-L4-DIFF-1000m-2020-2010-fv7.0.nc \
  --out /tmp/woody-carbon-replay
```

The acquisition script resumes bounded HTTP ranges, assembles them atomically and checks the producer MD5. The calibration also checks file size and checksum before opening any raster. `--haiti` can supply the preserved diagnostic input table; the default points to the preceding audit. Do not overwrite the original files when repeating acquisition or analysis.

For retained-output verification:

```sh
uv run --with netCDF4 --with numpy python verify.py
```

## Evidence chain

- `config.json` contains source/version/period, 0.47 carbon conversion, native validity, quality eligibility, grid-area weighting and quantile choices. It contains no hand-entered numerical cutoffs.
- `download_record.json` and `catalogue_check.json` record the expected source checksum/size and a fresh producer-listing check. `summary.json` records the observed source hashes, native metadata, grid counts, class totals, quality-filter sensitivity and Haiti comparison.
- `reference_histogram.csv` retains every observed positive dry-mass magnitude by native quality flag, with cell count and spherical area. This sufficient statistic reproduces the complete-grid weighted terciles without storing another copy of every raster cell. The original source URL/hash permits a full replay.
- `proposed_classes.csv` contains generated upper-inclusive boundaries in t C/ha; `haiti_samples.csv` retains signed NetCDF observations and classifications alongside the earlier GeoTIFF values.
- `manifest.json` hashes retained audit files. The large source raster is not committed or redistributed. Local download caches are disposable after verification; the source pin and public acquisition route remain available to the team.

The reference is the complete eligible mapped grid, not a sample and not a census of independently measured loss. Cell areas use a spherical Earth and the actual latitude bounds. Because grid width is constant, longitude cancels in the relative weighting. The weighted empirical CDF selects the first observed magnitude reaching each tercile; tied magnitudes stay together. Quantisation means class areas need not be exactly equal.

Quality flags 1 and 2 form the approved classification reference; flag 1-only and all valid positive differences are sensitivity comparisons, not silently interchangeable calibrations. Producer flags and source uncertainty remain distinct from magnitude labels. The source uses zero-coded global background; numeric validity alone does not establish geographic coverage. Flag 0 with zero difference stays unassessed pending independent coverage/applicability evidence. Gain, unreliable change, invalid input and inconsistent sign/quality retain their separate states. No None/very-little threshold is invented.

Haiti diagnostics reuse equal-land-cover-stratum locations and report distinct grid cells. They do not estimate national area shares or validate temporal change. Matching sampled GeoTIFF values, if found, would not establish global format identity; the numerical calibration remains pinned to NetCDF.

Attribution: Santoro and Cartus (2026), ESA CCI Biomass v7.0, GAMMA Remote Sensing and the CCI Biomass consortium. [Producer dataset record](https://catalogue.ceda.ac.uk/uuid/6429d1aafe1e43b9b414e4a5a7f8b903/); [dataset terms](https://artefacts.ceda.ac.uk/licences/specific_licences/esacci_biomass_terms_and_conditions_v2.pdf). The RuralScan reference, carbon conversion and class boundaries are derived modifications, not producer-endorsed severity bands.
