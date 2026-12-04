# Belowground biomass and soil carbon: deeper source review

**Subsequent decision, 3 December 2026:** Pete [approved OpenLandMap-soildb for the soil-carbon component](2026-12-03-openlandmap-soil-source-decision.md). That decision supersedes the soil-source recommendation status in this historical review; scientific limitations and other pending decisions remain.

3 December 2026. Follow-up to Pete's request for more research on belowground biomass (BGB) and soil carbon. This is a bounded scientific desk review for opportunity-variable classification, extending the [global carbon comparison](2026-12-03-carbon-dataset-scientific-review.md). It is not a systematic review, independent accuracy trial, dataset acquisition or source approval.

## Recommendation

**Subsequent authorised inspection:** [HUMERIS Haiti findings](2026-12-03-humeris-haiti-inspection.md) close the annual-band unit and access holds: OC is g/kg with ÷100 decoding; 2023 native-grid Haiti coverage is 94.87%. Supplement tables were recovered and visually checked. Stock conversion, change uncertainty and edition equivalence remain unresolved. This follow-up supersedes the initial access/units status recorded below; no replacement was approved.

**Use Harmonized Global Biomass 2010 as the leading reusable candidate for root-stock context across land uses. Keep OpenLandMap-soildb as provisional soil-change context; add HUMERIS as a serious alternative for investigation. No reviewed source yet establishes an independently validated global recent root-loss classifier across forests, crops and grasslands.**

The root and soil pools must remain distinguishable within the existing carbon concern. Living-root biomass is not soil organic carbon (SOC). Static stock, modelled change, historical depletion and future mitigation potential answer different questions. This review does not add another opportunity variable or change approved class rules.

Selection prioritises pool and temporal fit, validation of change, transferable coverage, uncertainty and reusable access. Finer pixels or higher stock-prediction scores alone do not determine the winner. Published validation statistics below have different targets, units and sampling designs; they are not a performance league table.

## Living roots: global options

