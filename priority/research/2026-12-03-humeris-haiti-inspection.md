# HUMERIS: Haiti access, units and classification fit

**Subsequent decision, 3 December 2026:** Pete [approved OpenLandMap-soildb for the soil-carbon component](2026-12-03-openlandmap-soil-source-decision.md). That decision supersedes the soil-source recommendation status in this historical review; scientific limitations and other pending decisions remain.

3 December 2026. Pete authorised investigation following the [BGB/SOC review](2026-12-03-bgb-soil-carbon-deep-review.md), and consultation with the existing CDH **Climate Asset GitHub** chat. Research and diagnostic findings below do not approve a replacement binding.

## Finding

**HUMERIS is accessible and useful for soil-carbon concentration context or trend sensitivity. It is not a direct carbon-stock-loss replacement for OpenLandMap.** Annual OC units and Haiti access are now resolved. Stock conversion, change uncertainty and source-edition equivalence remain unresolved.

| Check | Result | Implication |
|---|---|---|
| Annual series | Authenticated GEE query returned 39 images, IDs 1985–2023, one `b1` band per image. | Annual access verified; no need to request global raster files for a bounded query. |
| Native support | EPSG:4326, 0.008983152841195215° cells; nominal 1 km; published depth 0–30 cm. | Broad landscape context; interpolation cannot create field-scale accuracy. |
| Annual OC units | Organic carbon content **g/kg soil**; decode `b1 × 0.01`. | Concentration, not t C/ha stock. Unit/scale hold closed for this annual band only. |
| Haiti 2023 valid mask | **94.8706%** of pinned-boundary native-grid area. | Approximately 5.13% unassessed, not zero carbon. |
| Haiti 1985 / 2000 valid masks | **96.1279% / 95.6451%**. | Footprint changes over time. |
| Common 2000–2023 endpoints | **94.6865%**. | Compare identical valid spatial support. This diagnostic pair does not select the classification period. |
| Common support across all 39 years | **93.8283%**. | Full-series comparison requires a smaller common footprint. |
| Statistics asset | `mean`, `median`, `sd`, `kendall`. | Temporal variability is not prediction error. Do not use `sd` as change uncertainty. |
| Uncertainty collection | Four images, one per property; OC has `uncert_half`, with no year. | No annual endpoint-error series established. Band name does not establish interval coverage, units or multiplier. |
| Reuse and version | Mendeley v3 states CC BY 4.0; live GEE metadata pinned in audit. | GEE assets are not explicitly version-labelled v3; byte equivalence to that deposit is unverified. |

Coverage comes from [retained calculations](humeris-audit-20261203/summary.json), using the existing LSIB boundary, native grid, cell-centre inclusion and pixel-area sums. It is numerical mask coverage, not Haiti-specific scientific validation. The [audit](humeris-audit-20261203/README.md) preserves 27 small diagnostic samples spanning nine WorldCover strata, metadata, hashes and replay script. No national mean carbon or loss classes were calculated.

## Scientific checks

The supplement was recovered through the [Europe PMC package endpoint](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13229180/supplementaryFiles). Tables S1 (PDF p.2), S2 (p.6) and S8 (p.15) were visually checked. S1 specifies OC concentration in g/kg. S2 describes multiplying targets by 100 for storage; the [author's GEE example](https://github.com/samapriya/awesome-gee-community-datasets/issues/452) independently shows annual rasters divided by 100.

Table S8 reports OC random-forest validation: original-scale **CCC 0.758, RMSE 80.04 g/kg, MAE 30.99 g/kg, R² 0.636**; log-space CCC is **0.906**. These are prediction-validation metrics, not Haiti pixel errors or change-detection accuracy. A held-out-year test also predicts concentrations; it does not by itself validate paired stock changes. The recovered supplement's hash and locators are in [sources.json](humeris-audit-20261203/sources.json).

The [main paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC13229180/) describes uncertainty via a model of absolute residuals. That does not supply a calibrated confidence interval for a difference between years. The separately observed `uncert_half` asset needs its own documented interpretation; no assumption that it uses annual OC's scale or a particular confidence level is made.

## Consequences for the simple classification table

1. **Keep concentration trends as context/sensitivity.** Concentration loss cannot silently enter the approved carbon-stock-loss classes.
2. **Retain OpenLandMap provisional stock-change context.** HUMERIS is an additional comparison, not a demonstrated accuracy improvement or approved replacement.
3. **If stock conversion is later pursued**, specify depth, compatible bulk density and coarse-fragment corrections, plus their temporal assumptions and uncertainty. A fixed bulk density is an assumption, not evidence of unchanged soil mass. No conversion was performed here.
4. **Use common valid cells for change.** Missing or uncertain cells remain unassessed; agreement between products sharing observations does not independently validate change.

Fixed global positive-loss terciles remain the approved approach per declared carbon component/product/period. Numeric cuts and the higher-of-soil/woody combination remain unresolved; no None/very-little cutoff is introduced. BGB remains a separate pool within the one carbon concern. Infrastructure remains active as a [separate overlay](../infrastructure/README.md); Brayden's hazard-variable confirmation and KBA access holds are unaffected.

## CDH consultation

At Pete's request, the existing **Climate Asset GitHub** chat (`01a1d3f8-e3a4-7873-b510-e95dbbbc47f8`, local host) was asked for global BGB/SOC alternatives and HUMERIS caveats. It checked its catalogue/provider context and did not establish a stronger replacement. Its recommendation was HGB for living-root stock context, soildb for provisional SOC-stock change and HUMERIS for concentration-trend sensitivity. It specifically flagged separate uncertainty-band decoding, correlated endpoint errors, common spatial support and shared training data.

This is a cross-chat research suggestion, not independent expert peer review or source approval. Primary evidence and direct GEE results above remain the basis for the finding. No external email or team message was sent.

## Remaining bounded questions

- What exactly does `uncert_half` encode: unit, scale, calibration, confidence interpretation and temporal scope?
- Which immutable GEE revision corresponds to the published v3 release?
- Is there validated paired SOC-stock-change evidence that supports using HUMERIS for loss severity after conversion?

Those questions remain scientific/source-contract holds. They do not prevent retaining HUMERIS as concentration context. This inspection closes the unit and Haiti-access questions without expanding the nine-variable scope or activating a runtime binding.
