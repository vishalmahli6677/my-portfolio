
import pandas as pd
import numpy as np
import re
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "house_price.csv"

df = pd.read_csv(DATA_PATH)

# Convert Indian property prices
def convert_price(value):
    if pd.isna(value):
        return np.nan

    value = str(value).strip().lower().replace(",", "")

    if value in ["call for price", ""]:
        return np.nan

    match = re.match(r"^([\d.]+)\s*(lac|lakh|cr|crore)$", value)

    if match:
        number = float(match.group(1))
        unit = match.group(2)

        if unit in ["lac", "lakh"]:
            return number * 100000
        return number * 10000000

    return np.nan


df["Target_Price"] = df["Amount(in rupees)"].apply(convert_price)

# 1. Price percentiles
print("\n========== PRICE PERCENTILES ==========")
print(
    df["Target_Price"]
    .quantile([0.25, 0.50, 0.75, 0.90, 0.95, 0.99, 0.999])
)

# 2. Count expensive properties
print("\n========== EXPENSIVE PROPERTY COUNTS ==========")

for threshold in [1e8, 5e8, 1e9, 5e9]:
    count = (df["Target_Price"] > threshold).sum()
    print(f"Above Rs. {threshold:,.0f}: {count}")

# 3. Most expensive properties
print("\n========== TOP 20 EXPENSIVE PROPERTIES ==========")

columns = [
    "Title",
    "location",
    "Amount(in rupees)",
    "Target_Price",
    "Price (in rupees)",
    "Carpet Area",
    "Super Area"
]

print(
    df.nlargest(20, "Target_Price")[columns]
    .to_string(index=False)
)

# 4. Inspect area values
print("\n========== CARPET AREA EXAMPLES ==========")
print(df["Carpet Area"].dropna().sample(
    min(20, df["Carpet Area"].notna().sum()),
    random_state=42
).to_list())

print("\n========== SUPER AREA EXAMPLES ==========")
print(df["Super Area"].dropna().sample(
    min(20, df["Super Area"].notna().sum()),
    random_state=42
).to_list())

# 5. Inspect unusual price-per-square-foot values
print("\n========== PRICE COLUMN EXTREMES ==========")
print(df["Price (in rupees)"].describe(
    percentiles=[0.90, 0.95, 0.99, 0.999]
))

print("\n========== ZERO PRICE VALUES ==========")
print((df["Price (in rupees)"] == 0).sum())