| Source | Coverage and time | Strengths / accuracy evidence | Limitations | Role for RuralScan |
|---|---|---|---|---|
| **Harmonized Global Biomass (HGB), Spawn et al. 2020** | Global 300 m, reference year 2010; woody, grassland, cropland and tundra biomass carbon | Harmonised aboveground and belowground pools with pixel uncertainty; broadest practical land-use coverage among these stock candidates. Official [GEE catalogue](https://developers.google.com/earth-engine/datasets/catalog/NASA_ORNL_biomass_carbon_density_v1) documents units and empirical land-cover-specific derivation. | BGB is inferred from aboveground maps and empirical relationships. One reference year; not an annual root-loss series. Cropland/herbaceous standing biomass needs seasonal interpretation. The [paper, validation discussion](https://www.nature.com/articles/s41597-020-0444-4) identifies the lack of independent spatial BGB validation. | **Preferred root-stock context candidate**, including agricultural settings. Never subtract it from an unrelated later product to manufacture loss. |
| **Huang et al. 2021 forest-root map** | Global forests, approximately 1 km; static fine- and coarse-root biomass | Built from 10,307 measurements; four-fold cross-validation R²=0.85 and MAE=2.18 kg **per tree**, not per mapped hectare. Public author archive. | Forest mask excludes many trees outside forests. AGB is a predictor, so roots are not independent of aboveground inputs. Regional performance varies: Africa R²=0.60 and MAE=44 kg. Tree-level validation cannot establish pixel stock-change accuracy. [Paper, methods/results](https://essd.copernicus.org/articles/13/4263/2021/) | Forest root-stock/allometric sensitivity comparison; cannot fill cropland or grassland loss. |
| **Ma et al. 2021 allocation maps** | Global forest, shrubland and grassland; 30 arcseconds, approximately 1 km; static root mass fraction and derived biomass; **cropland excluded** | 17,814 observations aggregated to 6,893 spatially distinct records; explicit spatially buffered validation. Explains root allocation across vegetation types rather than assuming one universal ratio. | Spatial validation R² is 0.16 forest, 0.34 shrubland and 0.39 grassland. Authors warn of high pixel uncertainty and discuss aggregation beyond 10 km; this is not a universally validated resolution rule. No temporal root-loss validation. [Paper](https://www.nature.com/articles/s41559-021-01485-1), [author manuscript, p.1111](https://constantinzohner.com/wp-content/uploads/2023/03/ma_et_al_2021_natecoevo_rootmassfraction.pdf), [code/data repository](https://github.com/haozhima95/Global_mapping_root_shoot_ratio) | Useful allocation sensitivity evidence for non-crop systems. Reusable raster release and licence need separate verification. |
| **CTrees JMRV** | Global annual land-carbon accounting product; 1 km, 2000–2025 in producer documentation | Includes modelled above- and belowground biomass; temporally explicit accounting. | BGB derives from AGB through IPCC relationships. The time series therefore does not independently observe roots; complete crop/grass-root representation is not established. SOC, peat, deadwood and litter are omitted. [Producer specification](https://ctrees.org/data/datasets/global-land-carbon-stocks-emissions-removals) | Candidate for an explicitly **inferred woody-root component**, conditional on access and pool checks. Prior raster-access hold remains. |
| **Kanop** | Commercial biomass service; exact release and reusable global delivery not audited here | Provider documents remote-sensing AGB modelling and local calibration options. | BGB uses secondary regional allometric equations; commercial access does not solve independent root-change validation. [Provider methodology](https://www.kanop.io/blog/our-methodology) | Retain as a commercial lead, not a selected open global default. |

### What an inferred root component would mean

These are analytical implications, not newly approved rules. Let `r = BGB / AGB`. With a fixed ratio, `BGB(t) = r × AGB(t)` and root change is `r × AGB change`: it adds a pool estimate, but no independent temporal observation. If ratios vary by vegetation or date, estimate both endpoints and propagate ratio uncertainty. Do not apply a forest ratio to cropland or grassland.

Root mass fraction is a different quantity: `RMF = BGB / (AGB + BGB)`, hence `r = RMF / (1 − RMF)`. Biomass mass also needs a stated carbon fraction before comparison with carbon-stock products. HGB already supplies carbon density; applying a second carbon fraction would be wrong.

Root death can transfer carbon from living biomass to dead organic matter before atmospheric release. Living-root decline is therefore not automatically ecosystem carbon emission. Fine-root treatment must be consistent with SOC sampling to avoid overlapping pools. Seasonal harvest and root turnover further limit interpretation of crop/grass biomass changes as durable carbon loss.

## Soil-carbon options and new leads

| Source | Spatial / temporal support | Scientific strengths | Limitations and decision |
|---|---|---|---|
| **OpenLandMap-soildb** | Global 30 m product family; multi-year blocks across 2000–2022+; multiple depth intervals. Prior Haiti checks used 120 m uncertainty products. | Open workflow, density products suitable for depth integration, spatial and temporal validation, uncertainty layers. | Repeated observations remain limited; endpoint uncertainty does not establish change accuracy. **Retain provisional context**, not validated fine-scale loss. [Paper, §§4.1 and 4.4–4.5](https://essd.copernicus.org/articles/18/989/2026/), [existing comparison](2026-12-03-carbon-dataset-scientific-review.md#soil-carbon-alternatives). |
| **HUMERIS, Dalle Vaglie et al. 2026** | Global annual 1985–2023, 1 km, 0–30 cm; OC among four soil properties | Random-forest reconstruction with spatial-block and held-out-year tests. Reported OC concordance correlation coefficient is **0.906 in log space**. | Uneven observations favour North America/Europe; uncertainty model predicts absolute errors, not automatically a confidence interval for temporal stock change. No verified ready-to-use t C/ha loss layer or Haiti-specific validation. **Strong new alternative for comparison**, not yet a replacement. [Paper, results/methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC13229180/) |
| **WORLDSOILS** | Published portfolio: European 100 m and regional 50 m SOC concentration; 0–20 cm; overlapping three-year composites | Sentinel-2 and soil observations; mapped uncertainty and explicit validation documentation. | Global inputs and ambitions do not establish a delivered global product. No Haiti layer verified. Overlapping composites are not independent annual measurements; concentration differs from stock. **Not a global Haiti default at present.** [Portfolio](https://world-soils.com/resources/portfolio/), [product card, pp.1–2](https://world-soils.com/wp-content/uploads/2024/03/WS_Products_Definition_Card_v1.pdf) |
| **Wang et al. 2025 soil-and-litter change** | Global 1° annual estimates, 2011–2020 | Carbon-budget approach uses atmospheric inversions and vegetation-carbon change, providing a different large-scale constraint. | Residual estimate; inversion uncertainty matters, and soil-plus-litter is not a fixed-depth SOC pool. Too coarse for Haiti opportunity footprints; resampling creates no detail. **Broad benchmark only.** [Paper](https://www.nature.com/articles/s41467-025-64929-3) |
| **GSOCS-LULCC, 2026** | Global compilation: 8,748 records, 1,967 sites, 912 studies; land-use transitions | Observed stock-change evidence with paired-site, chronosequence and repeated-measurement designs; depth and equivalent-soil-mass metadata support careful screening. | Point/study evidence, not a wall-to-wall raster; designs are not interchangeable. Haiti record coverage not checked. **Useful validation/calibration lead**, not a spatial binding. [Author archive](https://zenodo.org/records/20774640) |

Soils Revealed recent change, the DSMst–RothC series and Padarian's model remain alternatives assessed in the [earlier table](2026-12-03-carbon-dataset-scientific-review.md#soil-carbon-alternatives). SoilGrids remains stock context; changes between its release versions are not historical soil loss. Future soil-management scenarios remain NbS response evidence.

### HUMERIS access and unresolved checks

The [Mendeley version 3 archive](https://data.mendeley.com/datasets/z8v8m579z4/3), published 15 September 2026, declares CC BY 4.0. Downloadable files describe time-series summary maps; annual access uses GEE. The paper names `projects/gee-mdv/assets/HUMERIS/Map/OC`; this is an author asset, not an official GEE catalogue collection. No authenticated query, Haiti valid-cell check or global export was performed here.

The published global release is 1 km. A finer regional demonstration does not prove independently validated 30 m global coverage. The source description and main text did not settle the OC band's complete unit/scale contract in this review; the supplementary archive retrieval did not complete. Confirm units, scaling and any stock conversion before binding. Also establish paired-change uncertainty and the independence of validation observations. Shared legacy soil inputs mean agreement with another soil map is a sensitivity comparison, not automatically independent validation.

## Accuracy of stocks is not accuracy of change

Two studies directly support this distinction:

- **Broeg et al. 2024, Bavarian cropland:** general SOC concentration predictions had R²=0.61 and RMSE=5.6 g/kg; direct validation of temporal trend metrics was much weaker (R² around 0.16–0.17). Directional classification performed better, with 95% of sites either correctly classified or predicted stable; that is not 95% accuracy of loss magnitude. [Paper, abstract and §§3.4, 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC11626691/).
- **Tian et al. 2026, European repeated surveys:** individual-location change signals were often weak relative to prediction noise. Aggregation helped in some settings, with differing results between countries and methods. This supports testing aggregation; it does not justify a universal resolution or confidence cutoff. [Paper, results/discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC13066779/).

Neither study tests Haiti or ranks the global candidates head-to-head. They justify retaining change uncertainty separately from severity. A global tercile can rank noisy positive predictions perfectly reproducibly while remaining scientifically uncertain.

SOC concentration requires bulk density, coarse-fragment treatment and depth to become a stock per area. Stock comparisons must also consider changing soil mass: fixed-depth and equivalent-soil-mass results can differ. When a product already supplies carbon density in kg/m³, integrate over depth; do not multiply by bulk density again. Consistent pool, depth, period and units are prerequisites for classification, not extra opportunity variables.

## Haiti evidence worth retaining

| Study | What exists | Appropriate use and limit |
|---|---|---|
| **Dorvil et al. 2024, Saint-Raphaël** | 78 plots across intensive, semi-intensive, agroforestry and permanent grazing systems; 0–30 and 30–50 cm stocks. Fieldwork spans 2020–2022. | Local stock plausibility and soil/system heterogeneity. Two campaigns do not establish a repeated-plot loss series. Carbonate-rich soils also require clarity on organic versus total carbon. No national coverage or raw georeferenced-data access claimed. [Publisher paper, pp.44–47](https://www.afes.fr/wp-content/uploads/2023/11/EGS_2024_31_Dorvil-et-al_43-58.pdf) |
| **Jeune et al. 2019, Bretelle watershed, Cabaret** | 70 georeferenced samples and bulk density, 0–20 cm, across 1,242 ha; kriged SOC-stock map. | Local stock benchmark, not recent temporal loss or a national replacement. Depth must be reconciled before comparison with 0–30 cm layers. Raw point reuse/access unverified. [University journal, methods](https://revues.ueh.edu.ht/index.php/red/article/fullText/75) |

These studies make a later local check more credible than comparing global products alone. Their inclusion here does not claim acquisition of original field data or permission to redistribute it. No new Haiti root-change validation study was established by this search.

## Platforms, reuse and register implications

**GEE:** HGB has an official collection; HUMERIS documents an author-hosted asset. **Microsoft Planetary Computer:** [HGB STAC collection](https://planetarycomputer.microsoft.com/api/stac/v1/collections/hgb) supplies another route to the same static product, not independent evidence. **AWS:** the [NASA vegetation registry](https://registry.opendata.aws/nasa-vegetation/) lists HGB holdings; its protected bucket path does not establish anonymous access. Hosting changes delivery convenience, not scientific fitness. Pin the producer's version, attribution and applicable data terms before release. Huang's [Figshare metadata](https://api.figshare.com/v2/articles/12199637) lists a data/code archive but returned empty licence fields in this check; public availability alone does not establish reuse terms. No archive was downloaded.

| Classification / register question | Decision after this review |
|---|---|
| BGB stock context | Recommend HGB; retain Huang/Ma for sensitivity. No new accepted binding. |
| Independent BGB-loss component | Still unsupported across all land uses. A woody-root estimate from AGB would need explicit approval, documented ratios and uncertainty. |
| SOC source | Retain OpenLandMap provisional context; add HUMERIS candidate with unit, access, Haiti and change-validation holds. |
| Approved classes | Fixed global terciles of positive modelled loss per component/product/period remain approved. Numeric boundaries remain unset; no justified None/very-little cutoff. |
| Combining components | Higher-of-soil/woody proposal remains unapproved. Neither source completeness nor uncertainty is solved by taking a maximum. |
| Dataset register | Link this rationale from future accepted T1/BIND records; distinguish stock/change, root/SOC pool, land-use coverage, depth, reference dates, units and quality. Use existing context-specific override mechanism. No schema migration, formal SRC/EV dataset intake or runtime activation here. |

The next useful source check is HUMERIS's band/uncertainty contract and Haiti coverage, while retaining a simple, explicit root-stock context option. Infrastructure remains in the [separate active workstream](../infrastructure/README.md); climate-variable confirmation and KBA access holds are unaffected.

## Review trail and stopping point

Primary papers, author archives and provider catalogues were searched/read on 3 December 2026. Query families covered global belowground/root biomass maps and change; crop/grass root allocation; global annual SOC change and validation; HUMERIS/WORLDSOILS; Haiti SOC field studies; and GEE, Microsoft and AWS holdings. Followed relevant citation and data-availability links. Comparison covers five root products/services and five soil options/new leads, with earlier soil alternatives cross-referenced.

Ma's p.1111, Dorvil's p.44 and the WORLDSOILS product card p.1 were visually checked. HUMERIS main text was read through the [Europe PMC full-text endpoint](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13229180/fullTextXML); its supplement remains unreviewed. No new rasters, quantitative Haiti tests or common independent validation experiment were completed. Stop here because additional product names alone cannot settle the remaining unit, temporal-validation and coverage questions.
