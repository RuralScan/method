# Carbon loss: Haiti checks of the promising broader-land-use candidates

**4 December status:** [soil](soil-carbon-calibration-20261203/approval-20261204.json) and [woody](woody-carbon-calibration-20261204/approval-20261204.json) numerical classes are approved. The historical proposals below remain as an evidence trail. The [current combined-class proposal](2026-12-04-combined-carbon-classification-proposal.md) retains the common-period/spatial-support gate; no combined result is approved.

**Subsequent decision, 3 December 2026:** Pete [approved OpenLandMap-soildb for the soil-carbon component](2026-12-03-openlandmap-soil-source-decision.md). That decision supersedes the soil-source recommendation status in this historical review; scientific limitations and other pending decisions remain.

26 November 2026. Follow-up authorised by Pete. Research and binding preparation only: no scientific acceptance, runtime release, four-class cutoffs or aggregation rule introduced. The earlier forest-only proposal is superseded as a proposal for the whole carbon concern; its forest-domain data inspection remains valid. Infrastructure stays in scope through the existing [infrastructure notes](../infrastructure/README.md).

**3 December 2026 source-review update:** the [global scientific comparison](2026-12-03-carbon-dataset-scientific-review.md) refines the preliminary shortlist below. ESA CCI v7 is now the recommended woody-loss screening candidate because of its explicit change-quality guidance; CTrees remains an alternative and the inspected Haiti dataset. OpenLandMap remains provisional soil-change context. These recommendations do not approve a binding, numeric cuts or the proposed component combination. Historical findings below are preserved.

## Decision supported by these checks

Retain **OpenLandMap-soildb soil-carbon change** and **CTrees woody-biomass change** as the leading complementary candidates. Both have useful numerical coverage beyond forests in Haiti. Neither currently supports an unqualified four-class map of total ecosystem carbon loss. The unresolved issue is interpretation and change uncertainty, not basic access.

Treat these as components of the single carbon concern in the nine-variable visual method. Roots, herbaceous biomass, deep peat, deadwood and litter are not silently filled with zero. Do not sum gross forest emissions with overlapping soil/biomass stock differences.

## Coverage actually checked

