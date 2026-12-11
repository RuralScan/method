---
title: Pending suitability rule overrides
slug: t4-overrides
summary: Inspect a proposed suitability rule, its evidence and reasoning, and the separate steps required before it can affect a scan.
sources:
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

**This is where a proposed override helps:** it records an explicit alternative, such as representing broad moisture limitation with rainfall relative to atmospheric demand, rather than transferring a rainfall-only rule outside its evidence domain. Reviewers can see the sources, mechanism, proposed curve and the analyst's choices. The curve still needs scientific approval; choosing a more relevant variable does not establish its numerical thresholds. [src: override-review:suitability/overrides/candidates/agroforestry__planted_silvoarable__climate_override_v1.json §justification]

An accepted rule that already matches the district and planting practice takes priority. A global fallback would be considered only after documenting why accepted contextual and transferable rules do not apply, never because inputs are missing or a more favourable score is wanted. [Inspect the pending planted-agroforestry proposal](https://ruralscan.github.io/method/dashboard.html#overrides/agroforestry__planted_silvoarable__climate_override_v1); it does not automatically apply to regeneration from existing farmland trees or rootstock. [src: override-review:suitability/overrides/reviews/forest-moisture-2026-12-11/README.md §Combined rule and scope] [src: override-review:suitability/overrides/candidates/agroforestry__planted_silvoarable__climate_override_v1.json §profile.scope]

The records below are pending review inputs. They do not change accepted mappings, activate a dataset binding or alter opportunity hectares. The same pinned records appear in the dashboard's Rule overrides view. Historical analytical tables and current finding reviews keep their separate editions. [src: evidence:suitability/overrides/README.md §Dashboard and methods integration]

## Context evidence before a global fallback

The proposed selection policy works per limiting process. First use an accepted relationship whose family, target ecosystem, establishment pathway, environmental domain, measurement definition and spatial support match the scan. Otherwise retain an accepted relationship already demonstrated to transfer across that domain. Consider an approved global fallback only after recording why neither applies. Geographic proximity alone does not establish fit; transferable slope or soil relationships do not need automatic overrides.

Missing inputs, unresolved context, equally specific conflicts and scientific holds are not evidence-domain mismatch. They cannot silently trigger fallback. A more favourable fallback score is not a reason to discard applicable evidence. This precedence policy still requires method and runtime adoption; it is not a claim that a selector is implemented. Any future replacement must identify exact mapping IDs and scientific-content hashes, retain evidence and history, and pass the existing scientific acceptance route.

### Forest restoration: proposed moisture and cold convention

[Open the forest-restoration rule and safeguard review](https://ruralscan.github.io/method/dashboard.html#overrides/forest_restoration). The current pending candidate combines moisture and cold for native forest and woodland recovery, including naturally open dry formations. It covers reforestation and enrichment planting, assisted regeneration, and passive regeneration or secondary succession. Afforestation, plantations, protection/community-based forest management, farmland farmer-managed natural regeneration and shrub or krummholz restoration are outside this candidate. Open woodland does not have to become closed forest; no canopy-cover mask is imported. [src: override-review:suitability/overrides/reviews/forest-moisture-2026-12-11/README.md §Combined rule and scope]

The proposed moisture membership is:

```formula
moisture support = AI² / (AI² + 0.01)
```

AI is annual precipitation divided by reference evapotranspiration. Membership is 0.20 at AI 0.05 and 0.80 at AI 0.20. These are explicit analyst planning choices on established aridity-zone boundaries, not fitted restoration-success probabilities. Literature supports the water-supply/evaporative-demand mechanism and the inclusion of dry forests and open woodlands; it does not calibrate these numerical memberships. Positive AI retains a nonzero dry tail, zero gives zero, and missing remains unknown. No hard dry cutoff is introduced. [src: override-review:suitability/overrides/candidates/forest_restoration__native_forest_woodland__climate_fallback_v1.json §profile.score and justification] [src: override-review:suitability/overrides/reviews/forest-moisture-2026-12-11/README.md §Evidence versus analyst choices]

The proposed climate component takes the minimum of moisture support and the two cold memberships, retaining the pending cold anchors and strict lower screens. Warmth cannot compensate for moisture limitation. Independent ecological-baseline, host and legal gates still apply. A climate score is not whole suitability or an area fraction; it must not be multiplied by hectares. Known water refuges remain conditional and unscored, and unknown baseline stays unresolved. The existing planting no-conversion principle remains adopted; its spatial binding and explicit regeneration application remain pending. [src: override-review:suitability/overrides/reviews/forest-moisture-2026-12-11/README.md §Combined rule and scope]

The catalogue below shows the formula, curves, scope, mechanism, source citations and locators, analyst choices, sensitivity alternatives and remaining decisions. Sensitivity alternatives are planning choices, not confidence intervals. Source registration and claim review are shown separately from scientific approval; a registered source does not approve the convention. All relationships remain pending and inactive. The earlier cold-only and calibration-held worksheets remain accessible as history. The combined candidate is now discoverable through the original catalogue plus append-only additions; neither this display nor candidate discovery activates it. [src: override-review:suitability/overrides/reviews/forest-moisture-2026-12-11/README.md §Dashboard update] [src: override-review:workflows/t4_synthesis/override_candidates.py §catalogue_paths]

## Four distinct decisions

Table: Decisions between a pending rule and an active spatial calculation.

| Decision | What it establishes | What it does not establish |
|---|---|---|
| Rule proposal | The relationship, justification and exact scope are available for review | Scientific acceptance |
| Scientific acceptance | An eligible human accepts the exact proposal and its stated applicability | That a runtime can execute it |
| Technical implementation | A representation and reference evaluator reproduce the authored rules | Ecological validation or activation in a scan |
| Runtime activation | A supported consumer explicitly uses accepted mappings and bindings in a pinned configuration | Site-level feasibility |

Source admission and evidence Keep belong to their own records. Neither accepts an override. A successful software test or merge does not supply scientific approval. The current candidates are pending and inactive; their reference representation is implemented, while production spatial integration remains separate. [src: evidence:suitability/overrides/README.md §What is implemented] [src: evidence:workflows/t4_synthesis/README.md §Human scientific acceptance]

## Read scope before interpreting a score

A candidate may name several practices, with explicit family, subpractice, pathway and contextual limits. Official accepted proposals still address one current family at a time. Missing or mismatched scope cannot silently inherit an exclusion. In particular, retaining existing parkland trees does not imply the recruitment constraints proposed for regeneration to upright trees. [src: evidence:suitability/overrides/README.md §Pending rules created]

The climate candidates separate continuous membership from named exclusion screens and conditional water pathways. Their nested minimum does not permit warmth to compensate for dryness or moisture to compensate for cold. The temperature-only derivation, climate-class transfer and mixed historical input periods are declared policy choices with limitations; the memberships are not survival probabilities. Missing inputs stay unknown, and an independently known host, legal or cold exclusion remains visible. [src: evidence:suitability/overrides/README.md §Pending rules created]

The mangrove candidate preserves the archived native index and reports the source's estimated restorable hectares separately. Its typological polygons support a score; they do not delineate restoration footprints. Partial units without verified allocation retain bounds rather than a point estimate. Neither score multiplication nor polygon-area fractions establish restoration hectares. A spatial adapter and supported eligible-loss footprint are required before pixel-level opportunity intersection. [src: evidence:suitability/overrides/README.md §Mangrove area and release safeguards]

## Inspect the decision trail

For each candidate, inspect the source edition and locator, what it reports, the mechanism interpretation, authored choices, transfer limits and binding assumptions. The references are not fabricated evidence units. Any missing admission, calibration or transfer decision stays explicit. Exact prior mapping fingerprints, dependencies and supersession must be resolved through the official proposal and acceptance route before replacement; a candidate's intention to replace a variable is not a withdrawal. [src: evidence:suitability/overrides/README.md §Provenance and remaining review]

[[ch:suitability-synthesis]] explains the acceptance and packaging route. [[ch:farming-systems-and-data]] distinguishes dataset choice from relationship transfer, and [[ch:m1-suitability]] explains opportunity-space interpretation. The expandable records below show the pinned candidate data, continuous curves, separate screens and worked reference outputs. They provide no control to accept or activate a rule. [src: evidence:suitability/overrides/README.md §Dashboard and methods integration]

## Pending rule catalogue


## Assumptions and limits

The catalogue is a read-only projection of the authoritative pending candidates, not another analytical rule store. Each card distinguishes source-reported relationships, mechanism interpretation and analyst choices. Continuous functions and named exclusion screens appear separately. Source-register presence and source-linked finding states refresh from the current published evidence base, with the observation date shown. If that refresh fails, the pinned fallback is explicitly labelled; they do not approve a curve, replace a mapping or establish present runtime support. Older admission statements remain preserved in the exact candidate but do not override the newer register snapshot. [src: evidence:suitability/overrides/README.md §Dashboard and methods integration]

The farmland FMNR/assisted-regeneration candidate has its own moisture function and dry-limit screen. Those rules are not inherited by native forest/woodland recovery. The cold combination does not replace these. Mangrove scores retain their source scale, while whole-unit estimates and partial-unit allocation bounds remain separate from score and from any verified restoration footprint. Missing exact replacements, acceptance records, binding decisions or spatial adapters remain unresolved. [src: evidence:suitability/overrides/README.md §Pending rules created] [src: evidence:suitability/overrides/README.md §Mangrove area and release safeguards]

## Where this is configured

The original pending override CSV and append-only catalogue additions generate typed candidate records under the evidence repository's suitability overrides. The shared dashboard and this chapter display those same records; earlier OVR projections are not a second acceptance route. [[table:T4]] production mappings still require exact per-family scientific acceptance and packaging under the synthesis contract. Candidate references retain citations and locators; [[table:SRC]] and [[table:EV]] record admission and finding review separately. [src: evidence:suitability/overrides/README.md §What is implemented] [src: evidence:workflows/t4_synthesis/contract.json]
