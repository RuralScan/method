# Active visual-method classification scope

**Global-reference decision, 4 December 2026:** [approved policy and methods wording](research/2026-12-04-carbon-global-reference-decision.md). Keep fixed global default bands for soil and woody carbon; document contextual alternatives rather than recalculating country/project terciles automatically. Soil and woody numerical cuts are now approved separately; combined scoring remains proposed.

25 November 2026. Pete instructed: “ok stick to those nine variables in the visual method, keep the other work saved separately, and proceed to the next one that still needs classification” and “rememeber the bank want this ifnrastrcuture stuff too (if possible)”.

The published [Opportunity space problem table](https://ciat.github.io/nbs_ruralscan/redesign/03-opportunity.html) contains the following nine problems. The machine-readable list is `classifications/visual_variables.csv`.

## Classification decisions — updated 6 December 2026

Primary task: gather evidence for the nine opportunity-variable classifications, agree their High/Medium/Low/None-or-very-little meanings, and record the rules, rationale and limitations. Dataset access, geometry repair, raster processing and runtime integration are supporting implementation work; they do not determine whether a classification interpretation has been agreed. Existing technical investigations remain saved separately. Infrastructure remains a separate optional requirement.

| Opportunity variable / measure | None / very little | Low | Medium | High | Classification decision and rationale |
|---|---|---|---|---|---|
| Drought — agricultural drought frequency | 0% | >0% to 10% | >10% to 20% | >20% to 100% | **Approved 6 December.** One score for the assessed livelihood. Use cropland for crops or grassland for grazing. Count years when >30% of the selected land type experienced FAO agricultural drought in Season 1. Require all 42 years (1984–2025). Missing data, no season or no applicable land are unassessed. [Rationale, livestock applicability and binding limits](research/2026-12-06-agricultural-drought-frequency.md) |
| Flooding — JRC river-inundation depth, RP20 | Confirmed not flooded within assessed coverage | ≥0.09 to <1 m | ≥1 to <3 m | ≥3 m | **Proposed classes; Brayden selected JRC RP20.** Preserve CEMS depth bands, combine deepest categories. Depths below 0.09 m, missing coverage and permanent water are unresolved states, not automatically None. Return period must be stated. [Evidence](research/2026-11-25-flood-hazard-classes.md) |
| Soil erosion — modelled soil loss, t/ha/year | 0–1 | >1–3 | >3–5 | >5 | **Approved.** Retain first three published erosion bands and combine higher bands; upper-inclusive endpoints. Not a universal soil-specific safe-loss threshold. Cropland-only and catchment products retain their separate limitations. [Rationale](research/2026-11-25-soil-erosion-global-classes.md) |
| Heat — mean annual days with Tmax >35°C, 1991–2020 | Zero exceedances, complete record | >0 to <14 days/year | ≥14 to <28 days/year | ≥28 days/year | **Proposed hot-day frequency classes.** OECD two- and four-week exposure breaks, with RuralScan endpoint and grouping conventions. Livelihood severity remains uncalibrated. Show raw frequency. [Rural evidence and proposed rule](research/2026-12-05-rural-heat-evidence.md) |
| Rural poverty — share below $3/day, 2021 PPP | No justified separate cutoff | ≤ first income-tier cut | > first and ≤ second cut | > second cut | **Income-tier design and numerical provisional defaults approved, 2 December 2026.** LIC: 40.86 / 67.17%; LMC: 5.92 / 39.49%; UMC: 0.22 / 4.27% (rounded here). Fixed area-record terciles; contextual review required. All-population rates are not rural-only estimates. [Full precision and rationale](classifications/README.md#poverty) |
| Food insecurity — applicable IPC acute area phase | Phase 1, Minimal | Phase 2, Stressed | Phase 3, Crisis | Phase 4, Emergency; Phase 5, Famine | **Approved for acute assessments.** Preserve native labels; mandatory Phase 5 flag. Acute and chronic assessments remain distinct; earlier chronic 1/2/3/4 mapping is retained for applicable chronic sources. FIES percentages cannot use these phase classes. [Approval and limitations](research/2026-11-27-food-insecurity-approved.md) |
| Biodiversity priority — higher of BII depletion and KBA proximity classes | BII depletion ≤10%; KBA >5 km | BII depletion >10–20%; KBA 1.5–5 km | BII depletion >20–40%; KBA outside but <1.5 km | BII depletion >40%; within/on KBA boundary | **Approved: classify each input, then take the higher.** Depletion = 100 − BII. Exact 1.5 km belongs to Low; exact 5 km also Low. Both inputs must be available; missing is Not assessed. BII is coarse context; distances are screening conventions, not ecological effect thresholds. [BII rationale](research/2026-11-26-biodiversity-loss-classes.md), [combined rule and KBA rationale](conservation/README.md) |
| Carbon loss — modelled stock decline per declared pool and period | Unassigned; no justified cutoff | Eligible positive loss ≤ component Q1 | > component Q1 and ≤ Q2 | > component Q2 | **Global-tercile approach and both component numerical classes approved.** Woody bands use the verified ESA v7 complete-grid reference. See component table below for exact cuts, periods and status. Retain quality and omitted-pool limitations; the [higher-component combination](research/2026-11-26-carbon-loss-followup.md#proposed-combined-carbon-loss-class--2-december-2026) remains proposed. |
| Water stress — Aqueduct native baseline category | WRI Low | WRI Low-medium | WRI Medium-high | WRI High/Extremely high; arid/low-use or physical scarcity with flags | **Approved.** Preserve published categories and merge highest bands; do not recreate equality from rounded percentages. Missing stays unknown. [Evidence and rationale](research/2026-11-25-water-stress-four-classes.md) |

Missing, invalid or inapplicable observations are **Not assessed**, never None. “Approved” above concerns classification meaning, independently of later dataset implementation. This table distinguishes approved decisions from numerical proposals and links to their source records; it activates no runtime rule.

### Carbon component bands

Values are t C/ha over each stated comparison, not annual rates. These remain two components of the single carbon concern; their different pools, periods and eligibility are retained.

| Component | Source / support / period | Low | Medium | High | Decision |
|---|---|---|---|---|---|
| Soil, 0–30 cm | OpenLandMap v20250204; native 30 m; 2000–2005 minus 2020–2022 blocks | >0–1.2 | >1.2–3.6 | >3.6 | **Approved 4 December.** Magnitude-only context; temporal confidence unverified. [Analysis and methods](research/2026-12-03-soil-carbon-classification-calibration.md) |
| Woody aboveground | ESA CCI v7 NetCDF; nominal 1 km; 2010–2020 | >0–1.41 | >1.41–5.17 | >5.17 | **Approved 4 December.** Valid positive loss with producer quality flag 1 or 2; keep quality separate. Unreliable change and unconfirmed zero/background are unassessed. [Analysis, reference and methods](research/2026-12-04-woody-carbon-numerical-calibration.md) |

Neither component has a justified None/very-little cutoff. Soil/woody combination and runtime release remain separate decisions; the approved biodiversity maximum rule does not automatically apply here.

### Next classification work

1. Carbon loss: soil and woody classes are approved. Review the [combined-class proposal](research/2026-12-04-combined-carbon-classification-proposal.md): higher assessed component, explicit missing/no-decline handling, and a period/spatial-support gate. Current periods differ, so a combined mapped result remains held.
2. Heat and river flooding: review the [heat frequency proposal](research/2026-12-05-heat-frequency-classes.md) and RP20 depth crosswalk. [Runtime alignment](research/2026-12-05-heat-flood-runtime-alignment.md) records missing-data and aggregation holds. Coastal flooding remains a distinct scenario; the agricultural drought-frequency classification is approved for opportunity mapping.

Poverty numerical bands are now approved as provisional contextual defaults; the [decision table](research/2026-11-25-poverty-context-calibration.md#numeric-bands-for-review--2-december-2026) records acceptance and retained limitations.

T5 identifies the opportunity variable; classification records hold its rule and rationale. T1 describes datasets and BIND selects sources by context. Data-access or geometry holds belong with those dataset records, not in place of classification decisions. Existing CSV rules remain authoritative where present; linked approved decision tables preserve subsequent acute-food and biodiversity interpretations awaiting configuration integration.

Visual labels anchor scope, not scientific thresholds or proxy choice. Existing approvals can refine placeholder metrics shown in the mock-up (for example, IPC chronic food insecurity). Carbon and biodiversity retain legacy T5 IDs only for traceability: this does not equate sequestration potential with observed carbon loss or biodiversity priority with observed biodiversity loss.

Pete subsequently required alignment with Brayden's intended hazard variables. The [alignment record](research/2026-11-25-climate-hazard-alignment.md) distinguishes physical hazards from agricultural impacts, exposure and vulnerability. Guidance has now been received for heat, river and coastal flooding; the opportunity table now uses agricultural drought frequency, while Brayden’s physical drought indicator remains a separate decision. The [5 December branch inspection](research/2026-12-05-heat-flood-runtime-alignment.md) distinguishes selected measures from provisional runtime settings. This does not expand the nine-variable scope.

The broader historical T5 table remains intact. Extra-variable notes and rules are [saved separately](supplementary/README.md), excluded from default core selection. No new classification is approved by this scope correction. The generator checks nine unique visual entries and prevents supplementary rules from entering the core rule table.

Infrastructure is retained as an [active optional exposure overlay](infrastructure/README.md), as requested by the Bank and Pete. It does not create a tenth environmental or livelihood problem, and mapped exposure does not establish avoided damage or NbS protection benefits.

Source check: inspected the currently published Stage 03 and Stage 05 HTML on 25 November 2026. The local retired-repository copy still contains an older soil-degradation row; the current published nine-row problem list governs this review. Existing local feedback dated 9 November 2026 records the Bank infrastructure request and the later exposure-only scope.

26 November update: Pete requested merging BII and KBAs for simplicity, superseding the separate-overlay presentation. The same biodiversity entry is now labelled [Biodiversity priority](conservation/README.md), with depletion and KBA proximity retained as distinct inputs. Maximum-class combination is approved; 1.5/5 km KBA distances are approved from an explicit adaptation of IBAT screening bands. Nine core entries remain; infrastructure stays active.
