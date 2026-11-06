import pandas as pd
import numpy as np
import re
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "house_price.csv"

df = pd.read_csv(DATA_PATH)


def convert_price(value):
    if pd.isna(value):
        return np.nan

    value = str(value).strip().lower().replace(",", "")

    match = re.match(r"^([\d.]+)\s*(lac|lakh|cr|crore)$", value)

    if not match:
        return np.nan

    number = float(match.group(1))
    unit = match.group(2)

    if unit in ["lac", "lakh"]:
        return number * 100000

    return number * 10000000


def convert_area(value):
    if pd.isna(value):
        return np.nan

    value = str(value).lower().strip().replace(",", "")

    match = re.search(r"([\d.]+)\s*([a-zA-Z]+)", value)

    if not match:
        return np.nan

    number = float(match.group(1))
    unit = match.group(2)

    if unit == "sqft":
        return number

    elif unit in ["sqyrd", "sqyard", "sqyards"]:
        return number * 9

    elif unit in ["sqm", "sqmt", "sqmeter", "sqmeters"]:
        return number * 10.7639

    return np.nan


df["Target_Price"] = df["Amount(in rupees)"].apply(convert_price)

df["Carpet_Area_sqft"] = df["Carpet Area"].apply(convert_area)


print("Original dataset rows:", len(df))

# Step 1: Valid target price
price_data = df[df["Target_Price"] > 0].copy()

print("After valid price:", len(price_data))

# Step 2: Valid carpet area
area_data = price_data[
    (price_data["Carpet_Area_sqft"] >= 200) &
    (price_data["Carpet_Area_sqft"] <= 10000)
].copy()

print("After area filtering:", len(area_data))

print("\n========== ROWS REMOVED ==========")
print("Missing/invalid target price:", len(df) - len(price_data))
print("Invalid or outlier area:", len(price_data) - len(area_data))

print("\n========== REMAINING DATA ==========")
print("Rows:", len(area_data))
print("Percentage retained:", round(len(area_data) / len(df) * 100, 2), "%")

print("\n========== TARGET PRICE DISTRIBUTION ==========")
print(area_data["Target_Price"].describe(
    percentiles=[0.25, 0.50, 0.75, 0.90, 0.95, 0.99]
))

print("\n========== AREA DISTRIBUTION ==========")
print(area_data["Carpet_Area_sqft"].describe())

print("\n========== TOP 10 MOST EXPENSIVE REMAINING PROPERTIES ==========")

print(
    area_data.nlargest(10, "Target_Price")[
        [
            "Title",
            "location",
            "Amount(in rupees)",
            "Carpet_Area_sqft"
        ]
    ].to_string(index=False)
)