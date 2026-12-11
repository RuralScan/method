# Section 3.4: classification provenance and practice explanations

Review specification, 11 December 2026. This documents the integration route; it does not activate classifications, approve synthesis rows or change the deployed visual methodology.

## Where the classification decisions live

The Opportunity variables work owns the scientific choices. The [nine-variable decision table](../priority/visual-scope.md) is the current reader-facing index, including later approvals not yet promoted into configuration. [Contextual classification documentation](../priority/classifications/README.md) explains datasets, calibration, full-precision values and limitations. Use these together, not the mock-up’s synthetic 0–100 thresholds.

| Information required in Section 3.4 / C.5 | Authoritative location |
|---|---|
| Nine displayed problems and retained variable IDs | [visual_variables.csv](../priority/classifications/visual_variables.csv) |
| Approved interpretation, exact boundary conventions and approval record | [Decision table and its linked records](../priority/visual-scope.md) |
| Existing machine-readable rules, native units, direction, context, category mappings and source IDs | [rules.csv](../priority/classifications/rules.csv); JSON is generated |
| Source URLs, hashes and locators | [sources.csv](../priority/classifications/sources.csv) |
| Dataset candidates, spatial support and unresolved binding checks | [Binding index](../priority/bindings/README.md), [candidates.csv](../priority/bindings/candidates.csv) |
| T5-to-classification references | [T5_classification_refs.csv](../priority/T5_classification_refs.csv) |
| Runtime release state | [release.json](../priority/release.json) — currently proposals only, not a runtime release |
| Flood context/event override | [Flood policy](../priority/infrastructure/2026-12-10-flood-dataset-policy.md) |

Scientific approval, configuration promotion and runtime availability are three separate statuses. For example, poverty bands are approved provisional defaults in the decision record while the existing CSV still says proposed. Show both facts; do not silently rewrite the CSV status or infer an active release. More recent named decisions supersede historical proposal wording only within their explicit scope.

## Classification information visible beside each problem

Use the same side panel from maps and Table 3.4, headed **Data and class boundaries**. Show the selected metric, source/version/field, native units, support and period; context selection and any transformation; exact None/Low/Medium/High intervals; direction; missing/invalid/inapplicable handling; and links to the rule and approval record. Display full-precision rules behind rounded labels. Preserve original categories for categorical data.

Do not impose one generic interval convention. Heat and river depth have lower-inclusive transitions; the soil-erosion rule uses upper-inclusive endpoints. Poverty and carbon have no justified separate None band. Missing is Not assessed. Biodiversity uses the higher of BII-depletion and KBA-proximity classes with both inputs required. Carbon components remain separate and the combined pilot score is Unassessed. Drought frequency is the approved agricultural measure, not a generic drought-intensity index.

A displayed distribution must identify its denominator, selected opportunity footprint, assessed coverage and applied rule/version. NoData is separate from None. Changing a class in C.5 must update every dependent map and summary consistently. A user override must be labelled as a scenario override, retain the approved default and never appear to create a new scientific approval. Until connected data and accepted runtime rules exist, keep the distribution explicitly illustrative.

## What the practice could do

Keep Brayden’s corpus-to-table work unchanged. The narrative is a presentation of the selected evidence-backed row, not a second synthesis workflow. The existing [effect contract](../data-model/agent-effects-contract.json) and [practice-page renderer](../methodology-reference/build/pages_practices.py) already provide the relevant fields.

Add an expandable **How this practice could help** panel beside the response columns. It should read in this order:

1. **Mechanism:** recorded `effect_mechanism` or `mitigation_mechanism`, linked to the exact T3/T6 row.
2. **Where it applies:** family, farming system, context, comparator, outcome, effect locus and timescale from the row’s applicability record.
3. **Assumptions and conditions:** recorded `conditionality` and relevant applicability constraints.
4. **Limits and possible trade-offs:** recorded `caveats`, mixed results and transferability limits. Do not turn absence of a caveat into evidence of no adverse effect.
5. **Evidence and review state:** evidence IDs, source/locator links, confidence and row acceptance state. Source count is not an effect magnitude.

