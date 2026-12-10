# Mapped transport routes in the Artibonite river-flood window

The approved 20-year river flood intersects **141.39 km** of mapped roads, tracks and paths in the existing Artibonite valley test window. Of 1,461.04 mapped km, 1,319.65 km have unresolved exposure. No cell in this window establishes assessed dry land, so a percentage of assessed road length would be misleading. These aggregates apply to this window and the pinned inventory.

| Modelled ground-level river depth | Mapped line km |
|---|---:|
| Low, 0.09 to below 1 m | 108.43 |
| Medium, 1 to below 3 m | 30.83 |
| High, 3 m or more | 2.13 |
| Unassessed | 1,319.65 |

The linework includes 4,009 OpenStreetMap features with positive length in the window. Tracks alone contribute 54.34 km of confirmed overlap. The [class breakdown](results.json) retains paths and motor-road classes for separate interpretation. About 1.00 km of mapped overlap carries a bridge or tunnel tag. Flood depth at ground level cannot establish deck inundation, road closure, isolation or the benefit of an intervention.

**Inputs.** The [pinned Geofabrik Haiti and Dominican Republic extract](../roads-haiti-audit-20261127/acquisition.json) supplies the linework (© OpenStreetMap contributors, ODbL). The [JRC tile inspection](../../research/flood-rp20-haiti-20261208/inspection.json) defines the 252 × 228 native-cell window and input hashes. Use raw depth and the permanent-water and spurious-depth flags. Missing or unresolved depths and flagged cells contribute to unassessed length. Both datasets describe modelled or mapped conditions and require local verification.

**Replay.** Run `python check.py ROAD_MEMBER_DIRECTORY FLOOD_TIFF_DIRECTORY` with GDAL's ogr2ogr on the path and Python packages rasterio, numpy, shapely and pyproj. The script verifies the archived file hashes, clips linework to the window, splits it at native raster boundaries and measures WGS84 geodesic lengths. Split lengths reconcile with independently measured clipped totals within one metre. A second check polygonised each exposed depth band and intersected the original lines with those polygons. All three exposed lengths agreed within one metre. [Review and reporting conventions](../2026-12-10-flood-infrastructure-review.md)
