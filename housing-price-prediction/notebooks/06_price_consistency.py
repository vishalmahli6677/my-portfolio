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

    return number * (100000 if unit in ["lac", "lakh"] else 10000000)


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

# Calculate price per sqft using total listing price and carpet area
df["Calculated_Price_Per_Sqft"] = (
    df["Target_Price"] / df["Carpet_Area_sqft"]
)

# Keep records with valid values for comparison
valid = df[
    (df["Carpet_Area_sqft"] >= 100) &
    (df["Target_Price"] > 0) &
    (df["Price (in rupees)"] > 0)
].copy()

print("\n========== CALCULATED PRICE PER SQFT ==========")
print(
    valid["Calculated_Price_Per_Sqft"].describe(
        percentiles=[0.01, 0.05, 0.50, 0.95, 0.99]
    )
)

print("\n========== ORIGINAL PRICE PER SQFT ==========")
print(
    valid["Price (in rupees)"].describe(
        percentiles=[0.01, 0.05, 0.50, 0.95, 0.99]
    )
)

# Compare the two price-per-sqft values
valid["Price_Ratio"] = (
    valid["Calculated_Price_Per_Sqft"] /
    valid["Price (in rupees)"]
)

print("\n========== PRICE RATIO ==========")
print(
    valid["Price_Ratio"].describe(
        percentiles=[0.01, 0.05, 0.50, 0.95, 0.99]
    )
)

print("\n========== EXTREME PRICE RATIOS ==========")

print(
    valid[
        [
            "Title",
            "location",
            "Amount(in rupees)",
            "Carpet_Area_sqft",
            "Price (in rupees)",
            "Calculated_Price_Per_Sqft",
            "Price_Ratio"
        ]
    ].sort_values(
        "Price_Ratio",
        ascending=False
    ).head(15).to_string(index=False)
)

print("\n========== AREA BETWEEN 100 AND 200 SQFT ==========")

print(
    df[
        (df["Carpet_Area_sqft"] >= 100) &
        (df["Carpet_Area_sqft"] < 200)
    ][
        [
            "Title",
            "location",
            "Amount(in rupees)",
            "Carpet Area"
        ]
    ].head(15).to_string(index=False)
)