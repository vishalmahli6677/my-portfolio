
import pandas as pd
import numpy as np
import joblib

from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.inspection import permutation_importance

# ==========================================
# 1. LOAD DATA AND TRAINED MODEL
# ==========================================

df = pd.read_csv("data/house_price_features.csv")

model = joblib.load("models/house_price_model.pkl")

X = df.drop(columns=["Target_Price"])
y = df["Target_Price"]

# Recreate the same test split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

# ==========================================
# 2. GENERATE PREDICTIONS
# ==========================================

predictions = model.predict(X_test)

mae = mean_absolute_error(y_test, predictions)
rmse = np.sqrt(mean_squared_error(y_test, predictions))
r2 = r2_score(y_test, predictions)

print("\n========== MODEL PERFORMANCE ==========")
print(f"MAE: ₹{mae:,.2f}")
print(f"RMSE: ₹{rmse:,.2f}")
print(f"R2 Score: {r2:.4f}")

# ==========================================
# 3. PERMUTATION FEATURE IMPORTANCE
# ==========================================

print("\nCalculating feature importance...")

importance = permutation_importance(
    model,
    X_test,
    y_test,
    scoring="neg_mean_absolute_error",
    n_repeats=5,
    random_state=42,
    n_jobs=-1
)

importance_df = pd.DataFrame({
    "Feature": X_test.columns,
    "Importance": importance.importances_mean,
    "Std": importance.importances_std
})

importance_df = importance_df.sort_values(
    by="Importance",
    ascending=False
)

print("\n========== FEATURE IMPORTANCE ==========")
print(importance_df.to_string(index=False))

importance_df.to_csv(
    "data/feature_importance.csv",
    index=False
)

# ==========================================
# 4. ERROR ANALYSIS
# ==========================================

results = pd.DataFrame({
    "Actual_Price": y_test.values,
    "Predicted_Price": predictions
})

results["Absolute_Error"] = abs(
    results["Actual_Price"] - results["Predicted_Price"]
)

results["Error_Percentage"] = (
    results["Absolute_Error"] /
    results["Actual_Price"]
) * 100

print("\n========== ERROR BY PRICE RANGE ==========")

results["Price_Range"] = pd.cut(
    results["Actual_Price"],
    bins=[
        0,
        3000000,
        5000000,
        10000000,
        20000000,
        50000000,
        np.inf
    ],
    labels=[
        "Below 30 Lakh",
        "30-50 Lakh",
        "50 Lakh-1 Crore",
        "1-2 Crore",
        "2-5 Crore",
        "Above 5 Crore"
    ]
)

error_summary = results.groupby(
    "Price_Range",
    observed=False
).agg(
    Records=("Actual_Price", "count"),
    MAE=("Absolute_Error", "mean"),
    Mean_Error_Percentage=("Error_Percentage", "mean")
)

print(error_summary.to_string())

# ==========================================
# 5. WORST PREDICTIONS
# ==========================================

print("\n========== 10 LARGEST PREDICTION ERRORS ==========")

worst_predictions = results.sort_values(
    by="Absolute_Error",
    ascending=False
).head(10)

print(worst_predictions.to_string(index=False))

# ==========================================
# 6. SAVE DIAGNOSTICS
# ==========================================

results.to_csv(
    "data/prediction_diagnostics.csv",
    index=False
)

print("\nDiagnostics saved successfully!")
