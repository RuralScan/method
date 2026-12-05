# Heat and flood: Brayden guidance and runtime alignment

**Current heat proposal.** See the [rural livelihood evidence and absolute hot-day frequency bands](2026-12-05-rural-heat-evidence.md). The school-derived bands below are retained as the earlier candidate.

5 December 2026. Pete instructed capture of Brayden's guidance, heat/flood classification work, drought pending and infrastructure retained. This records source selection and proposals, not approval of new opportunity bands or an accepted runtime release. The nine-variable scope remains unchanged.

## Guidance received

Source: Pete's CGIAR Teams direct chat with Brayden Youngberg, observed on 5 December. The UI showed the times below; the calendar date of individual replies was not independently resolved. These are paraphrases, not a verbatim transcript.

| UI time | Brayden's guidance | Decision boundary |
|---|---|---|
| 09:18 | Project-risk implementation started on a runtime branch; opportunity space could reuse many variables; configuration interaction needs coordination | Shared inputs, separate opportunity classification and investment-risk rules |
| 09:24 | Heat: CHIRTS from the Hub, days above 35°C | Runtime identifies the product precisely as CHIRTS-ERA5 Tmax, not a heat-index or standalone AgERA5 replacement |
| 09:25, edited | River flooding: JRC 20-year flood; project-risk depth greater than 0.5 m | RP20 selected; 0.5 m is the investment screen, not four opportunity classes |
| 09:34 | Precipitation probably CHIRPS; actual variable undecided; concerns about SPEI cross-pixel comparisons | Drought remains pending; do not turn this concern into a blanket scientific rejection of SPEI |
| 09:35 | Coastal flooding: Aqueduct Floods | Source selected; precise future scenario comes from draft code, not this message |

## Pinned branch inspection

