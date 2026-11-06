
import os
import joblib
import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer, TransformedTargetRegressor
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder
from sklearn.ensemble import ExtraTreesRegressor

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

# 1. Load dataset
df = pd.read_csv("data/house_price_features.csv")

X = df.drop(columns=["Target_Price"])
y = df["Target_Price"]

# 2. Define features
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

# 3. Split data for validation
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42
)

# 4. Preprocessing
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

# 5. Define the selected model
extra_trees = ExtraTreesRegressor(
    n_estimators=150,
    max_features=1.0,
    min_samples_leaf=2,
    random_state=42,
    n_jobs=-1
)

# 6. Build validation pipeline
validation_pipeline = Pipeline(steps=[
    ("preprocessor", preprocessor),
    ("regressor", extra_trees)
])

validation_model = TransformedTargetRegressor(
    regressor=validation_pipeline,
    func=np.log1p,
    inverse_func=np.expm1
)

# 7. Evaluate on the validation test set
print("Evaluating final model...")

validation_model.fit(X_train, y_train)
predictions = validation_model.predict(X_test)

mae = mean_absolute_error(y_test, predictions)
rmse = np.sqrt(mean_squared_error(y_test, predictions))
r2 = r2_score(y_test, predictions)

print("\n========== FINAL MODEL PERFORMANCE ==========")
print(f"Model: Extra Trees Regressor")
print(f"MAE: ₹{mae:,.2f}")
print(f"RMSE: ₹{rmse:,.2f}")
print(f"R2 Score: {r2:.4f}")

# 8. Train final model on the complete dataset
print("\nTraining final model on the complete dataset...")

final_pipeline = Pipeline(steps=[
    ("preprocessor", preprocessor),
    ("regressor", ExtraTreesRegressor(
        n_estimators=150,
        max_features=1.0,
        min_samples_leaf=2,
        random_state=42,
        n_jobs=-1
    ))
])

final_model = TransformedTargetRegressor(
    regressor=final_pipeline,
    func=np.log1p,
    inverse_func=np.expm1
)

final_model.fit(X, y)

# 9. Save model
os.makedirs("models", exist_ok=True)

joblib.dump(
    final_model,
    "models/house_price_model_final.pkl"
)

# 10. Save validation metrics
metrics = pd.DataFrame([{
    "Model": "Extra Trees Regressor",
    "MAE": mae,
    "RMSE": rmse,
    "R2": r2
}])

metrics.to_csv("data/final_model_metrics.csv", index=False)

print("\nFinal model trained successfully!")
print("Model saved: models/house_price_model_final.pkl")
print("Metrics saved: data/final_model_metrics.csv")
