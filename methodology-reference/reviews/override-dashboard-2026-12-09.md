# Dashboard override reconciliation — 9 December 2026

## Scope and inspected revisions

The request was to make the four pending climate/mangrove proposals easy to find and inspect inside the dashboard, rather than relying on GitHub explanations. This change presents existing authored rules; it neither extracts new findings nor accepts relationships.

- Method base: `6d0ed36b0f6b5ddb21cb1f126b55daf58448e48d`.
- Publication base: `aa28145` (merged version-history menu).
- Prior evidence operating pin: `e1af63844d03393ea407841e351cd06582e99bd5`, the merge of evidence PR 121.
- Inspected current evidence main and new operating pin: `75fa9d71a5746e6d8e3652c4dcb7e7e35b702175`.
- Evidence PR 121 and method PR 130 both verified merged. These are representation/evaluation changes, not scientific acceptance.

The override directory is byte-identical between the prior operating pin and the inspected current evidence revision. CSV and typed candidate JSON remain authoritative and untouched. The older producer `OVR_t4_overrides` projection is not imported as a second rule store or treated as an acceptance receipt. Current typed scopes are displayed exactly; support for multiple declared practices remains, without extending these candidates to additional practices.

## Gaps found and changes

1. The Overrides view existed but was buried under Evidence. A direct dashboard tool link now opens it. Its independently loaded snapshot was hidden by the bulk evidence-loading guard; it now remains usable when that unrelated download is loading or fails.
2. Core content was collapsed. The view now opens with four rule summaries and shows source relationships, mechanisms, analyst choices, exact continuous equations, exclusions and remaining approval requirements. Optional evidence/binding detail remains expandable in the same page.
3. Existing curves did not state the exact equations. The renderer now prints the declared logistic/log-logistic 20/80 functions and nested minimum, using the candidate's inputs and anchors. Curves still come from the pinned official evaluator; the browser does not evaluate analytical rules.
4. Candidate admission wording was stale: Berdugo still names an admission pull request as pending. The candidate remains immutable, while the displayed status is joined to the newer source and evidence registers by exact source ID. Six climate source IDs are registered, all extraction pending, with no source-linked EV units. The mangrove source ID has no matching SRC or EV record. Neither absence nor registration is presented as a scientific vote.
5. The view previously asserted runtime implementation was absent. It now states the narrower supported fact: reference evaluation is implemented, relationship approval is pending, activation is false, and production integration is not established by these candidate records.
6. Practice pages buried their override links inside historical background. Relevant practice and method pages now carry a visible route to the dashboard catalogue, generated from declared candidate scope.

The renderer and snapshot URLs share a version query so an older cached v1 renderer is not paired with the new v2 review snapshot.

## Scientific boundaries retained

FMNR/ANR retains its own aridity function and independent dry-limit screen alongside the cold combination. Retention-only parklands do not inherit recruitment constraints. Temperature-only derivation, missing values, strict-screen equality, conditional water pathways, mixed climate periods, host and legal exclusions remain explicit.

Mangrove native score, source estimated hectares and whole/partial-unit accounting remain separate. The synthetic partial-unit example still has score 0.6, no point estimate and bounds 0–100 hectares. Support polygons do not become restoration footprints; no score-weighted hectares, polygon proration or new beneficiary buffer is introduced.

All four candidates remain pending with `activate=false`. Exact variable-withdrawal lists, mapping fingerprints/dependencies, authenticated acceptance and spatial activation receipts are not supplied by these candidates. The UI states the gaps rather than inferring replacements or approval. Mangrove dataset/code intake, publication/scenario provenance, geometry/topology checks and a verified loss footprint remain unresolved in the source account.

## Validation

- Six Python override tests: exact candidate bytes/hashes, updated register observations without candidate mutation, evaluator anchors/examples and activation guards.
- Eight JavaScript renderer tests: scoped selection, non-pending rejection, null versus zero, escaping, exact equation anchors, source-status separation and filter reset.
- Publication tests: 75 JavaScript and 22 Python checks.
- Full local methodology build and link/provenance/caption checks pass. Local preview retains the non-publication marker because private attribution clearance is performed in CI.
- Browser inspection: four summaries, direct workspace entry, FMNR exact curve/dry screen, mangrove partial-unit result, Berdugo status, and navigation away/back while the bulk historical dataset is deliberately unavailable.

No analytical table, candidate, source/evidence register, human decision or runtime configuration is changed.
