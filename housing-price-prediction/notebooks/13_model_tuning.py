
import pandas as pd
import numpy as np
import joblib

from sklearn.model_selection import train_test_split, RandomizedSearchCV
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
# 1. LOAD DATA
# ==========================================

df = pd.read_csv("data/house_price_features.csv")

X = df.drop(columns=["Target_Price"])
y = df["Target_Price"]

# ==========================================
# 2. FEATURE DEFINITIONS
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
# 5. RANDOM FOREST PIPELINE
# ==========================================

random_forest = RandomForestRegressor(
    random_state=42,
    n_jobs=1
)

pipeline = Pipeline(steps=[
    ("preprocessor", preprocessor),
    ("regressor", random_forest)
])

model = TransformedTargetRegressor(
    regressor=pipeline,
    func=np.log1p,
    inverse_func=np.expm1
)

# ==========================================
# 6. HYPERPARAMETER SEARCH
# ==========================================

parameter_grid = {
    "regressor__regressor__n_estimators": [
        100, 150, 200, 250
    ],

    "regressor__regressor__max_features": [
        0.5, 0.7, 1.0
    ],

    "regressor__regressor__min_samples_leaf": [
        1, 2, 3, 5
    ],

    "regressor__regressor__max_depth": [
        15, 20, 30, None
    ],

    "regressor__regressor__min_samples_split": [
        2, 5, 10
    ]
}

search = RandomizedSearchCV(
    estimator=model,
    param_distributions=parameter_grid,
    n_iter=10,
    cv=3,
    scoring="neg_mean_absolute_error",
    random_state=42,
    n_jobs=-1,
    verbose=2
)

# ==========================================
# 7. TRAIN AND SEARCH
# ==========================================

print("\nStarting hyperparameter tuning...")
print("This may take several minutes.")

search.fit(X_train, y_train)

best_model = search.best_estimator_

print("\n========== BEST PARAMETERS ==========")
print(search.best_params_)

print("\nBest cross-validation MAE:")
print(f"₹{-search.best_score_:,.2f}")

# ==========================================
# 8. EVALUATE ON UNTOUCHED TEST DATA
# ==========================================

predictions = best_model.predict(X_test)

mae = mean_absolute_error(y_test, predictions)

rmse = np.sqrt(
    mean_squared_error(y_test, predictions)
)

r2 = r2_score(y_test, predictions)

print("\n========== TUNED MODEL PERFORMANCE ==========")

print(f"MAE:  ₹{mae:,.2f}")
print(f"RMSE: ₹{rmse:,.2f}")
print(f"R2 Score: {r2:.4f}")

# ==========================================
# 9. COMPARE WITH ORIGINAL MODEL
# ==========================================

original_model = joblib.load(
    "models/house_price_model.pkl"
)

original_predictions = original_model.predict(X_test)

original_mae = mean_absolute_error(
    y_test,
    original_predictions
)

print("\n========== MODEL COMPARISON ==========")

print(f"Original MAE: ₹{original_mae:,.2f}")
print(f"Tuned MAE:    ₹{mae:,.2f}")

if mae < original_mae:
    print("Tuned model performed better!")
else:
    print("Original model performed better or equally.")

# ==========================================
# 10. SAVE TUNED MODEL
# ==========================================

joblib.dump(
    best_model,
    "models/house_price_model_tuned.pkl"
)

print("\nTuned model saved successfully!")
