# Global carbon-loss datasets: scientific comparison and source recommendation

**Subsequent decision, 3 December 2026:** Pete [approved OpenLandMap-soildb for the soil-carbon component](2026-12-03-openlandmap-soil-source-decision.md). That decision supersedes the soil-source recommendation status in this historical review; scientific limitations and other pending decisions remain.

3 December 2026. Requested by Pete after questioning the basis of the carbon-source shortlist. This is a bounded scientific desk review, not an exhaustive systematic review or an independent validation experiment. It compares published methods, producer documentation, validation reports and access metadata. Recommendations are for RuralScan's opportunity-variable classification, not carbon accounting or credit issuance.

## Recommendation

The subsequent [BGB and soil-carbon deep review](2026-12-03-bgb-soil-carbon-deep-review.md) adds root-stock comparisons, HUMERIS, WORLDSOILS, change-validation studies and Haiti field evidence. It recommends HGB for root-stock context and retains HUMERIS as a soil alternative requiring further checks; neither closes the independently validated root-loss gap or approves a replacement binding.

**Prefer ESA CCI Biomass v7 as the candidate for global woody aboveground loss screening; retain CTrees 100 m as the alternative and comparison product. Retain OpenLandMap-soildb as provisional soil-change context. No reviewed product establishes reliable total ecosystem carbon loss across all land uses at landscape scale.** These are review judgments, not newly approved bindings.

The earlier shortlist was based on useful access and Haiti coverage checks. Those checks did not establish scientific superiority. This review refines that shortlist: change-quality documentation matters more than grid size alone. ESA is preferred for transparent screening of uncertain change, not because a common validation experiment proves it more accurate than CTrees. Soil change remains the weaker component.

The global framework is reusable across countries, with versioned national overrides where better evidence exists. Global coverage does not guarantee local accuracy. Keep the nine-variable scope and the separate [infrastructure requirement](../infrastructure/README.md).

## Decision criteria

In descending order of relevance:

1. **Metric fit:** actual-period modelled stock change, distinguished from standing stock, gross emissions, historical carbon debt and future mitigation potential.
2. **Change credibility:** temporal consistency, change-specific uncertainty and appropriate independent validation. Stock accuracy alone is insufficient.
3. **Coverage:** geographic extent, land-use domain and explicitly represented carbon pools.
4. **Scoping usefulness:** temporal support and spatial detail sufficient to distinguish landscapes without implying field precision.
5. **Reuse:** transparent methods, versioned public data, workable licence and reproducible access. Prefer hosted processing where scientifically equivalent.

No numerical league table is assigned: published errors differ in units, spatial support, reference data and validation design. A low stock RMSE cannot be compared directly with a change uncertainty or a soil-concentration error.

## Woody biomass and forest emissions

AGB = aboveground biomass; BGB = belowground biomass; SOC = soil organic carbon. Biomass mass requires a declared carbon fraction before expressing results as carbon mass.

