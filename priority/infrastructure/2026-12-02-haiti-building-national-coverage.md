# Haiti buildings: full HDX country inspection

2 December 2026. The [HDX Haiti Google Building Footprints package](https://data.humdata.org/dataset/buildings-google-hti) provides a readable country download after Earth Engine aggregate requests timed out. Full-file geometry, attribute and overlap checks are now complete for this acquired inventory. This advances the [1 December assessment](2026-12-01-haiti-buildings.md); it does not erase the earlier query failures, establish national completeness or activate a runtime binding.

## Acquired source and meaning

HDX curates Google Open Buildings v3 with UN Geospatial Hub country boundaries. The ZIP is **239,168,926 bytes**, SHA-256 `c91b8714f235d993b600713e72088aebd3a70527fc551a8ffb862ffb1a82b9cb`. Catalogue size matches; every ZIP member passed CRC checking. The native geodatabase contains **3,957,905** MultiPolygon records in EPSG:4326, with unique snapshot-local `OBJECTID` values, `area_in_meters` and `confidence`. Plus Codes and Google source IDs are absent; do not use OBJECTID as a persistent cross-source identifier.

The underlying inference is May 2023; HDX's February 2026 file date is not a newer observation year. Imagery age still varies. HDX records **ODbL** for its curated database; retain that source condition rather than silently reusing the CC BY label from the direct Google route. Original files and complete review queues remain local outside Git.

All records pass basic nonempty/valid geometry checks; stored area is positive and confidence lies in the published domain. This establishes internal readability, not positional accuracy, current existence or inventory completeness. Confidence ranges from 0.6500 to 0.9820 and all stored values lie on a 0.0001 grid.

## Country and department counts

| Selection | Footprints with positive area |
|---|---:|
| Complete HDX country file | 3,957,905 |
| Pinned LSIB Haiti boundary | **3,908,076** |
| CNIGS/IHSI departmental union | **3,957,065** |

Boundary differences are explicit: 49,466 footprints intersect the national union but not pinned LSIB; 477 intersect LSIB but not that union. These are geographic-selection disagreements, not automatic data errors. HDX's original UN selection can also omit features that another boundary would include; clipping this file cannot recover them. These totals describe the acquired inventory, not a verified count of all real buildings in Haiti or the entire global Google asset under LSIB.

Department counts use an interior representative point of each LSIB-clipped footprint. This gives one assignment per footprint; 681 remain unmatched and none have ambiguous point assignments. A footprint can physically straddle departments, so this accounting convention must not replace its geometry in exposure work.

| Department | All mapped footprints | Confidence ≥0.75 sensitivity | Publisher tile 90%-precision sensitivity |
|---|---:|---:|---:|
| UNMATCHED | 681 | 345 | 155 |
| Artibonite | 639,853 | 378,909 | 176,458 |
| Centre | 314,794 | 181,952 | 81,695 |
| Grande-Anse | 116,553 | 69,053 | 32,034 |
| Nippes | 104,185 | 57,136 | 25,266 |
| Nord | 344,075 | 207,139 | 107,929 |
| Nord-Est | 139,082 | 91,566 | 52,937 |
| Nord-Ouest | 203,997 | 124,231 | 61,546 |
| Ouest | 1,527,575 | 847,539 | 375,416 |
| Sud | 289,852 | 165,490 | 74,645 |
| Sud-Est | 227,429 | 125,593 | 54,697 |
| Total | **3,908,076** | **2,248,953** | **1,042,778** |

All ten departments contain mapped footprints. The 0.75 sensitivity retains 57.5%; publisher tile-specific thresholds retain 26.7%. Tile `8ed` uses 0.822 and tile `8eb` uses 0.816, with inclusive comparisons. All selected native footprint centroids resolve to exactly one of these two tiles. These are sensitivity views, not approved inclusion cutoffs or Haiti-validated precision estimates. No low-confidence detection is silently turned into absence.

## Nationwide duplicate and overlap checks

No repeated OBJECTIDs or exact normalized native geometry duplicates were found across the complete acquired file. This does not exclude topologically equivalent polygons with different vertices, near duplicates or multiple detections of one real building.

The positive-area overlap scan covers every valid footprint selected by pinned LSIB: **701,155 pairs**, with maximum intersection-over-union **0.9171**. Every pair is retained in the private review queue; no area threshold, snapping, deletion or merge was applied. Partial overlap does not establish duplicate identity. Pair totals are not counts of duplicate buildings, and their areas cannot be added as a unique overlapped footprint. The summed clipped footprint area is 207.956 km² and includes overlaps; it is not a union-area or exposure result.

## Comparison with direct Google acquisition

Using the same historical Jérémie study polygon, HDX supplies **17,006** positive-area footprints versus **17,127** in the previous direct Google acquisition. The 121-feature difference remains explicit; do not call the two source routes byte-identical or infer why each missing detection was excluded without curation documentation.

All 17,006 HDX footprints have a unique mutual best-overlap candidate in the Google subset. Their minimum intersection-over-union is 0.99268. Candidate confidence values agree when rounded to four decimal places; maximum absolute numerical difference is approximately 2.98×10⁻⁸, with no change at the inspected 0.75 or 0.822 cutoffs for these candidates. This is a narrow local consistency check, not a validated identity join or nationwide equivalence claim. Other incidental neighbour overlaps are kept separate from these comparisons. Exact geometry and numeric representations still differ.

## Binding use and remaining holds

Keep direct Earth Engine access as the preferred hosted route where bounded requests work. The HDX file supplies an inspected country-scale fallback for summaries and geometry diagnostics, with its exact version, UN-boundary curation, reduced fields, source licence and missingness recorded. Do not concatenate HDX and Google inventories or silently swap their IDs. Formal source/binding registration and a runtime adapter remain separate from this technical check.

National aggregate and exact/partial duplicate checks are now completed **for this HDX inventory**; the prior Earth Engine aggregate timeout remains a preserved route limitation. Remaining needs are current country-endorsed footprints where available, identity review of overlap candidates, an agreed confidence inclusion policy, and validation appropriate to the Haiti pilot. Geometry alone establishes neither occupancy, function, households, current standing condition nor critical-facility identity.

Power lines remain in scope with their [mapped coverage and attribute gaps](2026-11-29-haiti-power-geometry.md). KBA provider approval and Brayden's hazard selection remain pending. No hazard exposure, damage, protection benefits, infrastructure severity bands or extra core opportunity variable is introduced.

## Reproduction

The [audit package](buildings-national-audit-20261202/README.md) pins source bytes, scripts, boundary inputs, native metadata, configuration, summary results and full review-queue hashes. A second full run checks deterministic reproduction. Raw data and complete candidate queues remain in the local source archive, not Git or a new external publication. This is bounded dataset inspection, not formal SRC/EV dataset intake.
