# Woody aboveground carbon loss: numerical classification

**Global-reference decision, 4 December 2026:** [approved policy and methods wording](2026-12-04-carbon-global-reference-decision.md). Keep fixed global default bands for soil and woody carbon; document contextual alternatives rather than recalculating country/project terciles automatically. Soil and woody numerical cuts are now approved separately; combined scoring remains proposed.

4 December 2026. Pete instructed “ok go” after the [woody-method proposal](2026-12-04-woody-carbon-classification.md). Calibration and source checks are now complete. **Pete subsequently approved these numerical classes and limitations on 4 December 2026.** [Exact approval](woody-carbon-calibration-20261204/approval-20261204.json) and [approved CSV](woody-carbon-calibration-20261204/approved_classes.csv) preserve the settings and boundaries; runtime activation and soil/woody combination remain separate. Approved soil-carbon classes remain unchanged.

## Approved bands

These bands apply only to **ESA CCI Biomass v7.0, the published 0.01° (nominal 1 km) NetCDF change product, 2010–2020**, with the eligibility below. Units are **t C/ha over that comparison**, not per year.

| Class / state | Rule |
|---|---|
| Low | Eligible `0 < L ≤ 1.41` |
| Medium | Eligible `1.41 < L ≤ 5.17` |
| High | Eligible `L > 5.17` |
| No modelled net decline | Valid compatible producer gain/potential-gain status; retain signed change and leave unscored |
| Not assessed | Missing/invalid input, unreliable change, inconsistent sign/quality, or zero/background without independent coverage confirmation |
| None / very little | No justified cutoff; remains unassigned |

Eligibility requires a negative native biomass difference, valid native fields and producer quality flag **1 (loss) or 2 (potential loss)**. Keep that flag alongside the magnitude class. A High label is an upper relative rank within this reference; it does not establish severe ecological damage, measured loss, statistical significance or NbS mitigation potential.

[Historical generated proposal](woody-carbon-calibration-20261204/proposed_classes.csv) · [Full summary](woody-carbon-calibration-20261204/summary.json) · [Reproducible audit](woody-carbon-calibration-20261204/README.md).

## Source and conversion

The complete 186,991,408-byte NetCDF was acquired and matched the producer's published MD5. Its observed SHA-256, current catalogue check and native product/version/grid identifiers are retained. This resolves the earlier incomplete acquisition for the selected source. [ESA producer catalogue](https://catalogue.ceda.ac.uk/uuid/6429d1aafe1e43b9b414e4a5a7f8b903/), [acquisition evidence](woody-carbon-calibration-20261204/acquisition.json).