Do not infer flood protection from infiltration, reduced erosion, or proximity to an exposed road. State the supported outcome and spatial scale. No avoided-damage estimates or site-level protection claims belong in this scoping view. Missing narrative fields should read **Not yet documented in the selected evidence row**, with the evidence link retained.

The inspected evidence publication (`RuralScan/evidence/publication/recipe-candidate.json`, 11 December local snapshot) declares historical effect rows not accepted and has no new AI-led effect rows. Therefore historical or illustrative response text must retain an explicit review label. The latest accepted release must be checked when wiring the panel; this inspection does not classify every evidence item as unreviewed.

## Integration checks

- All nine problem links open the corresponding dataset and rule record, including later decision notes.
- Boundary values, missingness and direction agree with the selected rule; no invented thresholds.
- Maps, Table 3.4 and C.5 share one selected classification state.
- Mechanism text changes with practice/family/problem and retains applicability and evidence links.
- Historical/example ratings remain distinguishable from accepted synthesis; missing content is explicit.
- No T3/T6 resynthesis or new scoring is introduced by this display change.

## Review preview delivered

[Section 3.4 preview](section-3.4.html) provides a nine-problem selector, exact-boundary/source sidebar and recorded practice narrative with assumptions, conditions, applicability and source locators. It reuses historical planted-silvoarable T6 fields without running synthesis; those rows remain explicitly not accepted. Missing standalone caveats are labelled, not filled by invented evidence. The data snapshot records its classification and evidence hashes.

This is a standalone integration preview, not an edit to the retired seven-stage application. The supplied evidence-table workflow is untouched. Runtime wiring of distributions and user class overrides is outside this preview: the page reports no invented distribution.

## Variable-by-variable decision index


