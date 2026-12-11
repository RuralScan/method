# Contextual classification table

**10 December flood source decision:** [JRC global / World Bank Haiti / Google supporting evidence](../infrastructure/2026-12-10-flood-dataset-policy.md). The 8 December RP20 depth bands remain; 11 December approval sets Haiti RP25 alongside global RP20, both explicitly labelled. Descriptive exposure and numerical-priority eligibility remain distinct.

**6 December drought decision.** [Agricultural drought frequency](../research/2026-12-06-agricultural-drought-frequency.md) is the approved opportunity classification. Cropland for crop systems and grassland for grazing systems are approved. Each assessment uses one score.

**Heat/flood proposals, 5 December 2026:** [heat frequency: zero / >0–<14 / 14–<28 / ≥28 days/year](../research/2026-12-05-rural-heat-evidence.md), using Brayden's CHIRTS-ERA5 Tmax >35°C measure; [river depth proposal](../research/2026-11-25-flood-hazard-classes.md) now tied to JRC RP20. These remain unapproved review tables. [Pinned runtime inspection](../research/2026-12-05-heat-flood-runtime-alignment.md) records completeness, coverage and aggregation holds; physical drought indicator remains pending, infrastructure retained. No generated rule or accepted binding changes.

**Global-reference decision, 4 December 2026:** [approved policy and methods wording](../research/2026-12-04-carbon-global-reference-decision.md). Keep fixed global default bands for soil and woody carbon; document contextual alternatives rather than recalculating country/project terciles automatically. Soil and woody numerical cuts are now approved separately; combined scoring remains proposed.

