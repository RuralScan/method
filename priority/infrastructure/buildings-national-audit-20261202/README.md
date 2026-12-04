# HDX Google Haiti building audit — 2 December 2026

This audit inspects the complete HDX country geodatabase after Earth Engine national aggregate queries timed out. It does not claim that the UN-boundary-curated HDX file contains every global Google v3 feature intersecting a different country boundary. Earlier GEE failures and the Jérémie audit remain preserved.

## Inputs and provenance

`acquisition.json` pins the original 239,168,926-byte ZIP, request URL, HTTP metadata, SHA-256, ZIP member CRCs and the catalogue metadata hash. The ZIP contains flat File Geodatabase members; extraction wraps them in `hti_buildings.gdb` without editing their contents. `container.json` preserves native CRS, fields, feature count and driver details. HDX records ODbL for this curated database; do not silently substitute the separate CC BY licence used for the earlier direct Google route.

`inputs.json` pins the diagnostic boundaries, publisher threshold rows and earlier Jérémie inputs. Original ZIP, metadata, reference inputs and complete review queues remain local outside Git; `archive-receipt.json` identifies the preserved package. Repository JSON files are diagnostic snapshots, not accepted T1/BIND records.

## Replay

Extract the local reviewed-source archive to a scratch directory, then extract `hti_buildings.gdb.zip` into a directory named `hti_buildings.gdb`. Do not redownload a mutable source for a frozen replay. From method root:

```sh
uv run --with pyogrio==0.11.1 --with pyarrow==19.0.1 --with shapely==2.1.2 --with pyproj==3.7.2 python priority/infrastructure/buildings-national-audit-20261202/analyze.py /path/to/inputs /path/to/inputs/boundary.json /path/to/inputs/departments.geojson /path/to/inputs/haiti_threshold_tiles.json /path/to/inputs/jeremie_study_area.geojson /tmp/building-national-replay
cmp priority/infrastructure/buildings-national-audit-20261202/inspection.json /tmp/building-national-replay/inspection.json
uv run --with shapely==2.1.2 --with pyproj==3.7.2 python priority/infrastructure/buildings-national-audit-20261202/compare_routes.py /path/to/inputs/google_jeremie.geojson /tmp/building-national-replay/hdx_jeremie.geojson /path/to/inputs/haiti_threshold_tiles.json /tmp/building-route-replay
cmp priority/infrastructure/buildings-national-audit-20261202/route_comparison.json /tmp/building-route-replay/route_comparison.json
python3 priority/infrastructure/verify_infrastructure.py
```

`acquire.py` and `inspect_container.py` each take a scratch directory as their first argument. Acquisition expects `hdx-metadata.json` from the public CKAN `package_show?id=buildings-google-hti` endpoint. It verifies downloaded bytes against the catalogue resource size and tests every ZIP member's CRC. A SHA-256 pins actual content; HTTP ETag is retained as metadata, not assumed to be a cryptographic checksum.

## Interpretation conventions

Country selection requires positive footprint area inside the pinned LSIB boundary. Fully covered valid polygons need no constructive intersection; crossing polygons are clipped. The national departmental-union count is an explicit sensitivity comparison, not a silent country-boundary replacement. Invalid/empty geometry is flagged, not repaired. Department summaries use an interior representative point of the clipped footprint, with unmatched and ambiguous assignments retained explicitly; this is a counting convention, not a replacement geometry for exposure work.

Exact duplicate checks hash normalized native geometries with no coordinate rounding. Partial-overlap checks cover all valid LSIB-selected polygons in equal-area EPSG:6933 and retain every positive-area pair once. Pair counts are not counts of duplicate buildings or additive overlapped areas. No snapping, geometry repair, automatic merge or deletion occurs. Exact coordinate equality does not cover all possible topological/fuzzy duplicates.

Tile-specific confidence thresholds and the 0.75 display threshold are sensitivity views only, read from provider rows and `config.json`; none is adopted as an inclusion policy. `compare_routes.py` reports the best positive-area intersection-over-union candidate for each GEE Jérémie footprint. It applies no acceptance cutoff and creates no accepted identity join. Source precision and geometry changes must remain visible.

The result is a checked mapped inventory, not completeness, field accuracy, current existence, household counts, critical-facility identity or hazard exposure. [Report and remaining holds](../2026-12-02-haiti-building-national-coverage.md).
