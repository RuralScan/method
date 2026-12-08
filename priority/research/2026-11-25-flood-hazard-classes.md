# Flooding: proposed river-inundation classes

**Update, 5 December 2026:** Brayden selected JRC **RP20**, superseding the unselected RP100 candidate below. The four depth classes remain proposed. [Guidance and pinned runtime alignment](2026-12-05-heat-flood-runtime-alignment.md).

25 November 2026. Next variable in the nine-problem review. Proposal only: no flood classes or default return period approved. [Brayden's confirmation is requested](2026-11-25-climate-hazard-alignment.md).

Measure: modelled river-flood inundation depth, in metres, for a declared return period. A 100-year scenario is a candidate because GloFAS publishes it as a standard static display; it is not yet the selected RuralScan default. A return period describes event probability, not a prediction that the event occurs regularly every 100 years. Compare classes only within the same scenario.

The [official CEMS flood-inundation documentation](https://confluence.ecmwf.int/plugins/viewsource/viewpagesrc.action?pageId=340780077), subsection “Global 'Flood hazard 100 year return period' layer”, and its linked legend publish depth bands 0.09–<1 m, 1–<3 m, 3–<10 m and ≥10 m, with permanent water separate. Proposed four-label crosswalk:

| RuralScan display | Published depth category / condition |
|---|---|
| None / very little | Confirmed not flooded within assessed coverage for the selected scenario |
| Low | 0.09 to below 1 m |
| Medium | 1 to below 3 m |
| High | 3 to below 10 m, or 10 m and above |

Rationale: retain the published category breaks and combine the two deepest bands. These labels summarize depth, not expected damage, safety for people, crop loss or NbS protection benefits. Preserve native depth and category. The lowest class does not mean no flood risk under other scenarios or flood mechanisms.

The legend alone does not settle data encoding for dry land, masked cells or depths below 0.09 m. Verify those states in the selected distribution before producing classes. Missing coverage, permanent water and spurious depths must retain explicit flags; they must not become None. Use verified native categories where available; do not substitute the existing upper-inclusive numerical convention for this legend's lower-inclusive bands.

The [official Earth Engine catalogue](https://developers.google.com/earth-engine/datasets/catalog/JRC_CEMS_GLOFAS_FloodHazard_v2_1) offers `JRC/CEMS_GLOFAS/FloodHazard/v2_1`, with separate depth/category bands for seven return periods (10, 20, 50, 75, 100, 200, 500 years), plus permanent-water and spurious-depth masks, at about 90 m. Prefer this hosted route if it meets the use case; the candidate has not been sampled or accepted here. Band descriptions/ranges are not a complete category decoder.

CEMS documentation limits GloFAS river simulations to catchments exceeding 500 km²; pluvial and coastal flooding are excluded. Consequently this is a river-flood screening layer, not complete flooding coverage. It does not establish protection by existing defences or site-level engineering performance. Reuse a verified selected scenario for [infrastructure exposure](../infrastructure/README.md), keeping inventory coverage and assessed denominators explicit.

Original official documentation, catalogue HTML and inspected legend PNG are archived with the drought verification packet: `0_Methodology_&_Frameworks/priority_classification/drought_flood_alignment_2026_11_25/reviewed_sources.zip`, SHA-256 `0ef2fd6ddbe77574a1ddc76f208a69fc59cf5ad8be033aa25822dbcfe5c2bfc4`. The legend was inspected on a white background because its source image has transparency. Remote team access was not checked.

## RP20 alignment and retained holds — 5 December 2026

Use the existing four-class proposal with `RP20_depth` (and its verified native category, where available). This is the selected 20-year river event, approximately 5% annual exceedance probability under the return-period model. The official Earth Engine catalogue explicitly states that per-return-period categories use the GloFAS static legend; the legend was visually rechecked and retains 0.09–<1, 1–<3, 3–<10 and ≥10 m. Thus its depth crosswalk can be proposed for RP20 without pretending RP100 and RP20 describe the same event. Exact 1 m is Medium; exact 3 m is High.

Brayden's **>0.5 m project-risk threshold** is kept separately. A location at 0.6 m can be Low in the descriptive opportunity depth scheme and exceed the investment-risk screen; the different questions and labels must remain visible. Low does not mean safe.

The draft runtime's `blank=0` and `unmask(0)` do not settle the dry-land/coverage distinction. None/very little requires confirmed dry land within an assessed domain. Keep unknown coverage, permanent water, flagged spurious depth and unresolved sub-0.09 m values unassessed. The approximately 90 m river model omits pluvial/coastal mechanisms and small catchments; no Haiti coverage test or national flood-source validation is claimed here.

Aqueduct coastal flooding stays in scope under the same flooding concern, with its own scenario. Runtime currently proposes 2050/RCP4.5/RP25, median sea-level projection, subsidence included. These are draft settings, not the river baseline scenario. Do not combine them by a maximum or silently label both RP20. Applying the river bands to coastal depth would be a separate descriptive adaptation, not published Aqueduct severity classes; leave that transfer pending until scenario, valid-domain and depth encoding are resolved. Infrastructure overlays retain each scenario and inventory-coverage limitations separately.

[Follow-up: flood-model basis and sector-risk distinction](2026-12-05-heat-sector-review-and-flood-basis.md#what-the-flood-classification-actually-measures). These classes describe depth, not common damage severity across crops, people and infrastructure.

## Haiti check of the RP20 depth classes

**Approved 8 December 2026 for opportunity mapping.** Use raw modelled depth in metres for the opportunity classes. In the Artibonite valley test window the Earth Engine RP20 category band grouped depths on both sides of 1 m into code 2. Applying the JRC GeoTIFF category codes to that hosted band would label shallow flooding Medium. The continuous depth band preserves the distinction. [Earth Engine catalogue](https://developers.google.com/earth-engine/datasets/catalog/JRC_CEMS_GLOFAS_FloodHazard_v2_1) · [JRC v2.1.2 producer definitions, F02](https://jeodpp.jrc.ec.europa.eu/ftp/jrc-opendata/CEMS-GLOFAS/flood_hazard/README.txt)

| Opportunity class | Rule for the selected river event | Cells in test window |
|---|---|---:|
| None / very little | Independently confirmed dry land within the modelled domain | 0 confirmed |
| Low | Valid depth ≥0.09 and <1 m | 3,025 |
| Medium | Valid depth ≥1 and <3 m | 879 |
| High | Valid depth ≥3 m | 17 |
| Unassessed | Permanent water, flagged spurious depth, missing coverage or unresolved shallow/background value | 53,535 |

The nominal 90 m window covers 57,456 grid cells centred near 19.23°N, 72.55°W. Of these, 19,970 carried the permanent-water flag **and** had a valid depth. A further 33,565 carried producer depth nodata (−9999) and category nodata (255). No spurious-depth flag or explicit dry value occurred. The minimum positive depth was 0.10 m; the 0.09 m display boundary comes from the published legend. Counts are for this test window only. They do not measure national coverage, flood frequency, damage or safety for livelihoods.

The producer reclassified raster had 10,525 code-1 cells and 13,305 code-2 cells before auxiliary exclusions. Over the same native-grid window, Earth Engine returned 23,830 code-2 cells spanning 0.10–2.984 m, and 61 code-3 cells spanning 3.000–3.113 m. Record the source version, band and geometry for each assessment. Keep a masked depth unassessed unless an assessed-domain source explicitly identifies dry land. This check does not validate the coastal scenario. [Native input hashes, boundaries and results](flood-rp20-haiti-20261208/inspection.json) · [GeoTIFF replay](flood-rp20-haiti-20261208/check.py) · [Earth Engine replay](flood-rp20-haiti-20261208/earth_engine.py)
