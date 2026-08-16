import pandas as pd
import geopandas as gpd
from shapely.geometry import Point
from pathlib import Path

# ============================================================
# LAGOS FLOOD IMPACT PROTOTYPE
# CSV -> GeoJSON
# ============================================================

# Change this ONLY if your CSV has a different filename
INPUT_FILE = "lagos_production_flood_data.csv"

OUTPUT_FILE = "lagos_flood_prototype.geojson"


# ------------------------------------------------------------
# 1. Load data
# ------------------------------------------------------------

print("Loading flood dataset...")

df = pd.read_csv(INPUT_FILE)

print(f"Loaded {len(df):,} records.")
print("\nColumns found:")
print(df.columns.tolist())


# ------------------------------------------------------------
# 2. Check required spatial columns
# ------------------------------------------------------------

required_columns = ["Latitude", "Longitude"]

missing = [
    column for column in required_columns
    if column not in df.columns
]

if missing:
    raise ValueError(
        f"Missing required columns: {missing}"
    )


# ------------------------------------------------------------
# 3. Detect flood prediction column
# ------------------------------------------------------------

possible_depth_columns = [
    "Predicted_Depth_M",
    "Flood_Depth_M"
]

depth_column = None

for column in possible_depth_columns:
    if column in df.columns:
        depth_column = column
        break

if depth_column is None:
    raise ValueError(
        "Could not find Predicted_Depth_M or Flood_Depth_M."
    )

print(f"\nUsing flood-depth field: {depth_column}")


# ------------------------------------------------------------
# 4. Create geometry
# ------------------------------------------------------------

geometry = [
    Point(lon, lat)
    for lon, lat in zip(
        df["Longitude"],
        df["Latitude"]
    )
]


# ------------------------------------------------------------
# 5. Convert to GeoDataFrame
# ------------------------------------------------------------

gdf = gpd.GeoDataFrame(
    df,
    geometry=geometry,
    crs="EPSG:4326"
)


# ------------------------------------------------------------
# 6. Create public-facing risk category
# ------------------------------------------------------------

def classify_depth(depth):

    if depth < 0.30:
        return "LOW"

    elif depth < 0.60:
        return "MODERATE"

    elif depth < 1.00:
        return "HIGH"

    else:
        return "SEVERE"


gdf["Risk_Level"] = gdf[depth_column].apply(
    classify_depth
)


# ------------------------------------------------------------
# 7. Create public interpretation
# ------------------------------------------------------------

def impact_description(row):

    depth = row[depth_column]

    if depth < 0.30:
        return (
            "Low prototype flood depth. "
            "Localized surface flooding may occur."
        )

    elif depth < 0.60:
        return (
            "Moderate prototype flood depth. "
            "Vehicle mobility and pedestrian movement "
            "may become difficult."
        )

    elif depth < 1.00:
        return (
            "High prototype flood depth. "
            "Road access and ground-level structures "
            "may be significantly affected."
        )

    else:
        return (
            "Severe prototype flood depth. "
            "Substantial inundation may affect roads, "
            "vehicles and ground-level infrastructure."
        )


gdf["Impact_Description"] = gdf.apply(
    impact_description,
    axis=1
)


# ------------------------------------------------------------
# 8. Remove invalid geometry
# ------------------------------------------------------------

gdf = gdf[
    gdf.geometry.notnull()
]


# ------------------------------------------------------------
# 9. Export
# ------------------------------------------------------------

gdf.to_file(
    OUTPUT_FILE,
    driver="GeoJSON"
)


# ------------------------------------------------------------
# 10. Summary
# ------------------------------------------------------------

print("\n==============================================")
print("LAGOS FLOOD PROTOTYPE GEOJSON CREATED")
print("==============================================")

print(f"Records: {len(gdf):,}")
print(f"Output:  {OUTPUT_FILE}")

print("\nRisk distribution:")

print(
    gdf["Risk_Level"]
    .value_counts()
)

print("\nFlood-depth statistics:")

print(
    gdf[depth_column]
    .describe()
)

print("\nDone.")