# Haiti poverty binding audit

Read [findings and limitations](../2026-12-02-poverty-haiti-binding.md). This is a reproducible technical diagnostic, not an accepted runtime binding. World Bank GSAP source values and geometry are attributed to the World Bank under the catalogue's CC BY 4.0 terms; no endorsement is implied.

`contract.json` pins original workbook, spatial ZIP, LSIB boundary and existing review configuration. `inspection.json` retains all ten Haiti rows, exact geometry identities, provisional classes and area accounting. `probe.py` reads the existing context resolver and preview helper rather than defining analytical thresholds. It fails on altered inputs, unexpected CRS, invalid geometry, missing rates or an incomplete/non-unique join. Overlay operations use native WGS84 geometry; resulting areas are measured in EPSG:6933. Projecting vertices before overlay produced a topology error, so no silent repair or snapping is applied. Separate projected polygon boundaries can differ by a few square metres after intersection; the sum-minus-union residual is retained as a numerical diagnostic, not evidence of duplicate departments.

The archive has no `.cpg`; unrelated countries contain names that fail UTF-8 decoding. The probe scans only the ASCII `code` field globally, then decodes Haiti records, which succeed unchanged. It neither guesses a global character encoding nor uses names for joining. Only the shape geometry/attributes are used from the 2023 package.

From the method repository root:

```sh
uv run --with openpyxl==3.1.5 --with pyshp==2.3.1 --with shapely==2.1.2 --with pyproj==3.7.2 python priority/research/poverty-haiti-audit-20261202/probe.py /path/to/GSAP_AM26.xlsx /path/to/GSAP_AM26_2023.ZIP /tmp/poverty-haiti-recheck.json
cmp priority/research/poverty-haiti-audit-20261202/inspection.json /tmp/poverty-haiti-recheck.json
python3 priority/research/poverty-haiti-audit-20261202/verify_audit.py
```

Acquire the exact files from URLs in `contract.json`; replacements with different hashes require a new inspection. The workbook is also retained in the [earlier calibration archive](../2026-11-25-poverty-context-calibration.md#reproduction). Original spatial ZIP and a local review bundle are retained outside Git in the sibling `poverty-haiti-20261202` scratch directory. `archive-receipt.json` identifies the bundle and its original-byte contents. No new external upload or remote team-access verification is claimed.

`verify_audit.py` checks pinned audit files, current configuration identity and record-level reconciliation offline; the full probe additionally re-reads original workbook and geometry. No global shapefile or source workbook is committed to Git.
