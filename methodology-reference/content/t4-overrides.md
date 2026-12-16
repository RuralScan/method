---
title: Suitability rule decisions and candidate history
slug: t4-overrides
summary: Check which suitability rules have scientific approval, which conditions still apply and what the original candidate records show.
sources:
  - method:decisions/t4-scoping-2026-12-13.md
  - evidence:suitability/overrides/README.md
  - evidence:suitability/overrides/overrides.csv
  - evidence:workflows/t4_synthesis/contract.json
  - evidence:workflows/t4_synthesis/README.md
---
## Why an override is proposed

An override records a deliberate relationship when pooling literature claims would not answer the intended suitability question. It must explain its scope, evidence, mechanism, quantitative representation and transfer assumptions. A source can inform the reasoning without having measured the proposed response. Source-reported relationships and the analyst's choices therefore remain separate. [src: evidence:suitability/overrides/README.md §Provenance and remaining review]

### Example: the same rainfall, different conditions for agroforestry

**Illustrative example, not field evidence or an approved threshold.** A team wants to screen where farmers could plant trees among crops. Imagine two districts both receive 600 mm of rain a year. In one, annual reference evapotranspiration (atmospheric water demand under standard reference conditions) is 1,000 mm; in the other it is 2,000 mm. Their aridity indices, rainfall divided by reference evapotranspiration, are 0.60 and 0.30. The same rainfall therefore represents different water limitation. These values are climate ratios, not suitability scores or chances of tree survival. [src: override-review:suitability/overrides/candidates/agroforestry__planted_silvoarable__climate_override_v1.json §justification.mechanism and profile.inputs.ai]

Now imagine the literature reports successful tree planting at several different rainfall totals. The rainfall at those study sites does not, by itself, establish the minimum needed elsewhere. Averaging those totals would not create a defensible universal rainfall threshold. The team still needs to judge which evidence applies to the proposed practice and conditions. [src: methodology/T4_generation_method.md §0. Why this method exists]

An override can represent water limitation through rainfall relative to atmospheric demand. This avoids transferring a rainfall-only rule beyond its evidence domain. Reviewers can see the sources, mechanism, proposed curve and the analyst's choices. The numerical thresholds require their own scientific judgment. [src: override-review:suitability/overrides/candidates/agroforestry__planted_silvoarable__climate_override_v1.json §justification]

