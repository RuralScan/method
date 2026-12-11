# Infrastructure pilot data contract

Version 1.0.0, 11 December 2026. [JSON Schema](infrastructure-exposure.schema.json) · [Artibonite instance](../priority/infrastructure/artibonite-pilot-20261211/pilot.json) · [pilot close-out](../priority/infrastructure/2026-12-11-pilot-closeout.md).

This additive **run-output contract** captures the completed descriptive pilot. It does not alter frozen T0–T7 columns, promote candidates into an executable BIND release, or activate optional scoring. Method owns these definitions; runtime adoption remains separate. Future executable use needs its own accepted input bindings and implementation checks.

## Relationship to the existing model

| Existing table | Responsibility | Pilot representation |
|---|---|---|
| T1 | Dataset edition, coverage, support, unit, licence and limitations | `hazard`, archived source metadata and input hashes; source selection is recorded separately from data completeness |
| T7 | Country/region and run footprint | `scope.country`, `scope.area`, boundary hash and `geometry_scope`; department diagnostics cannot be presented as opportunity-footprint results |
| BIND | Context-specific source selection | [Pilot selection ledger](../priority/infrastructure/artibonite-pilot-20261211/source-selections.csv): JRC RP20 global, World Bank RP25 Haiti; Google supporting only. Ledger is not an executable BIND table |
| T5 / M3 | Descriptive opportunity-space context | `summaries` preserves asset type, quantity and native unit. This pilot has no M1 mask and remains a department diagnostic |
| M4 | Optional priority after accepted eligibility and aggregation | `priority.enabled=false`, `status=held`, null score; no extra T5 priority or classification is silently generated |
| T3 / M2b / T6 | Investment risk and intervention response | No conversion of existing infrastructure overlap into NbS vulnerability, avoided damage or protection benefit |

## Output semantics

`run_id`, `contract_version`, source edition, return period, resolution, input hashes and declared footprint identify the result. Inventory age differs from survey date. Raw source terms stay in archived audits; the normalized packet makes current interpretations explicit.

Each summary has an asset type, reporting group and unit. Line routes use kilometres. Buildings, schools, health types and electrical assets use mapped records, not verified unique institutions. Separate inventories and nested site/component records must not be summed. `positive_with_blank_quantity` is a subset of positive records, not an additional population. For lines it is null because the geometry is partitioned by length, not counted as mixed records.

Electrical records retain stable source IDs, geometry type, parent/child IDs, record-level flags and review status. The distinction between `site`, `component_or_generator_record` and `held_identity_record` prevents parent plants and their generators/transformers being added as independent facilities. Parentage means mapped containment unless independently confirmed. A probable official-name match does not replace geometry or clear operational/capacity flags.

Points use containing-cell depth; polygons use positive-area intersection and retain maximum positive depth plus area by class. Edge contact is excluded. All positive values count as overlap; display intervals are lower-inclusive 0.09–<1 m, 1–<3 m and ≥3 m. Positive values below 0.09 m remain separately labelled. These display intervals are not the upper-inclusive priority-classification contract and do not assign priority scores.

Blank overlap, valid zero and positive depth are separate booleans. A feature can have positive and blank overlap simultaneously. Blank means no published positive depth with physical coverage interpretation unresolved; it is neither confirmed dry nor proof of missing modelling. Missing/corrupt input or absent inventory is a different unassessed state and must not be encoded as a blank-only observation. This frozen successful-run edition does not accept failed-input results.

`depth_m` is null if no valid depth observation applies. No record in this pilot encounters a valid zero. `confirmed_dry_quantity` and `assessed_domain_exposure_pct` remain null. The schema prohibits a numeric priority score in this edition; completeness, assessed-domain denominator and aggregation remain unresolved. Enabling scoring requires a new accepted contract version, not filling these nulls.

## Verification and reproducibility

Run `python3 priority/infrastructure/verify_pilot.py` with `jsonschema` installed. It validates the schema and source archive hashes, checks all 18 electrical IDs and original flags, reconciles source-derived counts/line lengths and prevents held records or parent components being silently promoted. Checks include rejected numeric-score and invalid-band examples.

Archived diagnostics retain source URLs and hashes, with workstation paths replaced by explicit `local-cache/` or `local-audit/` tokens. These tokens are provenance references, not downloadable files. Large source geometry/raster caches are not bundled; this packet permits offline verification of the reported results, not a claim that full geospatial rerun inputs or a deployed runtime are included. Producer licences still apply.
