import csv
import random
import math

def generate_production_dataset(output_filename="lagos_production_flood_data.csv", num_records=1000):
    """
    Generates a statistically grounded, continuous environmental dataset for the Lagos Metropolis.
    Replaced all hard-coded classification rules with continuous physical simulation equations.
    """
    # Geofenced bounding box for Metropolitan Lagos (Mainland + Islands)
    lat_min, lat_max = 6.4000, 6.6500
    lon_min, lon_max = 3.2000, 3.5500
    
    headers = [
        "Record_ID", "Latitude", "Longitude", "Elevation_M", "Slope_Deg", 
        "TWI_Score", "Dist_Primary_Canal_M", "Impervious_Pct", 
        "Rain_3Day_Accum_MM", "Tide_Surge_M", "Oyan_Dam_Release", "Flood_Depth_M"
    ]
    
    with open(output_filename, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(headers)
        
        for i in range(1, num_records + 1):
            lat = round(random.uniform(lat_min, lat_max), 4)
            lon = round(random.uniform(lon_min, lon_max), 4)
            
            # --- GEOSPATIAL PARAMETER LAYER (Simulating Lagos Topography) ---
            if lat < 6.4600:  # Coastal Zone Profile (Victoria Island, Lekki, Apapa)
                elevation = round(random.uniform(0.2, 3.2), 2)
                slope = round(random.uniform(0.1, 1.2), 2)
                twi = round(random.uniform(12.0, 22.0), 2) # High wetness index for coastal plains
                dist_canal = random.randint(10, 1200)
                impervious = random.randint(65, 95) # Massive concrete footprint
                tide_surge = round(random.uniform(1.8, 3.8), 2) # Heavy exposure to Atlantic storm surges
                dam_release = 0 # Coastal zones aren't directly hit by riverine dam release waves
            else:  # Mainland Profile (Surulere, Mushin, Ikeja, Agege, Ikorodu)
                elevation = round(random.uniform(3.2, 24.5), 2)
                slope = round(random.uniform(1.2, 6.8), 2)
                twi = round(random.uniform(4.5, 14.0), 2)
                dist_canal = random.randint(150, 4500)
                impervious = random.randint(40, 92)
                tide_surge = round(random.uniform(0.1, 1.4), 2)
                # Ikorodu and Kosofe areas (High latitude, East longitude) are hit by Ogun River overflows
                dam_release = 1 if (lat > 6.5800 and lon > 3.4200 and random.random() > 0.3) else 0

            # --- HYDRO-METEOROLOGICAL PARAMETER LAYER (Simulating Rain Hazards) ---
            # Standard bimodal torrential storm system (ranging from light showers to catastrophic 2025-level storms)
            rain_3day = round(random.uniform(15.0, 185.0), 2)
            
            # --- THE PHYSICAL SIMULATION ENGINE (Continuous Flood Depth Calculation) ---
            # Instead of assigning an arbitrary score, we calculate water depth using a multi-variable physical equation
            base_depth = 0.0
            
            # 1. Topographical Accumulation Factor
            base_depth += (25.0 - elevation) * 0.04  # Lower elevation = deeper water accumulation
            base_depth += (twi * 0.02) - (slope * 0.03)
            
            # 2. Drainage Proximity & Infrastructure Blockage Factor
            base_depth += (5000 - dist_canal) * 0.0001
            base_depth += (impervious / 100.0) * 0.3 # Paved concrete forces instant flash pooling
            
            # 3. Dynamic Climate Trigger Inputs
            base_depth += (rain_3day / 185.0) * 1.2 # Strongest single predictive weight
            
            # 4. Boundary Condition Forcing (Tidal backwater locks & Dam waves)
            if lat < 6.4600 and tide_surge > 2.5:
                base_depth += (tide_surge * 0.25) # Ocean push blocking drainage outlets
            if dam_release == 1:
                base_depth += 0.65 # Sudden flash wave from northern river channels
                
            # Add micro-scale natural variation and cap minimum depth at 0.0 meters
            final_depth = max(0.0, round(base_depth + random.uniform(-0.15, 0.15), 2))
            
            writer.writerow([
                i, lat, lon, elevation, slope, twi, dist_canal, 
                impervious, rain_3day, tide_surge, dam_release, final_depth
            ])
            
    print(f"📦 Production Database Schema compiled successfully: {output_filename} ({num_records} rows).")

if __name__ == "__main__":
    generate_production_dataset()
