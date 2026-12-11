# Frozen Artibonite infrastructure pilot

[Close-out and interpretation](../2026-12-11-pilot-closeout.md) · [data contract](../../../data-model/infrastructure-exposure.md).

- `pilot.json`: normalized WB RP25 department result; 12 separate quantity groups and 18 electrical record observations. Scoring held, runtime inactive.
- `source-selections.csv`: source/context decisions and deferred EDH replacement need; not executable BIND rows.
- `power-wb.json`, `ground-assets-wb.json`: archived RP25/RP100 observations and input hashes.
- `rp100-comparison.json`: matched-model diagnostics; not a comparison of RP20 and RP25 defaults.
- `google-history.json`: supporting 1999–2020 wetness, with threshold and coverage limits.
- `electrical-inventory.json`, `electrical-wb25.json`, `electrical-verification.json`: source audit, exact record results and checks.
- `electrical-review.json`, `official-generation-candidates.json`, `official-source-acquisition.json`: identity findings, unmatched official leads and source receipts. No new locations or capacities adopted.
- `provenance.json`: original audit hashes and path-normalized archive hashes. Local-cache tokens are not supplied downloads; source geometry and rasters remain external inputs. Archive hashes are distinct from original receipt hashes where paths were normalized.

Validate with `python3 priority/infrastructure/verify_pilot.py` from repository root. This verifies packet consistency against archived audit outputs; it does not rerun the source raster overlays.

OpenStreetMap source data are © OpenStreetMap contributors (ODbL); Geofabrik distributes the dated bulk extract. Other dataset licences remain with their producers. Repository licensing does not relicense external data.
