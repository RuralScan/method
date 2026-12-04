# Soil-carbon numerical calibration audit

Supports the [proposed classification](../2026-12-03-soil-carbon-classification-calibration.md). **Approved on 4 December 2026:** [decision](approval-20261204.json) and [approved class table](approved_classes.csv). Approval covers the numerical settings and retained limitations; no runtime activation or independent validation. Original proposal files, script output and hashes are retained as the pre-approval calibration record. Their historical proposed status is superseded by this explicit decision.

## Files

- `config.json`: source assets, edition, period/depth, units, domain and quantile settings. Analytical choices are read from this file.
- `reference/` and `replicate/`: compressed CSVs containing every raw draw and queried value, plus acquisition settings/date. Each contains 50,000 locations. Gzip compression preserves the CSV data; source raster files are not included.
- `positive_reference.csv`: all 13,178 positive-loss observations used in the pooled reference, including coordinates, land cover and raw endpoints.
- `proposed_classes.csv`: generated review table; `summary.json`: counts, cutoffs, sensitivity and existing Haiti diagnostic application.
- `start_metadata.json`, `end_metadata.json`, `landcover_metadata.json`: queried GEE identities and metadata. `native_header.json` and `end_native_header.json`: producer 30 m GeoTIFF headers confirming decoding and grid. `tutorial_provenance.json`: producer notebook URL/revision/hash.
- `manifest.json`: retained-file hashes. `verify.py`: offline checks of input integrity, draw design, quantiles, boundary handling and conversion.

The native source mask and numeric nodata are retained. Source values outside the configured numeric range are invalid, not clipped. `-9999` is a query sentinel added to preserve masked records. Nonpositive signed change remains a separate unscored state. The coverage/domain rules do not prove a pixel's change is reliable.

## Reproduce offline

From this directory:

```sh
python3 verify.py
python3 analyze.py \
  --inputs reference/samples.csv.gz replicate/samples.csv.gz \
  --out /tmp/soil-carbon-calibration-replay \
  --haiti ../carbon-loss-audit-20261126/observations.json
```

The analysis regenerates the proposal CSV, positive reference and summary. Its bootstrap measures sampling variability, not model uncertainty. Keep source samples unchanged.

## Reacquire the bounded sample

Uses the existing authenticated Earth Engine environment. Run into fresh directories:

```sh
uv run --with earthengine-api python sample_global.py \
  --count 50000 --seed 20261203 --out /tmp/soc-reference
uv run --with earthengine-api python sample_global.py \
  --count 50000 --seed 20261204 --out /tmp/soc-replicate
```

The sampler performs read-only point queries, returns raw values and preserves missing observations. It resumes completed batches only within the same acquisition settings; use a new output directory if settings change. Live assets may change: recorded samples are reproducible offline, but identical future network results are not guaranteed. Full global rasters were not downloaded or hashed.

## Attribution

OpenLandMap-soildb: Hengl and colleagues; [paper](https://essd.copernicus.org/articles/18/989/2026/), [producer data access](https://github.com/openlandmap/soildb). Data released under CC BY; exact source paths/version are retained. WorldCover: Zanaga and colleagues, ESA WorldCover 2021 v200, [catalogue and CC BY 4.0 terms](https://developers.google.com/earth-engine/datasets/catalog/ESA_WorldCover_v200). Sampling, conversion, reference selection and class tables are RuralScan modifications, not producer-endorsed thresholds. Existing Haiti inputs retain their [prior provenance](../carbon-loss-audit-20261126/README.md).