Sampled 160 locations per present class in ESA WorldCover 2021, within the simplified LSIB Haiti polygon: **1,440 locations across nine classes**. The sampling grid is 100 m in UTM 18N; each carbon raster was then read at native resolution. Equal allocation supports within-class diagnostic comparisons, not national area estimates. WorldCover describes 2021 cover, not land-use history; “tree cover” is not necessarily nationally defined forest, and “grassland” does not establish grazing use. The boundary is an international fallback, not a country-endorsed pilot boundary. [WorldCover catalogue](https://developers.google.com/earth-engine/datasets/catalog/ESA_WorldCover_v200), [boundary catalogue](https://developers.google.com/earth-engine/datasets/catalog/USDOS_LSIB_SIMPLE_2017)

| WorldCover class | Sampled points | Soil: valid both periods | CTrees: valid 2000, 2022 and 2025 |
|---|---:|---:|---:|
| Tree cover | 160 | 160 | 160 |
| Shrubland | 160 | 160 | 160 |
| Grassland | 160 | 159 | 160 |
| Cropland | 160 | 160 | 160 |
| Herbaceous wetland | 160 | 153 | 160 |
| Mangroves | 160 | 140 | 159 |
| Bare/sparse vegetation | 160 | 158 | 160 |
| Built-up | 160 | 160 | 159 |
| Permanent water | 160 | 20 | 154 |

These are finite, unmasked values, not proof that every carbon pool is represented or accurate. The water results demonstrate why provider masks alone are insufficient: resolution, shoreline/mixed-pixel and domain differences require an explicit applicability mask. They do not prove the products measure aquatic carbon. Native pixels are larger than WorldCover cells; neighbouring cover can contribute.

## OpenLandMap soil-carbon lead

Checked 0–30 cm SOC density for 2000–2005 and 2020–2022. GEE raw values require **0.1 scaling** to kg C/m³; native nodata is 32767. For this fixed depth, stock in t C/ha is density × 0.3 × 10. Do not multiply density by bulk density again. Do not label period differences annual emissions.

Retrieved producer-native **120 m mean, 16th and 84th percentile layers for both periods**, using the same grid, units and depth. At 20 deliberately spatially spread locations across tree, shrub, grass, crop, wetland and mangrove classes, every pair of period prediction intervals overlapped. These locations are a diagnostic subset, not independent field validation or a representative uncertainty sample.

For example, a cropland location has a modelled fixed-depth change of −1.5 t C/ha, while the marginal period prediction ranges are much wider. The saved corner-envelope calculation is descriptive only: subtracting marginal quantiles does not construct a calibrated confidence interval for change. Overlap does not prove no real change; cross-time error dependence is unresolved.

The paper explicitly warns about limited repeat soil observations, prediction uncertainty and difficulties validating trends. Its block periods reduce interannual noise but do not eliminate those issues. Consequently this is a useful **modelled soil-change context candidate**, with four-level scoring still pending a defensible change-uncertainty convention. [Paper, §§2.11, 4.4–4.5](https://essd.copernicus.org/articles/18/989/2026/), [producer access tutorial](https://github.com/openlandmap/soildb/blob/main/OpenLandMap_soildb_tutorial.ipynb)

## CTrees biomass lead

Checked annual 100 m AGB and uncertainty for 2000, 2022 and 2025 through community GEE; previous work also verified anonymous AWS native COG reads. Both bands use 0.1 scaling. Retain **dry biomass** units until an explicit carbon-fraction conversion is chosen. The public 100 m collection is woody AGB; numerical values in cropland/grassland do not establish coverage of crop biomass, grass roots or soil. [Producer](https://ctrees.org/data/datasets/global-aboveground-biomass), [GEE band definitions](https://gee-community-catalog.org/projects/ctrees_global/), [AWS](https://registry.opendata.aws/ctrees-agb-100m-global/)

In the tree-cover sample, median absolute 2000–2025 AGB difference was 2.6 Mg/ha, compared with median supplied stock uncertainties of 22.2 and 22.05 Mg/ha. Cropland equivalents were 1.2 versus 14.7 and 15.55 Mg/ha. These descriptive comparisons flag a problem to resolve; they are **not temporal significance tests**, since stock errors can be correlated across years. Do not assign high/medium/low solely because a nonzero difference exists.

The 2022 image enables examination of an endpoint near the soil product's final period; a single 2022 stock is still not identical temporal support to a 2020–2022 soil block. No combined physical total has been calculated.

## Roots and access

CTrees JMRV includes AGB plus BGB inferred from IPCC defaults, with annual 1 km stocks through 2025. Its producer still directs raster requests to the contact form; public jurisdiction summaries are not an inspected gridded download. It excludes soil, peat, deadwood and litter. Its forest/non-forest accounting does not establish complete non-woody root-carbon change. [JMRV methods/access](https://ctrees.org/data/datasets/global-land-carbon-stocks-emissions-removals)

Following the cited scientific lineage found a downloadable 2000–2019 live-biomass dataset accompanying Xu et al. (2021). That study works at 10 km and explicitly concerns woody vegetation, with allometrically inferred roots. This is a possible coarse comparison, not a solution to the herbaceous/root gap or evidence of access to current 1 km JMRV rasters. No file in that older package was substituted for JMRV. [Study](https://pmc.ncbi.nlm.nih.gov/articles/PMC11205271/), [author dataset](https://zenodo.org/records/4161694)

No provider message or form was submitted. Provider questions needed for the next binding decision:

- JMRV: obtain Haiti/global raster access, pool-separated AGB/BGB if available, exact units/masks, version and uncertainty definitions.
- CTrees: clarify cross-year covariance or supplied change uncertainty and validation in non-forest systems; confirm coverage of herbaceous vegetation versus woody plants within those land covers.
- OpenLandMap: establish how to quantify uncertainty of period differences, and whether paired model outputs or a recommended operational change threshold are available.

## Published classification rationale found

UNCCD's 2026 reporting manual, §1.3.6 action 5, uses **relative SOC decline >10%** as a default degradation screen. It allows statistical or relative-change approaches and calls for national verification. This supplies a published starting point for **soil-carbon degradation**, not universal biomass-loss thresholds or four severity bands. Its reporting periods also differ from OpenLandMap's blocks. [UNCCD reporting manual](https://prais4-reporting-manual.unccd.int/en/2026/SO1.html)

The 2025 advanced-unedited addendum uses “10 per cent or more” and says the starting threshold should be refined for country and dataset uncertainty. The equality convention therefore needs explicit source/version selection before implementation. No 10% rule was applied to this sample. [Addendum, printed p.83, PDF page 91](https://www.unccd.int/sites/default/files/2025-07/GPG%20Addendum_%20Advanced%20Unedited%20Version.pdf)

Do not relabel changes within 10% as proven absence of loss. Low/medium/high subdivisions above a screen would still require an explicit project rule and reference population; the cited guidance does not supply them.

## Classification evidence and next decision

2 December 2026: the active task is classification evidence and table completion. Further raster acquisition, geometry processing and adapter work are deferred unless needed to answer a specific classification question.

| Evidence | What it supports | What it does not establish | Classification consequence |
|---|---|---|---|
| [UNCCD 2026 manual, SOC Step 5 and §1.3.6 action 5](https://prais4-reporting-manual.unccd.int/en/2026/SO1.html#step-5-identify-significant-soc-changes) | Suggested starting screen of more than 10% net SOC decline, with national and dataset-specific refinement; alternative statistical-significance approach | Four loss-severity bands, all ecosystem carbon pools, or universal applicability to any difference between modelled stocks | A possible soil-only degradation screen; no new RuralScan cutoff adopted. Exactly 10% is not comprehensively resolved by the Step 5 wording; retain the previously noted difference from the 2025 addendum |
| OpenLandMap SOC methods and uncertainty evidence above | Modelled fixed-depth soil-stock differences across stated periods | Calibrated confidence of each change or published four-band severity scale | Keep candidate measure and uncertainty caveat; None/Low/Medium/High divisions remain unset |
| CTrees woody AGB methods and uncertainty evidence above | Woody aboveground biomass stock changes across stated years | Total ecosystem carbon loss, herbaceous/root completeness or established four-band change classes | Keep woody component separate when assessing classification evidence; no fabricated common thresholds |
| Earlier forest-emissions proposal | A possible distribution-based Low/Medium/High comparison within a defined forest-emissions reference | Approved numerical cuts, a valid None state or coverage of carbon loss across other land uses | Historical forest-only proposal retained; not the answer for the full carbon variable |

The UNCCD web wording was rechecked on 2 December 2026. Step 5 calls 10% an example and a suggested starting point, with refinement allowed; the summary uses >10%. It does not prescribe four classes. Next decision is the carbon-loss measure and reference framework, followed by an explicit class proposal supported by that evidence. No new approval is inferred from dataset availability.

## Proposed carbon-loss class template — 2 December 2026

**Subsequent approval, 2 December 2026:** Pete replied “ok good, approve, nexg” to the recommendation below. Approved: fixed global terciles of positive modelled carbon-stock loss, calibrated separately for each component and comparison period; no invented None/very-little cutoff; uncertainty and omitted pools remain explicit. This approves the classification approach, not numerical cutoffs, a soil/woody combination rule or runtime release. The original proposal wording below is preserved as the decision's basis.

**Recommendation for review: fixed global terciles of positive modelled carbon-stock loss, with no invented None/very-little cutoff.** Apply the same class template separately to the soil and woody-biomass components already under review. These are components of the existing carbon concern, not additional opportunity variables. This proposal extends the relative-class approach beyond the earlier forest-emissions-only proposal; it does not adopt numerical cuts or a component-combination rule.

For a declared carbon pool, depth where relevant, dataset edition and comparison period, define loss magnitude as `L = stock_start − stock_end`, in tonnes C/ha over that period. This measures net stock decline within that pool, not gross emissions or future sequestration potential. Preserve signed change; do not clip gains into fabricated zero observations. Dry biomass requires an explicit carbon-fraction conversion before it can carry carbon units. Different periods, pools, soil depths or model versions require separate reference distributions.

| Requested display class | Proposed rule | Meaning / limitation |
|---|---|---|
| None / very little | Unassigned for now | No supported negligible-loss cutoff or common absence-of-loss condition established. A nonpositive estimate can be reported as **no modelled net decline in this pool and period**, without claiming no gross loss or no loss in other pools |
| Low | `0 < L ≤ Q33` | Lower third of positive estimated losses within the fixed reference |
| Medium | `Q33 < L ≤ Q67` | Middle third within that reference |
| High | `L > Q67` | Upper third within that reference |
| Not assessed | Missing, invalid, outside the source's applicable domain, or no usable reference | Never converted to Low or None |

`Q33` and `Q67` mean the exact one-third and two-thirds sample quantiles, not rounded 33% and 67% positions. Use the existing linear-interpolation convention, upper-inclusive boundaries and preserved ties. Numerical values remain **not calculated / not approved**. A collapsed pair of cuts requires review, not arbitrary splitting.

Use one fixed, physically area-representative **global reference per component/product/period**, rather than refitting each Haiti area or World Bank income tier. This is a RuralScan design proposal: it keeps comparisons stable and lets High mean high modelled loss within the stated reference. It does not make High soil loss physically equivalent to High woody-biomass loss. Retain raw amounts alongside labels. National/ecological overrides would require a separate rationale and recorded reference.

### Evidence supporting the recommendation

| Source and locator | Evidence relevant to classification | Transfer limit |
|---|---|---|
| [Peeler et al. (2023), Figure 3 caption, article p.5 / PDF p.6](https://nwfirescience.org/sites/default/files/publications/Peeler_2023_Environ._Res._Lett._18_094040.pdf#page=6); [US Forest Service publication record](https://research.fs.usda.gov/treesearch/66603) | Uses three quantiles to display Low/Moderate/High categories, including a modelled wildfire carbon-loss indicator | Published precedent for relative ranking only. Western US conifer wildfire study; no numerical thresholds, fire model, normalization, weights or US ecological relationships are transferred to Haiti or global land uses |
| [UNCCD 2026 reporting manual, SOC Step 5](https://prais4-reporting-manual.unccd.int/en/2026/SO1.html#step-5-identify-significant-soc-changes) | Suggested >10% net SOC-decline screen with contextual refinement | Three change states, not four loss-severity classes. Soil-only and period-dependent; cannot supply universal biomass thresholds. Keep as a separate contextual degradation flag if later selected, not as a None cutoff |
| [OpenLandMap-soildb paper, §4.5](https://essd.copernicus.org/articles/18/989/2026/) | Discusses detection limits, temporal block predictions and uncertainty of stock trends | A nonzero estimated decline is not automatically a statistically established change. Relative classes describe model output; uncertainty must accompany them |
| [CTrees product methods, Data at a Glance and Uncertainty estimates](https://ctrees.org/data/datasets/global-aboveground-biomass) | Reports biomass units, carbon-conversion guidance and annual stock uncertainty | No transferable four-band loss-severity scale identified on the product page; annual stock uncertainty is not itself uncertainty of a multi-year difference |

The bounded search did **not establish** a universal published four-band carbon-loss scheme. It is not proof that none exists. Searches on 2 December 2026 included `carbon stock loss severity classification thresholds low moderate high soil biomass UNCCD percent decline`, `carbon loss classification quantiles biomass`, and `soil organic carbon loss 10% 25% 50% classification`. Sources above were checked for actual change measures, class definitions, pool coverage and geographic transferability. Stock concentration/soil-health classes, potential mitigation, and fire severity were excluded as substitutes for carbon loss. This is classification research; no formal SRC/EV intake is claimed.

### Remaining classification decision

The Low/Medium/High template is now approved as recorded above. Numerical calibration remains outstanding. A **single combined carbon class is not yet defined**: summing, averaging or taking the maximum of soil and woody classes would each be a further methodology decision. Do not carry the approved biodiversity maximum rule across automatically. Belowground biomass, herbaceous biomass, deep peat, deadwood and litter remain explicit coverage gaps rather than assumed zeros. Neither a gain nor absence of a score in one component establishes absence of loss in the others.

Keep modelled-loss magnitude and uncertainty distinct. Do not claim statistically demonstrated loss from the tercile label, or turn an uncertain sign into None. No new uncertainty threshold, raster analysis, data download or runtime work is required to review this proposal. Infrastructure remains in scope separately; climate-variable confirmation remains with Brayden.

## Proposed combined carbon-loss class — 2 December 2026

**Recommendation for review: retain one carbon-loss opportunity variable and take the higher soil or woody-biomass loss class, when both components have an applicable assessment.** This combination is proposed, not covered by the earlier approval of component terciles. Its purpose is to flag relatively high modelled loss in either assessed pool. It does not estimate total ecosystem carbon loss, atmospheric emissions or a net carbon balance.

First distinguish each component's state: a positive modelled loss with an approved/calibrated Low, Medium or High class; a valid nonpositive stock-loss estimate labelled **no modelled net decline**; or an unavailable/invalid/inapplicable assessment. The nonpositive state is descriptive and receives no invented None/very-little score. Keep signed changes and uncertainty visible. Neither nonpositive estimated change nor an uncertain sign proves absence of gross loss.

| Soil result | Woody-biomass result | Proposed combined display |
|---|---|---|
| Low, Medium or High | Low, Medium or High | Higher class; retain both classes and identify the driver |
| Positive loss with a class | Valid assessment showing no modelled net decline | Class of the component with positive loss |
| Valid assessment showing no modelled net decline | Positive loss with a class | Class of the component with positive loss |
| No modelled net decline | No modelled net decline | **No modelled net decline in assessed pools**; unscored, not None/very little |
| Any result | Missing, invalid, inapplicable or positive loss without a calibrated class | **Not assessed** for the combined variable; retain available component results as partial context |
| Missing, invalid, inapplicable or positive loss without a calibrated class | Any result | **Not assessed** for the combined variable; retain available component results as partial context |

Illustrations: soil High + woody Low gives High, driven by soil; soil Low + woody Medium gives Medium, driven by woody biomass. Soil High + valid woody gain still gives High for this screening concern, with the gain explicitly retained. This intentionally allows a loss concern in one pool to remain visible despite a gain in another; it must not be reported as a negative total carbon balance.

### Rationale and evidence boundary

A maximum is transparent, avoids arbitrary weights and keeps one carbon variable in the nine-variable menu. Averaging ordinal classes would dilute a high component and imply a weighting choice; summing them would imply that two relative ranks measure additive carbon quantities. Using the higher class is a **RuralScan screening convention**, not a published universal carbon-pool aggregation standard. It resembles the project's approved biodiversity presentation but requires its own decision.

There is a broader methodological precedent for allowing deterioration in one component to remain visible: [UNCCD 2026 manual, §1.4.3 Step 1](https://prais4-reporting-manual.unccd.int/en/2026/SO1.html#step-1-calculate-sustainable-development-goal-indicator-15-3-1) combines land-cover, productivity and SOC degradation indicators using One-Out All-Out. That is a binary land-degradation assessment, **not** an ordinal maximum of soil and woody-carbon loss. It supports the general rationale only; UNCCD does not validate or prescribe this proposed carbon rule.

Use a common, explicitly declared assessment window and compatible spatial support for a combined result. Retain each source's actual temporal support; a soil block average and a single biomass year are not automatically equivalent. The existing differently supported candidate observations do not yet establish a combined-period result. This requirement identifies later calibration work; no new processing is undertaken here.

The result must be described as **relative carbon-loss concern in assessed soil and woody aboveground biomass pools**. Belowground biomass, herbaceous biomass, deeper soil/peat, deadwood and litter are not filled with zeros. Dataset omissions remain explicit even when both selected components are available. Retain uncertainty and the driving component; High is a relative modelled-loss rank, not proof of ecological damage or intervention benefit.

**Decision still needed:** accept or revise this maximum-class rule and its no-decline/missing-data handling. Component terciles are already approved; numerical calibration remains outstanding. Infrastructure stays separate and in scope. Climate-hazard selection still awaits Brayden in the recorded workstream.

## Binding status and next decision

| Component | Resolved | Remaining hold | Proposed current role |
|---|---|---|---|
| OpenLandMap SOC | GEE/native access, scaling, depth, period labels, sampled Haiti coverage, native uncertainty access | Temporal-change uncertainty; representativeness; classification | Unscored modelled soil-change context candidate |
| CTrees 100 m | GEE/AWS access, scaling, annual bands, sampled Haiti coverage | Change uncertainty; non-woody coverage; classification | Woody-carbon-change candidate |
| CTrees 1 km JMRV | Published pools and request route | Raster access and verification; non-woody root scope | Hold as live-biomass alternative |
| Total carbon concern | Complementary components identified | Pool/time alignment, aggregation and four-class rules | One concern; no new priority variables |

Infrastructure remains in scope, including national replacement needs for Haiti. No climate-hazard selection changed.

## Reproducibility

[Audit directory](carbon-loss-audit-20261126/README.md) contains compact observations, image metadata, native soil uncertainty reads, computed summaries, scripts and SHA-256 manifest. This is bounded technical inspection, not formal SRC/EV dataset intake or a production binding. Numbers above can be checked offline against the retained records. Raw per-image responses and full boundary snapshot also remain in the local research workspace.

## Related mitigation-potential comparison

The [Naturebase ↔ RuralScan crosswalk](2026-11-26-naturebase-nbs-crosswalk.md) assesses all six NbS groups and current families. It keeps practice-specific mitigation opportunity separate from carbon-loss need and identifies pathway-specific binding checks.
