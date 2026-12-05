# Soil-carbon loss: approved numerical classification

**Global-reference decision, 4 December 2026:** [approved policy and methods wording](2026-12-04-carbon-global-reference-decision.md). Keep fixed global default bands for soil and woody carbon; document contextual alternatives rather than recalculating country/project terciles automatically. Soil and woody numerical cuts are now approved separately; combined scoring remains proposed.

3 December 2026. Pete authorised numerical calibration after approving OpenLandMap and the fixed-global-tercile approach. **Subsequently approved by Pete on 4 December 2026**, including the numerical classes, calibration settings and limitations. [Exact approval record](soil-carbon-calibration-20261203/approval-20261204.json). No runtime release is activated. This completes a reproducible candidate calibration, not independent validation of carbon loss.

## Approved classes

For **OpenLandMap-soildb v20250204, 0–30 cm soil, 2000–2005 block minus 2020–2022 block**, use the following loss classes. Units are **tonnes C/ha between those block predictions**, not tonnes per year.

| State / class | Approved rule | Interpretation |
|---|---|---|
| Low | `0 < L ≤ 1.2` | Lower part of the fixed global positive-loss reference |
| Medium | `1.2 < L ≤ 3.6` | Middle part of that reference |
| High | `L > 3.6` | Upper part of that reference; not a universal severe-degradation threshold |
| No modelled net decline | Valid `L ≤ 0` | Retain signed change; unscored, not None/very little |
| Not assessed | Missing, invalid, outside applicable support, or inadequate evidence for the intended use | No fabricated zero or Low class |
| None / very little | No threshold established | No new cutoff introduced |

All three magnitude classes carry **temporal-change confidence unverified**. They rank model output; they do not establish that loss is statistically distinguishable from prediction error. For an application requiring confirmed loss, the magnitude-only proposal is insufficient and those locations must remain unassessed for that claim.

The [historical proposed CSV table](soil-carbon-calibration-20261203/proposed_classes.csv), [reference observations](soil-carbon-calibration-20261203/positive_reference.csv), [summary](soil-carbon-calibration-20261203/summary.json) and [replay instructions](soil-carbon-calibration-20261203/README.md) preserve the calibration. The [approved CSV table](soil-carbon-calibration-20261203/approved_classes.csv) records current acceptance. Exact upper-inclusive boundaries are 1.2 and 3.6; equal values stay together.

## Depth, period and conversion rationale

