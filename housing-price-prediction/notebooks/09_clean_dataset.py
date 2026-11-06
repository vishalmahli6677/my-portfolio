
import pandas as pd
import numpy as np
import re
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "house_price.csv"
OUTPUT_PATH = BASE_DIR / "data" / "house_price_cleaned.csv"

df = pd.read_csv(DATA_PATH)

original_rows = len(df)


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


# Step 1: Remove missing or invalid prices
df = df[df["Target_Price"] > 0].copy()

after_price_filter = len(df)


# Step 2: Filter carpet area
df = df[
    (df["Carpet_Area_sqft"] >= 200) &
    (df["Carpet_Area_sqft"] <= 10000)
].copy()

after_area_filter = len(df)


# Step 3: Calculate price per sqft for outlier filtering
df["Calculated_Price_Per_Sqft"] = (
    df["Target_Price"] / df["Carpet_Area_sqft"]
)


# Step 4: Remove extreme price-per-sqft records
df = df[
    (df["Calculated_Price_Per_Sqft"] >= 1000) &
    (df["Calculated_Price_Per_Sqft"] <= 100000)
].copy()

after_outlier_filter = len(df)


# Step 5: Select useful columns
selected_columns = [
    "Title",
    "location",
    "Status",
    "Floor",
    "Transaction",
    "Furnishing",
    "facing",
    "Bathroom",
    "Balcony",
    "Ownership",
    "Car Parking",
    "Carpet_Area_sqft",
    "Target_Price"
]

cleaned_df = df[selected_columns].copy()


# Step 6: Remove any remaining duplicate rows
cleaned_df.drop_duplicates(inplace=True)


# Step 7: Save cleaned dataset
cleaned_df.to_csv(OUTPUT_PATH, index=False)


# Final report
print("\n========== CLEANING SUMMARY ==========")

print("Original rows:", original_rows)

print("After valid price:", after_price_filter)

print("After area filtering:", after_area_filter)

print("After price-per-sqft filtering:", after_outlier_filter)

print("Final rows after duplicate removal:", len(cleaned_df))

print(
    "Percentage retained:",
    round(len(cleaned_df) / original_rows * 100, 2),
    "%"
)

print("\n========== FINAL DATASET SHAPE ==========")
print(cleaned_df.shape)

print("\n========== FINAL COLUMNS ==========")
print(cleaned_df.columns.tolist())

print("\n========== MISSING VALUES ==========")
print(cleaned_df.isnull().sum())

print("\n========== TARGET PRICE SUMMARY ==========")
print(cleaned_df["Target_Price"].describe())

print("\n========== AREA SUMMARY ==========")
print(cleaned_df["Carpet_Area_sqft"].describe())

print("\n========== SAMPLE CLEANED DATA ==========")
print(cleaned_df.head(10).to_string(index=False))

print("\nCleaned dataset saved successfully!")
print(OUTPUT_PATH)
