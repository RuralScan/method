# Heat: proposed annual hot-day frequency classes

**Current heat proposal.** See the [rural livelihood evidence and absolute hot-day frequency bands](2026-12-05-rural-heat-evidence.md). The school-derived bands below are retained as the earlier candidate.

**Currency/sector follow-up, 5 December:** the [broader guidance review](2026-12-05-heat-sector-review-and-flood-basis.md) confirms this is a recent school-specific precedent, not Bank-wide advice. Keep these bands as a candidate; do not yet recommend them as a universal rural default. The review below preserves the original proposal and its rationale.

5 December 2026. Proposal only; no numerical approval or runtime activation. [Brayden guidance and runtime inspection](2026-12-05-heat-flood-runtime-alignment.md) resolve the intended measure: **mean annual number of days with daily maximum 2 m air temperature strictly above 35°C**. Align provisionally with the runtime's CHIRTS-ERA5 `Tmax`, 1991–2020 baseline, native 0.05° support. Counts are calculated within each year before taking the 30-year mean; the result can be fractional. This is frequency of hot days, not heatwave duration, humidity-adjusted heat stress or estimated crop/health loss.

## Published precedent and proposed crosswalk

The World Bank's [Rapid Diagnostics of School Infrastructure in Rio Grande do Sul](https://documents1.worldbank.org/curated/en/099625007202629991/pdf/IDU-d750af44-4620-4e14-a885-f5a9e6fa1631.pdf), Table 2.6 (printed p.28), uses yearly average days above 35°C. Tables 2.9 and 2.11 (printed pp.32–33; PDF pages 32–33) assign six scores using <1, 1–5, 6–10, 11–15, 16–20 and >20 days. The source concerns Brazilian school-service susceptibility and uses Haskoning's Twinn data. It is a published applied screening precedent, not a globally validated rural damage threshold.

| RuralScan label | Proposed mean annual days, h | Adaptation |
|---|---|---|
| None / very little | 0 ≤ h < 1 | Retain the source's first break; describe as very little recorded exceedance, not absence of heat risk |
| Low | 1 ≤ h ≤ 5 | Retain first positive band |
| Medium | 5 < h ≤ 10 | Extend the printed integer 6–10 band continuously |
| High | h > 10 | Combine the source's three highest bands and close the fractional gap above 10 |

The fractional endpoint convention and six-to-four collapse are **RuralScan proposals**, not verbatim source rules. For example, 0.9 → Very little, 1 and 5 → Low, 5.1 and 10 → Medium, 10.1 → High. Do not round the multi-year mean before classification. Negative, missing, invalid and insufficiently complete observations are Not assessed. Preserve h and the source/period with the class.

## Why this option; what it does not establish

This is the closest reviewed published numerical precedent to Brayden's chosen indicator. It avoids borrowing thresholds from a different temperature metric. Its limitations remain substantial: schools in one Brazilian setting are not all rural livelihoods; daily air temperature omits humidity, solar load, wind, night-time cooling and adaptation. The bands describe screening frequency only. They do not establish mortality, crop-yield reductions, worker safety, asset damage or NbS benefits. Historical 1991–2020 exposure is not present-day or future climate risk.

Use these as fixed, explicitly provisional global display defaults if approved; retain country-specific alternatives with named rationale and versions rather than automatically recomputing local percentiles. This global-default recommendation is new for heat and is not inferred from the earlier carbon approval. Sensitivity to the 35°C threshold, baseline and class boundaries should remain visible; local or national evidence can replace the default through the dataset/context mechanism.

| Other reviewed source | What it supports | Reason not to substitute its thresholds |
|---|---|---|
| [UNDP/OPHI Global MPI 2025](https://hdr.undp.org/system/files/documents/global-report-document/mpireport2025en.pdf), technical annex, printed p.23 / PDF p.25 | Binary high-heat exposure at ≥30 days with Tmax ≥35°C; ERA5, survey-year subnational context | Different equality rule, time support and binary purpose; does not supply four frequency classes or validate the proposed 10-day cut |
| [Climate Transparency 2020 technical note](https://www.climate-transparency.org/wp-content/uploads/2020/12/CTR-2020_Technical-Note.pdf), pp.7–8 | Annual Tmax >35°C frequency and five global quantile classes after min–max normalization | Printed cuts are normalized values, not days; cannot apply them directly to CHIRTS frequency. Distribution-based calibration remains an alternative if the applied-screening transfer is rejected |
| [World Bank Climate Change Knowledge Portal metadata](https://climateknowledgeportal.worldbank.org/metadata), heat-risk categories | Daily temperature-intensity thresholds including 30, 35, 40 and 45°C | Temperature intensity categories are not annual counts above a single threshold |

The [Hub catalogue](https://cgiar-climate-data-hub.github.io/catalog/chirts-era5-daily/) documents daily `Tmax`, the Zarr route, 0.05° grid and packed tenths-of-a-degree values decoded by xarray. Check the actual source metadata and completeness before calculation. Catalogue coverage includes Haiti geographically; this review did not establish valid Haiti pixels, annual completeness or local accuracy. [Runtime inspection](2026-12-05-heat-flood-runtime-alignment.md#runtime-issues-to-resolve-before-using-these-classifications) records the missing-day and aggregation holds.

## Methods text proposed for adoption

Heat opportunity context is represented by the 1991–2020 mean annual count of days with maximum 2 m air temperature above 35°C, using CHIRTS-ERA5. Provisional classes adapt an applied World Bank school-infrastructure screening: <1, 1–5, >5–10 and >10 days per year. Continuous endpoints accommodate fractional climatological means. These are descriptive frequency classes, not universal impact thresholds; transfer from the original school context requires local review. Missing or incomplete records remain unassessed. Native temperature support and assessed-area coverage are retained when summarising opportunity space and infrastructure exposure.

## Review trail

Primary-source search on 5 December used: `"heat" "days above 35" "low" "medium" "high"`; `"heat" "30 days" "10 days" "35" hazard classification`; `"hot days" "35" "classification" "risk" thresholds`. This was targeted follow-up, not a systematic literature review. The World Bank tables and UNDP annex were downloaded and visually checked; CEMS legend was separately checked on white. Public URLs, byte hashes and locators are in [inspection.json](heat-flood-review-20261205/inspection.json). No new formal SRC/EV extraction or dataset intake is claimed.
