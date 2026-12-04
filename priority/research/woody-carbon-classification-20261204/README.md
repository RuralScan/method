# Woody-carbon classification audit — 4 December 2026

Supports the [method proposal](../2026-12-04-woody-carbon-classification.md). This is an inspected proposal, **not a completed numerical calibration**. Source choice, period, support, quality filter and conversion remain proposed. No runtime release is activated.

## Evidence retained

- `config.json`: explicit proposed choices, with numerical cutoffs null.
- `class_template.csv`: Low/Medium/High formulas, nonpositive/missing handling, and no invented None cutoff.
- `download_record.json`: producer listing, source URL, size and **expected** MD5. The full-file checksum has not been independently verified.
- `native_metadata.json`: successfully read NetCDF/HDF5 source metadata. No full raster or global reference is implied.
- `gee_inventory.json`: read-only official/community asset checks; community stock collection is v6 and the tested official v7 ID was unavailable to the caller.
- `tiff_metadata.json`, `aggregated_list.json`: alternative GeoTIFF metadata/listing, including v7 versus v6 band-description and processing-history inconsistencies. These files are not silently treated as interchangeable with NetCDF.
- `provenance.json`: source documents, locators, hashes, access findings and incomplete-read status.
- `manifest.json`: hashes of this audit's retained files, not the uncompleted global raster.

A full 187 MB NetCDF acquisition and a bounded remote Haiti NetCDF window were attempted but stopped incomplete after slow reads. Incomplete byte caches remain temporary scratch material and were not used to report coverage, classes or numerical thresholds. This is an acquisition limitation, not evidence that the dataset is unavailable or unusable.

## Recheck metadata

Write new observations outside this immutable audit:

```sh
uv run --with fsspec --with aiohttp --with h5py python inspect_metadata.py --out /tmp/woody-metadata-recheck
uv run --with rasterio python inspect_tiff_metadata.py --out /tmp/woody-tiff-metadata-recheck
```

`inspect_haiti.py` preserves the attempted NetCDF window inspection. It did not complete in this session. An existing equal-land-cover-stratum sample supplies locations, so even a successful replay would not estimate national area percentages. Do not label it a successful coverage check merely because the script exists.

## Successful Haiti GeoTIFF diagnostic

`haiti_tiff_samples.csv` retains all 1,440 queried locations; they occupy 1,269 unique 1 km cells. `haiti_tiff_summary.json` deduplicates the sample: 946 cells carry quality flag 3, 65 flag 1, 37 flag 2, 166 flag 4, 51 flag 5, and four flag 0. Of the 102 loss/potential-loss cells, three have a rounded difference of zero; 99 meet the proposed negative-difference plus loss-flag eligibility. Those zero differences are not invented positive losses or a None class.

The GeoTIFF band-description version mismatch remains unresolved. These are diagnostic reads from the v7 archive path, not proof of NetCDF equivalence, national area fractions, temporal-change accuracy or approved classes. The same equal-stratum locations used in earlier work are retained; duplicate grid cells are reported.

Replay separately:

```sh
uv run --with rasterio python inspect_haiti_tiff.py --out /tmp/woody-haiti-recheck
```

## Next numerical calculation

Verify the selected source data and native validity; calculate cell-area-weighted positive-loss terciles conditional on the proposed quality eligibility; retain the reference histogram/sample and exact cutoffs; compare stronger-loss-only eligibility with the proposed loss-plus-potential-loss eligibility; check Haiti coverage and interpretation. Recalibrate if period, spatial support, source edition or eligibility changes. Do not borrow soil thresholds or calibrate separately to Haiti.

Attribution: Santoro and Cartus, ESA CCI Biomass v7.0, GAMMA Remote Sensing and the CCI Biomass consortium. [Dataset record](https://catalogue.ceda.ac.uk/uuid/6429d1aafe1e43b9b414e4a5a7f8b903/) and [dataset terms](https://artefacts.ceda.ac.uk/licences/specific_licences/esacci_biomass_terms_and_conditions_v2.pdf). RuralScan's eligibility/tercile proposal is not an ESA-endorsed severity classification. No full source raster or producer software is redistributed here.
