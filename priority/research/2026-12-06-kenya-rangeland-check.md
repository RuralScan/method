# Kenya rangelands and the agricultural drought score

**Decision, 6 December 2026.** Keep one FAO Season 1 grassland drought-frequency score for grazing systems. Apply the [approved global classes](2026-12-06-agricultural-drought-frequency.md). No applicable grassland, no season or an incomplete annual series is unassessed. A Low class means that few assessed first seasons crossed the widespread grassland-stress threshold.

## Coverage and the 2022 drought

Across nine Kenyan counties with pastoral or agropastoral livelihoods, every county had locations with 42 valid annual observations. Coverage varied from 56.8% in Tana River to 81.3% in Isiolo. The final column illustrates how a single drought appeared in the source. Each sampled location inherits the FAO reporting area's flag when more than 30% of its grassland was stressed. Percentages in this column use complete-series locations only. They measure neither the share of herds affected nor the share of grass biomass lost. [FAO Kenya indicators](https://www.fao.org/giews/earthobservation/country/index.jsp?code=KEN&lang=en)

| County | Locations inside boundary | Complete 1984–2025 | Coverage | Locations flagged in Season 1 of 2022 |
|---|---:|---:|---:|---:|
| Baringo | 787 | 624 | 79.3% | 0.2% |
| Garissa | 3,291 | 1,895 | 57.6% | 85.9% |
| Isiolo | 1,850 | 1,504 | 81.3% | 99.9% |
| Mandera | 1,916 | 1,484 | 77.5% | 99.7% |
| Marsabit | 5,535 | 3,875 | 70.0% | 90.2% |
| Samburu | 1,539 | 1,151 | 74.8% | 99.3% |
| Tana River | 2,764 | 1,569 | 56.8% | 99.9% |
| Turkana | 5,125 | 2,947 | 57.5% | 0.4% |
| Wajir | 4,157 | 3,091 | 74.4% | 0.6% |

In May 2022 FEWS NET reported poor vegetation in western Wajir and across Marsabit. FAO's widespread first-season flag showed up strongly in Marsabit and rarely in Wajir. A localized May observation and a seasonal reporting-area flag answer different questions. This comparison illustrates the limits of the score. It does not establish county-level accuracy or attribute the Wajir difference to browse or seasonality. [FEWS NET, May 2022](https://fews.net/east-africa/kenya/key-message-update/may-2022)

**Reproducing the check.** Read the 42 unique 1984–2025 records from FAO ASI_A filtered to Grassland and Season 1. Export each by locked raster ID as unrendered Float32 using nearest-neighbour sampling. Use an EPSG:4326 grid of 285 columns × 315 rows with bounds (33, −5, 42.5, 5.5), about 3.7 km spacing. Assign grid centres to county polygons. Count a series as complete when every value lies in [0, 100], then apply the strict >30% event test to 2022. The denominator for coverage includes all grid centres within each county, irrespective of land use. This is a coarse coverage check for these nine counties. [FAO annual ASI service](https://asis-esri.fao.org/image/rest/services/ASI_A/ImageServer) · [County boundaries, geoBoundaries KEN-ADM1-32016919](https://www.geoboundaries.org/data/snapshots/1c423398df24ddf6e730b116567d2181c9782778d0459c3f3b76ca2f9f12b6bc/gbOpen/KEN/ADM1/geoBoundaries-KEN-ADM1.geojson)

## Optional local follow-up

Where grazing depends on shrubs and trees, explore county drought bulletins that distinguish **pasture** (grass and herbs) from **browse** (leaves and shoots). If needed, separate woody and herbaceous forage estimates can help explain a discrepancy. Marsabit research found that distinguishing the two improved livestock mortality modelling. Kenyan field validation also found that the association between satellite vegetation indices and observed forage condition varied across counties. Neither study calibrated RuralScan's four frequency classes. [Marsabit forage study](https://www.nature.com/articles/s41598-024-62893-4) · [Kenyan field validation](https://doi.org/10.1088/1748-9326/ac16a2)

Where herds depend on a second forage season, check local grazing calendars against FAO's season dates. A task team can compare Season 2 with the same season's National Drought Management Authority pasture and browse reports, particularly where a failed short-rains season or successive poor rains affected dry-season reserves. Record whether this qualifies the interpretation of Season 1. These are examples for local investigation. They add no score, weight or county-specific classification rule. [FAO Kenya seasonal products](https://www.fao.org/giews/earthobservation/country/index.jsp?code=KEN&lang=en) · [NDMA, Marsabit county bulletin](https://knowledgeweb.ndma.go.ke/Content/LibraryDocuments/Marsabit_DEW_Bulletin_June_202420240715161340.pdf)
