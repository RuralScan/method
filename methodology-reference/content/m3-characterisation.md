---
title: "M3: Opportunity space and infrastructure exposure"
slug: m3-characterisation
summary: Define the candidate footprint, describe its people and landscape, and inspect infrastructure exposure before prioritisation.
sources:
  - method:priority/README.md
  - method:priority/infrastructure/README.md
  - method:priority/infrastructure/2026-12-11-pilot-closeout.md
  - method:data-model/infrastructure-exposure.md
  - method:priority/infrastructure/2026-12-10-flood-dataset-policy.md
  - methodology/modules/M1_suitability.md
  - method:priority/research/2026-11-26-biodiversity-loss-classes.md
  - method:priority/conservation/README.md
  - method:priority/research/2026-11-26-soil-erosion-binding.md
  - method:priority/research/2026-11-27-ipc-enssan-acquisition-and-classes.md
  - method:priority/research/2026-11-27-food-insecurity-approved.md
  - method:priority/research/2026-11-27-aqueduct-haiti-coverage.md
  - method:priority/research/2026-11-26-carbon-loss-followup.md
  - method:data-model/priority-contract.json
  - methodology/modules/M3_characterisation.md
  - method:handbook/implement-a-scan.md
  - methodology/opportunity_space_T5.md
  - methodology/modules/M5_scorecard.md
  - methodology/framework.md
  - methodology/modules/M4_hotspots.md
  - AGENTS.md
  - schema/registers/BIND_dataset_binding.csv
  - schema/spec.md
  - methodology/T4_generation_method.md
---

## Question this module answers

Module 3 (M3) describes who and what lies within the opportunity space: rural people, production systems, environmental conditions, development concerns and mapped infrastructure exposed to hazards. It supplies context and eligible priority indicators to M4. It does not rank areas or estimate the benefits an intervention would cause. [src: methodology/modules/M3_characterisation.md §2]

## Define the opportunity space

Start with the family-level result from [[ch:m1-suitability|How suitability is calculated]]. Record which scored locations qualify for the candidate footprint, with the selection rule and class boundaries. Keep excluded and unknown locations separate. Report the footprint in its valid unit: a candidate corridor or applicability zone is not automatically plantable area. [src: methodology/modules/M1_suitability.md §6.8 Classification & fingerprint extraction] [src: methodology/T4_generation_method.md §2.4 Spatial product type & the resolution trap]

State the rule used to select candidate areas and any display-class boundaries. Relative classes describe a location's position within a reference area; they are not universal thresholds of success. Changing the area or class breaks can change a relative shortlist. Keep excluded and unknown cells visible as separate states. [src: methodology/modules/M1_suitability.md §6.8 Classification & fingerprint extraction] [src: method:handbook/implement-a-scan.md §2. Run and interpret the first pass]

## From opportunity space to priority

First classify each selected concern inside the opportunity space. Check overlapping indicators, then apply the user's weights to obtain the priority score in M4. Raw values, problem classes and weights remain visible separately. [src: method:priority/README.md]

{{priority-workflow}}

M2b sits beside this workflow as an investment-risk screen. It never contributes another weighted term. The highest score identifies the strongest combination of selected concerns, not the greatest proven benefit from an intervention. [src: method:priority/README.md]

## Inputs

Use the M1 candidate-area definition, T5 variables, context-appropriate datasets and the geographic units needed for summaries. Keep excluded and unknown areas distinguishable from assessed candidate areas. Record the dates, units, spatial support and missing-data coverage of each input. [src: methodology/modules/M3_characterisation.md §3] [src: method:handbook/implement-a-scan.md §3. Build the scoping brief]

## Priorities and descriptors

Every [[table:T5]] row has a role. **Priorities** describe concerns that may enter M4's ranking. **Descriptors** explain the landscape but carry no priority weight. Population, for example, can describe how many people live within a shortlisted area without automatically making that area a higher priority. T6 effect rows attach to priorities, not descriptors. [src: methodology/opportunity_space_T5.md §mcda_role - priority vs descriptor]

Table: Themes organising the characterisation variables.

