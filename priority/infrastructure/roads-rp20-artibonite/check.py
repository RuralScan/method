"""Replay with Python, GDAL ogr2ogr, numpy, rasterio, pyproj and shapely.

Usage: python check.py ROAD_MEMBER_DIRECTORY FLOOD_TIFF_DIRECTORY
"""
import hashlib
import json
import math
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
import rasterio
from pyproj import Geod
from rasterio.windows import Window
from shapely.geometry import box, shape

HERE = Path(__file__).resolve().parent
ROADS, FLOOD = map(Path, sys.argv[1:])
road_files = json.loads((HERE.parent / "roads-haiti-audit-20261127/acquisition.json").read_text())
flood_files = json.loads((HERE.parents[1] / "research/flood-rp20-haiti-20261208/inspection.json").read_text())
window = Window(*flood_files["window_col_row_width_height"])
bounds = flood_files["bounds_wgs84"]


def verify(path, expected):
    with path.open("rb") as stream:
        if hashlib.file_digest(stream, "sha256").hexdigest() != expected:
            raise ValueError(f"Unexpected source revision: {path}")


for name, entry in road_files["members"].items():
    verify(ROADS / name, entry["sha256"])
arrays = {}
grids = set()
for key in ("depth", "water", "spurious"):
    entry = flood_files["files"][key]
    path = FLOOD / Path(entry["path"]).name
    verify(path, entry["sha256"])
    with rasterio.open(path) as ds:
        grids.add((ds.crs, ds.transform, ds.shape))
        grid = ds.window_transform(window)
        arrays[key] = ds.read(1, window=window)
        assert list(ds.window_bounds(window)) == bounds
assert len(grids) == 1
depth = arrays["depth"]
bands = np.full(depth.shape, "unassessed", dtype=object)
# The pinned window has no explicit dry value. Auxiliary nodata means flag absent.
usable = ((arrays["water"] == flood_files["files"]["water"]["nodata"]) &
          (arrays["spurious"] == flood_files["files"]["spurious"]["nodata"]))
bands[usable & (depth >= 0.09) & (depth < 1)] = "low"
bands[usable & (depth >= 1) & (depth < 3)] = "medium"
bands[usable & (depth >= 3)] = "high"

features = json.loads(subprocess.check_output([
    "ogr2ogr", "-f", "GeoJSON", "-lco", "COORDINATE_PRECISION=15",
    "-spat", *map(str, bounds), "-select", "osm_id,fclass,bridge,tunnel",
    "/vsistdout/", str(ROADS / "gis_osm_roads_free_1.shp"),
]))["features"]
geod = Geod(ellps="WGS84")
extent = box(*bounds)


def lines(geom):
    if geom.geom_type == "LineString" and not geom.is_empty:
        yield geom
    elif hasattr(geom, "geoms"):
        for item in geom.geoms:
            yield from lines(item)


def breaks(a, b):
    """Fractional distances to grid lines strictly inside a segment."""
    for edge in range(math.floor(min(a, b)) + 1, math.ceil(max(a, b))):
        yield (edge - a) / (b - a)


def segments(line):
    for start, end in zip(line.coords, list(line.coords)[1:]):
        x, y = start[:2]
        dx, dy = end[0] - x, end[1] - y
        c, r = ~grid * (x, y)
        c2, r2 = ~grid * end[:2]
        cuts = sorted({0.0, 1.0, *breaks(c, c2), *breaks(r, r2)})
        for a, b in zip(cuts, cuts[1:]):
            m = (a + b) / 2
            # Half-open cells; clamp outer extent for a line on the window edge.
            col = min(int(window.width) - 1, max(0, math.floor(c + (c2 - c) * m)))
            row = min(int(window.height) - 1, max(0, math.floor(r + (r2 - r) * m)))
            metres = geod.inv(x + a * dx, y + a * dy, x + b * dx, y + b * dy)[2]
            yield bands[row, col], metres / 1000


total, crossing = Counter(), Counter()
by_type = defaultdict(Counter)
unsplit_km = 0
ids = set()
for feature in features:
    props = feature["properties"]
    parts = list(lines(shape(feature["geometry"]).intersection(extent)))
    if not parts:
        continue
    assert props["osm_id"] not in ids
    ids.add(props["osm_id"])
    for line in parts:
        unsplit_km += geod.geometry_length(line) / 1000
        for band, km in segments(line):
            total[band] += km
            by_type[props["fclass"]][band] += km
            if props["bridge"] == "T" or props["tunnel"] == "T":
                crossing[band] += km

assert abs(unsplit_km - sum(total.values())) < 0.001
def rounded(values):
    return {k: round(values[k], 6) for k in ("low", "medium", "high", "unassessed")}

print(json.dumps({
    "osm_features_with_window_linework": len(ids), "mapped_km": round(unsplit_km, 6),
    "km": rounded(total), "bridge_or_tunnel_tagged_km_included": rounded(crossing),
    "by_osm_fclass_km": {k: rounded(v) for k, v in sorted(by_type.items())},
}, indent=2))
