# Flood sources for opportunity space and optional infrastructure priority

## Decision and scope

On 10 December 2026 Pete selected **JRC as the global default, World Bank for Haiti, and Google as supporting evidence**, and requested integration into Opportunity space and optional hotspot priority. **On 11 December Pete selected World Bank RP25 as the Haiti default and retained JRC RP20 globally, with return periods clearly labelled.** This accepts source roles and these context-specific event defaults; it does not establish model accuracy, resolve blank-cell meaning, approve a damage function, or release a runtime binding.

| Context | Primary river-hazard source | Supporting evidence | Alternative-model check |
|---|---|---|---|
| Global | JRC/CEMS global river-flood raw depth, **20-year event (RP20)**, verified edition/band | Google inundation history where delivered | Suitable country/local source where available |
| Haiti (HTI) | World Bank Haiti revised June 2021 flood-depth maps, **25-year event (RP25)**, provisional country override | Google inundation history | JRC at the same return period |

The country override takes precedence: selecting Haiti initializes World Bank RP25; selecting Global initializes JRC RP20. Both source and event must be visible on Opportunity space, Hotspot priority and any exported summary. This approved change of default must not be presented as a matched-event comparison. Native source, edition, band, return period, model scope, inventory date and coverage flags accompany every output. The country choice is not a pixel-by-pixel gap-filling rule: World Bank blanks must not automatically be filled with JRC or Google.

## Event selection and depth

