"""Inspect Earth Engine's RP20 bands on the exact Haiti window in inspection.json."""
import json
from pathlib import Path

import ee

ee.Initialize()
bounds = json.loads(Path(__file__).with_name("inspection.json").read_text())["bounds_wgs84"]
region = ee.Geometry.Rectangle(bounds, geodesic=False)
collection = ee.ImageCollection("JRC/CEMS_GLOFAS/FloodHazard/v2_1").filterBounds(region)
print("Tiles", collection.aggregate_array("system:index").getInfo())
image = collection.mosaic()
projection = ee.Image(collection.first()).select("RP20_depth").projection().getInfo()
options = dict(geometry=region, crs=projection["crs"], crsTransform=projection["transform"], maxPixels=200000)
depth = image.select("RP20_depth")
category = image.select("RP20_depth_category")
water = image.select("permanent_water_class")
spurious = image.select("spurious_depth_category")

def histogram(layer):
    return layer.reduceRegion(ee.Reducer.frequencyHistogram().unweighted(), **options).getInfo()

print("Native categories and flags", histogram(category.addBands(water).addBands(spurious)))
print("Depth range by native category", depth.addBands(category).reduceRegion(
    ee.Reducer.minMax().group(1, "code"), **options).getInfo())
# These two auxiliary layers mark flagged areas. Preserve the native depth mask.
clean = depth.updateMask(water.unmask(0).eq(0)).updateMask(spurious.unmask(0).eq(0))
classes = clean.gte(1).add(clean.gte(3)).add(1).updateMask(clean.gte(0.09))
print("Positive depth classes", histogram(classes))
