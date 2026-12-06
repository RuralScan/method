# Agricultural drought frequency for the opportunity table

On 6 December 2026 Pete approved the four display classes for cropland and subsequently approved grassland for grazing systems, with one drought score per assessment. The approved measure is the share of years when FAO detected drought stress across more than 30% of an administrative area's selected land type in Season 1. The percentage affected within a season defines the event. Its frequency over years determines the class. Retain the frequency with the class. [FAO global ASIS catalogue](https://www.fao.org/giews/earthobservation/access.jsp?lang=en)

| Ordinal class | Frequency of qualifying years | Qualifying years in a complete 1984–2025 series |
|---|---:|---:|
| 0 · None / very little | 0% | 0 of 42 |
| 1 · Low | >0% to 10% inclusive | 1–4 of 42 |
| 2 · Medium | >10% to 20% inclusive | 5–8 of 42 |
| 3 · High | >20% to 100% inclusive | 9–42 of 42 |

FAO used breaks at 10%, 20% and 30% in its global rainfed cropland and pastureland assessments. RuralScan reserves zero for no qualifying event and combines FAO's high and very high frequencies. Season 1 gives one reproducible layer. FAO's published figures used the higher frequency across available seasons for 1984–2018. Our season and period choices therefore give different maps even with the same source bands. A zero can still include localized or second-season drought. [FAO, The State of Food and Agriculture 2020, figures 5 and 6](https://digitallibrary.un.org/record/3930108/files/cb1447en.pdf#page=58)

## Binding and coverage

Select one FAO Annual Agricultural Stress Index (ASI) record per year for the chosen land type and Season 1. For Haiti, use the verified 1984–2025 series. Count years with more than 30% affected, divide by 42 and classify the unrounded frequency. Require 42 valid observations. Treat 252 (no data), 253 (no season), 254 (no applicable land), raster nodata and out-of-range observations as unassessed. The 30-arcsecond delivery grid carries administrative-area values (GAUL level 2). [FAO catalogue](https://www.fao.org/giews/earthobservation/access.jsp?lang=en) · [Earlier binding inspection](../bindings/hold-resolution.md#drought-recurrence)

## Approved grazing-system selection

Use FAO grassland for grazing-dependent livelihoods and cropland for crop livelihoods. For mixed systems, record which livelihood is being scoped and select the corresponding land type once. If dependence on local grazing is unclear, leave the grazing assessment unassessed. Local grassland vegetation stress indicates potential disruption of grazing forage. Herd mobility, purchased feed, drinking water and animal losses require other evidence.

FAO's Global Agricultural Stress Index System uses a grassland mask from **Global Land Cover-SHARE (GLC-SHARE)**. Global Pasture Watch is a separate product. The FAO land-cover mask identifies the vegetation used to compute grassland stress. Establishing actual grazing use at a project site requires land-use information. [ASIS methods, Table 1](https://www.mdpi.com/2072-4292/13/5/959#tbl1-remotesensing-13-00959) · [FAO ASIS 2, pp. 3 and 11](https://www.fao.org/giews/earthobservation/asis/data/ref/ASIS2_major_improvments.pdf#page=3)

The [Kenya rangeland check](2026-12-06-kenya-rangeland-check.md) illustrates when local pasture and browse reports or the second forage season can qualify interpretation. These checks preserve the single global score.

## Haiti coverage and period check, 6 December 2026

For each land type the service returned exactly one Season 1 annual ASI raster for every year from 1984 through 2025. Coverage below counts 30-arcsecond grid centres inside the ten CNIGS–IHSI department boundaries with a valid percentage in **every** year. Each department had some assessed cells for each selection. The denominator is all in-boundary grid centres. These percentages describe data coverage and cannot be read as hectares of grassland or cropland, grazing intensity or household exposure. [National boundaries](https://opendata.haitidata.org/catalogue/#/dataset/35) · [FAO annual ASI service](https://asis-esri.fao.org/image/rest/services/ASI_A/ImageServer)

| Selected system | In-boundary cells | Assessed across 42 years | Unassessed | Grid coverage |
|---|---:|---:|---:|---:|
| Grazing / grassland | 33,277 | 31,023 | 2,254 | 93.2% |
| Crops / cropland | 33,277 | 30,945 | 2,332 | 93.0% |

FAO’s GIEWS dataset record explicitly gives 1984–2025 and a 42-year denominator for Historic Drought Frequency (HDF). The ArcGIS item linked to the inspected service still describes 1984–2024 and illustrates a denominator ending in 2023. We compared its integer percentages against complete annual reconstructions through each candidate end year. The 2025 reconstruction matched most closely, within half a percentage point on 29,875 of 31,023 comparable grassland cells and 29,020 of 30,945 cropland cells. The reference period is confirmed. The exact vintage or processing of the inspected ArcGIS mosaic remains unresolved, so use the directly verified annual inputs for this score. [FAO GIEWS dataset record and formula](https://data.apps.fao.org/catalog/iso/f8568e67-46e7-425d-b779-a8504971389b) · [ArcGIS HDF item](https://www.arcgis.com/home/item.html?id=71a7a03a60e44734adf8c2bab91600f5) · [Department counts and period comparisons](fao-haiti-drought-20261206/inspection.json) · [Reproduce the check](fao-haiti-drought-20261206/check.py)
