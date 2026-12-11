# Visual methodology integration review

Baseline: CIAT/nbs_ruralscan commit `503ec1a7013923cfd1bc60c26f7ecf3781375ad8`, `docs/redesign/` and `docs/sle_geo.js`, copied read-only from the preserved 26 November visual-method checkout. Only web assets are included. Historical-version links point to their existing published URLs. The baseline version remains v2.2.1; the banner identifies the Practice and map-context review.

Section 3.4 retains the existing table, synthetic distributions, filter/sort and maps. Additions use `../section-3.4-data.js`, `../section-3.4-table.js` and `../section-3.4-table.css`: source/boundary drawer, recorded-evidence drawer, expandable narrative row. Fictional strength/confidence/count values remain labelled separately from historical evidence narratives. No analytical data, thresholds or evidence workflow is rewritten. Stages 2–5 and 7 now use one active practice; Setup and comparison retain a multi-practice shortlist. Three authored profiles (planted silvoarable agroforestry, riparian buffers and assisted natural regeneration) drive distinct illustrative footprints and descriptions. They are display examples, not approved suitability models.

No CIAT repository changes, merge or deployment. Latest infrastructure maps, hazard tabs, source/event controls and infographic now live in [Section 3.5](03-opportunity.html?tab=5#flood), beside 3.4. Its outline and cells use the shared fixture and live class/climate selection; no independent opportunity mask is created. The old standalone infrastructure URL redirects here. Optional priority remains a clearly gated review surface within 3.5; Stage 05 follows the active practice; infrastructure scoring remains held.

Shared maps include schematic watercourses and lakes, sea only on the coastal side, and neighbouring land. Watercourse order is unspecified. An optional dashed-purple protected-area context overlay is illustrative and does not alter exclusions or scores; a designation alone does not imply that every practice is prohibited. Existing example legal-exclusion masks remain separate.

## Classification follow-up to #173

C.5 and Section 3.4 now share `../opportunity-classification-rules.js` and `../opportunity-classification-panel.js`. The read-only display snapshot transcribes `priority/handoff/c5-opportunity-classes.md` from the classification owner's local commit `e18da72ab798ce88c9810a6f9ae2bd4e5097ad54`. Source links are pinned to method commit `0e250f6ed3b95e51c5d143eda2dc9ed0e171309d`. Scientific rules are displayed, not executed against synthetic cells. No source/evidence registers or Brayden's workflow are changed.

The default rule context is Sierra Leone (FY2027 LIC poverty reference, JRC RP20). Haiti is explicitly a country-switch example (LMC poverty reference, World Bank RP25), not a substitute observation source. Unverified coverage/values remain Not assessed; separate soil/woody carbon classes are retained and the combined pilot score is Unassessed. Existing synthetic maps and percentages remain demonstrator fixtures under separate controls.

## Setup links to the written method

Setup has a linked M0 screenshot and direct chapter/anchor links beside scope, practice, geography, dataset and rule choices. Method links open a new tab; no mock-up state or analytical approval is transferred. The existing M0 chapter links back to the published visual Setup. Screenshot provenance is in `assets/method-reference/sources.json`. This source change belongs to the integrated visual-method review; it does not switch the separately pinned standalone flood publication or deploy the integrated site.

## Method links across the walkthrough

Stages 2–7 and Technical configuration extend Setup's screenshot-and-link pattern with shared `stage-method.css`. Each page links its main methods chapters and adds contextual links inside the relevant tabs. Opportunity space distinguishes M1 suitability, M3 characterisation and M2 livelihood risk; Project risk retains M2b's separate investment-risk screen. Priorities link M4 weighting and M3 overlap checks; Comparison links M5, effect synthesis and economic limits; Next steps links M6 and country-application reporting. Configuration links dataset fitness, response approval, exclusions, correlation, classifications and the application record.

The screenshots are dated navigation cues with checksums in `assets/method-reference/sources.json`; links open current published chapters. They do not mirror analytical data, transfer mock-up settings or activate rules. Existing figure numbers and illustrative controls are retained. This remains source review, with publication handled separately.