Use 0–30 cm because it is a published standard topsoil interval and matches the earlier inspected density and uncertainty products. Compare the earliest and latest available blocks to represent long-term modelled change while avoiding an arbitrary single-year comparison. These are space-time block predictions, not complete annual observations: the start is 2000–2005 and the end is 2020–2022. No annualisation or claim of a precisely observed 22-year loss is made. [Hengl et al. 2026, §§2.10 and 4.5](https://essd.copernicus.org/articles/18/989/2026/).

Both native 30 m GeoTIFF headers were read and confirm scale 0.1, offset 0 and nodata 32767. Density is kg C/m³. At the stated depth, stock is density × 0.30 m × 10, in t C/ha. Consequently `L = 0.3 × (raw_start − raw_end)`. Do not multiply by bulk density again. This is the selected product's fixed-depth representation, not an independent equivalent-soil-mass assessment. Native headers and GEE asset metadata are retained in the audit.

## Global reference and reproducibility

Two independent samples of **50,000 locations each** were drawn over longitude −180° to 180° and latitude −56° to 76°, within the soil product's broad geographic extent. Uniform longitude and uniform sine(latitude) give a uniform spherical surface-area design, avoiding the high-latitude overrepresentation of equally weighted longitude/latitude grid cells. This is a finite Monte Carlo reference, not a census of every global pixel or exact ellipsoidal-area integration.

The reference is conditioned on valid values in both soil blocks and an explicit rural-land screening domain from WorldCover 2021: tree cover, shrubland, grassland, cropland, bare/sparse vegetation, herbaceous wetland, mangrove, and moss/lichen. Built-up, permanent water and snow/ice are excluded. This is a recent-cover scoping domain, not historical land-use reconstruction or a national definition of rurality. Areas beyond the source extent or lacking valid source support are not represented. [WorldCover class definitions](https://developers.google.com/earth-engine/datasets/catalog/ESA_WorldCover_v200).

Both soil inputs were queried at their native 0.00025° grid, without coarse averaging; WorldCover was sampled with nearest-neighbour semantics on that query grid. After validity/domain checks, **23,620** of the 100,000 drawn locations were eligible; **13,178** had positive modelled loss. The remainder of the draw includes ocean, excluded land cover and missing soil support. Every raw draw is retained, including rejected observations, so exclusions can be audited.

The two positive-loss samples were pooled with equal weight per area-uniform draw. Exact one-third and two-thirds quantiles use linear interpolation at `(n − 1) × q`, matching the project's approved convention. Seeds, domain, assets, conversion and quantile settings are saved in configuration. Native integer encoding produces loss increments of 0.3 t C/ha; preserving ties means the resulting class counts are not exactly equal: **4,768 Low, 4,265 Medium and 4,145 High**.

### Sensitivity checks

| Reference check | Positive observations | Q1/3 | Q2/3 |
|---|---:|---:|---:|
| First independent draw | 6,505 | 1.2 | 3.6 |
| Second independent draw | 6,673 | 1.2 | 3.6 |
| Pooled proposed reference | 13,178 | 1.2 | 3.6 |
| All valid source values, without the WorldCover domain filter | 13,449 | 1.2 | 3.6 |
| Vegetated rural classes, excluding bare/sparse cover | 12,482 | 1.2 | 3.6 |
| Cropland and grassland only | 5,612 | 1.2 | 3.6 |

Cutoffs are stable across these checks. A 400-replicate bootstrap also retained these boundaries at its 2.5th and 97.5th percentiles, partly reflecting tied, discretised values. **This describes reference-sampling variability only. It does not quantify model error, temporal-change confidence, regional transfer error or ecological importance.** No further accuracy claim follows from stable quantiles.

## Uncertainty treatment

The recommended scoping treatment is to retain modelled-loss magnitude and its unverified temporal confidence separately, with no automatic significance filter. Existing 16th/84th percentile maps describe marginal stock predictions. Their overlap or subtraction does not supply a calibrated interval for change without cross-time error information. The earlier 20-location Haiti diagnostic found all endpoint intervals overlapping; this remains a caution, not proof of zero change. Those uncertainty reads are at 120 m and are not presented as exact 30 m confidence flags. [Earlier inspection](2026-11-26-carbon-loss-followup.md#openlandmap-soil-carbon-lead).

The source paper discusses detection limits through illustrative assumptions; those examples do not establish a transferable pixelwise cutoff for this global reference. We have not imposed a 10% degradation screen, a universal minimum detectable loss, or an uncertainty-derived None class. The proposed numbers therefore support **relative modelled soil-carbon-loss concern** only. They should not be described as measured loss, statistically confirmed decline, severe ecological damage, emissions, or carbon-credit quantities.

## Haiti diagnostic application

Applying the proposed cuts to the existing 1,440-point diagnostic gives 129 Low, 194 Medium and 277 High; 490 eligible points show no modelled net decline, 30 lack valid paired soil values, and 320 are outside the rural-land reference domain. This sample deliberately gives equal representation to land-cover strata. **These counts are not Haiti area percentages, an opportunity-footprint result or independent validation.** No new national scored raster was generated.

## Decision and methods integration

The [OpenLandMap source choice](2026-12-03-openlandmap-soil-source-decision.md) and global-tercile approach remain approved. This proposal makes the remaining choices concrete: v20250204, 0–30 cm, earliest/latest blocks, the recorded rural-land reference and magnitude classes with an explicit confidence limitation. Pete approved these numerical cutoffs and settings on 4 December 2026, retaining every stated limitation. No accepted T1/BIND row, scoring release or soil/woody maximum is asserted.

For the methods: describe the reference as **a fixed, spherical-area-uniform global sample within mapped rural-land and paired-source coverage**, state its exclusions and sample size, retain the exact version/depth/block periods, and describe High as a relative modelled-loss rank. Do not refit these cuts separately within Haiti or income groups. If the source, temporal/depth support or reference domain changes, recalibrate and version the result.

The existing contextual-rule loader assumes country-coded survey samples and does not represent this paired-raster source contract or unscored nonpositive state directly. The proposal therefore remains in its linked review CSV rather than being forced into a misleading runtime-ready row. This is consistent with the existing linked decision-table route; schema/runtime changes are not needed to review the classes.

Infrastructure remains in the [separate active scope](../infrastructure/README.md). Climate-hazard confirmation, KBA access and other carbon-pool decisions are unchanged.
