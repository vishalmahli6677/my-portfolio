
import pandas as pd
import numpy as np
import re
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "house_price.csv"

df = pd.read_csv(DATA_PATH)


# Convert listing price into numerical rupees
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


# Create numerical columns
df["Target_Price"] = df["Amount(in rupees)"].apply(convert_price)

df["Carpet_Area_sqft"] = df["Carpet Area"].apply(convert_area)


# Apply initial filtering rules
df = df[
    (df["Target_Price"] > 0) &
    (df["Carpet_Area_sqft"] >= 200) &
    (df["Carpet_Area_sqft"] <= 10000)
].copy()


# Calculate price per square foot for investigation
df["Calculated_Price_Per_Sqft"] = (
    df["Target_Price"] / df["Carpet_Area_sqft"]
)


# 1. Price per sqft distribution
print("\n========== PRICE PER SQFT PERCENTILES ==========")

print(
    df["Calculated_Price_Per_Sqft"].describe(
        percentiles=[0.90, 0.95, 0.99, 0.995, 0.999]
    )
)


# 2. Count unusually expensive properties per sqft
print("\n========== PRICE PER SQFT COUNTS ==========")

for limit in [30000, 50000, 75000, 100000, 200000, 500000]:

    count = (
        df["Calculated_Price_Per_Sqft"] > limit
    ).sum()

    print(f"Above Rs.{limit:,} per sqft: {count}")


# 3. Investigate properties above Rs.1 lakh per sqft
print("\n========== PROPERTIES ABOVE RS.1 LAKH PER SQFT ==========")

expensive_per_sqft = df[
    df["Calculated_Price_Per_Sqft"] > 100000
].copy()

print(
    expensive_per_sqft[
        [
            "Title",
            "location",
            "Amount(in rupees)",
            "Carpet_Area_sqft",
            "Calculated_Price_Per_Sqft"
        ]
    ].sort_values(
        by="Calculated_Price_Per_Sqft",
        ascending=False
    ).head(20).to_string(index=False)
)


# 4. Investigate properties above Rs.10 crore
print("\n========== PROPERTIES ABOVE RS.10 CRORE ==========")

expensive = df[
    df["Target_Price"] > 100000000
].copy()

columns = [
    "Title",
    "location",
    "Amount(in rupees)",
    "Carpet_Area_sqft",
    "Calculated_Price_Per_Sqft"
]

expensive = expensive.sort_values(
    by="Target_Price",
    ascending=False
)

print(
    expensive[columns].head(20).to_string(index=False)
)


# 5. Final dataset information
print("\n========== INVESTIGATION SUMMARY ==========")

print("Remaining records:", len(df))

print(
    "Median price per sqft:",
    round(df["Calculated_Price_Per_Sqft"].median(), 2)
)

print(
    "Median property price:",
    round(df["Target_Price"].median(), 2)
)
