# Classify problems and weight priorities

**Flood source decision, 10 December 2026:** JRC global default; World Bank Haiti override; Google historical wetness as unscored supporting evidence. [10 December source-selection policy](infrastructure/2026-12-10-flood-dataset-policy.md) defines Stage 03 exposure and Stage 05 optional-priority behaviour. **11 December: Haiti defaults to World Bank RP25; Global retains JRC RP20.** Label each source/event; these defaults are not matched-event comparisons. Blanks remain outside mapped footprint with unresolved physical interpretation. Numerical priority remains held where coverage/denominator gates fail.

**Global-reference decision, 4 December 2026:** [approved policy and methods wording](research/2026-12-04-carbon-global-reference-decision.md). Keep fixed global default bands for soil and woody carbon; document contextual alternatives rather than recalculating country/project terciles automatically. Soil and woody numerical cuts are now approved separately; combined scoring remains proposed.

[Machine-readable contract](../data-model/priority-contract.json). This is the current T2/T5 priority interface. The CSVs in `data-model/configuration/` and their frozen definition snapshot retain historical inputs; their old normalization, default-weight and climate-mode fields do not supply defaults to this route. Adopting the new contract does not calibrate those historical variables or change any evidence finding.

The [current T2 registry](t2/README.md) preserves all eleven IDs with explicit candidate data and readiness blockers. Its historical CSV remains available for reproduction. T2 is a registry of climate-risk variables. There is no combined Climate Risk Index or Mode A/B calculation in this route. T5 identifies priorities and descriptors. Each selected variable refers to one classification rule and a shared `concern_id`. The same climate concern appearing in both registries must enter the stack once. M2b investment risk remains a separate screen.

## Classification

Retain raw values and units. Class scores are **none 0, low 0.33, medium 0.66, high 1**. These are ordinal decision conventions, not probabilities or estimated benefits. A high score means more of the selected concern. Benefit, potential and safeguard indicators still need their own explicit interpretation; a label cannot supply it.

Thresholds are the default. Specify three strictly increasing cutoffs in native units. Every cutoff is an upper bound included in the lower raw-value interval. With higher values meaning more concern, the four intervals receive none, low, medium, high. Reverse the labels when lower values mean more concern. Record exact units, context, version and justification. Values outside a dataset's valid domain must be supplied as missing by the dataset adapter, not forced into a class.

Terciles are an explicit relative alternative. Supply and identify a separate reference sample, with its area/population and period. Calculate its one-third and two-thirds quantiles using linear interpolation at `(n - 1) * q`; save sample hash, sample count and realized cutoffs. Apply these fixed cutoffs to comparison periods, rather than recalculating them for every map. Remove missing values and any explicitly defined no-problem observations before fitting. With no defensible no-problem condition, use only low, medium and high; never make the lowest tercile mean none. Keep tied values together. Collapsed cutoffs fail instead of arbitrarily splitting identical observations. Quintiles are not supported.

### Poverty must be contextualized

Choose the poverty measure, poverty line, reference year and classification for the setting. Prefer suitable published classifications; do not transfer US concentrated-poverty thresholds to international poverty estimates. A national poverty line may be appropriate for a country application; international comparisons require a consistent line and purchasing-power-parity vintage. Subnational all-population rates describe area context and must not be presented as rural-only estimates.

Where no suitable published classes exist, the default poverty calibration uses a global reference distribution within each World Bank income tier: low, lower-middle and upper-middle income. Regional or national adaptations require documented contextual justification. Record the grouping vintage, included areas, weighting and fixed cutoffs. Income groups identify the comparison set; they do not themselves establish poverty severity. Review these choices against the intended setting before application. Missing remains unknown, and no positive “none/very little” band is assumed. The [initial low- and middle-income calibration](research/2026-11-25-poverty-context-calibration.md) includes the separate tier results and pooled comparisons; its numerical cutoffs remain provisional, not accepted runtime rules.

Missing data remains unknown. Missingness cannot mean no problem. The rule reference records a justification; validators check structure and provenance fields, not the truth of that justification or the authenticity of scientific approval. Illustrative rules are marked as such and cannot be passed off as calibrated country defaults.

