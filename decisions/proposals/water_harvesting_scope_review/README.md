# Water-harvesting scope proposal

Proposal for scientific review, 10 December 2026. No family assignments, eligibility
approvals, mappings, evidence records or published interfaces change in this package.
The [crosswalk](subpractice_crosswalk.csv) covers all 18 current water-harvesting
registry records and the existing homegarden exclusion. It is a derived, updated
copy of the [earlier crosswalk](https://github.com/CIAT/nbs_ruralscan/blob/89bad5dd/methodology/audits/wh_scope_review_20261104/subpractice_crosswalk.csv),
checked against current method and evidence definitions. It adds explicit admission
status and homegardens, and removes personal attribution from the explanatory text.
The [scope question](https://github.com/RuralScan/method/issues/164) remains open.

## Proposed distinctions

Keep in-field conservation, microcatchments and terracing distinct where their actual
water source and slope modification differ. Classify a bund or pit by its function,
not its name. Eyebrow terraces collect runoff from an upslope donor area; this does
not make them equivalent to bench terraces. The combined stone-bund/fanya-juu entry
needs disaggregation for review: progressive terracing and simple contour retention
must not inherit each other's constraints automatically.

Within the present runoff-catchment family, review three separate purposes:

| Proposed group | Current records | Why distinguish it? |
|---|---|---|
| Surface storage | Farm ponds, communal tanks | Retaining water in a basin differs from intentionally infiltrating it. |
| Recharge | Percolation tanks | Recharge depends on the receiving substrate, not a generic impermeable-storage assumption. |
| Alluvial or sediment storage | Sand dams, subsurface dams | Storage in channel sediment requires its own channel and aquifer context; preserve both variants. |

Check dams remain purpose-dependent until their actual storage, recharge or erosion
control function is established. Macro-catchment harvesting remains an umbrella for
routing unspecified evidence, not an extra intervention. Keep spate/flood spreading
separate: ephemeral channel and sediment processes are not a surface-storage label.
These are proposed groups, not adopted family IDs or new numerical rules. The
inferences use the existing registry definitions; this package does not claim a new
reading of source papers or resolve the historical calibration holds.

## Eligibility is still conditional

The crosswalk separates existing exclusions, routing metadata, proposed
nature-compatible field management and proposed hybrid interventions. No technology
name is certified as an NbS. For field management, specify the soil/vegetation and
ecosystem-management component. For engineered storage, recharge or channel
structures, establish the ecological component, biodiversity pathway, habitat
baseline and downstream consequences. Water conservation alone is insufficient.

All potentially eligible interventions carry `source_and_definition_review_required`.
This classification review has not completed source-specific admission assessments.
Current admission requires the [inclusion protocol](https://github.com/RuralScan/evidence/blob/f8cf37045f7dd04fbace552633d9d3404ed69b65/handbook/nbs-inclusion.md),
including authorised definition inspection and source-level evidence. A strong,
demonstrated harvesting function can qualify when secondary; weak incidental
benefits cannot. Missing checks remain holds. No evidence is admitted or reused by
this proposal, and no findings are rerouted. Existing rooftop and homegarden
exclusions remain settled scope decisions, not a new eligibility vote.

## Current-state check

The method registry and its adopted evidence copy match for all 19 rows. The
[snapshot](snapshot.json) pins input revisions and hashes and records both retained
history and analytical rows; neither establishes target coverage or search status.

| Surface inspected | Observed state | Proposed correction after review |
|---|---|---|
| Water-harvesting cookbook, “Choose a family” | Rooftop harvesting and cross-family context remain in the same choice table as interventions. | Remove rooftop from target choices; retain a separate “Excluded historical record” note. Put cross-family evidence in a context section. |
| Agroforestry cookbook, “Choose a family” | Homegardens and cross-family context remain offered beside target families. | State homegardens are outside landscape scope; retain history separately. Keep the five target agroforestry families unchanged. |
| Water-harvesting reference chapter | Rooftop already excluded from the main table; cross-family is explicitly a context tag. | Preserve this distinction and align cookbook wording. |
| Current published evidence queue | Rooftop and homegardens each have zero T3, T4, T6 and T6E analytical rows. Their historical findings remain present (58 and 20 respectively, including dropped records). | Preserve exclusions and history; do not delete findings or infer eligibility from retained counts. |
| Cookbook analytical counts | Counts cite an older pinned edition; current snapshot differs. | Label the edition explicitly when retaining those counts. Refresh from one adopted edition in a separate publication change, without mixing editions. |

Inspected sources: [water-harvesting cookbook](https://github.com/RuralScan/method/blob/6eaac7ee6117685176f0e69076decff5c31aafed/cookbook/water_harvesting_conservation.md),
[agroforestry cookbook](https://github.com/RuralScan/method/blob/6eaac7ee6117685176f0e69076decff5c31aafed/cookbook/agroforestry.md),
[reference chapter](https://github.com/RuralScan/method/blob/6eaac7ee6117685176f0e69076decff5c31aafed/methodology-reference/content/practice-water_harvesting_conservation.md),
and [published queue](https://github.com/RuralScan/evidence/blob/f8cf37045f7dd04fbace552633d9d3404ed69b65/publication/review-queue.json).
This is a source/data inspection, not a claim that every live dashboard interaction
has been tested. Live target denominators and status labels remain implementation
checks before any display change is declared complete.

## Consequences before implementation

The current runoff-catchment family contains nine T4 mappings, nine T3 rows, eleven
T6 rows and four economic rows. Do not copy these rows into each proposed branch.
Broad or unresolved evidence stays broad or held until its source supports narrower
assignment. Family splitting must not multiply independent-study votes. Preserve
evidence IDs, source provenance, review decisions and explicit calibration holds.

Target-practice counts must exclude rooftop, homegardens and context/umbrella tags.
Historical evidence counts may include them only when labelled as history. Use the
search register and progress ledger for search completion: broad evidence is not
proof that every proposed family received a targeted search.

Keep existing spatial-product distinctions during review. Applicability zones show
where siting might be examined, not structure area or a measured number of sites.
Spate remains zonal/linear. Field-system management area must not be reported as the
physical footprint of pits or bunds. No pixel-area totals, thresholds, weights or
new family identifiers are approved here.

A structural migration needs hydrological review and a separate recorded scientific
method decision before register or compiler changes. Hydrological review is not
complete. After that decision, prepare an explicit family transition and separate
protected evidence submission; update recipe text, mappings and displayed coverage
against the same adopted revision. This proposal's merge alone implements none of
those changes.

## Reproduce the inventory

Use the method and evidence input revisions recorded in `snapshot.json`. Run from
the method checkout, writing to a fresh output file:

```sh
python3 decisions/proposals/water_harvesting_scope_review/build_snapshot.py \
  --evidence-repo /path/to/evidence --out /tmp/water-harvesting-scope-snapshot.json
```

The check requires one crosswalk row per relevant registry record, matching current
family and spatial product, and identical method/evidence definitions. It reads
registers and the published queue; it writes only the requested snapshot. When run
from the proposal commit, the recorded method revision changes but input hashes and
inventory remain identical unless the underlying data changed.
