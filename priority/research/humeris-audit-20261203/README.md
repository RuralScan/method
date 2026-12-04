# HUMERIS Haiti inspection — 3 December 2026

Bounded access, decoding and coverage inspection supporting the [scientific note](../2026-12-03-humeris-haiti-inspection.md). No carbon-stock conversion, classification, source approval or runtime binding.

- `collection.json`: live GEE collection count, annual IDs and first-image metadata.
- `endpoint_metadata.json`: metadata/version IDs for 1985, 2000, 2022 and 2023.
- `oc_summary_metadata.json`: OC statistics and uncertainty image metadata. `sd` is a temporal statistic; `uncert_half` has no verified decoding/confidence contract here.
- `coverage.json`: native-grid pixel-area sums, annual masks and common footprints. `summary.json` contains derived percentages and the verified annual-OC decoding contract.
- `samples_raw.geojson`: 27 diagnostic locations, first three in each of nine existing WorldCover strata, sampled for 39 years. Values remain raw. `-9999` is our missing sentinel, not a source nodata value. Samples are not area-weighted or independent field observations.
- `probe_manifest.json`: query date, Earth Engine API version and shared-input hashes. `sources.json`: primary references and supplement hash. `manifest.json`: retained-file hashes.

Native grid is EPSG:4326, approximately 0.008983153°; nominal 1 km is not constant metre spacing everywhere. Country inclusion uses cell centres (`sum().unweighted()`), summing pixel areas; this differs from fractional edge weighting. The denominator is the existing pinned LSIB Haiti boundary on that grid, not an independently validated national land area. The mask result demonstrates numerical coverage, not accuracy or the physical reason for missing pixels.

Replay in a **fresh output directory**, using the existing authenticated Earth Engine environment:

```sh
uv run --with earthengine-api python probe_haiti.py \
  --inputs ../haiti-diagnostic-inputs-20261126 \
  --output /tmp/humeris-replay
```

The script reproduces coverage, raw samples and endpoint metadata. Catalogue/summary metadata were separate read-only `getInfo()` calls against the asset IDs retained in their files. Global rasters were not downloaded. Live assets can change: this is a pinned result snapshot, not a claim of immutable replay or byte identity with Mendeley v3.

**Attribution:** Dalle Vaglie, Francini, Chirici and Martellozzo, HUMERIS, [Mendeley v3](https://data.mendeley.com/datasets/z8v8m579z4/3), CC BY 4.0; [author GEE access and decoding example](https://github.com/samapriya/awesome-gee-community-datasets/issues/452). Sampling, metadata selection and coverage summaries are RuralScan modifications; no producer endorsement. Shared boundary/WorldCover inputs retain their [own notices](../haiti-diagnostic-inputs-20261126/README.md). Source PDF stays outside Git.