| Theme | Question | Role |
|---|---|---|
| Climate hazard | Where is climate exposure concentrated? | Priority |
| NbS response | Where are environmental problems the practice might address? | Priority |
| People and production | Where are livelihoods and production under pressure? | Priority |
| Equity and inclusion | Whose disadvantage needs attention? | Priority |
| Context | What describes the landscape and its people? | Descriptor |

[src: methodology/opportunity_space_T5.md §The five-lens scheme (v0.3.0)]

The environmental-need theme does not measure an intervention's effect. Water stress or biodiversity loss can be present where evidence for a particular practice's response is weak. M5 presents that response evidence separately. [src: methodology/modules/M3_characterisation.md §5] [src: methodology/modules/M5_scorecard.md §6]

## Method

### 1. Assemble suitable inputs

Select data for the target geography through [[table:T1]] and [[table:BIND]], following [[ch:farming-systems-and-data]]. Preserve the difference between a gridded estimate, an administrative statistic and a mapped feature. Resampling a national statistic does not create within-country information. [src: methodology/modules/M3_characterisation.md §6] [src: methodology/opportunity_space_T5.md §Spatial-grain rule]

A priority needs subnational information to distinguish locations within a country. A country-only value remains context or a qualified flag. Report unavailable indicators and any fallback sources so the reader can see which concerns the assessment covers. [src: methodology/opportunity_space_T5.md §Spatial-grain rule]

### 2. Classify each concern and retain raw values

Each T2 or T5 priority refers to a versioned classification rule. The common scores are **none = 0, low = 0.33, medium = 0.66, high = 1**. They describe the concern being prioritised, not suitability, a probability or a measured intervention benefit. Descriptors remain in their original units. [src: method:data-model/priority-contract.json]

**Thresholds are the default.** Record three ordered cutoffs in native units, the direction of concern, context and justification. A value exactly on a cutoff belongs to the lower raw-value interval; reverse the class labels where lower raw values mean more concern. Keep the source values and units available beside the classes. [src: method:priority/README.md §Classification]

**Terciles are a relative alternative.** Use an explicitly identified reference area/population and period, retaining its realised cutoffs for comparisons. Three groups cannot create a fourth no-problem class: define a defensible no-problem condition first, or use only low, medium and high. Do not split tied values to force equal group sizes. Collapsed cutoffs require another rule. Quintiles are not used. [src: method:priority/README.md §Classification]

A missing value is **unknown**, never none. A rule needs its own reference, units, scope and decision record; this method supplies no unreviewed universal cutoffs for poverty, drought or other concerns. AI may propose a classification with supporting reasoning; validating its format does not approve its science. [src: method:priority/README.md §Execution and approval boundary]

**Poverty must be contextualized to the setting.** Select an appropriate poverty measure, poverty line, reference year and class interpretation. Do not transfer US concentrated-poverty thresholds to international poverty estimates. Prefer suitable published classifications; otherwise default to global reference distributions within each World Bank income tier, recording the grouping vintage, weighting and fixed cutoffs. Regional or national adaptations require documented contextual justification. These classes are relative to the comparison group, not universal severity thresholds. A subnational all-population estimate remains area context, not a rural-only estimate; missing or a low relative rank does not establish absence of poverty. [src: method:priority/README.md §Poverty must be contextualized]

### 3. Check overlap and correlations before weighting

Group variables by meaning, then inspect their raw and classified relationships inside the opportunity space. Choose and record one representative for each shared concern. A climate variable appearing in both T2 and T5 must not enter twice under different names. Preserve the omitted variables for interpretation and explain the choice. Correlation alone does not make distinct policy concerns interchangeable. [src: method:priority/README.md §Correlation and weighting]

The reference evaluator reports correlations but does not automatically delete variables or change weights. CRITIC is assessed as a comparison method in [[ch:m4-hotspots]], not adopted as a hidden correction to user priorities. The final selection and any retained correlated concerns belong in the sensitivity record. [src: method:priority/README.md §Correlation and weighting]

### 4. Summarise the candidate areas

Describe the opportunity space and its geographic subdivisions using quantities appropriate to each dataset: totals, shares or distributions with stated denominators. Examples include population, production value, dominant farming systems and the distribution of environmental concerns. Report missing-data coverage and use the family's valid footprint unit. [src: methodology/modules/M3_characterisation.md §6] [src: method:handbook/implement-a-scan.md §3. Build the scoping brief]

