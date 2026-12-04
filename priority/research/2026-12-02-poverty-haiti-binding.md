# Haiti poverty: source-area join and interim limitations

2 December 2026. Technical inspection of an existing core variable. Numerical classifications remain provisional; no executable binding or new threshold is adopted.

**Ten Haiti observations join one-to-one to ten World Bank source polygons using exact `geo_code`, with matching names and valid geometry.** They cover approximately 98.25% of the pinned LSIB Haiti boundary. The unmatched portion stays unknown. This resolves the previously untested spatial join for these records, not the question of current or rural-specific representativeness.

## Source and period contract

The [World Bank GSAP catalogue](https://datacatalog.worldbank.org/search/dataset/0042041/global-subnational-poverty-atlas-gsap) supplies Fall 2026 lined-up estimates under CC BY 4.0. Read the [AM26 workbook](https://datacatalogfiles.worldbank.org/ddh-published/0042041/DR0052555/AM26%20-%20GSAP%20data.xlsx), `Data 2024`, field `poor300_ln`: population share below $3/day in 2021 purchasing-power-parity dollars. Native fractions become percentages by multiplying by 100. Other poverty-line fields are separate indicators.

For Haiti, every row uses the **2012 ECVMAS consumption survey**, lined up to **2024**, with `vintage_gap=12`. These are all-population representative-area estimates, not rural-only measurements, 2024 survey observations, or present-day conditions. Preserve both years in maps, tables and notebook outputs. A rural opportunity-space intersection does not turn the underlying headcount into a rural-only estimate.

The catalogue exposes a [2023 AM26 spatial ZIP](https://datacatalogfiles.worldbank.org/ddh-published/0042041/DR0095593/GSAP_AM26_2023.ZIP), but no 2024 spatial ZIP was listed during inspection. Its Haiti polygon attributes explicitly identify **GAUL 2015, administrative level 1**. The original `geo_code` joins all ten 2024 workbook rows exactly; `geo_code2_new` is retained but is not used as an alternative or fuzzy join. Only geometry is read from the 2023 package: its accompanying 2023 poverty data are not substituted for the 2024 workbook values. Keep resource year, geometry vintage, survey year and lineup year separate.

## Diagnostic classes

The pinned FY2027 country table places Haiti in **LMC (lower-middle income)**. The existing `poverty_wb_lmc` rule compares areas globally within that income tier, using equally weighted area records. Full-precision upper-inclusive cuts remain 5.916666666666663% and 39.486666666666665%; displayed values below are rounded. This income-group choice does not change the selected $3/day poverty measure.

| Source area | Poverty headcount (%) | Provisional class |
|---|---:|---|
| Artibonite | 45.85 | High |
| Centre | 64.74 | High |
| Grande Anse | 69.46 | High |
| Nippes | 57.31 | High |
| Nord | 55.34 | High |
| Nord Est | 71.44 | High |
| Nord Ouest | 70.87 | High |
| Ouest | 26.07 | Medium |
| Sud | 54.97 | High |
| Sud Est | 50.87 | High |

Nine High and one Medium; no Low observations. No justified None/very-little cutoff exists. Missing, invalid and unmatched values remain unknown. These labels describe relative position within the selected reference distribution, not absolute severity equivalence across income tiers. The user approved the contextual design; numerical cutoffs remain provisional in the existing review workflow. See [calibration rationale](2026-11-25-poverty-context-calibration.md).

## Spatial interpretation and limitations

- The ZIP passes its complete CRC check; exact original-byte hashes, WGS84 CRS, native IDs, source row numbers, raw rates and area accounting are recorded in the [audit](poverty-haiti-audit-20261202/README.md).
- All ten departments are represented, but this is administrative presence, not complete matching of national boundaries. Source polygons and LSIB differ: roughly 475 km² of LSIB remains uncovered, while roughly 108 km² of source geometry lies outside LSIB. Do not fill these differences with nearest-area values or zero. No claim about the legal boundary or cause of the discrepancy follows from this comparison.
- Preserve the source survey geography. A newer national administrative layer can be assessed as a replacement only with a documented source-compatible crosswalk; matching department names alone is insufficient.
- Department-level values cannot differentiate communities, farms or pixels within a department. Area shares intersecting opportunity space describe where classifications occur; they do not estimate people in poverty. Do not average headcount rates by polygon area to report an aggregate population rate. Population denominators and compatible survey geography would be needed.
- A country-endorsed, sufficiently recent subnational poverty source, ideally separating rural population, remains the preferred replacement. No newer source was acquired or verified in this bounded inspection. GSAP is a candidate for coarse historical context, subject to this explicit age limitation and local review.

## Register integration and remaining scope

This report and its audit supply technical evidence for the dataset register; they do not silently create or replace T1/BIND rows. The existing classification CSV still defines the reference group and thresholds, while a future context-resolved binding must identify the value workbook, exact geometry package/key, temporal fields, units and unmatched-area handling. The current source-inspection state and `runtime_ready=false` remain unchanged until the normal acceptance route is completed.

Infrastructure remains active: [country building inspection](../infrastructure/2026-12-02-haiti-building-national-coverage.md), [power-line inspection](../infrastructure/2026-11-29-haiti-power-geometry.md), schools, health and roads retain their coverage and national-replacement gaps. KBA approval and Brayden's hazard selection remain pending in the recorded workstream; no new inbox status is asserted here.
