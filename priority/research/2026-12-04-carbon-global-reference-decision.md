# Carbon-loss classes: global reference and contextual review

**Subsequent decision, 4 December:** Pete separately approved the [woody numerical classes and limitations](woody-carbon-calibration-20261204/approval-20261204.json). The original global-reference ruling below is retained as recorded; its then-pending woody numerical status is superseded by that approval. Combined scoring and runtime activation remain unresolved.

Decision recorded 4 December 2026. Pete approved logging this ruling and opening a pull request for the accumulated classification and dataset research (reply: “hmm ok. log this decision and raise PR for the work we have not committed yeat”). Scientific decision ID: `carbon_loss_global_reference`.

## Ruling

Use a fixed global reference for the default soil-carbon and woody-carbon loss bands, calibrated separately for each component, dataset release and observation period. Do not recalculate terciles automatically for each country, region, project boundary or World Bank income group. A globally sourced dataset and a globally calibrated classification are distinct choices; record both.

The classes describe **relative modelled carbon-loss magnitude within the stated global reference**, not universal ecological-damage severity, restoration feasibility, recoverable carbon or a measured treatment effect. Keep source quality and uncertainty alongside magnitude. Missing, unreliable or inapplicable values remain unassessed. Valid nonpositive change is retained as no modelled net decline, without inventing a None/very-little cutoff. Producer zero/background ambiguity remains unassessed.

## Rationale and contextual alternatives

Fixed bands make the same physical loss receive the same default label across applications of the same component/version. Recomputing local terciles would assign a High class even in a comparatively low-loss country and would change labels when a project boundary changes. Country income tiers are relevant to the separate poverty interpretation; they do not provide a biophysical basis for carbon-loss classes.

Contextual review remains necessary. If a different reference is scientifically justified, prefer ecological comparators: biome, vegetation and starting biomass for woody carbon; climate, soil, land use and starting stock for soil carbon. A country or regional reference can be used when justified for the intended decision, but must be an explicit, versioned alternative, labelled as locally relative and not directly comparable with the default global labels. Keep the raw loss and units available.

Record the alternative's rationale, reference geography/population, dataset release, pool and soil depth where relevant, time period, quality/missing-value rules, weighting, cutoffs and approval. Do not silently replace the global default or relabel historical outputs. A better national dataset may replace a global source after checking metric, depth, period, resolution and quality compatibility; recalibrate and version its classes where those differ. Source replacement alone does not establish threshold transferability.

## Current component decisions and limits

| Component | Default reference and bands | Decision status |
|---|---|---|
| Soil organic carbon, 0–30 cm | OpenLandMap-soildb v20250204; 2000–2005 minus 2020–2022 block stocks. Low: 0 < L ≤ 1.2; Medium: 1.2 < L ≤ 3.6; High: L > 3.6 t C/ha. Global sampled positive-loss reference. | Numerical cuts approved separately; magnitude context only, temporal-change confidence unverified. |
| Woody above-ground carbon | ESA CCI Biomass v7 NetCDF; 2010–2020, nominal 1 km. Proposed Low: 0 < L ≤ 1.41; Medium: 1.41 < L ≤ 5.17; High: L > 5.17 t C/ha. Global area-weighted positive-loss reference, quality flags 1/2. | Global-reference policy approved here; numerical cuts and associated source/quality settings remain proposed. |

These quantities are period totals, not annual loss rates. The soil and woody periods, reference domains and uncertainty differ; ordinal classes are not interchangeable physical measurements. This decision does not additionally approve woody numerical cuts, a maximum-of-components carbon score, independent root-loss estimates or runtime activation.

Evidence and methods: [soil calibration and approval](2026-12-03-soil-carbon-classification-calibration.md), [woody calibration and sensitivity](2026-12-04-woody-carbon-numerical-calibration.md), [dataset comparison](2026-12-03-carbon-dataset-scientific-review.md), [root/soil review](2026-12-03-bgb-soil-carbon-deep-review.md), and [OpenLandMap source decision](2026-12-03-openlandmap-soil-source-decision.md). This ruling refines the previously approved global-tercile approach; it does not supersede the general T2/T5 classification decision.

## Methods wording

> Carbon-loss classes use fixed, versioned global reference distributions, calibrated separately for each carbon component, source release and stated period. They indicate relative modelled loss magnitude rather than universal ecological severity. Applicability and uncertainty are reviewed in context; any alternative ecological, regional or national calibration is documented and labelled explicitly. Thresholds are not automatically recalculated within each application area. Raw values, units, quality flags and unassessed areas remain available alongside class labels.

## Dataset-register and delivery boundary

Classification records define interpretation. Dataset bindings identify the source, context, units, coverage, decoding and readiness needed to apply it. The research tables and approval notes support those records; acquisition or a successful audit does not activate an accepted binding/runtime package. Future binding releases must reference the applicable classification version and contextual decision.

The active opportunity-variable scope remains the nine visual-method variables. [Infrastructure](../infrastructure/README.md), including power lines and buildings, remains an additional scoping overlay with national-source replacement guidance and coverage limits. Climate-hazard selection awaits Brayden; KBA access awaits provider review. Neither hold is resolved by this carbon decision.