A count of residents within a candidate zone is not a count of beneficiaries. It describes spatial overlap; whether those residents benefit depends on access, design, participation and where the intervention's effects occur. M5 addresses effect interpretation and M6 the local assessment. [src: methodology/modules/M3_characterisation.md §4] [src: methodology/modules/M5_scorecard.md §6]

## Biodiversity context at its supported resolution

Use the selected NHM Biodiversity Intactness Index v2.1.1 2020 raster provisionally as coarse landscape context. Its 5-arc-minute grid is approximately 10 km at the equator. State the year and native resolution in the display and methods; resampling does not reveal farm-scale variation or fine changes at conservation-site boundaries. Preserve missing cells and distinguish modelled condition relative to a reference from observed annual loss. [src: method:priority/research/2026-11-26-biodiversity-loss-classes.md §Approved interim use: coarse context]

Retain the approved four BII classes and the higher-of-BII-and-KBA rule for the single Biodiversity priority entry. Keep each input's resolution and the controlling input visible. Both inputs must be valid: where KBA data are unavailable, the BII input may be shown as coarse context while the combined priority remains Not assessed. This interim use does not add another weight or claim that runtime adoption is complete. [src: method:priority/conservation/README.md §Interim BII resolution decision]

## Soil erosion within its supported land systems

The inspected GloSEM 1.3 baseline represents modelled water erosion on cropland, including fractional cropland in mixed cells. Its approximately 100 m grid does not supply erosion estimates for every forest, rangeland or other rural land system. Unsupported cells remain Not assessed; neither missing values nor absent mapped crop support mean Very little erosion. Retain the source year, model version, native resolution and assessed crop footprint. Broader-coverage or suitable national sources require their own contextual binding and coverage checks. [src: method:priority/research/2026-11-26-soil-erosion-binding.md §Source choice by land-system coverage]

Classify valid erosion rates using the approved bands: 0–1, >1–3, >3–5 and >5 tonnes/ha/year. The published rates are not multiplied by cropland fraction. Keep rate classification separate from any total soil-loss estimate, which requires actual cell area and valid cropland fractions. Do not treat these modelled rates as measured annual losses or apply the same numerical cutoffs to susceptibility categories, gully-line labels or river sediment yield. [src: method:priority/research/2026-11-26-soil-erosion-binding.md §Exact candidate inputs and interpretation]

## Food insecurity: retain the measure, period and geography

Acute food-insecurity phases and household food-access prevalence describe different conditions. The Integrated Food Security Phase Classification (IPC) reports area severity; Haiti's National Food and Nutrition Security Survey (ENSSAN) reports household prevalence. Do not apply IPC phase classes to survey percentages or mix current assessments with projections. Acute need also reflects conflict, prices, displacement and assistance; it does not measure the share an NbS could remedy. [src: method:priority/research/2026-11-27-ipc-enssan-acquisition-and-classes.md §IPC limitations and checks] [src: method:priority/research/2026-11-27-ipc-enssan-acquisition-and-classes.md §ENSSAN use and geographic limitations]

The Haiti IPC export covers September 2026 to February 2027. An approved four-class interpretation is available for applicable acute assessments, separate from chronic-food-insecurity rules. Preserve native phase names alongside the project labels, the mandatory Phase 5 critical flag and the separate risk-of-famine flag. Missing or unassessed inputs are not the lowest class. Approval of this interpretation does not resolve footprint limitations or establish an accepted spatial binding or runtime release. [src: method:priority/research/2026-11-27-food-insecurity-approved.md]

Acquisition alone does not establish a usable footprint. Some IPC areas have point-only representations, duplicate features or invalid polygons; these cannot yet support complete class-area totals. Deduplicate populations by assessment area, without adding departmental totals again. ENSSAN's metropolitan, remaining-Ouest and displaced-camp groups need verified geographic definitions before spatial joins. Keep its published table as qualified context meanwhile. [src: method:priority/research/2026-11-27-ipc-enssan-acquisition-and-classes.md §IPC limitations and checks] [src: method:priority/research/2026-11-27-ipc-enssan-acquisition-and-classes.md §ENSSAN use and geographic limitations]

