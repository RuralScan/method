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

The records below are pending review inputs. They do not change accepted mappings, activate a dataset binding or alter opportunity hectares. The same pinned records appear in the dashboard's Rule overrides view. Historical analytical tables and current finding reviews keep their separate editions. [src: evidence:suitability/overrides/README.md §Dashboard and methods integration]

## Context evidence before a global fallback

The proposed selection policy works per limiting process. First use an accepted relationship whose family, target ecosystem, establishment pathway, environmental domain, measurement definition and spatial support match the scan. Otherwise retain an accepted relationship already demonstrated to transfer across that domain. Consider an approved global fallback only after recording why neither applies. Geographic proximity alone does not establish fit; transferable slope or soil relationships do not need automatic overrides.

Missing inputs, unresolved context, equally specific conflicts and scientific holds are not evidence-domain mismatch. They cannot silently trigger fallback. A more favourable fallback score is not a reason to discard applicable evidence. This precedence policy still requires method and runtime adoption; it is not a claim that a selector is implemented. Any future replacement must identify exact mapping IDs and scientific-content hashes, retain evidence and history, and pass the existing scientific acceptance route.

### Forest restoration: three separate reviews

[Open the forest-restoration reviews in the dashboard](https://ruralscan.github.io/method/dashboard.html#overrides/forest_restoration). The [specialist review and behavior cases](https://github.com/RuralScan/evidence/blob/b3d25f1/suitability/overrides/reviews/forest-restoration-2026-12-11/README.md) explain the proposed scope and approval evidence. These non-executable worksheets are linked explicitly below; they are not typed candidates and synthesis does not discover them automatically.

- **Cold component:** pending transfer review. A high cold membership does not establish adequate water, ecological appropriateness, full climate suitability or opportunity hectares.
- **Moisture component:** calibration held. No numerical forest curve is approved; agroforestry, farmer-managed regeneration and historical carbon-project aridity thresholds cannot be inherited automatically. Unknown moisture remains unknown combined support, while known independent exclusions remain reportable.
- **Ecosystem safeguard:** the existing planting no-conversion principle remains adopted. Spatial binding and explicit application to regeneration are pending. The safeguard applies independently of both local and global climate rules. Natural open ecosystems must be distinguished from degraded former forest now grass-covered; appropriate forested-wetland recovery remains possible. No blanket grassland or wetland mask is adopted.

Report unknown and conditional areas separately, without automatic eligible hectares or adding overlapping planting and regeneration footprints. Scientific acceptance, spatial binding, context selection and runtime integration remain distinct decisions. The worksheet records exact scope, mechanisms, source claims, analyst choices, bindings, unknown behavior and approval gaps.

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

The catalogue is a read-only projection of the authoritative pending candidates, not another analytical rule store. Each card distinguishes source-reported relationships, mechanism interpretation and analyst choices. Continuous functions and named exclusion screens appear separately. Source-register presence and source-linked finding states are read at the displayed evidence revision; they do not approve a curve, replace a mapping or establish present runtime support. Older admission statements remain preserved in the exact candidate but do not override the newer register snapshot. [src: evidence:suitability/overrides/README.md §Dashboard and methods integration]

FMNR and assisted natural regeneration have their own moisture function and dry-limit screen. The cold combination does not replace these. Mangrove scores retain their source scale, while whole-unit estimates and partial-unit allocation bounds remain separate from score and from any verified restoration footprint. Missing exact replacements, acceptance records, binding decisions or spatial adapters remain unresolved. [src: evidence:suitability/overrides/README.md §Pending rules created] [src: evidence:suitability/overrides/README.md §Mangrove area and release safeguards]

## Where this is configured

The authoritative pending override CSV generates typed candidate records under the evidence repository's suitability overrides. The shared dashboard and this chapter display those same records; earlier OVR projections are not a second acceptance route. [[table:T4]] production mappings still require exact per-family scientific acceptance and packaging under the synthesis contract. Candidate references retain citations and locators; [[table:SRC]] and [[table:EV]] record admission and finding review separately. [src: evidence:suitability/overrides/README.md §What is implemented] [src: evidence:workflows/t4_synthesis/contract.json]
