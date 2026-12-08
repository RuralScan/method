"""Replay Haiti hot-day classification against pinned CHIRTS-ERA5 Zarr v3."""
import json
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import requests
import shapely
import zstandard
from shapely.geometry import shape

HERE = Path(__file__).resolve().parent
REV = "ce9fbfbeb3fb45e61ba9f2e60fa284b39b4266e8"
ROOT = f"https://huggingface.co/datasets/aaguilar90/chirts-era5-daily/resolve/{REV}/chirts-era5-daily.zarr"
BOUNDARY = HERE.parent / "haiti-diagnostic-inputs-20261126/boundary.json"


def read(key):
    for attempt in range(4):
        try:
            response = requests.get(f"{ROOT}/{key}", timeout=45)
            response.raise_for_status()
            return response.content
        except requests.RequestException:
            if attempt == 3:
                raise
            time.sleep(2 ** attempt)


def unpack(key, dtype):
    return np.frombuffer(zstandard.ZstdDecompressor().decompress(read(key)), dtype=dtype)


def check():
    meta = json.loads(read("Tmax/zarr.json"))
    attrs = meta["attributes"]
    assert meta["dimension_names"] == ["time", "lat", "lon"] and meta["data_type"] == "int16"
    assert (attrs["units"], attrs["scale_factor"], attrs["add_offset"], attrs["_FillValue"]) == ("degC", 0.1, 0.0, -32768)
    nt, ny, nx = meta["chunk_grid"]["configuration"]["chunk_shape"]
    time_meta = json.loads(read("time/zarr.json"))
    assert time_meta["attributes"]["units"] == "days since 1980-01-01"
    offsets = unpack("time/c/0", "<i4")
    dates = np.datetime64("1980-01-01") + offsets.astype("timedelta64[D]")
    # The complete baseline falls within the first coordinate chunk in this release.
    baseline = np.flatnonzero((dates >= np.datetime64("1991-01-01")) & (dates < np.datetime64("2021-01-01")))
    expected = np.arange("1991-01-01", "2021-01-01", dtype="datetime64[D]")
    assert np.array_equal(dates[baseline], expected)
    lat, lon = unpack("lat/c/0", "<f8"), unpack("lon/c/0", "<f8")
    features = json.loads(BOUNDARY.read_text())["features"]
    country = shapely.union_all([shape(f["geometry"]) for f in features])
    west, south, east, north = country.bounds
    yy, xx = np.meshgrid(np.where((lat >= south) & (lat <= north))[0],
                         np.where((lon >= west) & (lon <= east))[0], indexing="ij")
    inside = shapely.contains_xy(country, lon[xx], lat[yy])
    y, x = yy[inside], xx[inside]
    valid = np.zeros(len(y), dtype=int)
    hot = np.zeros(len(y), dtype=int)
    years = np.unique(np.datetime_as_string(expected, unit="Y"))
    assert len(years) == 30
    for by, bx in sorted(set(zip(y // ny, x // nx))):
        mask = (y // ny == by) & (x // nx == bx)
        rows, cols = y[mask] % ny, x[mask] % nx

        def count_chunk(t):
            selected = baseline[baseline // nt == t] % nt
            cube = unpack(f"Tmax/c/{t}/{by}/{bx}", "<i2").reshape(nt, ny, nx)
            values = cube[selected[:, None], rows, cols]
            return (values != attrs["_FillValue"]).sum(axis=0), (values > 350).sum(axis=0)

        with ThreadPoolExecutor(max_workers=5) as pool:
            for good_days, hot_days in pool.map(count_chunk, np.unique(baseline // nt)):
                valid[mask] += good_days
                hot[mask] += hot_days
    complete = valid == expected.size
    h = hot[complete] / len(years)
    return {"dataset_revision": REV, "period": ["1991-01-01", "2020-12-31"],
            "expected_dates": int(expected.size), "grid_centres_inside": len(y), "complete_cells": int(complete.sum()),
            "class_counts": {"none": int((h == 0).sum()), "low": int(((h > 0) & (h < 14)).sum()),
                             "medium": int(((h >= 14) & (h < 28)).sum()), "high": int((h >= 28).sum()),
                             "unassessed": int((~complete).sum())},
            "range_days_per_year": [float(h.min()), float(h.max())] if h.size else None}


if __name__ == "__main__":
    print(json.dumps(check(), indent=2))