The [8 December core opportunity rule](../research/2026-11-25-flood-hazard-classes.md#haiti-check-of-the-rp20-depth-classes) approved **JRC RP20**. The 11 December decision retains that global default and explicitly establishes World Bank RP25 for Haiti. JRC offers RP10/20/50/75/100/200/500; the selected World Bank distribution offers RP5/25/100. If RP20 is requested in Haiti, report “World Bank has no 20-year layer” and require an explicit supported scenario selection or an explicitly selected JRC alternative. Do not relabel RP25 as RP20, interpolate a synthetic RP20, or silently fall back to JRC.

Use RP100 for the existing matched-model comparison example; it is not a newly approved universal baseline. Haiti RP25 is now the approved country default, distinct from global RP20. Cross-country comparisons require matching event definitions. No map combines return periods by average or maximum.

Depth is water depth in metres. World Bank's **10 m** and JRC's approximately **90 m** refer to horizontal cell resolution, not water depth or demonstrated accuracy.

For the infrastructure overlay, count any valid published positive-depth overlap. Retain the approved display bands **0.09–<1 m, 1–<3 m, ≥3 m**; 0.09 m comes from the published legend, not a damage threshold. No positive values below 0.09 m occurred in the inspected inputs. If a future input supplies such values, report positive shallow depth separately with class unresolved; do not drop it or call it dry. Preserve raw depth. Depth bands are descriptive, not shared damage severities for crops, buildings, schools or electrical equipment.

## Opportunity space: presentation contract

Stage 03 infrastructure section shows:

1. Primary source and event resolved from context: **Global — JRC · 20-year river flood**; **Haiti — World Bank · 25-year flood**. Show native resolution separately; label country override and the differing return periods. Controls expose only supported events, with the unavailable-event state above.
2. Flood-depth map with raw depth on inspection, display bands, separate coverage interpretation and JRC auxiliary exclusions where applicable.
3. Mapped roads/power line kilometres, buildings and facility records by asset type and exposure band. Points and footprints keep their different geometry semantics. Record positive-area/length overlap, partial overlap and identity flags. Never sum line kilometres, building area and facility counts into an unexplained total.
4. Optional **Google historical wetness (1999–2020)** evidence toggle, with legend distinct from modelled flood depth; alternative JRC comparison toggle in Haiti at matching return period.
5. Scope label: “Mapped exposure; not damage, service disruption or protection by an NbS.” Infrastructure display does not change structural suitability or establish downstream hydraulic connectivity. Risk to the investment remains in M2b, separately.

Department-wide diagnostic numbers must not appear as results for a smaller opportunity footprint. Until actual opportunity geometry is intersected, label them Artibonite department diagnostics. Unverified inventory records are not automatically unique buildings or institutions.

## Optional hotspot priority: presentation and eligibility

Retain one optional **Infrastructure exposed to river flooding** entry, off by default, alongside the existing problem menu. Selecting it uses one primary hazard source and explicit event, shown beside the optional control: **JRC · 20-year** globally or **World Bank · 25-year** for Haiti. Changing context resets to the approved context default and updates both surfaces; an intentional scenario override stays clearly labelled. Google supporting evidence and the alternative JRC model never receive additional weights or additive priority points.

Before scoring, require comparable inventory coverage, interpretable assessed hazard coverage, a declared denominator in the relevant asset unit, and an accepted transformation/aggregation rule. Existing positive-footprint overlays alone do not satisfy these gates. Show the control with an eligibility explanation; while gates remain unresolved, offer descriptive exposure and suppress its numerical contribution. Do not silently assign zero, renormalize away missing coverage, or fabricate hotspot rankings.

When an accepted implementation permits weighting, retain the unweighted exposure result and a ranking-without-infrastructure comparison. Prevent the same underlying flood concern entering twice through the core flood-hazard criterion and this optional hazard–asset criterion: select the representative or an explicitly reviewed grouping before weighting. Do not add ad hoc weights or sum heterogeneous asset units. A JRC alternative scenario tests ranking sensitivity after the same eligibility checks; it does not become a second criterion.

## Blank cells, masks and historical evidence

| State | User-facing meaning | Scoring treatment |
|---|---|---|
| Valid positive model depth | Mapped flooding at selected event | Eligible exposure observation; broader scoring gates still apply |
| Producer NoData / no positive-footprint overlap | Outside mapped flood footprint — physical coverage interpretation unresolved | Not zero-risk; neither confirmed dry nor automatically outside modelling domain |
| Independently confirmed assessed dry land | Confirmed dry for this model/event | Zero only within verified applicable assessed coverage |
| JRC permanent-water or spurious-depth flag | Source exclusion, shown separately | Exclude; never relabel dry |
| Absent/corrupt tile or asset inventory | Data unavailable / inventory coverage gap | Unassessed, never zero |
| Google history polygon overlap | Supporting historical wetness evidence | No depth, return-period class or extra score |
| No Google history polygon overlap within delivered tile | Below published threshold or removed constant water; no published historical-wetness polygon | Not proof of safety or automatic missingness |

Google history derives from GLAD satellite observations for 1999–2020 at 128 m, with smoothing and constant-water removal. Producer-labelled thresholds are ≥0.5%, ≥1% and ≥5% wet frequency; inspected polygons are not perfectly nested. Preserve each published geometry. Label their union **any published historical-wetness polygon**, not an exact ≥0.5% frequency measurement. No separate observation-validity or removed-water mask was supplied. Historical wetness can include seasonal or agricultural water and does not establish a present-day structure existed or flooded during that record. Live Flood Hub forecasts are not this historical layer and are not a long-term priority criterion.

## Acceptance examples for visual and runtime consumers

- Global RP20 selects JRC raw continuous RP20 depth; raw values 0.5, 1 and 3 m display in the existing low, medium and high bands.
- Haiti RP100 selects World Bank RP100. JRC RP100 can be compared separately; no mixed-source raster is generated.
- Selecting Haiti initializes World Bank RP25; selecting Global again restores JRC RP20. Both surfaces and summaries update their source/event labels. An explicitly requested Haiti RP20 remains unsupported by World Bank; require an explicit JRC alternative instead of relabelling RP25.
- A NoData asset is outside mapped footprint with unresolved interpretation, not “unexposed”. A missing inventory is not zero assets.
- Turning Google evidence on changes evidence display only, never hazard depth or priority score.
- With unresolved assessed coverage, optional priority stays unscored and explains the hold. Descriptive mapped exposure remains available.
- A school and its building footprints remain separate inventory views. An overlapping power corridor is not an outage estimate.
- Existing RP20 diagnostic reports remain historical results; newer source selection does not rewrite their provenance.

## Sources and implementation status

[World Bank catalogue](https://datacatalog.worldbank.org/search/dataset/0048128/haiti-flood-hazard-maps) · [JRC product](https://developers.google.com/earth-engine/datasets/catalog/JRC_CEMS_GLOFAS_FloodHazard_v2_1) · [JRC producer definitions](https://jeodpp.jrc.ec.europa.eu/ftp/jrc-opendata/CEMS-GLOFAS/flood_hazard/README.txt) · [Google resources](https://sites.research.google/gr/floodforecasting/resources/) · [Google encoding README](https://storage.googleapis.com/flood-forecasting/inundation_history/README.txt).

Source selection and presentation policy are accepted for integration. Runtime ownership remains with Diego. Exact bindings, denominator/aggregation rules and an immutable executable release remain separate; this method change does not claim deployed runtime. World Bank producer clarification remains pending. Visual-method owner applies this contract to its own Stage 03/05 controls; publication/versioning follows that workstream.
