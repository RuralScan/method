# Haiti IPC geometry: repair diagnostics and conflicting footprints

2 December 2026. Follow-up to the [approved acute classes](2026-11-27-food-insecurity-approved.md). The original 27 November acquisition remains unchanged. No new download, provider contact, spatial-score release or adopted geometry repair is claimed.

**The two invalid polygons can be made valid consistently by two algorithms, but this does not resolve the complete spatial binding.** Candidate repaired polygons cover 96.85% of the pinned Haiti boundary, with 8.20 km² assigned conflicting native phases by overlapping polygons. Eight assessment areas still have only point representation. Keep the complete assessment table available as source context; do not present a complete classified footprint.

## What the new check resolves

The [reproducible audit](ipc-geometry-audit-20261202/README.md) reads the exact original GeoJSON, the previously workbook-reconciled inspection and the approved class CSV. Thirty unique assessment records retain native phase, date, population, confidence, humanitarian-assistance and famine-risk fields. Repeated map representations agree on these fields and are counted once: **11,224,797 analysed people, including 5,943,469 in Phase 3+**. These are provider assessment totals, not estimates allocated to the candidate polygons.

The diagnostic now uses the **approved** phase crosswalk rather than the historical proposal file. It retains the mandatory Phase 5 flag even though this release contains only Phase 3 and Phase 4. Twenty records have valid polygon representation, two have invalid polygons and eight have point-only representation. Every record's spatial score stays unreleased pending footprint review. Approved phase meaning and source-area geometry readiness remain separate.

The source is the [official IPC Haiti analysis](https://www.ipcinfo.org/ipc-country-analysis/details-map/en/c/1165467/?iso3=HTI), current period **1 September 2026–28 February 2027**, analysis ID `87143457`. This audit does not fetch a newer release or use the projected period. Preserve the original five-phase label beside any future four-class display.

## Repair comparison

Shapely 2.1.2 provides `linework`, which preserves input edges while rebuilding polygon interiors, and `structure`, which assumes shells and holes are correctly designated. Agreement is a useful computational diagnostic, not independent confirmation of the provider's intended boundary. [Official method documentation](https://shapely.readthedocs.io/en/2.1.2/reference/shapely.make_valid.html).

| Invalid source polygon | Candidate repaired area (km²) | Polygon parts | Difference between repair footprints |
|---|---:|---:|---:|
| Nippes HT01 | 637.726844 | 4 | 0 km²; topologically equal |
| Ouest HT07+HT03 | 2,438.949815 | 7 | 0 km²; topologically equal |

Both methods produce valid MultiPolygons without collapsed line/point remnants for these two features. Their binary encodings differ, so the audit records both hashes and compares topology explicitly. Areas computed from the original invalid rings are retained only as diagnostics: they are not a valid reference footprint against which to claim repair accuracy. No repaired vector is substituted into the original export.

## Coverage and overlap

All overlays use native WGS84 geometry, with resulting area measured in EPSG:6933. Coverage denominator is the pinned LSIB Haiti fallback boundary, not a national endorsement or assessment-population denominator.

| Diagnostic subset | Polygons | Boundary coverage | Uncovered area (km²) | Sum of polygon areas minus union (km²) | Union of overlaps carrying different phases (km²) |
|---|---:|---:|---:|---:|---:|
| Originally valid polygons only | 20 | 85.6467% | 3,892.15 | 11.60 | 7.97 |
| All polygons, using candidate repairs | 22 | 96.8460% | 855.28 | 17.05 | 8.20 |

The sum-minus-union measure counts repeated coverage multiplicity; it is not necessarily the geographic union of all overlaps. The cross-phase figure explicitly unions conflicting overlap geometries, avoiding repeated counting. Fifteen candidate polygon pairs have positive-area phase conflicts. Largest examples are Sud HT01 et HT07 versus Sud HT08 (about 2.10 km²) and Nippes HT07 + HT08 versus Sud HT01 et HT07 (about 1.73 km²). Full pair identities and areas are retained in the audit. No minimum overlap size is silently discarded.

Do not resolve conflicts by first feature, highest phase, averaging, rasterization order or unreviewed sliver deletion. Where a future adapter cannot establish a unique applicable source area, retain an explicit geometry-conflict state with no score. A later provider-corrected partition can supersede this snapshot through a new versioned inspection.

## Points and outstanding footprint limits

Eight point-only areas represent **2,664,521 analysed people**. Thirteen point features include repeated markers and markers for three polygon-backed areas. The audit checks each marker against candidate polygons; some point-only markers lie within another assessment area's polygon, while others do not. No marker falls inside a different-phase candidate polygon in this snapshot. That observation does not establish the missing area's extent or remove possible population/footprint nesting.

Do not buffer markers, assign whole municipalities from names, or add their populations to overlapping polygon totals. Poor/very-poor urban groups and displaced populations are not automatically wall-to-wall administrative units. The 855 km² uncovered polygon area cannot be interpreted as the spatial footprint of those 2.66 million people. Provider-supplied footprints or explicit non-spatial applicability rules remain needed.

## Binding hand-off

Resolved: reproducible repair-method comparison; complete overlap pair queue; distinction between same-phase and conflicting-phase overlaps; marker containment diagnostics; approved crosswalk attached to deduplicated source records with native flags preserved.

Still held: adoption of repaired geometry; authoritative partition/exclusion handling; point-only footprints; accepted T1/BIND adapter and spatial score release. No new classification or scientific threshold is introduced. ENSSAN remains separate household-prevalence context, with its existing Ouest/camp geography and weighting gaps. IPC-derived values retain **CC BY-NC-SA 3.0 IGO** conditions and IPC attribution; no endorsement or broader downstream permission is implied.

[Infrastructure](../infrastructure/README.md) remains active, including roads, schools, health, power lines, buildings and national-source replacement needs. KBA approval and Brayden's hazard choices remain pending in the recorded workstream; this inspection does not assert a fresh inbox check.
