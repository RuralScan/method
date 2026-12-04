# Woody aboveground carbon loss: classification-method proposal

**Subsequent completed calibration:** [numerical bands, full-grid reference and format checks](2026-12-04-woody-carbon-numerical-calibration.md) now propose **1.41 / 5.17 t C/ha** boundaries. The selected NetCDF is fully acquired and checksum-verified. Zero/background handling is refined there; earlier acquisition findings below remain as history. Numerical approval and runtime activation remain separate.

4 December 2026. Pete approved the [soil-carbon numerical classes](2026-12-03-soil-carbon-classification-calibration.md) and requested the woody-carbon classification next. The fixed-global-tercile approach is already approved. **The woody source, period, spatial support, quality filter and carbon conversion below are proposed. Numerical woody cutoffs have not been calculated.** This note records the analysis and makes the remaining calibration specification reviewable; it does not assert a completed woody classifier or runtime binding.

## Recommended specification

| Choice | Proposal | Rationale / limitation |
|---|---|---|
| Source | ESA CCI Biomass v7.0; CTrees retained as alternative | Follows the [scientific comparison](2026-12-03-carbon-dataset-scientific-review.md). Preference reflects explicit change-quality information, not proven superiority in a common Haiti validation. |
| Measure | Decline in woody **aboveground** carbon stock, t C/ha over the stated comparison | Keeps the pool explicit. Does not represent total ecosystem loss, gross emissions or achievable NbS mitigation. |
| Initial period | 2010–2020 | A published decadal change product permits direct inspection of producer-supplied quality flags. It describes historical change; it misses losses after 2020. A later comparison would require a separate calibration and matching quality processing. |
| Support | Published 0.01° aggregate, nominally 1 km | Coarse scoping context. Native 100 m stock pixels should not be interpreted individually. These proposed cuts must not later be applied to a 100 m surface. |
| Carbon conversion | `L = −0.47 × diff`, where producer `diff = AGB2020 − AGB2010`, Mg dry matter/ha | Uses the IPCC default carbon fraction as an explicitly approximate convention. Keep dry-biomass differences too. A common multiplier rescales thresholds without changing ranks; species-specific fractions could alter ranks. |
| Reference | All valid positive-loss cells passing quality flags 1 or 2, across the product's mapped global support | Area-weighted, fixed reference; no World Bank income split or Haiti-specific refitting. No forest-only mask, so woody vegetation in agricultural land remains eligible. This is not a rural-only reference or an assessment of crop/grass biomass. |
| Quantiles | Inverse area-weighted empirical CDF at 1/3 and 2/3 | Spherical cell area from latitude bounds; retain ties. This explicitly differs from unweighted point-sample interpolation. Version the reference and resulting boundaries. |

