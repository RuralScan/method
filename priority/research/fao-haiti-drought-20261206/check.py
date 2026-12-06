"""Recheck FAO Season 1 coverage in Haiti. Run with Python, numpy, rasterio, requests, shapely."""
import hashlib
import json
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import rasterio
import requests
from rasterio.features import rasterize
from rasterio.transform import from_bounds
from shapely.geometry import shape
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
DEPARTMENTS = HERE.parents[1] / "infrastructure/facilities-haiti-audit-20261127/departments-acquisition.json"
BASE = "https://asis-esri.fao.org/image/rest/services"
YEARS = list(range(1984, 2026))


def request(url, **params):
    for attempt in range(4):
        try:
            response = requests.get(url, params=params, timeout=60)
            response.raise_for_status()
            return response
        except (requests.ConnectionError, requests.Timeout):
            if attempt == 3:
                raise
            time.sleep(2 ** attempt)


def records(service, fields):
    result = request(f"{BASE}/{service}/ImageServer/query", where="Season='Season 1'",
                     outFields=f"OBJECTID,Name,Season,Land_Type,{fields}", returnGeometry="false", f="json").json()
    return [feature["attributes"] for feature in result["features"]]


def check():
    boundary = request(json.loads(DEPARTMENTS.read_text())["url"]).json()
    features = sorted(boundary["features"], key=lambda f: f["properties"]["code_dep"])
    assert len(features) == 10
    shapes = [shape(f["geometry"]) for f in features]
    west, south, east, north = np.array(unary_union(shapes).bounds) * 120
    ticks = np.array([np.floor(west), np.floor(south), np.ceil(east), np.ceil(north)], dtype=int)
    width, height = int(ticks[2] - ticks[0]), int(ticks[3] - ticks[1])
    bounds = ticks / 120
    grid = from_bounds(*bounds, width, height)
    dep = rasterize([(geom, i) for i, geom in enumerate(shapes, 1)], (height, width), transform=grid)
    inside = dep > 0

    def export(service, record):
        response = request(f"{BASE}/{service}/ImageServer/exportImage", f="image", format="tiff",
                           bbox=",".join(map(str, bounds)), size=f"{width},{height}", bboxSR=4326,
                           imageSR=4326, pixelType="F32", compression="LZW", adjustAspectRatio="false",
                           interpolation="RSP_NearestNeighbor", renderingRule=json.dumps({"rasterFunction": "None"}),
                           mosaicRule=json.dumps({"mosaicMethod": "esriMosaicLockRaster",
                                                  "lockRasterIds": [record["OBJECTID"]]}))
        with rasterio.MemoryFile(response.content) as mem, mem.open() as ds:
            assert ds.crs.to_epsg() == 4326 and ds.transform.almost_equals(grid)
            assert (ds.height, ds.width, ds.count, ds.dtypes[0]) == (height, width, 1, "float32")
            values = ds.read(1, masked=True).filled(np.nan)
        return values

    annual = records("ASI_A", "Year")
    historic = records("HDF", "Drought_Affected_Area")
    audit = {"boundary_geometry_sha256": hashlib.sha256(unary_union(shapes).wkb).hexdigest(),
             "bounds": bounds.tolist(), "size": [width, height], "inside_cells": int(inside.sum()), "land_types": {}}
    for kind in ["Grassland", "Cropland"]:
        selected = sorted([r for r in annual if r["Land_Type"] == kind and r["Year"] in YEARS],
                          key=lambda r: r["Year"])
        assert [r["Year"] for r in selected] == YEARS
        (hdf,) = [r for r in historic if r["Land_Type"] == kind and
                  r["Drought_Affected_Area"] == "Land Affected > 30 Percent"]
        with ThreadPoolExecutor(max_workers=5) as pool:
            series = np.stack(list(pool.map(lambda r: export("ASI_A", r), selected)))
        published = export("HDF", hdf)
        valid = (series >= 0) & (series <= 100)
        complete = valid.all(axis=0) & inside
        available = (published >= 0) & (published <= 100) & inside
        counts = ((series > 30) & valid).cumsum(axis=0)
        comparison = {}
        for year in (2023, 2024, 2025):
            n = year - YEARS[0] + 1
            common = valid[:n].all(axis=0) & available
            frequency = counts[n - 1] * 100 / n
            comparison[year] = {"common_cells": int(common.sum()), "within_half_percentage_point":
                                int((common & (np.abs(frequency - published) <= 0.5)).sum())}
        event_totals, n_cells = np.unique(counts[-1][complete], return_counts=True)
        audit["land_types"][kind] = {
            "annual_record_range": [selected[0]["Name"], selected[-1]["Name"]], "annual_records": len(selected),
            "hdf_record": hdf["Name"], "complete_annual_cells": int(complete.sum()),
            "hdf_valid_cells": int(available.sum()), "hdf_flags_inside": {
                code: int((inside & (published == code)).sum()) for code in (252, 253, 254)},
            "comparison_to_integer_hdf": comparison,
            "event_counts_on_complete_cells": {int(k): int(v) for k, v in zip(event_totals, n_cells)},
            "departments": {f["properties"]["nom2_dep"]: {
                "inside": int((dep == i).sum()), "complete": int(((dep == i) & complete).sum())}
                for i, f in enumerate(features, 1)}}
    return audit


if __name__ == "__main__":
    Path(sys.argv[1]).write_text(json.dumps(check(), indent=2, ensure_ascii=False) + "\n")
