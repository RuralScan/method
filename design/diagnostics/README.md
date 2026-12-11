# Artibonite electrical exposure diagnostic

Pinned presentation export of the critical-infrastructure session, 11 December 2026. This is a full Artibonite department diagnostic, without rural or opportunity-space masks. It is separate from the Sierra Leone illustrative maps and is not recalculated by their controls.

Source artifacts:

- `output/artibonite-electrical-wb25-20261211/asset-results.csv`, `results.json`, `verification.json`: sites/components audit and World Bank RP25 overlay (11 December).
- `output/artibonite-power-wb-20261210/README.md`: route lengths for World Bank RP25 (10 December). Exact copied totals: mapped 6.556253 km; positive overlap 3.583354 km; blank 2.972899 km. Display rounded to three decimals.

These outputs were supplied from `/Users/pstewarda/Documents/rprojects/ruralscan/`. CSV and verification are copied unchanged. The presentation JSON preserves record results, source artifact SHA-256 and analytical input hashes; it is not a replacement inventory. No geometry or raster cache is included. Record links point to live OSM and are identifiers, not guarantees of unchanged current tags. OSM attribution: © OpenStreetMap contributors, ODbL. Department boundary comes from the pinned CNIGS/IHSI dataset; no boundary geometry is redistributed.

Scenario: World Bank Haiti, 25-year return period, revised June 2021 raster, native 10 m cells, depth in metres. Points use containing-cell depth. Polygons use exact positive-area cell intersections, independently checked against merged class polygons; edge-only contact does not contribute. Polygon display depth is the maximum positive intersecting depth, not depth throughout the polygon. Display classification uses raw values; visible depths are rounded.

All positive depths count as overlap. Bands remain 0.09–<1 m, 1–<3 m and ≥3 m. Eight records are entirely blank; one positive-overlap substation polygon is partly blank. No records intersect valid zero-depth cells. Blank means outside mapped flood footprint with physical interpretation unresolved, not dry or necessarily unmodelled.

Keep sites, components, held identities and route kilometres separate. Do not infer independent facility counts, equipment inundation, capacity, outages, customers served or NbS protection. No new scoring eligibility follows from this diagnostic.

Regenerate the HTML panel from the pinned presentation JSON with `python3 design/build-electrical-diagnostic.py`. This performs no hazard analysis or scientific rule changes.
