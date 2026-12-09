# Carbon loss in the pilot

## Approved pilot display

Pete approved separate soil and woody aboveground loss classes under **Carbon loss** on 9 December 2026. Report each available class with its period. Display the combined pilot score as **Unassessed** in all cases. For example, an area with High soil loss and Low woody loss displays both classes and an Unassessed combined score.

The soil product compares 2000–2005 with 2020–2022 at 30 m. The woody product compares 2010 with 2020 at nominal 1 km. The different periods and spatial resolutions limit comparison. The higher-of-two rule below remains a historical proposal for a future assessment using compatible inputs. [Approval on PR 153](https://github.com/RuralScan/method/pull/153#issuecomment-7554355815)

## Original proposal

4 December 2026. **Proposal for review; not approved and not runtime-ready.** Both component class interpretations are now approved: [soil](soil-carbon-calibration-20261203/approval-20261204.json) and [woody aboveground carbon](woody-carbon-calibration-20261204/approval-20261204.json). This note develops the remaining [2 December combination proposal](2026-11-26-carbon-loss-followup.md#proposed-combined-carbon-loss-class--2-december-2026); it adds no tenth opportunity variable.

### Proposed rule for compatible inputs

Use the **higher of the two assessed component classes**, retaining which component drives it. Keep soil and woody raw values, periods, quality and coverage visible. This is one relative carbon-loss concern, not a sum of tonnes or an ecosystem carbon balance.

Apply the table only after the temporal and spatial compatibility gate below is met.

| Soil component | Woody component | Proposed combined result |
|---|---|---|
| Low, Medium or High | Low, Medium or High | Higher class; retain both drivers if tied |
| Low, Medium or High | Valid no-modelled-net-decline state | Soil class; retain woody signed change/state |
| Valid no-modelled-net-decline state | Low, Medium or High | Woody class; retain soil signed change/state |
| Valid no-modelled-net-decline state | Valid no-modelled-net-decline state | No modelled net decline in assessed pools; unscored |
| Any state | Missing, unreliable, invalid or inapplicable | Not assessed; preserve available component as partial context |
| Missing, unreliable, invalid or inapplicable | Any state | Not assessed; preserve available component as partial context |

No None/very-little cutoff is introduced. Woody zero/background is an unassessed state, not a confirmed no-decline observation. A high loss in one pool remains visible even if the other pool gains; this does not establish a negative total carbon balance. Examples: soil High + woody Low → High (soil); soil Low + woody Medium → Medium (woody); soil High + unknown woody → Not assessed, with soil High retained separately.

## Compatibility gate and current consequence

Preserve the earlier proposal's requirement for a common, explicitly declared assessment window and compatible spatial support. **The currently approved components do not meet that condition:** soil compares 2000–2005 and 2020–2022 block-average stocks, whereas woody change covers 2010–2020. Native supports also differ (soil 30 m; woody nominal 1 km). Shared map coordinates alone do not make their observations comparable.

For now, retain both approved component classes side by side under the single carbon concern; **do not produce a combined mapped score**. Do not annualize the different periods to manufacture equivalence or upsample woody data to imply 30 m information. Before a combined release, document the comparison window, assessment support and aggregation, check quality/coverage at that support, and recalibrate/version any changed component metric. This is a binding/release condition, not a reason to undo the separate classification approvals or start new raster processing now.

A period-mixed historical-concern summary could be considered later as a different explicitly labelled interpretation. It is not authorized by this proposal and must not silently replace the compatibility requirement.

## Rationale and evidence boundary

The maximum keeps a high component concern visible, avoids adding or averaging ordinal ranks, and avoids introducing arbitrary soil/woody weights. It may emphasize an erroneous extreme, so source quality filters and the driving component must remain visible. A missing component cannot support a complete comparison; the proposed rule therefore retains partial information without assigning a full combined class.

This is a **RuralScan screening convention**, not a published carbon-accounting standard. The [UNCCD 2026 manual, section 1.4.3, Step 1](https://prais4-reporting-manual.unccd.int/en/2026/SO1.html#step-1-calculate-sustainable-development-goal-indicator-15-3-1), checked 4 December 2026, provides a limited analogy: its land-degradation method flags a land unit when any one of three sub-indicators deteriorates. Its output is binary and its indicators differ. It does not prescribe these ordinal carbon classes, validate a soil/woody maximum or remove the compatibility requirement. The direct rationale here is a transparent scoping decision, with limitations recorded.

Belowground biomass, herbaceous biomass, deeper soils/peat, deadwood and litter remain omitted; do not fill them with zero. The result, if later released, should be labelled **relative carbon-loss concern in assessed soil and woody aboveground pools**, never total ecosystem carbon loss, validated damage or recoverable mitigation potential.

## Review history, 4 December 2026

Accept or revise the maximum-class table, missing/no-decline handling and compatibility condition. Component class boundaries are not being reopened. No combination approval is inferred from Pete's approval of the woody classes.

Drought, flooding and heat remain the only core variables awaiting hazard-indicator confirmation; Brayden was reminded in Teams on 4 December. Drought's existing display interpretation remains approved, conditional on hazard selection. [Infrastructure](../infrastructure/README.md), including power lines and buildings, remains in scope as a separate optional overlay, with national-source replacement and coverage limitations. KBA access remains a separate dataset hold, not a new classification decision.

## Can the current sources support a common period?

**Recommendation for review, 8 December 2026.** For the current pilot, show the two approved classes under one carbon-loss heading with their dates and leave the combined score unassessed. For example, a High soil class and a Low woody class from the current products can both be displayed; those observations do not produce a combined High. This is a period mismatch even where both measurements are present and high quality.

The soil baseline uses the 2000–2005 block. ESA v7 starts in 2005, so five of the six calendar years in that baseline have no ESA observation. Substituting the 2005 biomass map would change the meaning of the baseline. At the other endpoint ESA does provide all three years, 2020–2022. [OpenLandMap temporal design](https://essd.copernicus.org/articles/18/989/2026/) · [ESA v7 observation years](https://climate.esa.int/en/catalogue/6429d1aafe1e43b9b414e4a5a7f8b903/)

If a single combined map becomes necessary, the **2005–2010 and 2020–2022 blocks** are a candidate to explore. The live Earth Engine listing for OpenLandMap soil carbon density confirms the 0–30 cm assets `2005_2010_b0_30cm` and `2020_2022_b0_30cm`, with inclusive calendar-year endpoints. ESA lists an annual stock map for every year in each block. This would create new woody block-mean and soil-change measures. It requires comparable spatial support, validation of the woody change uncertainty across blocks and recalibration of the class limits for both measures. ESA supplies a quality flag for its published two-year comparisons; applying that flag to a difference of block means would require separate justification. Calendar overlap alone establishes neither a usable binding nor a new score. The higher-of-two rule remains a proposal for compatible, assessed inputs.
