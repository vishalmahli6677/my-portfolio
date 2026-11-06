import pandas as pd
import numpy as np
import re
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "house_price.csv"

df = pd.read_csv(DATA_PATH)


# Convert price into numerical rupees
def convert_price(value):
    if pd.isna(value):
        return np.nan

    value = str(value).strip().lower().replace(",", "")

    match = re.match(
        r"^([\d.]+)\s*(lac|lakh|cr|crore)$",
        value
    )

    if not match:
        return np.nan

    number = float(match.group(1))
    unit = match.group(2)

    if unit in ["lac", "lakh"]:
        return number * 100000

    return number * 10000000


# Convert carpet area into square feet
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


# Area distribution
area = df["Carpet_Area_sqft"].dropna()

print("\n========== AREA PERCENTILES ==========")
print(
    area.quantile(
        [0.01, 0.05, 0.10, 0.25, 0.50, 0.75, 0.90, 0.95, 0.99, 0.999]
    )
)


# Count suspicious area values
print("\n========== AREA OUTLIER COUNTS ==========")

print("Below 100 sqft:", (area < 100).sum())
print("Below 200 sqft:", (area < 200).sum())
print("Above 5000 sqft:", (area > 5000).sum())
print("Above 10000 sqft:", (area > 10000).sum())
print("Above 50000 sqft:", (area > 50000).sum())


# Investigate unusually small areas
print("\n========== VERY SMALL PROPERTIES ==========")

small = df[df["Carpet_Area_sqft"] < 200]

print(
    small[
        [
            "Title",
            "location",
            "Amount(in rupees)",
            "Target_Price",
            "Carpet Area",
            "Carpet_Area_sqft"
        ]
    ].head(15).to_string(index=False)
)


# Investigate unusually large areas
print("\n========== VERY LARGE PROPERTIES ==========")

large = df[df["Carpet_Area_sqft"] > 10000]

print(
    large[
        [
            "Title",
            "location",
            "Amount(in rupees)",
            "Target_Price",
            "Carpet Area",
            "Carpet_Area_sqft"
        ]
    ].sort_values(
        by="Carpet_Area_sqft",
        ascending=False
    ).head(15).to_string(index=False)
)


# Investigate suspicious price per square foot
print("\n========== PRICE PER SQFT EXTREMES ==========")

print(
    df["Price (in rupees)"].describe(
        percentiles=[0.01, 0.05, 0.50, 0.95, 0.99]
    )
)