| Opportunity variable / measure | None / very little | Low | Medium | High | Classification decision and rationale |
| Drought — agricultural drought frequency | 0% | >0% to 10% | >10% to 20% | >20% to 100% | **Approved 6 December.** One score for the assessed livelihood. Use cropland for crops or grassland for grazing. Count years when >30% of the selected land type experienced FAO agricultural drought in Season 1. Require all 42 years (1984–2025). Missing data, no season or no applicable land are unassessed. [Rationale, livestock applicability and binding limits](../priority/research/2026-12-06-agricultural-drought-frequency.md) |
| Flooding — JRC river-inundation depth, RP20 | Confirmed not flooded within assessed coverage | ≥0.09 to <1 m | ≥1 to <3 m | ≥3 m | **Approved 8 December for the 20-year river event.** Classify raw depth in metres. In the [Haiti check](../priority/research/2026-11-25-flood-hazard-classes.md#haiti-check-of-the-rp20-depth-classes), the Earth Engine category band grouped Low and Medium together. Missing coverage, unresolved shallow values, permanent water and flagged spurious depths are unassessed. Return period must be stated. [Evidence](../priority/research/2026-11-25-flood-hazard-classes.md) |
| Soil erosion — modelled soil loss, t/ha/year | 0–1 | >1–3 | >3–5 | >5 | **Approved.** Retain first three published erosion bands and combine higher bands; upper-inclusive endpoints. Not a universal soil-specific safe-loss threshold. Cropland-only and catchment products retain their separate limitations. [Rationale](../priority/research/2026-11-25-soil-erosion-global-classes.md) |
| Heat — mean annual days with Tmax >35°C, 1991–2020 | Zero exceedances, complete record | >0 to <14 days/year | ≥14 to <28 days/year | ≥28 days/year | **Approved for cross-country scoping.** OECD two- and four-week exposure breaks, with RuralScan endpoint and grouping conventions. The [Haiti check](../priority/research/2026-12-05-rural-heat-evidence.md#haiti-baseline-check-8-december-2026) found all four classes in complete records. Show raw frequency. Livelihood severity remains uncalibrated. [Rural evidence and approved display rule](../priority/research/2026-12-05-rural-heat-evidence.md) |
| Rural poverty — share below $3/day, 2021 PPP | No justified separate cutoff | ≤ first income-tier cut | > first and ≤ second cut | > second cut | **Income-tier design and numerical provisional defaults approved, 2 December 2026.** LIC: 40.86 / 67.17%; LMC: 5.92 / 39.49%; UMC: 0.22 / 4.27% (rounded here). Fixed area-record terciles; contextual review required. All-population rates are not rural-only estimates. [Full precision and rationale](../priority/classifications/README.md#poverty) |
| Food insecurity — applicable IPC acute area phase | Phase 1, Minimal | Phase 2, Stressed | Phase 3, Crisis | Phase 4, Emergency; Phase 5, Famine | **Approved for acute assessments.** Preserve native labels; mandatory Phase 5 flag. Acute and chronic assessments remain distinct; earlier chronic 1/2/3/4 mapping is retained for applicable chronic sources. FIES percentages cannot use these phase classes. [Approval and limitations](../priority/research/2026-11-27-food-insecurity-approved.md) |
| Biodiversity priority — higher of BII depletion and KBA proximity classes | BII depletion ≤10%; KBA >5 km | BII depletion >10–20%; KBA 1.5–5 km | BII depletion >20–40%; KBA outside but <1.5 km | BII depletion >40%; within/on KBA boundary | **Approved: classify each input, then take the higher.** Depletion = 100 − BII. Exact 1.5 km belongs to Low; exact 5 km also Low. Both inputs must be available; missing is Not assessed. BII is coarse context; distances are screening conventions, not ecological effect thresholds. [BII rationale](../priority/research/2026-11-26-biodiversity-loss-classes.md), [combined rule and KBA rationale](../priority/conservation/README.md) |
| Carbon loss — modelled stock decline per declared pool and period | Unassigned; no justified cutoff | Eligible positive loss ≤ component Q1 | > component Q1 and ≤ Q2 | > component Q2 | **Global-tercile approach and both component numerical classes approved.** Woody bands use the verified ESA v7 complete-grid reference. See component table below for exact cuts, periods and status. Show each class with its period and quality limitations. The [approved pilot decision](../priority/research/2026-12-04-combined-carbon-classification-proposal.md#approved-pilot-display) leaves the combined score **Unassessed**, including where both classes are available. |
| Water stress — Aqueduct native baseline category | WRI Low | WRI Low-medium | WRI Medium-high | WRI High/Extremely high; arid/low-use or physical scarcity with flags | **Approved.** Preserve published categories and merge highest bands; do not recreate equality from rounded percentages. Missing stays unknown. [Evidence and rationale](../priority/research/2026-11-25-water-stress-four-classes.md) |
| Component | Source / support / period | Low | Medium | High | Decision |
| Soil, 0–30 cm | OpenLandMap v20250204; native 30 m; 2000–2005 minus 2020–2022 blocks | >0–1.2 | >1.2–3.6 | >3.6 | **Approved 4 December.** Magnitude-only context; temporal confidence unverified. [Analysis and methods](../priority/research/2026-12-03-soil-carbon-classification-calibration.md) |
| Woody aboveground | ESA CCI v7 NetCDF; nominal 1 km; 2010–2020 | >0–1.41 | >1.41–5.17 | >5.17 | **Approved 4 December.** Valid positive loss with producer quality flag 1 or 2; keep quality separate. Unreliable change and unconfirmed zero/background are unassessed. [Analysis, reference and methods](../priority/research/2026-12-04-woody-carbon-numerical-calibration.md) |

## Table integration completed

The [integrated Section 3.4](visual-method/03-opportunity.html?tab=4#tp-4) replaces the standalone page as the review entry. Sources and exact boundaries open in the existing side drawer. Practice mechanisms and conditions expand beneath the corresponding table row; existing table columns, filtering and sorting remain. The drawer displays both the actual synthetic C.5 settings and approved method boundaries with explicit distinctions. This review-copy integration leaves the retired repository and Brayden’s workflow untouched.
