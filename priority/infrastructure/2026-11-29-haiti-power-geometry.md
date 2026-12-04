# Haiti power lines: coverage, geometry and identity checks

29 November 2026. Full inspection of the already acquired OSM power-line snapshot advances the next remaining infrastructure binding. This is mapped linework, not an authoritative utility network, complete national inventory, circuit count or hazard-exposure result. Existing [national acquisition gaps](2026-11-26-haiti-national-infrastructure.md) remain open.

## Result

| Native power tag | Haiti-intersecting ways | Clipped mapped length (km) |
|---|---:|---:|
| `line` | 259 | 153.497 |
| `minor_line` | 51 | 31.994 |
| `cable` | 0 | 0.000 |
| Total | **310** | **185.491** |

All returned ways have positive length within the pinned LSIB Haiti boundary. All pass basic geometry validity and simplicity checks; no geometry was repaired. Repeating the clip against the CNIGS/IHSI department union gives the same count and length within numerical precision. This does not establish either boundary's legal authority or completeness of the query.

The OSM base timestamp is **26 November 2026, 21:52:35 UTC**; its administrative-area index is dated 17:04:01 UTC. No refreshed extract is implied by this 29 November analysis. The original query selects ways tagged `power=line`, `minor_line` or `cable` using the Haiti OSM administrative-area selector. It is not a complete retrieval of all electrical assets, relation-only records, lifecycle-prefixed tags, substations or service connections. The [documented area filter](https://wiki.openstreetmap.org/wiki/Overpass_API/Overpass_QL#By_area_(area)) includes ways with points on segments inside the area, but does not guarantee boundary-only matches. Its indexed OSM area can lag source edits and differs from the later diagnostic boundaries. Clipping cannot recover assets omitted by the query or absent from OSM.

OSM distinguishes [power lines](https://wiki.openstreetmap.org/wiki/Tag:power%3Dline), [minor lines](https://wiki.openstreetmap.org/wiki/Tag:power%3Dminor_line) and [insulated cables](https://wiki.openstreetmap.org/wiki/Tag:power%3Dcable). These native labels do not independently validate voltage, engineering classification or operation. Zero returned cable ways does not establish absence of underground networks.

## Geographic presence

| Department | Intersecting ways | Mapped km |
|---|---:|---:|
| Artibonite | 20 | 6.556 |
| Centre | 15 | 42.364 |
| Grande-Anse | 0 | 0.000 |
| Nippes | 6 | 1.478 |
| Nord | 10 | 6.714 |
| Nord-Est | 4 | 1.942 |
| Nord-Ouest | 0 | 0.000 |
| Ouest | 256 | 126.435 |
| Sud | 0 | 0.000 |
| Sud-Est | 0 | 0.000 |

Linework occurs in **six departments**. Grande-Anse, Nord-Ouest, Sud and Sud-Est have no returned linework: their inventory coverage is unknown, not evidence of no electricity infrastructure. Department way counts overlap when a way crosses a boundary and must not be summed as distinct ways. Lengths are clipped separately; all mapped line length is assigned, with only floating-point residual between the departmental sum and union-covered length. No country coverage percentage can be calculated without a defensible reference inventory.

## Duplicates and flags

No repeated OSM way IDs, exact normalized geometry groups or topologically equal full-geometry pairs were found. **One pair shares 7.464 m** of linework: `way/48646970` and `way/48646971`. Keep both pending review; coincident routes can represent separate circuits. Geometric union length is 185.483 km, compared with 185.491 km summed ways. The union is a geometry diagnostic, not an accepted deduplicated network total.

Two further ways have conflicting asset tags: `way/49063604` has `building=yes`; `way/308796677` has `highway=path`. Both remain in the descriptive total and the review queue; neither is endorsed as a verified electrical asset. No automatic deletion, merge, snapping or topology repair was applied. Near-parallel lines, fuzzy duplicates, electrical connectivity and distinct circuit identity were not established. Passing an exact-overlap check does not establish uniqueness.

## Attribute completeness and binding limits

Voltage is missing for **272/310** ways (87.7%). The 38 populated values comprise 30 tagged `69000` and eight tagged `115000`; do not infer voltage for other ways or convert tag counts into distinct transmission circuits. Operator is missing on **277/310** ways (89.4%); the other 33 say `EDH`, which is a contributor-supplied tag rather than utility verification. Names are missing on 309 ways, reference identifiers on 308, and explicit `location` on all 310. Retain native values and unknown states.

There is no established current operating status, capacity, customer count, service reliability or dated field verification. A recent OSM snapshot does not supply those facts. Seek EDH and relevant operators' dated GIS inventories, including transmission/distribution geometry, voltage, status, source coverage and permitted sharing. National data should replace the global fallback only over the verified geography, dates and asset types; do not concatenate overlapping networks.

Use this binding provisionally for **mapped line context**, with inventory gaps visible. Exposure needs a selected hazard footprint and explicit intersection definition; outage, downstream impacts or avoided damage cannot be inferred from overlap alone. Brayden's hazard choices remain pending. No infrastructure severity classes, weights or runtime T1/BIND activation are introduced.

## Reproduction and continuing scope

The [audit directory](power-haiti-audit-20261129/README.md) records exact inputs, code, configuration, source timestamps, full overlap/flag records and geodesic length calculations. The original OSM response and national departmental polygons remain in their existing source archives outside Git. © OpenStreetMap contributors, ODbL; CNIGS/IHSI departmental reuse terms remain unspecified. Repository licensing does not relicense source data.

**Buildings remain in scope:** Google Open Buildings v3 is the selected server-hosted fallback, but its earlier five-feature diagnostic establishes access only. Broader Haiti coverage, confidence inclusion policy and footprint duplicates remain to check; current CNIGS/MTPTC/local-authority inventories are still needed. The historical Jérémie inventory cannot substitute for nationwide current rural coverage. KBA provider approval and Brayden's climate-hazard choices remain separate holds.
