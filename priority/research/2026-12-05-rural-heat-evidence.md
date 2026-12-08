# Hot-day frequency and rural livelihoods

**Finding, 5 December 2026.** Rural household and sector studies support screening for frequent heat. None of the reviewed studies estimates annual hot-day counts at which losses switch from low to medium to high across crops, livestock, trees and outdoor workers. For the scoping table, the closest match to Brayden's indicator is an OECD annual exposure display with fixed breaks measured in weeks of hot days. Use the raw days/year value alongside any class.

| Evidence and locator | Measurement and finding | What it establishes for this rule |
|---|---|---|
| [World Bank Paraguay household analysis, Fig. 8 and Tables A.16–17](https://documents1.worldbank.org/curated/en/099331411062421620/pdf/IDU-8dbff1ed-233a-447c-90fc-3c8ef3b583e8.pdf#page=24) | Compared counts above 25, 30 and 35°C in the 90 days before household interviews against poverty, by agricultural activity and rural/urban residence. Additional heat days were associated with higher poverty among rural agricultural households. | Direct evidence that repeated heat matters for livelihoods. Estimates are marginal associations over 90 days. Multiplying them into annual damage estimates or inferring a change point would exceed the study design. |
| [World Bank South Asia study, Table 4](https://documents1.worldbank.org/curated/en/099327010072426463/pdf/IDU-2871f1b9-f77a-4f2d-ab04-e48c0b4b795a.pdf#page=29) | In the rural India firm-location sample, the first quartile was 58.8 days/year with Tmax above 35°C over 2009–13. | A >10-day High band from the Brazilian school study would put at least three quarters of this sample in High. Even a 28-day band can saturate. Always show days/year to distinguish places within High. This sample cannot calibrate thresholds for other countries. |
| [Rice flowering experiment, Jagadish et al., abstract](https://acsess.onlinelibrary.wiley.com/doi/10.2135/cropsci2007.10.0559) | Six hours of heat during flowering reduced spikelet fertility more than two hours. Fertility was lower at 38°C than at 35°C. | Timing, hours and intensity matter even within one hot day. |
| [Dairy study in Israel, results](https://pmc.ncbi.nlm.nih.gov/articles/PMC12227047/) | Twelve years of daily cow records linked humid heat to milk losses persisting beyond the exposure day. | Humidity and delayed responses affect livestock losses. |
| [Sullivan et al., tropical forest plot study](https://pubmed.ncbi.nlm.nih.gov/32439789/) | Across 590 permanent plots, hotter climates were associated with lower woody productivity and biomass. | Ecological evidence for trees at long-term climate scale. Annual frequency cutoffs for forestry livelihoods were outside the study. |
| [Sahu et al., Indian rice harvesters, field measurements](https://www.jstage.jst.go.jp/article/indhealth/51/4/51_2013-0006/_html/-char/en) | Harvesting productivity fell under hotter working conditions. The authors measured heat during work using air temperature and wet-bulb globe temperature. | Farm labour responds at hourly scale and to working conditions. Annual air-temperature counts alone cannot quantify safe work time. |

## Approved cross-country bands for the scoping table

[OECD Skills Outlook 2023, Fig. 4.2](https://www.oecd.org/en/publications/oecd-skills-outlook-2023_27452f29-en/full-report/component-10.html) reports population shares by annual number of days with daily maximum temperature above 35°C, using breaks at two, four, six and eight weeks, averaged over 2017–21. Population enters when reporting how many people experience each band. The breaks themselves are fixed counts. Weeks here mean cumulative days anywhere in the year.

Let h be the unrounded 1991–2020 mean annual count of CHIRTS-ERA5 days with Tmax strictly above 35°C. Apply these fixed breaks to valid native cells in each country.

| RuralScan display | h (days/year) | Rationale |
|---|---|---|
| None / very little | 0 | Reserve this for a complete baseline with zero exceedances. Other forms of heat stress remain possible. |
| Low | 0 < h < 14 | Some exposure, below the OECD two-week break. |
| Medium | 14 ≤ h < 28 | At least two and under four weeks. |
| High | h ≥ 28 | At least four weeks. Pool the upper OECD bands for the four-label display. |

The choice to split out zero, merge upper bands, include exact 14 and 28 in the higher band, and apply these breaks to a 30-year grid climatology are approved RuralScan display conventions. Read High as **frequent hot days in the baseline**. The amount of loss for any livelihood requires local information. A complete zero describes only the selected indicator. Incomplete or missing data are unassessed. Neither the OECD source nor the rural studies validate these breaks as damage thresholds. If the displayed class must mean *severity of livelihood loss*, leave that class unassigned and show h alone.

[UNDP/OPHI's 2025 technical annex, p.23](https://hdr.undp.org/system/files/documents/global-report-document/mpireport2025en.pdf#page=25) uses a 30-day high-exposure screen in a survey year with Tmax **at least** 35°C. This is a separate reporting precedent. It does not validate the 28-day boundary. The [World Bank Haiti diagnostic, footnote 47](https://documents1.worldbank.org/curated/en/709131656602892706/pdf/Haiti-Systematic-Country-Diagnostic-Update-Pathways-to-Responding-to-Recurrent-Crises-and-Chronic-Fragility.pdf#page=29) discusses a projected humidity-adjusted heat index. It supplies no Haiti calibration for this historical Tmax indicator. The previously reviewed school cuts remain an education-specific example. Global or country quantiles have no role in assigning these classes.

**Review scope.** Targeted primary-source searches covered annual days above 35°C and rural poverty/income, OECD absolute durations, rice flowering, milk production, forest plots, farm labour and Haiti. Included studies either evaluated relevant outcomes or documented an explicit exposure scale. This was a targeted evidence review. Transfer to Haiti and local outcome severity remain unverified.

## Haiti baseline check, 8 December 2026

**Decision approved by Pete, 8 December 2026.** Use one heat score for the frequency of very hot days across the opportunity area. Report the unrounded mean annual count alongside the class. A strictly greater-than comparison excludes days at exactly 35°C. Two and four weeks mean cumulative hot days anywhere in the year. [OECD Skills Outlook 2023, Figure 4.2](https://www.oecd.org/en/publications/oecd-skills-outlook-2023_27452f29-en/full-report/component-10.html)

| Approved cross-country class | Mean annual days with daily maximum air temperature above 35°C | Haiti grid centres |
|---|---|---:|
| None / very little | Exactly 0 in a complete baseline | 411 |
| Low | Greater than 0 and below 14 | 448 |
| Medium | At least 14 and below 28 | 42 |
| High | 28 or more | 19 |
| Unassessed | Incomplete daily record | 0 |

The Hub CHIRTS-ERA5 daily Tmax store contained all 10,958 unique expected dates for 1991–2020. All 920 native 0.05° grid centres inside the project's simplified Haiti boundary had a valid value for every date. Mean annual counts ranged from 0 to 49.87 days. The replay counts hot days across the complete record and divides by 30, which equals the mean of the 30 annual counts including leap days. With the verified scale of 0.1°C and zero offset, the exact packed-data test is greater than 350. Missing dates or missing temperatures cannot establish a zero. [Data Hub temperature catalogue](https://cgiar-climate-data-hub.github.io/catalog/chirts-era5-daily/) · [Pinned input revision](https://huggingface.co/datasets/aaguilar90/chirts-era5-daily/tree/ce9fbfbeb3fb45e61ba9f2e60fa284b39b4266e8) · [Replay](heat-haiti-20261208/check.py) · [Results](heat-haiti-20261208/inspection.json)

Counts describe grid centres in the simplified boundary. Smaller islands and coastal areas may be omitted. Population, agricultural land use and infrastructure exposure were not used as weights. This source check establishes data availability and shows that the bands distinguish locations in Haiti. Local yield losses, animal heat stress and safe outdoor work time require other evidence. [Boundary scope](haiti-diagnostic-inputs-20261126/README.md)
