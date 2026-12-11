# Critical-infrastructure pilot close-out

**11 December 2026 — closed for pilot scoping at Pete's instruction.** Further EDH inventory pursuit and field/asset verification are deferred. Preserve gaps for interpretation and future feasibility; they are not a reason to expand this pilot. The frozen [pilot packet](artibonite-pilot-20261211/pilot.json), [data contract](../../data-model/infrastructure-exposure.md) and archived audits carry the work forward.

## What was completed

- Inspected Haiti road, building, school, health and power inventories, including geometry, identity and completeness limitations. Earlier dated audit reports remain intact.
- Expanded flood diagnostics to the whole Artibonite department; checked World Bank RP25/RP100 ground assets and mapped line routes, matched World Bank/JRC RP100 footprints, and Google historical wetness as supporting evidence.
- Adopted JRC RP20 globally and World Bank RP25 in Haiti, clearly labelled. Google history is supporting evidence only. This source-role decision does not approve an executable binding or an additional priority weight.
- Corrected blanket “missing/unassessed” interpretations of World Bank blank cells: no published positive depth, with physical coverage meaning unresolved. Producer clarification is pending; the pilot does not assume dry ground.
- Acquired dated OSM bulk electrical inventory; checked all 18 Artibonite records against WB RP25, retained sites/components/held identity separately, and reviewed public authoritative identity/coverage evidence.
- Shared results and presentation requirements with the visual-method owner. That workstream owns wireframe implementation and deployment; no UI edits belong to this close-out.

## Artibonite results, World Bank 25-year

Table: Mapped department diagnostics, without an opportunity-space or rural mask.

| Inventory | Mapped quantity | Positive-depth overlap |
|---|---:|---:|
| Power routes | 6.556 km | 3.583 km |
| Building footprints | 640,168 records | 184,345 records |
| Schools | 634 records | 276 records |
| Hospitals | 203 records | 51 records |
| Clinics | 12 records | 3 records |
| Doctors | 18 records | 12 records |
| Substation sites | 5 records | 4 records |
| Plant sites | 2 records | 1 record |
| Generators, excluding held solar-thermal record | 7 records | 2 records |
| Transformer component | 1 record | 1 record |
| Pole-mounted transformer components | 2 records | 1 record |
| Held solar-thermal record, excluded from electricity totals | 1 record | 1 record |

These are mapped records and route kilometres, not independent verified facilities, capacity or customers. An exposed transformer sits inside the exposed plant. Buildings and facility records are different overlapping inventory views. Never sum these rows into one infrastructure total. Source-derived precision, depth partitions and all flags live in the packet.

Eight electrical records fall entirely in blank cells; one exposed substation footprint is partly blank. None intersects valid zero-depth cells. No confirmed-dry count or assessed wet-and-dry exposure percentage is supported. Flood depth at ground level near a pole, indoor building or underground site does not establish equipment inundation, damage or outage.

## Identity and coverage review

Drouet plant identity is corroborated by the official sector plan; Degence is a probable Deluge-Lanzac association, not a confirmed alias. Approximate-position, underground/indoor, conflicting-tag and current-operation flags remain. Sky Light Gas remains an unresolved substation identity; its original diagnostic record is preserved, not accepted into a verified-site denominator. Solar-thermal identity stays held out of electricity totals.

Found April 2018 EDH/CNIGS regional map, November 2022 EDH national map reproduced in the 2026 sector plan, and ANARSE-reported existing generation entries. Published thermal coordinates are rounded to roughly kilometre increments; hydro entries to roughly 100 m. Gonaives, Marchand and Saint-Marc generation entries remain unmatched. No complete surveyed EDH GIS inventory was obtained. This does not claim none exists. The ANARSE geoportal announcement of 7 December 2026 says outputs are under technical review before publication. Acquisition is deferred for this pilot.

[2026 sector-plan announcement](https://anarse.gouv.ht/publication-du-plan-de-developpement-du-secteur-electrique-en-haiti/) · [2018 map](https://anarse.gouv.ht/wp-content/uploads/2018/05/Reseaux_artibonite.pdf) · [Geoportal announcement](https://anarse.gouv.ht/haiti-energy-project-six-livrables-techniques-pour-appuyer-la-planification-et-la-regulation-du-secteur-energetique/). Source download hashes and page locators accompany the [review records](artibonite-pilot-20261211/electrical-review.json) and [official candidates](artibonite-pilot-20261211/official-generation-candidates.json).

## Integration and handoff

The [output contract](../../data-model/infrastructure-exposure.md) links the pilot to T1/T7/BIND source/context responsibilities, M3 descriptors and M4's optional priority gates. T0–T7 columns and historical seed tables are unchanged. No classification, denominator, capacity weight, runtime binding or live hotspot score is activated by this close-out.

**Diego — runtime:** the packet provides source-selected scenario, native units, geometry semantics, record hierarchy, uncertainty flags, hashes and verified outputs. Keep department diagnostics distinct from actual opportunity intersections; preserve blank and missing-input distinctions. Reuse when implementing the pilot, without silently treating this archive as an executable release or assigning scores to held values.

**Brayden — hazard interpretation:** retain source/event labels, native depth, footprint interpretation hold and separate investment-risk lens. WB RP25 and global JRC RP20 are different events. Matched RP100 and Google history checks are sensitivity/supporting evidence, not substitutes or extra priorities.

**Visual method:** show routes, sites and components separately with uncertainty accessible. Artibonite results must not populate the Sierra Leone illustrative footprint. Optional infrastructure priority remains visible but unscored until its accepted coverage/denominator/aggregation conditions are met.

No further research is requested by this handoff. Reopen acquisition or methodological development only if required for a later delivery or explicitly requested. Pilot closure does not mean scientific uncertainties are resolved.
