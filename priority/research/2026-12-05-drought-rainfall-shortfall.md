# Drought and baseline water stress in the opportunity table

**6 December update.** Pete selected [FAO cropland drought frequency](2026-12-06-agricultural-drought-frequency.md) for the opportunity table. The rainfall ratio below records the earlier physical-hazard proposal.

5 December 2026. Keep both rows. Baseline water stress measures competition for the renewable water available to a basin. Meteorological drought measures an unusual precipitation shortfall for a place and period. A lightly used rainfed basin can have a major drought. An intensively irrigated basin can experience high water stress during a normal rainfall year. A drought can also aggravate pre-existing competition. The approved Aqueduct classification uses WRI's baseline indicator. [WRI indicator definitions](https://www.wri.org/aqueduct/help-center/water-risk-indicators)

## Candidate physical hazard for drought

Brayden's draft uses CHIRPS v3 monthly rainfall. For each native grid cell it sums monthly totals by calendar year over 1991–2020, divides the 10th percentile annual total by the median annual total, then averages the ratio onto the output grid. For scoping, the same quantity can be displayed as a percentage shortfall: 100 × (1 − ratio). If a typical year receives 1,000 mm and the dry-year estimate is 700 mm, the shortfall is 30%. Every cell uses the same dry-year probability. What varies across space is how much rain is missing relative to usual local rainfall. [Runtime variable](https://github.com/RuralScan/runtime/blob/78172833abdc80df8f044e5211fa10747ee47669/config/variables.toml#L219) · [Calculation](https://github.com/RuralScan/runtime/blob/78172833abdc80df8f044e5211fa10747ee47669/src/nbs_runtime/data/zarr_store.py#L44)

A 30-year baseline gives limited information about its dry tail. A zero median makes the ratio undefined, and incomplete years can leave too few totals to estimate it. Record completeness and mark unsupported estimates unassessed. Annual totals can conceal a long dry spell during planting. The approved FAO vegetation-health bands remain available for interpreting vegetation response. [Earlier FAO decision](2026-11-25-drought-four-classes.md)

## Evidence for class boundaries

| Source and measure | Published breaks | Fit to the draft |
|---|---|---|
| [India Meteorological Department, §3.6.3](https://mausam.imd.gov.in/met-oly/Met-Olympiad-Study-Material-Senior.pdf#page=62) | Uses seasonal rain below 75% of the long-term average to identify drought. Describes moderate deficits of 26–50% and severe deficits above 50%. | A precedent for proportional shortfall. Seasonal rainfall relative to a mean differs from the dry-year-to-median ratio. |
| [European meteorological drought study, §2.2, Table 1](https://www.frontiersin.org/journals/water/articles/10.3389/frwa.2021.716621/full#T1) | Percent-of-normal index below 80%, 70%, 55% and 40% marks slight, moderate, severe and extreme drought respectively. | The study applies these breaks to monthly or seasonal totals relative to a reference mean. Table 1 could support four display classes for that index by pooling severe/extreme. Transferring them to a historical annual quantile divided by a median would require separate justification. |

**Initial review of the median-based measure.** Carry forward the CHIRPS dry-year percentage shortfall as the candidate continuous measure. Keep the numerical opportunity classes pending Brayden's confirmation of the indicator and evidence for the breaks on that exact measure. The draft investment warning below 75% of median remains provisional. No Haiti rainfall estimates or livelihood-loss thresholds have been established in this review. [Draft risk configuration](https://github.com/RuralScan/runtime/blob/78172833abdc80df8f044e5211fa10747ee47669/config/project_risk.toml#L41)

## Proposed opportunity classes

Use the existing CHIRPS v3 annual totals for 1991–2020. At each native grid cell calculate **R = 100 × 10th-percentile annual rainfall / mean annual rainfall**. This equals the 10th percentile of the 30 annual percent-of-normal values because the denominator is fixed and positive within each cell. It answers how large the local annual rainfall shortfall is in a roughly one-in-ten dry year. The same probability and percentage bands apply across locations. The draft investment screen calculates its own median-based ratio. [Percent-of-normal definition](https://www.droughtmanagement.info/percent-of-normal-precipitation/)

| Opportunity class | Dry-year rainfall R | Example for 1,000 mm local mean |
|---|---|---|
| None / very little | R ≥ 80% | ≥800 mm |
| Low | 70% ≤ R < 80% | 700 to <800 mm |
| Medium | 55% ≤ R < 70% | 550 to <700 mm |
| High | R < 55% | <550 mm |

**Basis.** Khalaf and Hummadi use annual rainfall relative to the mean. Their normal range starts at 80%, slightly dry at 70%, moderately dry at 55%, severely dry at 40%, and very severely dry below 40%. An Andhra Pradesh study also applies these breaks to annual rainfall. RuralScan pools severe and very severe, groups normal and wetter values, and assigns exact boundaries to the less dry class. Applying these bands to the tenth-percentile year is a project proposal. Neither study calibrates losses to rural livelihoods in Haiti. [Khalaf and Hummadi, classification table](https://earth.uomosul.edu.iq/index.php/earth/en/article/download/40676/40450/40755#page=5) · [Andhra Pradesh study, classification table](https://arccarticles.s3.amazonaws.com/OnlinePublish/Final-article-attachemnt-with-doi-D-5687-6089603e9087340b9bdcbbb1.pdf#page=2)

**Haiti check before adoption.** Compare the proposed map against the published 12-month Asi Basin scheme with breaks at 85%, 75% and 65%, observing that paper’s endpoint conventions. For example, 60% gives Medium under this proposal and severe under the alternative. Report assessed land area by class, the share that changes class and unassessed area. Proposed completeness rule requires all 30 years, each with 12 distinct valid monthly totals, and a positive baseline mean. This check is pending. Annual totals can mask crop-season dry spells and omit irrigation, exposure and vulnerability. Use the labels for meteorological hazard only. [Asi Basin study, Table 4](https://link.springer.com/content/pdf/10.1007/s00024-026-04007-x.pdf#page=8)

**Review status.** Sent the mean-based opportunity proposal to Brayden on Teams on 5 December 2026. Indicator and classes await agreement.
