# Agricultural drought frequency for the opportunity table

On 6 December 2026 Pete approved one global cropland drought layer and its four display classes, and asked about livestock systems. The approved measure is the share of years when FAO detected drought stress across more than 30% of an administrative area's cropland in Season 1. The percentage affected within a season defines the event. Its frequency over years determines the class. Retain the frequency with the class. [FAO global ASIS catalogue](https://www.fao.org/giews/earthobservation/access.jsp?lang=en)

| Ordinal class | Frequency of qualifying years | Qualifying years in a complete 1984–2025 series |
|---|---:|---:|
| 0 · None / very little | 0% | 0 of 42 |
| 1 · Low | >0% to 10% inclusive | 1–4 of 42 |
| 2 · Medium | >10% to 20% inclusive | 5–8 of 42 |
| 3 · High | >20% to 100% inclusive | 9–42 of 42 |

FAO used breaks at 10%, 20% and 30% in its global rainfed cropland and pastureland assessments. RuralScan reserves zero for no qualifying event and combines FAO's high and very high frequencies. Season 1 gives one reproducible layer. FAO's published figures used the higher frequency across available seasons for 1984–2018. Our season and period choices therefore give different maps even with the same source bands. A zero can still include localized or second-season drought. [FAO, The State of Food and Agriculture 2020, figures 5 and 6](https://digitallibrary.un.org/record/3930108/files/cb1447en.pdf#page=58)

## Binding and coverage

Select FAO Historic Agricultural Drought Frequency, cropland, Season 1, >30% affected, with target period 1984–2025. Keep the administrative reporting unit (GAUL level 2) visible on maps. The nominal 1 km delivery grid repeats area summaries. Preserve provider flags 252 (no data), 253 (no season) and 254 (no applicable land) as unassessed. The catalogue lists 1984–2025, while the inspected historical-frequency service has inconsistent end-year metadata. Pin the actual release and denominator before pilot use. The existing annual-ASI reconstruction can produce the same single measure from 42 valid annual observations: count years with affected area strictly above 30%, divide by 42, and classify before rounding. Incomplete series stay unassessed. [FAO metadata](https://www.arcgis.com/home/item.html?id=71a7a03a60e44734adf8c2bab91600f5) · [Binding inspection and recurrence checks](../bindings/hold-resolution.md#drought-recurrence)

## Livestock systems — proposed application

For grazing-dependent livelihoods, select **grassland** within the same FAO product, using Season 1, the >30% event definition and the same frequency classes. Figure 6 provides direct pastureland precedent for the breaks. Grassland vegetation stress signals possible disruption of grazing forage. Herd mobility, water access, stored and purchased feed, animal mortality and household losses require other information. Housing and purchased-feed systems can have little connection to local grassland. [FAO pastureland assessment, figure 6](https://digitallibrary.un.org/record/3930108/files/cb1447en.pdf#page=59)

Use one drought score per assessment. For mixed systems, select the land type corresponding to the livelihood being scoped and record the choice. Where the livelihood or its forage base is unclear, leave livestock drought unassessed. Haiti's FAO viewer lists the grassland option. Valid Season 1 grassland coverage for a specific Haiti grazing area still needs a data check. Cropland classification is approved. Grassland selection for livestock remains a proposal. [FAO Haiti viewer](https://www.fao.org/giews/earthobservation/country/index.jsp?code=HTI&lang=en)