The native `diff` is end minus start, in Mg dry matter/ha. We calculate `L = −diff × 0.47`. The uniform 0.47 fraction is an approximate scoping convention from the IPCC aboveground forest-biomass default, not a species-specific measurement of wood carbon. Raw dry-mass changes remain in the audit. The raw tercile boundaries are **3 and 11 Mg dry matter/ha**, hence **1.41 and 5.17 t C/ha**. [IPCC 2006, Volume 4, Chapter 4, Table 4.3](https://www.ipcc-nggip.iges.or.jp/public/2006gl/pdf/4_Volume4/V4_04_Ch4_Forest_Land.pdf).

The prior scientific review explains [why ESA was preferred conditionally and why CTrees remains an alternative](2026-12-03-carbon-dataset-scientific-review.md). Selection does not demonstrate superior local change accuracy. Native quality flags and spatial support follow the [ESA guide, printed pp.40, 47 and 56–58](https://admin.climate.esa.int/media/documents/Product_User_Guide_PUG_V7.0.pdf).

## Global reference and exact calculation

We scanned the complete 18,000 × 36,000 grid. **8,350,448 cells** meet positive-loss eligibility. Their spherical whole-cell area totals approximately **7,355,712 km²**. This is the footprint of eligible modelled grid cells, not independently measured forest-loss area or an estimate of land completely cleared.

Each cell receives its spherical area weight from the source latitude bounds and 0.01° longitude width. There is no forest-only mask, income-tier split or Haiti refit. Woody vegetation across land covers can enter; herbaceous biomass does not thereby become represented. Coastal/mixed cells use whole-cell area, not forest or land fraction. This is not a rural-only reference.

The inverse weighted empirical CDF selects the first observed dry-loss magnitude reaching one-third and two-thirds of total eligible area. Native integer encoding gives 0.47 t C/ha increments after conversion. Equal values remain together: Low contains 3,185,110 cells (38.54% of reference area), Medium 2,472,510 (28.94%), and High 2,692,828 (32.52%). These unequal shares follow from ties, not three independently chosen severity thresholds.

The [reference histogram](woody-carbon-calibration-20261204/reference_histogram.csv) retains every positive-loss magnitude by quality flag with cell count and area. It reproduces the weighted boundaries without a duplicate per-cell raster export. The complete source is independently reacquirable from its pinned public URL and checksum.

## Sensitivity to eligibility

| Reference | Positive cells | Lower cutoff, t C/ha | Upper cutoff, t C/ha |
|---|---:|---:|---:|
| Approved reference: loss plus potential-loss flags 1 and 2 | 8,350,448 | 1.41 | 5.17 |
| Loss flag 1 only | 4,792,889 | 0.94 | 3.76 |
| All valid positive differences, without quality exclusion | 40,678,122 | 1.41 | 4.23 |

Equal-pixel weighting happens to give the same two primary cutoffs here; area weighting remains the specified method. Eligibility materially changes the reference and must be pinned with the bands. Flag 1-only cutoffs are lower: stronger source support does not necessarily mean a larger carbon amount. The all-positive comparison includes unreliable changes and is not the approved classifier. None of these checks validates model accuracy.

## Zero/background and Haiti findings

All 648 million array cells pass the declared numeric ranges, including extensive zero-coded background. Therefore **numeric validity is not geographic coverage**. The reference excludes those zero cells through its positive-loss and quality requirements. For application, flag 0 with zero difference remains unassessed zero-or-background until independent source coverage/applicability is established; it cannot establish None or no decline by itself. A confirmed applicable zero-stock observation could later be reported separately, with its domain evidence retained.

NetCDF `diff`, `diff_sd` and `diff_qf` exactly match the previous GeoTIFF reads at all **1,440 Haiti diagnostic locations**, representing **1,269 distinct cells**. The GeoTIFF's conflicting band-description version remains a metadata issue; this bounded agreement is not proof of global format identity. Calibration uses only the checksum-verified NetCDF.

The distinct-cell diagnostic gives **49 Low, 36 Medium and 14 High**. Another 946 carry unreliable-change flags, 217 show compatible gain/potential gain, three have loss flags but a rounded zero difference, and four are zero/background. Those four points are labelled permanent water in the existing WorldCover diagnostic; they are no longer described as no decline. [Retained observations](woody-carbon-calibration-20261204/haiti_samples.csv).

The diagnostic deliberately samples land-cover strata equally and contains repeated grid cells. These counts are not national area percentages, opportunity-footprint results or field validation. Point land cover also cannot establish the entire 1 km cell's historical land use.

## Methods and remaining limits

Methods wording: *Historical woody aboveground carbon decline was characterised using the pinned ESA CCI v7 1 km 2010–2020 change product. Positive differences in the loss direction, carrying producer loss or potential-loss flags, were converted using a fixed carbon fraction of 0.47 and classified against a complete global area-weighted reference. Upper-inclusive boundaries were 1.41 and 5.17 t C/ha. Raw changes and producer quality flags were retained independently of the class. Unreliable, invalid, sign-inconsistent and unconfirmed zero/background observations remained unassessed.*

The endpoint is 2020; this does not describe subsequent loss. Averaging can conceal gains and losses within a cell. Regional retrieval bias, temporal error and mangrove/inundated-forest limitations remain. The quality flag is a screening convention rather than a 95% change-confidence guarantee. Roots, understory/non-woody biomass, deadwood, litter and soil are outside this component. Neither a gain nor an unassessed result establishes absence of loss in other pools.

Change source edition, time window, grid support or eligibility and recalibrate/version the reference. A uniform change in carbon fraction requires consistent rescaling and versioning of both values and thresholds; heterogeneous factors require a new reference. Suitable national data require a documented matching metric and calibration, not automatic reuse of these cuts.

Class definitions and their rationale belong with the opportunity-variable table; T1/BIND separately identify the source and context. No accepted binding, runtime release or soil/woody maximum is asserted. The soil and woody periods differ, and the proposed component combination remains a separate decision. The nine-variable scope is unchanged. [Infrastructure](../infrastructure/README.md) remains active; climate-hazard confirmation remains with Brayden.