An accepted rule that already matches the district and planting practice takes priority. A global fallback would be considered only after documenting why accepted contextual and transferable rules do not apply, never because inputs are missing or a more favourable score is wanted. [Inspect the original planted-agroforestry proposal](https://ruralscan.github.io/method/dashboard.html#overrides/agroforestry__planted_silvoarable__climate_override_v1); it does not automatically apply to regeneration from existing farmland trees or rootstock. [src: override-review:suitability/overrides/reviews/forest-moisture-2026-12-11/README.md §Combined rule and scope] [src: override-review:suitability/overrides/candidates/agroforestry__planted_silvoarable__climate_override_v1.json §profile.scope]

## Decisions of 13 December 2026

The method recognises four existing rules. The catalogue below preserves the submissions as reviewed. Its pending labels describe the candidate files at their pinned revision. This chapter records the later scientific decisions. Applying a rule to a map still requires a supported pathway, valid data and an explicit implementation. [src: method:decisions/t4-scoping-2026-12-13.md]

**Agroforestry.** Planted silvoarable and planted silvopastoral systems use aridity indices of 0.20 and 0.46 at moisture scores of 0.20 and 0.80. Farmer-managed and assisted natural regeneration on farmland use 0.03 and 0.20 at the same scores. Calculate climate support once as the minimum of moisture, warm-season mean and thermal duration support. Keep the separate cold and dry screens. Retention alone and unassigned practices do not inherit a recruitment score. [src: method:decisions/t4-scoping-2026-12-13.md §Agroforestry climate]

The scores are expert-defined scoping conventions. The [14 December review of eight climate and forest sources](https://github.com/RuralScan/evidence/blob/fe07871f2c03c332c892ded653bb0310059035b6/suitability/overrides/reviews/climate-sources-2026-12-14/README.md) retained two for planning guidance and six for background checks. None calibrated these scores. Keep the rainfall observation local and the outstanding intervention claims on hold. [[ch:suitability-synthesis]] explains how findings reach the method. [src: method:decisions/t4-scoping-2026-12-13.md §Agroforestry climate]

**Mangroves.** Keep the Worthington 2024 v1 restoration ease index at its published scale for positive restorable area. Report restorable hectares separately. [[practice:mangrove_restoration]] describes the independent, lower-reliability AI limits. [src: method:decisions/t4-scoping-2026-12-13.md §Mangrove restoration]

**Where direct evidence is missing.** Identify an AI-generated limit and record the proposed mechanism. Assign lower reliability to the cutoff without automatically reducing suitability. A missing spatial measurement remains a data gap. Existing holds take precedence. [src: method:decisions/t4-scoping-2026-12-13.md §AI provenance and reliability]

## Context evidence before a global fallback

The proposed selection policy works per limiting process. First use an accepted relationship whose family, target ecosystem, establishment pathway, environmental domain, measurement definition and spatial support match the scan. Otherwise retain an accepted relationship already demonstrated to transfer across that domain. Consider an approved global fallback only after recording why neither applies. Geographic proximity alone does not establish fit; transferable slope or soil relationships do not need automatic overrides.

Missing inputs, unresolved context, equally specific conflicts and scientific holds are not evidence-domain mismatch. They cannot silently trigger fallback. A more favourable fallback score is not a reason to discard applicable evidence. This precedence policy still requires method and runtime adoption; it is not a claim that a selector is implemented. Any future replacement must identify exact mapping IDs and scientific-content hashes, retain evidence and history, and pass the existing scientific acceptance route.

### Forest restoration under conditional approval

[Open the forest-restoration rule and safeguard review](https://ruralscan.github.io/method/dashboard.html#overrides/forest_restoration). The conditionally approved fallback combines moisture and cold for native forest and woodland recovery, including naturally open dry formations. It covers reforestation and enrichment planting, assisted regeneration, and passive regeneration or secondary succession. Afforestation, plantations, protection/community-based forest management, farmland farmer-managed natural regeneration and shrub or krummholz restoration are outside this candidate. Open woodland does not have to become closed forest; no canopy-cover mask is imported. [src: override-review:suitability/overrides/reviews/forest-moisture-2026-12-11/README.md §Combined rule and scope]

Moisture support follows this function.

```formula
moisture support = AI² / (AI² + 0.01)
```

AI is annual precipitation divided by reference evapotranspiration. Membership is 0.20 at AI 0.05 and 0.80 at AI 0.20. These are explicit analyst planning choices on established aridity-zone boundaries, not fitted restoration-success probabilities. Literature supports the water-supply/evaporative-demand mechanism and the inclusion of dry forests and open woodlands; it does not calibrate these numerical memberships. Positive AI retains a nonzero dry tail, zero gives zero, and missing remains unknown. No hard dry cutoff is introduced. [src: override-review:suitability/overrides/candidates/forest_restoration__native_forest_woodland__climate_fallback_v1.json §profile.score and justification] [src: override-review:suitability/overrides/reviews/forest-moisture-2026-12-11/README.md §Evidence versus analyst choices]

The climate component uses the minimum of moisture support and the two cold memberships. Verify the cold assumptions and strict lower screens before activation. Warmth cannot compensate for moisture limitation. Independent ecological-baseline, host and legal gates still apply. A climate score is not whole suitability or an area fraction; it must not be multiplied by hectares. Known water refuges remain conditional and unscored, and unknown baseline stays unresolved. The existing planting no-conversion principle remains adopted; its spatial binding and explicit regeneration application remain pending. [src: override-review:suitability/overrides/reviews/forest-moisture-2026-12-11/README.md §Combined rule and scope]

**Activation remains pending.** Complete source and finding review, verify the cold transfer and climate datasets, and test spatial safeguards, context selection and replacement of overlapping rules. Only where the fallback is activated and selected for a covered pathway does it replace the 200 mm annual rainfall minimum. Retain the minimum elsewhere. No other limit changes. [src: method:decisions/t4-scoping-2026-12-13.md §Forest restoration]

The catalogue below shows the formula, curves, scope, mechanism, source citations and locators, analyst choices, sensitivity alternatives and remaining decisions. Sensitivity alternatives are planning choices, not confidence intervals. Source registration and claim review are shown separately from scientific approval; a registered source does not approve the convention. The original candidate files remain inactive. The earlier cold-only and calibration-held worksheets remain accessible as history. The combined candidate is now discoverable through the original catalogue plus append-only additions; neither this display nor candidate discovery activates it. [src: override-review:suitability/overrides/reviews/forest-moisture-2026-12-11/README.md §Dashboard update] [src: override-review:workflows/t4_synthesis/override_candidates.py §catalogue_paths]

## Four distinct decisions

Table: Decisions between a pending rule and an active spatial calculation.

| Decision | What it establishes | What it does not establish |
|---|---|---|
| Rule proposal | The relationship, justification and exact scope are available for review | Scientific acceptance |
| Scientific acceptance | An eligible human accepts the exact proposal and its stated applicability | That a runtime can execute it |
| Technical implementation | A representation and reference evaluator reproduce the authored rules | Ecological validation or activation in a scan |
| Runtime activation | A supported consumer explicitly uses accepted mappings and bindings in a pinned configuration | Site-level feasibility |

Source admission and evidence Keep belong to their own records. Neither accepts an override. A successful software test or merge does not supply scientific approval. The pinned candidate snapshot predates the method decisions above. Its reference evaluator reproduces the proposed calculations. [src: evidence:suitability/overrides/README.md §What is implemented] [src: evidence:workflows/t4_synthesis/README.md §Human scientific acceptance]

## Read scope before interpreting a score

A candidate may name several practices, with explicit family, subpractice, pathway and contextual limits. Official accepted proposals still address one current family at a time. Missing or mismatched scope cannot silently inherit an exclusion. In particular, retaining existing parkland trees does not imply the recruitment constraints proposed for regeneration to upright trees. [src: evidence:suitability/overrides/README.md §Pending rules created]

The climate candidates separate continuous membership from named exclusion screens and conditional water pathways. Their nested minimum does not permit warmth to compensate for dryness or moisture to compensate for cold. The temperature-only derivation, climate-class transfer and mixed historical input periods are declared policy choices with limitations; the memberships are not survival probabilities. Missing inputs stay unknown, and an independently known host, legal or cold exclusion remains visible. [src: evidence:suitability/overrides/README.md §Pending rules created]

The mangrove candidate preserves the archived native index and reports the source's estimated restorable hectares separately. Its typological polygons support a score; they do not delineate restoration footprints. Partial units without verified allocation retain bounds rather than a point estimate. Neither score multiplication nor polygon-area fractions establish restoration hectares. A spatial adapter and supported eligible-loss footprint are required before pixel-level opportunity intersection. [src: evidence:suitability/overrides/README.md §Mangrove area and release safeguards]

## Inspect the decision trail

For each candidate, inspect the source edition and locator, what it reports, the mechanism interpretation, authored choices, transfer limits and binding assumptions. The references are not fabricated evidence units. Any missing admission, calibration or transfer decision stays explicit. Exact prior mapping fingerprints, dependencies and supersession must be resolved through the official proposal and acceptance route before replacement; a candidate's intention to replace a variable is not a withdrawal. [src: evidence:suitability/overrides/README.md §Provenance and remaining review]

[[ch:suitability-synthesis]] explains the acceptance and packaging route. [[ch:farming-systems-and-data]] distinguishes dataset choice from relationship transfer, and [[ch:m1-suitability]] explains opportunity-space interpretation. The expandable records below show the pinned candidate data, continuous curves, separate screens and worked reference outputs. They provide no control to accept or activate a rule. [src: evidence:suitability/overrides/README.md §Dashboard and methods integration]

## Original candidate catalogue


## Assumptions and limits

The catalogue is a read-only projection of the authoritative pending candidates, not another analytical rule store. Each card distinguishes source-reported relationships, mechanism interpretation and analyst choices. Continuous functions and named exclusion screens appear separately. Source-register presence and source-linked finding states refresh from the current published evidence base, with the observation date shown. If that refresh fails, the pinned fallback is explicitly labelled; they do not approve a curve, replace a mapping or establish present runtime support. Older admission statements remain preserved in the exact candidate but do not override the newer register snapshot. [src: evidence:suitability/overrides/README.md §Dashboard and methods integration]

The farmland FMNR/assisted-regeneration candidate has its own moisture function and dry-limit screen. Those rules are not inherited by native forest/woodland recovery. The cold combination does not replace these. Mangrove scores retain their source scale, while whole-unit estimates and partial-unit allocation bounds remain separate from score and from any verified restoration footprint. Missing exact replacements, acceptance records, binding decisions or spatial adapters remain unresolved. [src: evidence:suitability/overrides/README.md §Pending rules created] [src: evidence:suitability/overrides/README.md §Mangrove area and release safeguards]

## Where this is configured

The original pending override CSV and append-only catalogue additions generate typed candidate records under the evidence repository's suitability overrides. The shared dashboard and this chapter display those same records; earlier OVR projections are not a second acceptance route. [[table:T4]] production mappings still require exact per-family scientific acceptance and packaging under the synthesis contract. Candidate references retain citations and locators; [[table:SRC]] and [[table:EV]] record admission and finding review separately. [src: evidence:suitability/overrides/README.md §What is implemented] [src: evidence:workflows/t4_synthesis/contract.json]