[Runtime PR #15](https://github.com/RuralScan/runtime/pull/15), `feat/project-risk-data`, draft by `bjyberg`. Inspected commit `78172833abdc80df8f044e5211fa10747ee47669`. No runtime files were changed. File hashes and public-source locators are in [inspection.json](heat-flood-review-20261205/inspection.json).

| Input | Draft runtime configuration | Classification alignment |
|---|---|---|
| Heat | [variables.toml L184](https://github.com/RuralScan/runtime/blob/78172833abdc80df8f044e5211fa10747ee47669/config/variables.toml#L184): Hub CHIRTS-ERA5 Zarr; `Tmax`; strict `>35`; annual counts averaged over 1991–2020 | [Four-class proposal](2026-12-05-heat-frequency-classes.md) uses the same measure and baseline; period is a draft runtime setting, not a separate Teams endorsement |
| River flood | [L131](https://github.com/RuralScan/runtime/blob/78172833abdc80df8f044e5211fa10747ee47669/config/variables.toml#L131): `JRC/CEMS_GLOFAS/FloodHazard/v2_1`, `RP20_depth`, metres, mosaic | Retain [CEMS depth proposal](2026-11-25-flood-hazard-classes.md); replace the earlier unselected RP100 candidate with Brayden's RP20 |
| Coastal flood | [L144](https://github.com/RuralScan/runtime/blob/78172833abdc80df8f044e5211fa10747ee47669/config/variables.toml#L144): `WRI/Aqueduct_Flood_Hazard_Maps/V2`, `inundation_depth`; `inuncoast`, 2050, `rcp4p5`, projection 50, `wtsub`, RP25 | Keep as a distinct flooding subtype/scenario. No automatic maximum with baseline river RP20; no new tenth core variable. Coastal class transfer remains pending |
| Drought | [L219](https://github.com/RuralScan/runtime/blob/78172833abdc80df8f044e5211fa10747ee47669/config/variables.toml#L219): CHIRPS v3 `precip`; 1991–2020 annual totals, tenth quantile divided by median | Draft experiment only. Pete explicitly keeps drought pending; neither this metric nor its cutoffs are adopted |

Aqueduct's [catalogue](https://developers.google.com/earth-engine/datasets/catalog/WRI_Aqueduct_Flood_Hazard_Maps_V2) lists RP25 but no RP20, metre depths at nominal 1 km, and explicit year/climate/sea-level/subsidence selectors. It recommends broad regional screening, not property-scale inundation assessment. Matching units does not make scenarios interchangeable. Haiti valid coverage and dry/nodata encoding have not been verified in this review.

## Runtime issues to resolve before using these classifications

1. **Flood missingness:** both flood inputs set `blank=0`. The [mosaic reader L438–454](https://github.com/RuralScan/runtime/blob/78172833abdc80df8f044e5211fa10747ee47669/src/nbs_runtime/data/gee.py#L438) applies `unmask(0)` without a separate assessed-domain check. This cannot establish that every filled pixel is assessed dry land. Preserve native coverage, permanent water and spurious-depth states; zero-fill only where documented dry-land semantics support it. This is a classification blocker, not evidence that every masked pixel is missing.
2. **Heat completeness:** [days_above L37–41](https://github.com/RuralScan/runtime/blob/78172833abdc80df8f044e5211fa10747ee47669/src/nbs_runtime/data/zarr_store.py#L37) converts missing daily values to false comparisons and masks only cells with no valid observations at all. It does not enforce full years or the requested 30-year record. A [synthetic replay](heat-flood-review-20261205/README.md) returns 0.5 days/year from only two valid observations, confirming the missing completeness gate. Before classification, check decoded units/fill values, unique daily dates, expected leap days and valid-day/year coverage. Conservatively keep incomplete records unassessed until a documented completeness policy is agreed; do not treat missing days as cool days.
3. **Aggregation order:** the [Zarr reader L20–41](https://github.com/RuralScan/runtime/blob/78172833abdc80df8f044e5211fa10747ee47669/src/nbs_runtime/data/zarr_store.py#L20) averages native annual frequency onto the output grid. [Loader L155–180](https://github.com/RuralScan/runtime/blob/78172833abdc80df8f044e5211fa10747ee47669/src/nbs_runtime/data/variables_loader.py#L155) then applies thresholds to those grid values. Classifying mean frequency differs from calculating area shares in native frequency classes. For opportunity summaries, propose native-grid classification followed by area-weighted class shares and an assessed-area denominator. Report any coarse-grid mean classification explicitly; it is not a native-class area fraction. No fine-grid resampling creates new temperature information.
4. **Risk parameters are distinct:** [project_risk.toml L9](https://github.com/RuralScan/runtime/blob/78172833abdc80df8f044e5211fa10747ee47669/config/project_risk.toml#L9) explicitly marks all numbers except 0.5 m flood depth, and all actions, as starting values. Heat `above=10`, its `min_share=0.5`, flood `min_share=0.1` and `warn` are not approved opportunity rules. The published heat precedent independently supports a proposed 10-day split; it does not ratify runtime area-share or action settings. Teams directly confirmed the river threshold; do not infer separate coastal approval from its copied configuration.

## Dataset register and infrastructure

T5 retains the concern; classification tables hold bands and rationale. T1 describes the exact source/release/support; BIND resolves global versus national alternatives. Runtime `VarSpec` names are configuration identifiers, not evidence that an accepted BIND package exists. Record the metric, daily comparison operator, period/scenario, source version, valid-data mask and aggregation alongside any future binding. The current review changes no accepted T1/BIND or runtime configuration.

[Infrastructure](../infrastructure/README.md) remains active: roads, power lines, buildings, schools and health facilities. Use the same declared hazard scenario for each overlay; report assessed inventory counts/length/footprints and missing coverage separately. Heat at approximately 5 km and coastal flood at approximately 1 km provide coarse exposure context, not building-level thermal conditions or damage. National inventories should be acquired and assessed to replace global fallbacks where fitter; Haiti national-source gaps and duplicate flags remain open. No new inventory coverage or exposure calculation is claimed.

## Outcome and next decisions

- Heat: source/measure aligned; [published-band adaptation](2026-12-05-heat-frequency-classes.md) proposed for review.
- River flood: source and RP20 aligned; four depth classes still proposed, mask/coverage holds retained.
- Coastal flood: source aligned; draft future scenario preserved separately, class transfer and compatibility undecided.
- Drought: pending Brayden's final indicator. Prior vegetation-health work preserved as interpretation only.

The source review is bounded to these classification questions. It is not a full validation of runtime PR #15 or Haiti hazard rasters.
