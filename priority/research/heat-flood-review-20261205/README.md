# Heat/flood source inspection, 5 December 2026

[Main alignment report](../2026-12-05-heat-flood-runtime-alignment.md) and [heat proposal](../2026-12-05-heat-frequency-classes.md) contain the interpretation. `inspection.json` pins the inspected runtime revision, source-code SHA-256 hashes and downloaded public-source byte hashes/locators. Public documents remain accessible through the recorded publisher URLs; no PDF or raster is redistributed in this repository. These research records are not accepted SRC/EV units, BIND rows or runtime rules.

Runtime was inspected with `git show 78172833abdc80df8f044e5211fa10747ee47669:<path>` in a read-only clone of `RuralScan/runtime`. The World Bank heat table (PDF page 32, Table 2.9) and UNDP annex (PDF page 25) were rendered and visually inspected. The transparent CEMS legend was inspected on white. Their original downloaded bytes are identified in the JSON; a later changed publisher download must not silently replace that evidence.

A small synthetic check of the runtime's heat expression demonstrates the completeness issue; it is not a Haiti raster test:

```python
import numpy as np
import xarray as xr
x = xr.DataArray(
    [36., np.nan, 35., np.nan], dims="time",
    coords={"time": np.array([
        "1991-01-01", "1991-01-02", "1992-01-01", "1992-01-02"
    ], dtype="datetime64[D]")},
)
y = (x > 35).groupby("time.year").sum("time").mean("year")
y = y.where(x.notnull().any("time"))
assert float(y) == 0.5
```

Observed result: 0.5 days/year despite only two valid observations and an incomplete two-year calendar. This could fall in the proposed lowest class if completeness were not checked. It proves the expression lacks a completeness gate; it does not prove that actual CHIRTS data are incomplete. The exact 35°C observation correctly does not exceed the strict threshold.

Validation: existing classification consistency checks, 17 context-rule tests, local-link resolution for edited indexes/new reports, and `git diff --check` passed. Existing analytical CSV/JSON and runtime files are unchanged.