### Soil-carbon source and interpretation

OpenLandMap-soildb is the approved global source for the soil-carbon component of the carbon-loss concern. It supplies carbon density suitable for stock estimation over a declared depth; HUMERIS measures concentration and would require additional soil-mass information and temporal assumptions. The choice follows the [recorded scientific comparison and source decision](research/2026-12-03-openlandmap-soil-source-decision.md), including peer-reviewed publications, Haiti diagnostics and retained alternatives. It reflects metric fit, not demonstrated superiority in local change accuracy.

Record the exact edition, field, depth, period, conversion, native support, assessed footprint and uncertainty treatment for each application. Use compatible valid support across periods; missing or unreliable values remain unassessed. Endpoint prediction uncertainty does not directly establish change uncertainty. Suitable national data may refine the global source through a documented context-specific binding. Soil-carbon decline describes the stated soil pool, not total ecosystem loss or achievable mitigation.

The approved classification approach uses fixed global terciles of positive modelled loss per component/product/period. The [calibration approved on 4 December](research/2026-12-03-soil-carbon-classification-calibration.md) supplies boundaries of 1.2/3.6 t C/ha for v20250204, 0–30 cm, 2000–2005 minus 2020–2022 block stocks, using 13,178 positive observations from 100,000 spherical-area-uniform global draws. Pete approved its settings and magnitude-only treatment with unverified temporal-change confidence; no None/very-little cutoff is justified. Source selection does not activate a runtime binding or approve the separate soil/woody combination. The [decision record's methods text](research/2026-12-03-openlandmap-soil-source-decision.md#methods-text) provides the fuller rationale and reporting limitations.

### Woody-carbon classification approval

The [completed woody calibration](research/2026-12-04-woody-carbon-numerical-calibration.md) supplies approved **1.41/5.17 t C/ha** cutoffs for ESA v7 NetCDF, nominal 1 km, 2010–2020, using 8,350,448 positive-loss cells in a complete global area-weighted reference. Producer loss/potential-loss quality flags remain separate from magnitude; unreliable change and unconfirmed zero/background are unassessed. Source checksum, sensitivity, Haiti cross-format comparison, exact reference and methods are recorded. Pete approved the numerical settings and limitations on 4 December. This approval does not activate runtime rules or the soil/woody combination.

## Correlation and weighting

Inspect relationships within the declared opportunity area, retaining raw and classified indicators. Group variables by meaning first. Choose one representative per shared concern and record the reason. Statistical correlation alone cannot establish that two different policy concerns should be merged. Record retained correlated concerns and assess their influence in sensitivity runs.

The reference evaluator accepts explicit nonnegative weights on the selected concern set. A weight of zero omits that concern. It normalizes positive weights once for the whole stack:

`H(x) = sum(u_j * p_j(x)) / sum(u_j)`.

The denominator does not vary by pixel. Any missing positive-weight criterion gives an unknown score; missing zero-weight criteria do not block scoring. Outside the opportunity mask, the pixel is excluded; an unknown mask remains unknown. All-zero weights are an error. Output scores remain on 0–1 without a second min–max stretch or quintile map classification. Contributions sum to the score. User weights, class scores and synthesis evidence influence are separate quantities.

CRITIC is available for comparison only. It does not silently supply weights, change representatives or combine with user priorities. See the [assessment](../methodology-reference/reviews/critic-assessment-2026-11-24.md) for evidence and reproducible experiments.

## Execution and approval boundary

A reference evaluator is proposed in [runtime draft PR #11](https://github.com/RuralScan/runtime/pull/11); adoption is tracked in [runtime issue #12](https://github.com/RuralScan/runtime/issues/12). Runtime main has not adopted that draft. Its proposed `nbs_runtime.priority` module carries an independently pinned copy of the method contract. An analysis records its context, variable/rule versions, data references, aligned input hashes, reference-sample hashes, selection reasons and final weights. The initial example and tests use synthetic data. No real country thresholds or newly approved pilot results are bundled.

The API operates on aligned pixel sequences. A spatial caller remains responsible for CRS, grid alignment, valid-domain masks, dataset fitness and the actual geographic scope. This route does not alter the existing T4 notebook or run a live pilot. To adopt it for a pilot, supply reviewed classifications and dataset bindings, document the correlation review, then inspect the resulting coverage and sensitivity with the intended users.

## Classification catalogue under review

[Variable-by-variable audit](audit.md) · [Catalogue, acceptance and release proposal](catalogue.md) · [Runtime conformance vectors](test-vectors.json). The catalogue has no accepted runtime rules. Source observations, classification acceptance and user weights remain separate.

Current consolidated route: [T5 profiles, routing and preservation](consolidation.md). Historical 0.1 proposals remain immutable; IPLC is now unscored in the current sidecar.

The active classification review follows [exactly nine visual-method problems](visual-scope.md). The [contextual classification table](classifications/README.md) contains the core rules; crop production gap, agricultural dependency and gender inequity are retained separately in [supplementary work](supplementary/README.md), along with the unapproved catchment-yield proposal. Default review selection excludes supplementary rules. Historical T5 rows are preserved for traceability, not presented as an expanded core menu. CSVs remain authoritative and JSON is generated. No runtime release is activated.

[Drought intensity](research/2026-11-25-drought-four-classes.md): four-class interpretation approved and provider boundary equality verified. Selection as the core climate hazard awaits [Brayden's indicator confirmation](research/2026-11-25-climate-hazard-alignment.md), requested through Teams. Next proposal: [river-flood depth classes](research/2026-11-25-flood-hazard-classes.md), with return period still to confirm. The Bank's [infrastructure exposure request](infrastructure/README.md) remains active as a separate, optional desk-scoping overlay.

While hazard confirmation is pending, [biodiversity loss](research/2026-11-26-biodiversity-loss-classes.md) has an approved four-class BII depletion interpretation based on UNEP's global map bands; input selection, transformation and release remain pending. Next proposal: [carbon loss](research/2026-11-26-carbon-loss-classes.md), using modelled gross forest emissions and fixed global positive-value terciles. No None class can be inferred from native nodata. Infrastructure stays in scope.

Dataset follow-up: [first inspected binding candidates](bindings/README.md), with exact evidence pins, CSV-generated proposals and remaining adoption checks.

[Biodiversity priority](conservation/README.md): Pete requested one layer combining BII depletion and KBA proximity. Taking the higher ordinal class is approved, retaining the driver and both source inputs. This replaces the separate KBA overlay presentation; 1.5/5 km distance settings are approved; binding and runtime adoption remain pending. One core entry and one potential weight, not two. Road inspection is recorded; next infrastructure bindings: [health facilities and schools](infrastructure/2026-11-26-facility-bindings.md).

[Haiti national infrastructure follow-up](infrastructure/2026-11-26-haiti-national-infrastructure.md): CNIGS roads, MENFP school records, scoped government-hosted school points and historical Jérémie buildings acquired; OSM power lines and Google buildings checked as provisional fallbacks. Methods now require seeking suitable national replacements, with explicit dates, partial coverage and remaining utility/master-list acquisition gaps.


26 November: [BII 2020 is approved as provisional coarse context](research/2026-11-26-biodiversity-loss-classes.md#approved-interim-use-coarse-context), with approximately 10 km native support and the existing combined BII/KBA rule retained. Next binding: [soil erosion](research/2026-11-26-soil-erosion-binding.md). [Infrastructure fallbacks and national acquisition gaps](infrastructure/README.md) remain active.

[Other erosion datasets](research/2026-11-26-erosion-dataset-alternatives.md) compares broader GloSEM, EPM/mEPM, multi-process susceptibility, regional and Haiti local options. Coverage and process definitions govern substitution; the approved four soil-loss classes remain unchanged.

26 November carbon/Naturebase handover: [progress, remaining holds and proposed Brayden/Diego follow-up](research/2026-11-26-handover-brayden-diego.md). [Research index](research/README.md) links all completed inspections and audit records. These are technical checks and source selections, not accepted runtime bindings. Nine core problems and optional infrastructure scope are unchanged.
