# Haiti building inspection — 1 December 2026

Google Open Buildings v3 is inspected as a provisional footprint inventory. National departmental presence and a complete Jérémie study-area subset are separate scopes. Presence is not completeness, and local duplicate results do not establish national uniqueness. No runtime binding, confidence cutoff, automatic merge or hazard exposure is activated.

`department_presence.json` records bounded server queries; original sample features remain in the local source archive. `haiti_threshold_tiles.json` preserves the two publisher threshold rows intersecting the pinned Haiti boundary, including their global tile sample counts. `config.json` declares the 0.75 display sensitivity and estimated 90%-precision sensitivity; neither is an accepted inclusion policy. `inspection.json` contains the complete Jérémie summary and source hashes. `jeremie-acquisition.json` records all 18 pages and final feature count; no top-N truncation was used. `inputs.json` and the archive receipt pin inputs.

## Offline replay

Extract the local source archive to a scratch directory. It contains `google_jeremie.geojson`, `jeremie_study_area.geojson`, `haiti_threshold_tiles.json`, `boundary.json`, `departments.geojson`, the original historical ZIP, and `analysis/review_queue.json`. Use the pinned original bytes rather than rerunning a live query.

```sh
uv run --with pyshp==2.3.1 --with shapely==2.1.2 --with pyproj==3.7.2 python priority/infrastructure/buildings-haiti-audit-20261201/analyze_jeremie.py /path/to/extracted-inputs /tmp/building-replay /path/to/extracted-inputs/ro_jeremie_buildings.zip
cmp priority/infrastructure/buildings-haiti-audit-20261201/inspection.json /tmp/building-replay/inspection.json
python3 priority/infrastructure/verify_infrastructure.py
```

## Network probes

Acquisition scripts take an input/output scratch directory as their first argument. They require an already authorized Earth Engine account; they do not change billing, permissions or exports. Pin `earthengine-api==1.6.12`; geographic preparation also uses Shapely 2.1.2, pyproj 3.7.2 and pyshp 2.3.1. Provide the pinned `boundary.json`, `departments.geojson` and `ro_jeremie_buildings.zip` first. Run `prepare.py`, then `presence.py`, `acquire_jeremie.py` or `count_only.py` as needed. `query_gee.py` records attempted full regional aggregates, including failures; it is not required for offline checks. Requeries may have different retrieval times or source bytes. Do not overwrite the frozen inspection.

## Geometry and interpretation

Native Google footprints are selected by intersection with the historical study-area polygon, then clipped locally with positive-area inclusion. Historical geometry is already UTM zone 18N; Google is transformed from WGS84 into that CRS for area/overlap tests. Source invalid/empty geometries remain flagged, never repaired silently. Exact normalized geometry, repeated identifiers/Plus Codes and positive-area overlaps are separate checks. Intersection-over-union is descriptive; there is no overlap cutoff or merge rule.

Cross-source positive-area overlaps are many-to-many, not accepted building identities. Historical 2014/2016/2017 data and Google imagery underlying May 2023 inference are not contemporaneous reference/test observations. Overlap cannot estimate accuracy, recall, growth, demolition or disaster damage. Confidence is not a direct per-building probability or a nationally validated precision claim.

Google: CC BY 4.0, attributed to Google Research Open Buildings. National/project source conditions remain separate; files stay local, with no new redistribution or publication. [Findings and remaining limitations](../2026-12-01-haiti-buildings.md).
