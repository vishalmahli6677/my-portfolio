
import pandas as pd
import numpy as np
import re
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "house_price.csv"

df = pd.read_csv(DATA_PATH)


# Convert area values into square feet
def convert_area(value):

    if pd.isna(value):
        return np.nan

    value = str(value).lower().strip()
    value = value.replace(",", "")

    match = re.search(r"([\d.]+)\s*([a-zA-Z]+)", value)

    if not match:
        return np.nan

    number = float(match.group(1))
    unit = match.group(2)

    if unit in ["sqft", "sqft.", "sqft"]:
        return number

    elif unit in ["sqyrd", "sqyard", "sqyards"]:
        return number * 9

    elif unit in ["sqm", "sqmt", "sqmeter", "sqmeters"]:
        return number * 10.7639

    return np.nan


# Convert both area columns
df["Carpet_Area_sqft"] = df["Carpet Area"].apply(convert_area)

df["Super_Area_sqft"] = df["Super Area"].apply(convert_area)


# Inspect converted values
print("\n========== CARPET AREA CONVERSION ==========")

print(
    df[["Carpet Area", "Carpet_Area_sqft"]]
    .dropna()
    .head(20)
    .to_string(index=False)
)


print("\n========== SUPER AREA CONVERSION ==========")

print(
    df[["Super Area", "Super_Area_sqft"]]
    .dropna()
    .head(20)
    .to_string(index=False)
)


# Area statistics
print("\n========== AREA STATISTICS ==========")

print(df[[
    "Carpet_Area_sqft",
    "Super_Area_sqft"
]].describe())


# Missing area values
print("\n========== MISSING AREA VALUES ==========")

print(df[[
    "Carpet_Area_sqft",
    "Super_Area_sqft"
]].isnull().sum())


# Detect unsupported area formats
print("\n========== UNPARSED CARPET AREA VALUES ==========")

unparsed = df[
    df["Carpet Area"].notna()
    & df["Carpet_Area_sqft"].isna()
]

print(unparsed["Carpet Area"].value_counts().head(20))


# Investigate extreme prices
print("\n========== EXTREME PRICE INVESTIGATION ==========")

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


df["Target_Price"] = df["Amount(in rupees)"].apply(convert_price)

columns = [
    "Title",
    "location",
    "Amount(in rupees)",
    "Target_Price",
    "Carpet_Area_sqft",
    "Super_Area_sqft",
    "Price (in rupees)"
]

print(
    df.nlargest(10, "Target_Price")[columns]
    .to_string(index=False)
)
