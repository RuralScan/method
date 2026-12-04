# Haiti power-line audit — 29 November 2026

Inspects the pinned 26 November OSM response, without a fresh query. `inputs.json` pins all source bytes and existing archive locations. `config.json` declares native classes, inspected attributes and review tags; it introduces no severity thresholds. `inspection.json` retains full overlap pairs, attribute histograms and review flags. Original geometries remain outside Git.

Extract `osm_haiti_power.json` from the existing national-infrastructure archive and `departments.geojson` from the existing facilities archive described in `inputs.json`. Reuse the repository's exact LSIB diagnostic boundary. Source hashes are checked before processing; an error remark rejects the Overpass response.

```sh
uv run --with shapely==2.1.2 --with pyproj==3.7.2 python priority/infrastructure/power-haiti-audit-20261129/analyze.py /path/to/osm_haiti_power.json priority/research/haiti-diagnostic-inputs-20261126/boundary.json /path/to/departments.geojson /tmp/power-inspection.json
cmp priority/infrastructure/power-haiti-audit-20261129/inspection.json /tmp/power-inspection.json
python3 priority/infrastructure/verify_infrastructure.py
```

Lengths use WGS84 geodesics after native-coordinate clipping; intersection geometries contribute only linear parts. No buffers, snapping or repair. Exact normalized coordinate groups, topological equality and positive-length overlaps are separate tests. All overlap/flag candidates remain unresolved; geometric union length is not a distinct-circuit total. Department counts may repeat cross-boundary ways; lengths are partitioned geometrically and reconciled against their union.

The analysis cannot discover assets omitted by the original area-selector query or by OSM. No returned linework means unknown inventory coverage, never confirmed absence. No inventory completeness, operational status, hazard exposure or runtime acceptance is established. [Report and source conditions](../2026-11-29-haiti-power-geometry.md).
