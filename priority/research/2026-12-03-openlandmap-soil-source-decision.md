# OpenLandMap soil-carbon source decision and methods rationale

## Decision and authority

**Subsequent calibration:** the [numerical calibration](2026-12-03-soil-carbon-classification-calibration.md) supplies approved 1.2 and 3.6 t C/ha cutoffs with a pinned 0–30 cm, 2000–2005 versus 2020–2022 reference and uncertainty treatment. Pete separately approved those settings on 4 December 2026; the exact approval is linked below. Original decision boundaries below are preserved.

**Approved source selection, 3 December 2026:** use **OpenLandMap-soildb** as the global source for the soil-carbon component of the carbon-loss opportunity variable, retaining its provisional interpretation as modelled stock-change context.

Pete's instruction: “ok go with openlandmap, but make sure you have logged/recorded the analysis we have done to back up the decision and help inform the methods.”

This selects the source family and records the scientific rationale. Exact release assets, assessment period, quality treatment and numerical class calibration still need to be specified before a scored application. Source approval does not claim validated Haiti stock-loss accuracy or activate a runtime binding.

## Why this source was selected

The intended measure is **soil organic carbon stock decline per area, for a stated depth and period**. OpenLandMap supplies soil-carbon density, supporting stock estimation through the documented depth conversion. HUMERIS supplies carbon concentration in g/kg soil; stock conversion would additionally require compatible bulk density, coarse-fragment treatment and assumptions about their temporal behaviour. OpenLandMap therefore more directly matches the selected measure.

Both products have peer-reviewed methodological publications. Hengl et al. (2026), [OpenLandMap-soildb, Earth System Science Data](https://essd.copernicus.org/articles/18/989/2026/), documents model inputs, density/content products, spatial-block and held-out-year validation, and prediction intervals. Dalle Vaglie et al. (2026), [HUMERIS, Proceedings of the National Academy of Sciences](https://www.pnas.org/doi/10.1073/pnas.2534913123), documents annual soil-property reconstruction and validation. HUMERIS has the longer annual record. Neither publication supplies the project's severity bands or establishes superiority in a shared independent Haiti test.

**Selection rests on metric fit and fewer additional stock-conversion assumptions. It is not a claim of demonstrated higher accuracy, nor a preference based on pixel size or journal prestige.** OpenLandMap's nominal 30 m grid does not establish independently accurate 30 m change. Reported validation metrics must retain their scale and target; log-space concordance cannot be compared directly with original-scale concordance.

## Evidence trail retained

| Record | Contribution to the decision |
|---|---|
| [Carbon follow-up and initial Haiti inspection](2026-11-26-carbon-loss-followup.md) | Separates soil, woody biomass and omitted pools; documents actual access, native samples and uncertainty. |
| [Global carbon scientific comparison](2026-12-03-carbon-dataset-scientific-review.md) | Compares woody/emissions/soil alternatives, methods, validation, temporal support, platforms and reuse. |
| [BGB and soil-carbon deep review](2026-12-03-bgb-soil-carbon-deep-review.md) | Examines root-stock limitations, further soil alternatives, change-validation literature and Haiti field studies. |
| [HUMERIS inspection and CDH consultation](2026-12-03-humeris-haiti-inspection.md) | Resolves annual OC units/scale and Haiti access; records uncertainty and stock-conversion limits, plus cross-chat suggestions. |
| [OpenLandMap/CTrees diagnostic audit](carbon-loss-audit-20261126/README.md) | Preserves source metadata, diagnostic observations, uncertainty checks and reproducibility records. |
| [HUMERIS diagnostic audit](humeris-audit-20261203/README.md) | Preserves the 39-year inventory, native-grid coverage, 27 sample locations, decoding evidence, source locators and hashes. |

The comparison was a bounded scientific desk review with technical diagnostics, not an exhaustive systematic review or independent product-validation experiment. Primary papers and producer documentation support the findings. CDH consultation contributed research suggestions, not independent expert peer review. Earlier proposals and rejected alternatives remain available rather than being overwritten as if the choice had always been settled.

## Methods text

Soil-carbon loss is represented by modelled decline in soil organic carbon stock over a declared depth interval and assessment period. OpenLandMap-soildb is selected as the global input because it supplies carbon-density estimates suitable for depth-integrated stock estimation. The alternative HUMERIS series describes carbon concentration and would require additional soil-mass information and temporal assumptions to estimate stock change. Source selection is based on compatibility with the target measure; no common independent comparison has established that OpenLandMap predicts local change more accurately.

Each application records the source edition, density definition, depth, units, native spatial support, assessment periods, conversion and aggregation choices, and assessed footprint. Comparisons use compatible spatial support across periods. Missing or unreliable values remain unassessed. Separate endpoint prediction intervals do not establish uncertainty in their difference, and fine output cells do not imply equally fine change-detection accuracy. Suitable national or local data may replace the global default through a documented context-specific binding after checking comparable pools, depths, periods, coverage and uncertainty.

Positive modelled soil-carbon losses are classified using fixed global reference terciles for the specified component, product and period. These are relative scoping classes, not published ecological-damage thresholds. Numerical boundaries require a recorded reference sample and quality treatment. No None/very-little cutoff is currently justified; a valid nonpositive difference may be reported as no modelled net decline in the assessed pool and period. Soil-carbon decline is not total ecosystem carbon loss, direct annual emissions or an estimate of achievable NbS mitigation.

## Approval boundaries and configuration

| Item | Current status |
|---|---|
| OpenLandMap-soildb for global soil-carbon component | **Approved source choice** by this decision. Interpretation remains modelled stock-change context. |
| Fixed global positive-loss tercile approach | Previously approved, 2 December 2026; retained. |
| Exact edition/assets, depth, period, uncertainty treatment and numeric cutoffs | Not finalised by this approval. Earlier inspected assets and periods are evidence, not silent defaults. |
| HUMERIS | Retained concentration-context/sensitivity alternative; not selected as the stock-loss default. |
| Root stocks / root loss | Prior review and coverage limits retained; this decision does not approve a new BGB-loss component. |
| Woody dataset and higher-of-soil/woody combination | Separate decisions; this approval does not resolve them. |
| Runtime status | Not activated or claimed ready. |

The [classification table](../classifications/README.md), [visual decision table](../visual-scope.md) and [binding index](../bindings/README.md) link this decision. The [priority methods guide](../README.md#soil-carbon-source-and-interpretation) carries its operational interpretation. On preparation of an accepted T1/BIND record, link this rationale and retain the exact dataset/field/depth/period/unit/quality contract and any country override. No analytical schema columns or historical evidence-pinned candidate rows are reshaped by this record.

Infrastructure remains in the [separate active scope](../infrastructure/README.md). Climate-hazard confirmation and KBA access holds are unaffected.

**4 December 2026 acceptance:** Pete approved the [soil numerical classes and settings](2026-12-03-soil-carbon-classification-calibration.md), retaining the documented uncertainty and coverage limitations. The [exact approval](soil-carbon-calibration-20261203/approval-20261204.json) supersedes earlier pending-calibration language; source and numerical acceptance do not activate runtime or approve the separate soil/woody combination.