Sources: [ESA dataset and pool definition](https://catalogue.ceda.ac.uk/uuid/6429d1aafe1e43b9b414e4a5a7f8b903/); [ESA guide, printed pp.40, 47, 56–58](https://admin.climate.esa.int/media/documents/Product_User_Guide_PUG_V7.0.pdf); [IPCC 2006, Volume 4, Chapter 4, Table 4.3](https://www.ipcc-nggip.iges.or.jp/public/2006gl/pdf/4_Volume4/V4_04_Ch4_Forest_Land.pdf). These are source-supported inputs plus RuralScan design choices, not published RuralScan severity thresholds.

## Classification table

Let `Q1` and `Q2` be the two cutoffs from that eligible reference. Retain raw loss and the native quality flag alongside the label.

| Output | Proposed condition |
|---|---|
| Low | Eligible `0 < L ≤ Q1` |
| Medium | Eligible `Q1 < L ≤ Q2` |
| High | Eligible `L > Q2` |
| No modelled net decline | Valid nonpositive loss with compatible producer zero/gain status; retain signed change and leave unscored |
| Not assessed | Missing, invalid, inconsistent sign/flag, or producer unreliable-change flag |
| None / very little | No justified cutoff; remains unassigned |

**Quality is separate from magnitude:** producer flag 1 means loss, 2 potential loss, 3 unreliable change, 4 potential gain, 5 gain; 0 means both stocks zero. Flags 1 and 2 must not be relabelled High and Medium. Even a Low-magnitude result can carry the stronger loss flag, and a High result can remain potential loss. The flags are a producer screening convention, not a 95% confidence test or independent validation. The producer method includes neighbourhood filtering; recomputing endpoint intervals alone would not reproduce it. [Guide and producer tool](https://data.ceda.ac.uk/neodc/esacci/biomass/data/agb/maps/v7.0).

The proposal excludes unreliable changes from both the reference and scored output. This is deliberately a separate woody quality decision: the approved soil treatment retained magnitude with unverified temporal confidence. The soil approval does not automatically approve either woody treatment.

## What was checked

- The current producer catalogue identifies v7 and the public decadal aggregate. Anonymous range reads and native HDF5 metadata inspection succeeded. Native variables are `diff`, `diff_sd`, `diff_qf`; the grid is 0.01°, signed int16, fill −32768. Quality flags are dimensionless despite a misleading catalogue variable-unit listing. No additional scale factor is declared.
- The source file identifies 2010–2020, but its generic `time_coverage_duration` says `P1Y`. Period selection follows the named decadal product and explicit endpoint fields, not that inconsistent duration attribute.
- Official GEE catalogue and community stock inventory inspected here expose v6. The tested official v7 asset was unavailable to this caller. This is a bounded access finding, not proof that no other v7 host exists. Older assets were not substituted for v7.
- The alternative v7 GeoTIFF has file-level version 7 but `fv6.0` change-band descriptions, and its processing-history version differs from the NetCDF. This may reflect stale metadata; cross-format identity is not established. Keep formats distinct until checked.
- Public full-file transfer was slow and stopped incomplete. No global positive-loss reference, quantiles, or nationally representative Haiti coverage result was produced. Incomplete downloaded bytes were not read as a valid raster. The [audit](woody-carbon-classification-20261204/README.md) distinguishes successful metadata checks from incomplete data reads.

## Haiti diagnostic finding

A bounded read of the GeoTIFF alternative completed at the existing 1,440 Haiti diagnostic locations, representing **1,269 unique 1 km cells**. Quality flags identify 946 unreliable-change cells, 65 loss, 37 potential loss, 166 potential gain, 51 gain and four both-zero cells. Three of the 102 loss/potential-loss cells have rounded zero differences; **99** meet the proposed positive-loss eligibility. These observations support carrying the quality screen explicitly. They do not establish national area shares, validate change, resolve the GeoTIFF version-label discrepancy, or supply global thresholds. [Raw observations and deduplicated summary](woody-carbon-classification-20261204/README.md#successful-haiti-geotiff-diagnostic).

## Calibration and methods record

The [configuration](woody-carbon-classification-20261204/config.json) and [class-template CSV](woody-carbon-classification-20261204/class_template.csv) preserve this proposal. The next numerical calculation must: verify the complete source checksum or documented sampled subsets; apply native validity plus the proposed quality filter; accumulate positive-loss area by magnitude; calculate and preserve the exact weighted cutoffs; compare flags 1-only against flags 1+2 and all positive differences; and check Haiti applicability without treating an equal-stratum diagnostic as national area fractions. Numerical cutoffs remain null until that calculation is complete.

Methods wording: *Woody carbon loss is represented by a declared aboveground stock-change product and comparison period. Eligible declines are assigned relative Low, Medium and High classes using a fixed global area-weighted reference. Producer change-quality flags remain visible independently of magnitude. Missing and unreliable changes remain unassessed. The result describes historical modelled woody aboveground decline at its stated spatial support; it is not a total-carbon or site-level loss estimate.*

Regional retrieval errors, mangroves/inundated forests, temporal bias and omitted biomass pools remain limitations from the scientific review. Coarse averaging can conceal offsetting gains and losses within a cell. Roots, understory/non-woody biomass, deadwood, litter and soil are not supplied by this component. Soil and woody periods differ; their maximum remains a separate, unapproved methodology decision and would require an explicit time-window caveat.

## Scope and register fit

The classification is a component of the existing carbon concern, not a tenth opportunity variable. The class table records meaning and provenance; T1/BIND would separately identify and resolve the accepted product/version/context. No schema migration, accepted dataset binding or runtime activation is made here. Suitable national data can replace the global source only with a documented pool/period/support/quality match and recalibrated reference where needed.

Infrastructure remains in the [active separate exposure scope](../infrastructure/README.md), including power lines and buildings, their coverage gaps and national-data replacement recommendation. Drought, flooding and heat remain pending Brayden's hazard-variable confirmation.