| Product | Spatial / temporal support and pools | Strengths | Limitations and scientific assessment | Recommended role |
|---|---|---|---|---|
| **ESA CCI Biomass v7** | Global woody AGB; 100 m; 2005–2012 and 2015–2024. Coarser aggregates available. No BGB or soil. [Catalogue](https://catalogue.ceda.ac.uk/uuid/6429d1aafe1e43b9b414e4a5a7f8b903/) | Public versioned product; stock uncertainty, explicit change uncertainty and change-quality flags. | Change remains a research product; flags are not RuralScan severity classes. Temporal gaps and regional retrieval biases matter. Detailed evidence below. | **Preferred woody-loss screening candidate**, conditional on period selection, quality interpretation and Haiti applicability checks. |
| **CTrees Global AGB 100 m** | Annual 2000–2025; woody AGB, including woody vegetation outside forests. | Long annual record; stock uncertainty; accessible through AWS and community GEE. Producer reports extensive plot/lidar references. | Current product description is a preprint under review, although methodological lineage is peer reviewed. Public documentation reviewed did not establish a calibrated cross-year change-error product. Non-forest pixels do not establish herbaceous or root coverage. [Producer, methodology](https://ctrees.org/data/datasets/global-aboveground-biomass) | **Alternative and comparison**; especially useful where a 2000 baseline matters. Earlier Haiti coverage evidence retained. |
| **CTrees JMRV v2026** | Global 1 km; stocks 2000–2025, emissions/removals 2001–2025; live AGB+BGB carbon. | Broader live-biomass accounting, forest/non-forest summaries and annual record. | BGB inferred from AGB using IPCC defaults; excludes SOC, peat, deadwood and litter. Degradation accounting limited to tropical forests. Raster access remains by request; pixel uncertainty schema not verified. [Producer, methods/access](https://ctrees.org/data/datasets/global-land-carbon-stocks-emissions-removals) | **Conditional coarse AGB+BGB alternative**, not the open default or a complete ecosystem measure. |
| **GFW forest carbon flux model** | Approximately 30 m; forest gross emissions, removals and net flux. Published 2025 methods cover 2001–2023; prior local inspection separately pinned a 2001–2025 release. | Published gain–loss accounting and propagated uncertainty; includes relevant forest soil/organic-soil processes. | Different question from net stock decline across all land uses. Removal factors and assumptions contribute substantial uncertainty. Do not add overlapping fluxes to stock differences. [Gibbs et al. 2025, §§2.2, 3.3, 4](https://essd.copernicus.org/articles/17/1217/2025/) | **Forest-emissions alternative only**, if that narrower metric is explicitly selected. |
| **Chloris public Planetary Computer product** | Approximately 4.6 km; annual 2003–2019; woody aboveground stock/change. | Hosted global time series; captures woody change without requiring land-cover conversion. | Coarse and older; CC BY-NC-SA 4.0 constrains reuse. Metadata describes change as CO₂-equivalent per pixel while band units say tonnes: conversion must be resolved. No claim of independent Haiti validation. [Microsoft STAC record](https://planetarycomputer.microsoft.com/api/stac/v1/collections/chloris-biomass) | **Coarse comparison**, not preferred landscape default. |
| **Chloris operational product** | Producer advertises 10/30 m AGB stock/change, annual record since 2000; exact coverage varies by product. | Explicit pixel uncertainty and change-focused design. | Separate from the public 4.6 km release. Commercial/on-demand access and independently comparable change validation would need assessment. Producer performance claims are not our validation. [Producer](https://www.chloris.earth/data), [access distinction](https://app.chloris.earth/docs/1.11.1/quick_start_guide/01-account-organization-overview.html) | **Possible licensed alternative**, not selected for a freely reusable default. |
| **Xu et al. 2021 live woody biomass** | Global, approximately 10 km, 2000–2019; above- and inferred belowground live woody biomass. | Published framework and downloadable author archive. | Too coarse for small opportunity footprints; older endpoint; inferred roots do not resolve non-woody root losses. [Study](https://pmc.ncbi.nlm.nih.gov/articles/PMC11205271/), [archive](https://zenodo.org/records/4161694) | **Broad-scale comparison**, not preferred local classifier. |

### What the ESA documentation actually supports

The v7 [Product User Guide, §4, printed pp.39–40](https://admin.climate.esa.int/media/documents/Product_User_Guide_PUG_V7.0.pdf) supplies example change products for 2019–2020 and 2010–2020; other pairs use its tool. Change SD is the square root of summed endpoint variances: it does not explicitly include temporal covariance. Flags distinguish zero stocks, strong/potential decline, unreliable change, and potential/strong gain. They assess credibility and direction, not universal loss severity. The guide explicitly warns of large uncertainty and research-only status. Thus ESA offers a more explicit screening convention, not a solved uncertainty problem.

The [v7 validation report, §3.6, printed p.88](https://admin.climate.esa.int/documents/3356/Product_Validation_Intercomparison_Report_PVIR_V7.0.pdf) reports middle-biomass-range bias around/below 20% for most biomes, but RMSD above 20%. Low/high biomass perform worse; reference support is weaker for dry tropical forests/grasslands and mangroves, among other biomes. These are stock-map assessments, not accuracy guarantees for temporal loss in Haiti. The report cover identifies v7 dated 24 April 2026; some internal headers retain older version/date text. The relevant page was visually checked.

## Soil-carbon alternatives

| Product | Spatial / temporal support | Strengths | Limitations and scientific assessment | Recommended role |
|---|---|---|---|---|
| **OpenLandMap-soildb** | Global 30 m product family; block periods across 2000–2022+, depths 0–30, 30–60 and 60–100 cm. Prior Haiti uncertainty inspection used native 120 m products. | Recent endpoint, broad land-use coverage, published open workflow, spatial-block and temporal validation, mapped uncertainty. | Harmonized legacy soil observations; limited repeat measurements weaken trend validation. Fine pixels do not establish fine-scale change accuracy. Period-specific prediction intervals are not calibrated change intervals. [Hengl et al. 2026, §§4.1, 4.4–4.5](https://essd.copernicus.org/articles/18/989/2026/) | **Preferred provisional soil-context candidate**; not an established high-confidence pixel loss classifier. |
| **Soils Revealed: recent-change layers** | Global recent SOC modelling; 250 m and 2000–2018 documented in UNCCD's 2021 guidance. Distinct from historical debt and future scenarios. | Explicit temporal soil-carbon purpose; institutional scientific partnership. | Producer describes both modified IPCC and machine-learning approaches: exact layer lineage matters. Do not generalize Argentina pilot validation to the global layer. Current downloadable edition, licence and change uncertainty remain unverified in this review. [ISRIC project](https://isric.org/projects/space-time-statistical-modelling-soil-organic-carbon), [UNCCD guidance, printed p.12](https://www.unccd.int/sites/default/files/relevant-links/2021-03/Indicator_15.3.1_GPG_v2_29Mar_Advanced-version.pdf) | **Retained alternative**; cannot displace OpenLandMap on accuracy evidence presently available. |
| **DSMst–RothC topsoil series** | Global mineral-soil SOC, 0–30 cm; approximately 5 km; annual 1981–2018. | Long annual record; process-model covariate combined with digital soil mapping; downloadable GeoTIFFs, CC BY 4.0. | Coarse; ends 2018; excludes organic soils. Modelled temporal variation is not direct repeated sampling. Change-specific validation not established by the archive description. [Zhao et al. author archive](https://zenodo.org/records/5040380) | **Coarse sensitivity comparison**, not preferred recent landscape default. |
| **Padarian et al. 2022 semi-mechanistic SOC model** | Global 0–30 cm; 2001 baseline propagated through annual land-cover history to 2020. Grid and reusable release not verified here. | Explicit transition memory avoids immediate reversal of soil carbon when land cover changes back. | Land-cover-driven model assumptions; published validation metrics concern SOC concentration, not direct stock-change error. Baseline R²=0.52; concentration RMSE 9.44 SOC percentage points; temporal-test RMSE 8.72. These cannot rank performance against stock errors in t C/ha. [Paper, abstract/results](https://www.sciencedirect.com/science/article/pii/S0034425722003662) | **Research alternative**, pending a documented reproducible data release and change-validation assessment. |

The prior [Haiti inspection](2026-11-26-carbon-loss-followup.md#openlandmap-soil-carbon-lead) found overlapping soil prediction intervals at all 20 selected diagnostic locations. That flags uncertainty; it neither proves no loss nor constitutes independent field validation. The same caution applies to CTrees endpoint stock uncertainties. Both products have useful numerical Haiti coverage, which is a different claim from reliable local change detection.

## Useful products excluded from the recent-loss default

| Product / family | Useful contribution | Why it does not supply the required recent-loss measure |
|---|---|---|
| **SoilGrids 2.0** | Global soil-stock context, 250 m, quantified spatial uncertainty. | ISRIC explicitly states that SoilGrids has no single observation year. Subtracting release versions is not a temporal loss estimate. [ISRIC FAQ](https://docs.isric.org/globaldata/soilgrids/SoilGrids_faqs_04.html) |
| **Harmonized Global Biomass 2010** | 300 m above/belowground carbon across woody, grassland, cropland and tundra systems; uncertainty included. | One reference year, not a change series. Broad pool coverage does not justify differencing it against an unrelated later map. [Microsoft collection](https://planetarycomputer.microsoft.com/api/stac/v1/collections/hgb) |
| **GEDI L4B v2 in GEE** | 1 km biomass estimates with explicit sampling/model uncertainty; useful stock benchmark. | Multi-year 2019–2021 stock product, not annual loss; observation domain approximately 51.6°S–51.6°N. GEDI data used in another product's training cannot automatically serve as independent validation. [GEE catalogue](https://developers.google.com/earth-engine/datasets/catalog/LARSE_GEDI_GEDI04_B_002) |
| **Naturebase and Soils Revealed futures** | Practice-specific mitigation or soil-management scenarios. | Future potential is not past carbon loss. Earlier [component review](2026-11-26-crop-soil-components.md) remains relevant to NbS responses, not this need classification. |

## Access, platform and transferability

**Google Earth Engine:** prior inspection verified community CTrees and OpenLandMap access; official GEDI is a stock comparator. **AWS:** [CTrees registry](https://registry.opendata.aws/ctrees-agb-100m-global/) confirms annual 100 m coverage and CC BY 4.0. **Microsoft Planetary Computer:** its STAC collections confirm the coarse Chloris release and static HGB product; neither is a substitute for the newer commercial Chloris series. Platform presence is an access advantage, not evidence of accuracy.

ESA's [dataset-specific terms](https://artefacts.ceda.ac.uk/licences/specific_licences/esacci_biomass_terms_and_conditions_v2.pdf) permit use for any purpose with acknowledgement/citation; they are not labelled CC BY. OpenLandMap's paper states CC BY; the exact release must retain its own attribution. JMRV's producer states CC BY 4.0 but raster delivery remains a separate access issue. Soils Revealed's future-scenario approval does not establish terms for its recent-change layer.

No new Haiti raster checks were performed for ESA, Chloris, RothC or Padarian. Nominal global extent is insufficient to claim complete valid coverage in Haiti. National inventories, repeated soil samples or credible local maps can supersede a global default through the existing context-specific binding approach. A local product still needs matching pool definitions, dates and uncertainty; “national” alone does not prove better fitness.

## Consequences for the classification table and dataset register

| Decision | Status after this review |
|---|---|
| Fixed global positive-loss terciles, separately per component/product/period | **Previously approved**, 2 December 2026; retained. Relative ranking is not an ecological damage threshold. |
| Which global woody source to prefer | **New recommendation:** ESA CCI v7, conditional screening candidate; CTrees retained as alternative. No binding silently replaced. |
| Which soil source to prefer | **Recommendation retained with narrower interpretation:** OpenLandMap for provisional modelled soil-change context. |
| Eligibility of uncertain changes for classification | **Unresolved:** select and document quality treatment before calibration. ESA flags cannot be renamed High/Medium/Low; uncertain does not mean no loss. |
| Numerical terciles and assessment period | **Unset.** Source/version/period selection precedes calculation. Use compatible temporal support before any component combination. |
| None / very little | **Unset:** no universal negligible-loss threshold established. Missing or unreliable values cannot become None. |
| Higher-of-soil/woody combination | **Still proposed**, not approved; does not resolve uncertainty or omitted pools. |
| Dataset-register integration | This report is source-selection rationale. Future accepted T1/BIND records should link it and identify edition, pool/depth, period, units, quality treatment, scope and local overrides. No formal SRC/EV dataset intake or runtime activation claimed. |

For a simple present-day presentation: identify **woody aboveground loss** and **modelled soil-carbon change** explicitly under the one carbon concern. Do not label their maximum a measured total-carbon-loss result. Non-woody roots, other biomass pools, deep peat, deadwood and litter remain incomplete.

## Review trail and limits

Reviewed on 3 December 2026 using producer catalogues, scientific articles and linked documentation. Search terms included global biomass/carbon stock change, global SOC temporal change, Soils Revealed recent/space-time, and biomass/soil-carbon holdings in GEE, AWS and Microsoft. Followed scientific alternatives from the existing shortlist and soil-method literature. Core comparison contains seven woody/emissions options and four soil options; four additional product families are screened out by metric fit. Commercial offerings were considered but not exhaustively surveyed.

ESA validation was read from the linked producer PDF and its p.88 figure/text checked visually; the product guide's p.40 flags and warnings were also checked visually. Microsoft collection metadata was read directly from STAC. Other validation claims are explicitly attributed to papers or producers; no common independent test, new downloads of global rasters, numerical calibration or source approval was performed. Earlier diagnostic audits and historical proposals remain preserved.