T5 keeps one row per variable. Its `classification_set_ref` links to a core or supplementary rule set; each set holds context-specific rows. The active review follows exactly the nine problems in [visual scope](../visual-scope.md). This extension is tracked under [method issue #103](https://github.com/RuralScan/method/issues/103), with columns frozen in `columns.json` and the T5 manifest. It does not reshape the historical T5 table.

| File | Purpose |
|---|---|
| `visual_variables.csv` | The nine visual problems and their retained T5 IDs |
| `rules.csv` | Core visual-problem rules: binding, context, boundaries, rationale and version |
| `supplementary_rules.csv` | Previously approved extra-variable work, excluded from default selection |
| `country_groups.csv` | 218 economies and their pinned FY2027 World Bank income groups and regions |
| `reference_samples.csv` | 1,609 observed subnational area records used to reproduce poverty terciles |
| `sources.csv` | Source URLs, original-byte hashes and locators; technical provenance, not formal evidence acceptance |
| `rules.json` | Generated typed bundle; never edit directly |

Current classification decisions for all nine opportunity variables, including approved interpretations kept in linked decision tables, are summarized in the [classification decision table](../visual-scope.md#classification-decisions--updated-5-december-2026). Classification evidence and table completion are the active task; additional dataset engineering is deferred unless necessary to settle a classification question.

## Poverty

**Approved provisional defaults, 2 December 2026:** Pete accepted the numerical bands below (reply: “ok fine”). Approval covers the existing full-precision CSV values and contextual interpretation, retaining all limitations. [Decision record](../research/2026-11-25-poverty-context-calibration.md#numeric-bands-for-review--2-december-2026). No recalibration or threshold change was made.

Measure: population share below $3/day in 2021 PPP, GSAP Fall 2026, estimates aligned to 2024. The source fraction is multiplied by 100. Global reference distributions are calculated separately within FY2027 income tiers, with equal weight per published area record. They are not population-weighted or equally weighted by country. National-only observations are excluded. See the [calibration and source archive](../research/2026-11-25-poverty-context-calibration.md).

| Income tier | Areas | Low upper bound (%) | Medium upper bound (%) |
|---|---:|---:|---:|
| Low (LIC) | 339 | 40.86 | 67.17 |
| Lower-middle (LMC) | 525 | 5.92 | 39.49 |
| Upper-middle (UMC) | 745 | 0.22 | 4.27 |

Displayed bounds are rounded; CSV stores full precision. Values above the second bound are high. These are relative classes within each tier, not comparable absolute severity labels. Poverty needs contextual review before application. Regional or national alternatives need an explicit rationale and versioned record. There is no high-income default. Zero estimates remain low; no separate none/very-little band is justified. Missing or invalid values remain unknown. Estimates cover all population, not rural households alone.

[Haiti technical inspection](../research/2026-12-02-poverty-haiti-binding.md) now verifies all ten exact geography joins. Haiti selects the pinned LMC reference: nine areas High, Ouest Medium under provisional cuts. Every observation relies on a 2012 survey lined up to 2024; roughly 1.75% of the pinned boundary is unmatched. The technical findings alone did not approve numerical cuts. Pete subsequently approved the provisional defaults as recorded above; source-age limitations and runtime status remain unchanged.

## Carbon-loss approach — approved 2 December 2026

**Woody numerical classes approved, 4 December 2026:** [bands, analysis and methods](../research/2026-12-04-woody-carbon-numerical-calibration.md): **Low >0–1.41, Medium >1.41–5.17, High >5.17 t C/ha**, ESA v7 NetCDF, nominal 1 km, 2010–2020. Complete global area-weighted reference: 8,350,448 positive-loss cells with producer quality flag 1 or 2; retain quality separately. [Approved CSV](../research/woody-carbon-calibration-20261204/approved_classes.csv). Full source checksum verified; all three fields match the earlier Haiti sample reads. Unreliable change and unconfirmed zero/background remain unassessed. Pete approved these numerical bands/settings and limitations; [exact approval](../research/woody-carbon-calibration-20261204/approval-20261204.json). No runtime release or soil/woody combination is activated.

**Soil numerical classes approved, 4 December 2026:** [calibration and methods](../research/2026-12-03-soil-carbon-classification-calibration.md) now supply **Low >0–1.2, Medium >1.2–3.6, High >3.6 t C/ha**, for OpenLandMap v20250204, 0–30 cm, 2000–2005 minus 2020–2022 block stocks. The [approved CSV](../research/soil-carbon-calibration-20261203/approved_classes.csv) and [13,178-point positive reference](../research/soil-carbon-calibration-20261203/positive_reference.csv) preserve exact boundaries. Two independent global samples and tested domain alternatives agree. Pete approved the numerical settings and magnitude-only treatment with temporal-change confidence unverified; [exact decision](../research/soil-carbon-calibration-20261203/approval-20261204.json). Nonpositive change is unscored no-modelled-net-decline; missing/inapplicable stays Not assessed; no None cutoff. This approval resolves the soil numerical decision; runtime activation and the soil/woody combination remain separate.

**Soil source approved, 3 December 2026:** Pete selected OpenLandMap-soildb. [Decision, evidence trail and methods text](../research/2026-12-03-openlandmap-soil-source-decision.md). Selection reflects stock-metric fit; modelled change uncertainty remains. The subsequent numerical approval above covers release/depth/period, quality treatment and cuts. HUMERIS remains a concentration-context alternative. This approval supersedes the soil-source recommendation status in the historical reviews below.

**Deeper BGB/SOC review, 3 December 2026:** [comparison and classification implications](../research/2026-12-03-bgb-soil-carbon-deep-review.md) recommend HGB for root-stock context and retain HUMERIS as a soil alternative. The subsequent [HUMERIS inspection](../research/2026-12-03-humeris-haiti-inspection.md) confirms concentration in g/kg (raw ÷100), 39 accessible annual images and 94.87% Haiti coverage in 2023. It supports concentration context, not a direct stock-loss replacement. Independent root-loss coverage and soil change uncertainty remain unresolved. Static root stocks cannot use positive-loss classes. No numerical rules or approvals change.

**Source review, 3 December 2026:** [comparison table and selection rationale](../research/2026-12-03-carbon-dataset-scientific-review.md) recommended ESA CCI v7 for conditional woody-loss screening, CTrees as alternative, and OpenLandMap as provisional soil-change context. The subsequent approvals above select OpenLandMap for soil and the pinned ESA v7 NetCDF/quality settings for woody classification; runtime release remains separate.

[Approved approach, class table and evidence](../research/2026-11-26-carbon-loss-followup.md#proposed-carbon-loss-class-template--2-december-2026): Pete approved fixed global terciles of positive modelled loss, calibrated separately per carbon component and stated period, on 2 December 2026. No None/very-little cutoff is justified. Both component numerical cuts are now approved above; a single combined carbon rule remains undecided. Interpretation approval is recorded here; no uncalibrated numerical row or accepted runtime rule is asserted.

[Combined carbon-class proposal](../research/2026-11-26-carbon-loss-followup.md#proposed-combined-carbon-loss-class--2-december-2026): use the higher soil/woody loss class when both components are assessed. A valid nonpositive change is retained as no modelled net decline, not a fabricated None score; both non-declining stays unscored, and a missing component makes the combined result Not assessed. This combination is pending approval and is distinct from the already approved component terciles.

## Selection and checks

Review selection precedence is explicit country > region > income tier > global. Country membership must match the pinned vintage; unsupported contexts and ambiguous selectors fail. No country or regional overrides are currently supplied. The global soil erosion rule does not depend on income membership. Contextual rule sets and singular rule references cannot coexist on one T5 row.

```sh
python3 priority/context_rules.py generate
python3 priority/context_rules.py check
python3 priority/t5_refs.py
python3 -m unittest discover -s priority -p test_context_rules.py -v
```

The generator verifies fields, source references, domains, sample membership, fixed quantile reproduction and T5 linkage. Numeric boundaries are upper-inclusive. Manifest v2 introduced a `category_map` JSON column for provider-category crosswalks; numeric rows use `{}`. Water stress uses native categories and the existing inspected binding's raw-value guards. Its preview requires raw value and category together, retaining original inputs and special states. Missing raw values take precedence over category flags. The generated bundle embeds the matched binding candidate, so any change to its decode contract makes the bundle stale. These previews are not spatial processing adapters. Source hashes identify reviewed bytes but do not claim fresh network retrieval on every check.

Pete approved the four [soil erosion classes](../research/2026-11-25-soil-erosion-global-classes.md), [water stress classes](../research/2026-11-25-water-stress-four-classes.md), [food insecurity classes with coverage limits](../research/2026-11-25-food-insecurity-classes.md) and [crop production gap classes with crop/spatial limits](../supplementary/2026-11-25-production-gap-classes.md) on 25 November 2026. Their rationales record those approvals. Poverty numerical cuts were approved as provisional, context-dependent defaults on 2 December 2026. All six core and three supplementary rows retain the release-workflow state `proposed` and `runtime_ready=false`: that state concerns the complete source/binding/release package, not whether these interpretations were approved. The existing package route still needs an accepted release adapter. Historical profiles and proposals remain preserved and do not override this table.

Food insecurity uses `binding.validation=requires_local_assessment`, with no inspected binding candidate. Its complete integer category vocabulary is checked against the declared domain. `preview_documented_category` is a review helper: it returns unknown by default and requires explicit available/applicable coverage flags and matching classification units. Those flags are caller assertions, not dataset verification. Unknown, fractional, out-of-vocabulary and unavailable values cannot become Very little. This is not a complete global binding.

Manifest and generated bundle v3 make the nine-problem scope and supplementary separation explicit. Existing rule columns are unchanged; the new tables are declared in the manifest under issue #103. Supplementary work is physically separated in `supplementary_rules.csv` and [supplementary notes](../supplementary/README.md). The generated JSON has separate `rules` and `supplementary_rules` lists. `resolve` uses core rules by default; supplementary work requires `include_supplementary=True`. Scope checks reject extra variables in the core table. The historical 19-row T5 register remains preserved; it is not the active nine-problem menu.

[Drought intensity](../research/2026-11-25-drought-four-classes.md) now has an approved display mapping and verified lower-inclusive provider boundaries. It has not been added to the core table: the current numeric convention differs, and [Brayden's confirmation](../research/2026-11-25-climate-hazard-alignment.md) is needed on the intended hazard metric. Next proposal is [river-flood depth](../research/2026-11-25-flood-hazard-classes.md). Bank-requested [infrastructure exposure](../infrastructure/README.md) remains a separate active scoping option.

## Acute food-insecurity approval — 27 November 2026

Pete approved the [acute IPC crosswalk and limitations](../research/2026-11-27-food-insecurity-approved.md), including the mandatory Phase 5 flag. The [approved machine-readable crosswalk](../research/food-insecurity-approval-20261127/classes.csv) and hashed decision record preserve all five native phases: 1 → Very little, 2 → Low, 3 → Medium, 4/5 → High. This approval is recorded independently of the older chronic row in this bundle; no silent metric substitution occurs. The acute interpretation is approved, while its spatial adapter/geometry and source-context release remain held. ENSSAN percentages cannot use either IPC category crosswalk.

## Erosion source limitations retained — 29 November 2026

Pete requested capture of the [EPM/mEPM inspection limits](../research/2026-11-29-epm-haiti-inspection.md). Approved continuous classes remain 0–1, >1–3, >3–5 and >5 t/ha/year, with exact boundaries assigned to the lower interval. EPM/mEPM store categorical codes, so they require the documented candidate code lookup; their interval endpoints do not establish exact equivalence at 1, 3 or 5. Native nodata remains unassessed.

Treat the distributed Figure 3 products conservatively as catchment context, despite their approximately 1 km grid. Mixed-period annualized outputs are not contemporary observations, independent local pixels or a time series. Their process scope differs from RUSLE sheet/rill erosion; neither has established Haiti-specific pixel accuracy. Both have 95.74% valid coverage of the pinned Haiti boundary and map all valid area to High, so the four classes provide no within-Haiti differentiation. The separate Z coefficient cannot be classified as an erosion rate or fill missing erosion cells. Preserve the existing cropland-only source limitation and ESDAC's prohibition on source-data redistribution. No source substitution or runtime activation follows from access or these checks.

**Next carbon decision:** [combined-class table and rationale](../research/2026-12-04-combined-carbon-classification-proposal.md). The maximum remains proposed. Current soil/woody periods differ; retain component classes separately until the documented compatibility gate is met.