## Water stress: summarise classes at basin support

Aqueduct's inspected baseline has valid values across about 99.58% of the Haiti diagnostic boundary, but represents only two distinct basins. Broad coverage therefore supplies little local differentiation. Retain native basin support and the historical baseline; a finer output grid cannot create finer hydrological information. These country diagnostics are not percentages of an NbS opportunity footprint. [src: method:priority/research/2026-11-27-aqueduct-haiti-coverage.md §Result] [src: method:priority/research/2026-11-27-aqueduct-haiti-coverage.md §Coverage and interpretation limits]

For an application, intersect the basin data with its actual footprint. Check and dissolve repeated basin fragments, then report area in each class with whole-footprint and assessed-area denominators plus unknown area. Do not average fragment rows or basin ratios to assign a national stress class. This baseline describes demand relative to supply, not drinking-water access, seasonal drought or infrastructure damage. [src: method:priority/research/2026-11-27-aqueduct-haiti-coverage.md §Basin aggregation to use] [src: method:priority/research/2026-11-27-aqueduct-haiti-coverage.md §Coverage and interpretation limits]

## Carbon loss: distinguish components from a complete account

Inspected soil-carbon and woody-biomass change products remain complementary candidates. Their Haiti checks do not establish a four-class map of total ecosystem carbon loss. Preserve each product's pools, depth, units, periods and change uncertainty; missing roots or other pools are not zero. Finite values alone do not establish applicability to every land system. [src: method:priority/research/2026-11-26-carbon-loss-followup.md §Decision supported by these checks] [src: method:priority/research/2026-11-26-carbon-loss-followup.md §Coverage actually checked]

Modelled stock differences are not automatically annual emissions, and uncertainties for separate stock estimates do not establish uncertainty in their difference. Retain these qualifications before classifying or combining change. Practice-specific mitigation potential answers a different question; [[ch:m5-scorecard]] explains its use as a separate comparison. [src: method:priority/research/2026-11-26-carbon-loss-followup.md §OpenLandMap soil-carbon lead] [src: method:priority/research/2026-11-26-carbon-loss-followup.md §CTrees biomass lead]

## Infrastructure exposure and national datasets

Keep electrical line kilometres, site records and generator/transformer components separate. A component inside a plant is not another independent facility. Retain held identities and approximate, indoor, underground or pole-mounted locations; flood depth at ground level does not establish equipment inundation. The Artibonite pilot preserves these flags and reports department diagnostics, not opportunity-footprint results. [src: method:priority/infrastructure/2026-12-11-pilot-closeout.md]

The infrastructure output contract records source/event, scope, native units, geometry conventions, identity review and unresolved coverage. Pilot closure preserves those limitations; it does not activate a runtime binding or a numerical hotspot score. [src: method:data-model/infrastructure-exposure.md]

For river flooding, the current source policy uses JRC/CEMS globally with a 20-year event (RP20), and World Bank flood depth for Haiti with a 25-year event (RP25). Show the selected source and event beside every overlay; these defaults are not a matched-event country comparison. Google historical wetness is supporting evidence, not another hazard score. [src: method:priority/infrastructure/2026-12-10-flood-dataset-policy.md §Decision and scope]

Intersect the actual opportunity footprint, mapped inventory and selected hazard. Retain raw depth and separate assessed exposure from unresolved coverage. A blank hazard cell is not automatically dry, and an absent inventory is not zero infrastructure. The overlay describes existing exposure; it does not alter structural suitability or show that the proposed NbS would protect those assets. [src: method:priority/infrastructure/2026-12-10-flood-dataset-policy.md §Opportunity space: presentation contract]

Infrastructure can be requested as an optional priority in [[ch:m4-hotspots]], subject to comparable coverage, a declared denominator, an accepted transformation and checks against double-counting core flooding. Until those conditions are met, no numerical contribution is calculated. [[ch:m2b-project-risk]] remains the separate screen for risk to the proposed investment. [src: method:priority/infrastructure/2026-12-10-flood-dataset-policy.md §Optional hotspot priority: presentation and eligibility]

