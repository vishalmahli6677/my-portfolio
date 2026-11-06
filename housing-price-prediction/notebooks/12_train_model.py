
import pandas as pd
import numpy as np
import joblib

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer, TransformedTargetRegressor
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder
from sklearn.ensemble import RandomForestRegressor
from sklearn.dummy import DummyRegressor

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

# ==========================================
# 1. LOAD DATASET
# ==========================================

df = pd.read_csv("data/house_price_features.csv")

print("Dataset shape:", df.shape)

# Separate features and target
X = df.drop(columns=["Target_Price"])
y = df["Target_Price"]

# ==========================================
# 2. DEFINE FEATURE TYPES
# ==========================================

numeric_features = [
    "Carpet_Area_sqft",
    "BHK",
    "Bathroom",
    "Balcony",
    "Floor_Number",
    "Total_Floors",
    "Covered_Parking",
    "Open_Parking"
]

categorical_features = [
    "location",
    "Transaction",
    "Furnishing",
    "facing",
    "Ownership"
]

# ==========================================
# 3. TRAIN-TEST SPLIT
# ==========================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

print("\n========== DATA SPLIT ==========")
print("Training records:", len(X_train))
print("Testing records:", len(X_test))

# ==========================================
# 4. PREPROCESSING
# ==========================================

numeric_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="median"))
])

categorical_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])

preprocessor = ColumnTransformer(transformers=[
    ("num", numeric_transformer, numeric_features),
    ("cat", categorical_transformer, categorical_features)
])

# ==========================================
# 5. BASELINE MODEL
# ==========================================

baseline = DummyRegressor(strategy="median")

baseline.fit(X_train, y_train)

baseline_predictions = baseline.predict(X_test)

baseline_mae = mean_absolute_error(
    y_test, baseline_predictions
)

print("\n========== BASELINE MODEL ==========")
print(f"Baseline MAE: ₹{baseline_mae:,.2f}")

# ==========================================
# 6. RANDOM FOREST MODEL
# ==========================================

random_forest = RandomForestRegressor(
    n_estimators=150,
    max_features=1.0,
    min_samples_leaf=2,
    random_state=42,
    n_jobs=-1
)

model_pipeline = Pipeline(steps=[
    ("preprocessor", preprocessor),
    ("regressor", random_forest)
])

# Log-transform target during training
model = TransformedTargetRegressor(
    regressor=model_pipeline,
    func=np.log1p,
    inverse_func=np.expm1
)

# ==========================================
# 7. TRAIN MODEL
# ==========================================

print("\nTraining Random Forest model...")

model.fit(X_train, y_train)

print("Training completed!")

# ==========================================
# 8. MAKE PREDICTIONS
# ==========================================

predictions = model.predict(X_test)

# ==========================================
# 9. EVALUATE MODEL
# ==========================================

mae = mean_absolute_error(y_test, predictions)

rmse = np.sqrt(
    mean_squared_error(y_test, predictions)
)

r2 = r2_score(y_test, predictions)

print("\n========== MODEL PERFORMANCE ==========")

print(f"MAE:  ₹{mae:,.2f}")
print(f"RMSE: ₹{rmse:,.2f}")
print(f"R2 Score: {r2:.4f}")

print("\n========== MODEL COMPARISON ==========")

print(f"Baseline MAE: ₹{baseline_mae:,.2f}")
print(f"Random Forest MAE: ₹{mae:,.2f}")

if mae < baseline_mae:
    improvement = (
        (baseline_mae - mae) / baseline_mae
    ) * 100

    print(f"MAE improvement over baseline: {improvement:.2f}%")
else:
    print("Random Forest did not beat the baseline.")

# ==========================================
# 10. SAMPLE PREDICTIONS
# ==========================================

comparison = pd.DataFrame({
    "Actual Price": y_test.values[:10],
    "Predicted Price": predictions[:10]
})

comparison["Difference"] = (
    comparison["Actual Price"] -
    comparison["Predicted Price"]
)

print("\n========== SAMPLE PREDICTIONS ==========")
print(comparison.to_string(index=False))

# ==========================================
# 11. SAVE TRAINED MODEL
# ==========================================

joblib.dump(
    model,
    "models/house_price_model.pkl"
)

print("\nModel saved successfully!")
