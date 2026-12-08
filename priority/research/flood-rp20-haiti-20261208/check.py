"""Inspect four local JRC v2.1.2 tile files. Usage: python check.py TILE_DIRECTORY"""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
import rasterio
from rasterio.windows import Window

FILES = {
    "depth": "RP20/ID57_N20_W80_RP20_depth.tif",
    "category": "RP20/ID57_N20_W80_RP20_depth_reclass.tif",
    "water": "Permanent_WaterBodies/ID57_N20_W80_permanent_water.tif",
    "spurious": "Spurious_Depths/ID57_N20_W80_spurious_depth_areas.tif",
}
WINDOW = Window(8830, 823, 252, 228)
root = Path(sys.argv[1])
report = {"source": "https://jeodpp.jrc.ec.europa.eu/ftp/jrc-opendata/CEMS-GLOFAS/flood_hazard/",
          "window_col_row_width_height": [8830, 823, 252, 228], "files": {}}
arrays = {}
grids = set()
for key, name in FILES.items():
    path = root / Path(name).name
    with rasterio.open(path) as dataset:
        arrays[key] = dataset.read(1, window=WINDOW)
        grids.add((dataset.crs, dataset.transform, dataset.shape))
        report["files"][key] = {"path": name, "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                                "nodata": dataset.nodata}
        report["bounds_wgs84"] = list(dataset.window_bounds(WINDOW))
assert len(grids) == 1 and dataset.crs.to_epsg() == 4326
depth, category = arrays["depth"], arrays["category"]
water, spurious = arrays["water"], arrays["spurious"]
report["window_cells"] = int(category.size)
report["water_flags"] = int((water != report["files"]["water"]["nodata"]).sum())
report["spurious_flags"] = int((spurious != report["files"]["spurious"]["nodata"]).sum())
report["depth_category_nodata_agree"] = bool(np.array_equal(
    depth == report["files"]["depth"]["nodata"], category == report["files"]["category"]["nodata"]))
report["category_summary"] = {}
for code in np.unique(category):
    selected = category == code
    valid_depths = depth[selected & (depth != report["files"]["depth"]["nodata"])]
    unflagged = selected & (water == report["files"]["water"]["nodata"]) & (spurious == report["files"]["spurious"]["nodata"])
    report["category_summary"][int(code)] = {
        "all_cells": int(selected.sum()), "without_auxiliary_flags": int(unflagged.sum()),
        "valid_depth_range_m": [round(float(valid_depths.min()), 6), round(float(valid_depths.max()), 6)]
        if valid_depths.size else None,
    }
print(json.dumps(report, indent=2))