Roads, power lines, buildings, schools and health facilities may be overlaid with the selected hazards for desk scoping. Report mapped, assessed, potentially exposed and unassessed assets with their source dates and spatial coverage. Exposure does not establish damage, service disruption or protection by an NbS. Building footprints do not identify occupants or critical services, and mapped line length does not establish electricity-network capacity. [src: method:priority/infrastructure/README.md]

Acquire suitable national datasets from the responsible ministries, utilities and mapping agencies for country applications, including worked examples. Use these to replace global versions through context-specific bindings after checking observation dates, completeness, geometry, asset definitions, duplicates and use conditions. National origin alone does not guarantee currency or fitness; replace only the coverage the source supports. Global layers remain explicitly labelled fallbacks where suitable national data are unavailable. Preserve source boundaries and reconcile overlaps rather than adding inventories together. Missing features or missing hazard coverage remain unknown, never zero exposure. Record outstanding national-data acquisition needs in the hand-off. [src: method:priority/infrastructure/README.md §National data should replace global fallbacks where suitable]

T1 records source coverage and spatial support; BIND links each variable to a global default or a more specific country/region context in T7. Its specified fallback rule keeps missing national-data requirements visible while a global source is used. A national source may cover only some departments or asset types, so country coverage must not be interpreted as completeness. The Haiti source-selection table records provisional inventories and the national replacements still required; executable switching and coverage-aware combination must be verified in the runtime before claiming they occur automatically. [src: method:priority/infrastructure/README.md §How existing tables represent global and national data]

## Example: the production gap

`production_gap` is the shortfall between actual and attainable productivity of the dominant farming system. The appropriate quantity differs across systems: a crop-yield gap for cropping, a productivity measure for rangeland, and a documented combination for mixed systems. Context-specific bindings identify the relevant input. [src: AGENTS.md §What is locked] [src: schema/registers/BIND_dataset_binding.csv]

A crop-yield percentage and a rangeland productivity gap should not be pooled as though they were the same raw measurement. Retain their definitions, denominators and system context. If no suitable input exists, report that the priority was unavailable; do not fill the gap with a convenient but unrelated layer. [src: methodology/opportunity_space_T5.md §Priorities (13)] [src: schema/spec.md §BIND]

## Carry sensitive-data and safeguard questions forward

Population, poverty and production estimates may need confirmation with national sources. Apply the context-sensitivity guidance in [[ch:farming-systems-and-data]] and retain those qualifications in the hand-off. [src: methodology/T4_generation_method.md §2.6]

Mapped overlap with Indigenous Peoples' and local community land is a prompt for safeguard assessment and consultation. Absence of a mapped polygon is not evidence of absence of people or rights. [[ch:m6-handoff]] explains the next-step guidance; the overlap itself is not a completed safeguard assessment. [src: methodology/modules/M3_characterisation.md §12]

## Outputs

Provide raw and transformed priority layers, descriptive summaries, geographic distributions, data coverage and the record of representative-indicator choices. M4 uses eligible priorities to rank areas; M5 reads problem presence alongside response evidence; M6 receives contextual and validation questions. [src: methodology/modules/M3_characterisation.md §4]

## Assumptions and limits

Characterisation is limited by the dates, spatial support and coverage of its inputs. Relative scores do not establish absolute severity. Correlated variables can still represent distinct concerns, and a substituted source can change the meaning of an indicator. Country and field validation must confirm the locally important conditions before investment decisions. [src: methodology/opportunity_space_T5.md §Spatial-grain rule] [src: methodology/framework.md §Variable selection (two stages)] [src: method:handbook/implement-a-scan.md §3. Build the scoping brief]

## Where this is configured

[[table:T5]] identifies themes and roles; [[table:T1]] and [[table:BIND]] describe data and contextual choices; [[table:VONT]] describes units, resolution and sensitivity; [[table:T7]] defines summary units. [[table:T2]] supplies climate-variable definitions. Both registries reference the shared classification contract; the run record retains resolved cutoffs, reference hashes, indicator selection, unavailable data and user weights. [src: method:data-model/priority-contract.json]
