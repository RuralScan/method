# IPC geometry follow-up audit

Read [findings](../2026-12-02-ipc-geometry-followup.md). Original acquisition, approved class decision and provider geometry remain unchanged. `inspection.json` is a diagnostic table and geometry review queue, not a scored map or runtime binding.

- `contract.json` pins the original GeoJSON, period, boundary, previous workbook reconciliation and approved class decision.
- `analyze.py` groups repeated representations by area ID, checks consistent metadata, retains native fields/flags and reads the approved crosswalk. It compares two repair methods for invalid polygons, measures original-valid and candidate-repaired coverage, lists every positive-area polygon overlap and tests marker containment. Point markers never become footprints; repairs are not adopted; spatial scores remain null.
- `inspection.json` contains thirty area records, two repair diagnostics, complete overlap-pair lists and thirteen marker checks. Areas in EPSG:6933 follow WGS84 overlay; small numerical area residuals are retained, not treated as source errors.
- `manifest.json` pins local audit artifacts; `archive-receipt.json` records a private reproduction bundle outside Git.

Extract the original GeoJSON from the [earlier acquisition archive](../ipc-enssan-audit-20261127/README.md), then run from the method repository root:

```sh
uv run --with shapely==2.1.2 --with pyproj==3.7.2 python priority/research/ipc-geometry-audit-20261202/analyze.py /path/to/ipc_haiti_202610.geojson /tmp/ipc-geometry-replay.json
cmp priority/research/ipc-geometry-audit-20261202/inspection.json /tmp/ipc-geometry-replay.json
python3 priority/research/ipc-geometry-audit-20261202/verify_audit.py
```

Full replay uses GEOS 3.13.1 (recorded in output). Different geometry-library versions can change binary geometry hashes; retain that as a version change rather than loosening source checks. The offline verifier checks file identities, period/class/flag handling, deduplication, pair-union bounds and unreleased status; it does not re-read original geometry.

**IPC, analysis released 28 October 2026, acquired 27 November 2026, CC BY-NC-SA 3.0 IGO.** [Official analysis](https://www.ipcinfo.org/ipc-country-analysis/details-map/en/c/1165467/?iso3=HTI); [conditions](https://www.ipcinfo.org/ipcinfo-website/privacy-policy/). Derived diagnostics retain source terms, not the repository's code licence. No IPC endorsement is implied. Private bundle retained under sibling `ipc-geometry-20261202`; no new external upload or remote team-access verification.
