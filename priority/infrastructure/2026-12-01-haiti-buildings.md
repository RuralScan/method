# Haiti buildings: presence, confidence and Jérémie comparison

1 December 2026. Google Open Buildings v3 remains the provisional server-hosted footprint source. Checks now extend the earlier five-feature access test to every department and a complete subset for the historical Jérémie study area. No national inventory-completeness claim, automatic merge, new confidence default or runtime activation follows.

> **2 December follow-up:** [Full HDX country inspection](2026-12-02-haiti-building-national-coverage.md) now supplies country/department counts and nationwide exact/partial overlap checks for the acquired UN-boundary-curated inventory. Earlier GEE timeouts remain preserved; direct-Google/HDX equivalence and completeness are not assumed.

## Haiti presence and source limits

Read-only Earth Engine queries returned at least one footprint in **all ten departments**, intersected with the same pinned LSIB Haiti boundary used by previous diagnostics. These bounded samples establish presence only. They are not random samples, departmental building totals or validation of rural coverage. The source still represents May 2023 inference using imagery of varying ages, not a current December 2026 inventory. [Google Earth Engine catalogue](https://developers.google.com/earth-engine/datasets/catalog/GOOGLE_Research_open-buildings_v3_polygons).

Full national/regional aggregate queries exceeded the first 60-second request deadline. Those failures are retained separately from the successful presence and local geometry checks. Do not infer zero buildings, national totals, complete coverage or national uniqueness from a failed aggregate. A standalone national count also timed out at 240 seconds; the [query-status record](buildings-haiti-audit-20261201/query-status.json) preserves these holds.

## Confidence policy: retain sensitivity before adopting a cutoff

The publisher supplies estimated precision thresholds for S2 tiles. Two tiles intersect the pinned Haiti boundary:

| Source tile | Estimated 80% precision cutoff | Estimated 85% precision cutoff | Estimated 90% precision cutoff | Publisher tile samples |
|---|---:|---:|---:|---:|
| `8ed` | 0.700 | 0.760 | 0.822 | 7,716 |
| `8eb` | 0.696 | 0.751 | 0.816 | 26,290 |

Apply an inclusive `confidence >= cutoff` when reproducing these sensitivity views. Sample counts and estimates concern whole source tiles, not Haiti validation samples. Source confidence is distinct from estimated precision; 0.90 confidence is not the 90%-precision rule. Google's 0.75 map-display threshold is also not a locally calibrated acceptance threshold. Higher cutoffs trade detections retained against expected precision. [Publisher data format and quality guidance](https://sites.research.google/gr/open-buildings/).

**Proposed interim use:** retain all released footprints with confidence visible, alongside a tile-specific high-confidence sensitivity view. Do not silently discard lower-confidence assets or label them absent. Before operational counting, agree the inclusion policy for the pilot and check its implications against suitable local evidence. The present work adopts no cutoff.

## Complete Jérémie subset

The historical study-area polygon defines the comparison footprint. Earth Engine pagination acquired **17,127** Google polygons over 18 pages, without a confidence filter. All have valid, nonempty geometry and positive area inside the study polygon. The original historical ZIP contains **12,857** records: 12,856 valid positive-area polygons and one empty geometry. The two inventories differ in observation period, delineation and purpose.

| Check | Google v3 | Historical Jérémie inventory |
|---|---:|---:|
| Positive-area records in study footprint | 17,127 | 12,856 |
| Repeated source IDs | 0 | 0 |
| Exact normalized geometry duplicate groups | 0 | 1 pair |
| Positive-area overlap pairs within source | 3,911 | 784 |
| Maximum within-source intersection-over-union | 0.306 | 1.000 |

The historical exact duplicate pair has `OBJECTID` **2514 and 3504**. Retain both pending review. Google has no repeated Plus Codes in this subset. Partial overlaps can reflect delineation and mapping conventions; they are not proof of duplicate buildings. No records were deleted or merged. These results apply to Jérémie, not all Haiti.

Jérémie lies in tile `8ed`. Of 17,127 Google detections, **9,282 (54.2%)** pass the 0.75 display sensitivity; **3,248 (19.0%)** pass the publisher's 0.822 estimated-90%-precision threshold. This large change warrants an explicit policy rather than a hidden default. It does not demonstrate that excluded detections are false.

Without confidence filtering, 12,682 Google detections overlap at least one historical polygon, and 11,495 historical polygons overlap at least one Google detection. At the 0.822 sensitivity, those counts become 2,662 and 3,550 respectively. Matches are many-to-many; these are spatial comparisons, **not accuracy or recall estimates**. Temporal mismatch prevents interpreting unmatched features or differing counts as growth, demolition or disaster damage.

## Remaining binding limitations and next use

National geometry duplicates/overlaps remain unchecked; country and department totals require successful aggregation or another verified acquisition route. A detector footprint has no verified occupancy, function, current existence or critical-facility identity. Do not infer households, residents, schools or health facilities from building geometry alone. Missing detections may reflect model or imagery limitations, not absence of buildings.

Acquire suitable current CNIGS/MTPTC/local-authority footprints and source documentation for Haiti pilot areas. Replace the global fallback only where dates, coverage, geometry definitions and reuse conditions support the substitution. The historical urban Jérémie inventory cannot replace current rural or national data wholesale. Preserve source transitions and reconcile overlap; do not concatenate inventories.

Power lines remain active with their [coverage and attribute flags](2026-11-29-haiti-power-geometry.md). KBA provider approval and Brayden's hazard selection remain pending. No exposure, damage, people protected, protection benefits or infrastructure severity classes were computed. The nine core opportunity variables remain unchanged.

## Reproduction and preservation

[Audit package](buildings-haiti-audit-20261201/README.md) gives acquisition metadata, source hashes, confidence inputs, full local duplicate-review queue and replay commands. Original data and page samples are preserved locally outside Git; no new external publication or redistribution occurred. Google CC BY 4.0 attribution and historical source conditions remain separate. This bounded technical inspection does not register dataset contents as formal SRC/EV evidence or activate a T1/BIND release.
