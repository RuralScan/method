# Drought and baseline water stress in the opportunity table

5 December 2026. Keep both rows. Baseline water stress measures competition for the renewable water available to a basin. Meteorological drought measures an unusual precipitation shortfall for a place and period. A lightly used rainfed basin can have a major drought. An intensively irrigated basin can experience high water stress during a normal rainfall year. A drought can also aggravate pre-existing competition. The approved Aqueduct classification uses WRI's baseline indicator. [WRI indicator definitions](https://www.wri.org/aqueduct/help-center/water-risk-indicators)

## Candidate physical hazard for drought

Brayden's draft uses CHIRPS v3 monthly rainfall. For each native grid cell it sums monthly totals by calendar year over 1991–2020, divides the 10th percentile annual total by the median annual total, then averages the ratio onto the output grid. For scoping, the same quantity can be displayed as a percentage shortfall: 100 × (1 − ratio). If a typical year receives 1,000 mm and the dry-year estimate is 700 mm, the shortfall is 30%. Every cell uses the same dry-year probability. What varies across space is how much rain is missing relative to usual local rainfall. [Runtime variable](https://github.com/RuralScan/runtime/blob/78172833abdc80df8f044e5211fa10747ee47669/config/variables.toml#L219) · [Calculation](https://github.com/RuralScan/runtime/blob/78172833abdc80df8f044e5211fa10747ee47669/src/nbs_runtime/data/zarr_store.py#L44)

A 30-year baseline gives limited information about its dry tail. A zero median makes the ratio undefined, and incomplete years can leave too few totals to estimate it. Record completeness and mark unsupported estimates unassessed. Annual totals can conceal a long dry spell during planting. The approved FAO vegetation-health bands remain available for interpreting vegetation response. [Earlier FAO decision](2026-11-25-drought-four-classes.md)

## Evidence for class boundaries

| Source and measure | Published breaks | Fit to the draft |
|---|---|---|
| [India Meteorological Department, §3.6.3](https://mausam.imd.gov.in/met-oly/Met-Olympiad-Study-Material-Senior.pdf#page=62) | Uses seasonal rain below 75% of the long-term average to identify drought. Describes moderate deficits of 26–50% and severe deficits above 50%. | A precedent for proportional shortfall. Seasonal rainfall relative to a mean differs from the dry-year-to-median ratio. |
| [European meteorological drought study, §2.2, Table 1](https://www.frontiersin.org/journals/water/articles/10.3389/frwa.2021.716621/full#T1) | Percent-of-normal index below 80%, 70%, 55% and 40% marks slight, moderate, severe and extreme drought respectively. | The study applies these breaks to monthly or seasonal totals relative to a reference mean. Table 1 could support four display classes for that index by pooling severe/extreme. Transferring them to a historical annual quantile divided by a median would require separate justification. |

**Decision for review.** Carry forward the CHIRPS dry-year percentage shortfall as the candidate continuous measure. Keep the numerical opportunity classes pending Brayden's confirmation of the indicator and evidence for the breaks on that exact measure. The draft investment warning below 75% of median remains provisional. No Haiti rainfall estimates or livelihood-loss thresholds have been established in this review. [Draft risk configuration](https://github.com/RuralScan/runtime/blob/78172833abdc80df8f044e5211fa10747ee47669/config/project_risk.toml#L41)
