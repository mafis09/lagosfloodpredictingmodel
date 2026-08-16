import pandas as pd
import numpy as np
from sklearn.model_selection import KFold, cross_val_score
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score

# 1. Load the production-grade continuous database
try:
    df = pd.read_csv("lagos_production_flood_data.csv")
except FileNotFoundError:
    print("❌ Error: lagos_production_flood_data.csv not found! Run data_processor.py first.")
    exit()

# 2. Define Features (X) and Continuous Target (y)
X = df[["Elevation_M", "Slope_Deg", "TWI_Score", "Dist_Primary_Canal_M", "Impervious_Pct", "Rain_3Day_Accum_MM", "Tide_Surge_M", "Oyan_Dam_Release"]]
y = df["Flood_Depth_M"]

print("🤖 Initializing Multi-Model Enterprise Training Validation Array...")

# 3. Implement Professional K-Fold Cross-Validation (5 Splits)
kf = KFold(n_splits=5, shuffle=True, random_state=42)

# 4. Train and Validate a Continuous Random Forest Regressor
regressor = RandomForestRegressor(n_estimators=100, random_state=42)

mae_scores = []
r2_scores = []

for train_idx, test_idx in kf.split(X):
    X_tr, X_te = X.iloc[train_idx], X.iloc[test_idx]
    y_tr, y_te = y.iloc[train_idx], y.iloc[test_idx]
    
    regressor.fit(X_tr, y_tr)
    predictions = regressor.predict(X_te)
    
    mae_scores.append(mean_absolute_error(y_te, predictions))
    r2_scores.append(r2_score(y_te, predictions))

# 5. Output Performance Evaluations
print("\n=== MODEL PERFORMANCE REPORT (PEER-REVIEW STANDARD) ===")
print(f"✔ Cross-Validated Mean Absolute Error (MAE): {np.mean(mae_scores):.3f} meters")
print(f"✔ Model Variance Explanation (R² Confidence Score): {np.mean(r2_scores) * 100:.2f}%")

# Train final deployment weights across full matrix
regressor.fit(X, y)
df['Predicted_Depth_M'] = regressor.predict(X)

# 6. Save the continuous predictions for our GIS Spatial Layer
df.to_csv("lagos_continuous_predictions.csv", index=False)
print("\n✅ Continuous prediction arrays exported to 'lagos_continuous_predictions.csv' for GIS mapping.")
