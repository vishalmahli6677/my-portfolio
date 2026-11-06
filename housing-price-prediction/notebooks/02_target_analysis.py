
import pandas as pd
import numpy as np
import re
from pathlib import Path

# Load dataset
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "house_price.csv"

df = pd.read_csv(DATA_PATH)

# Convert Indian property prices into rupees
def convert_price(value):

    if pd.isna(value):
        return np.nan

    value = str(value).strip().lower().replace(",", "")

    if value in ["call for price", ""]:
        return np.nan

    match = re.match(
        r"^([\d.]+)\s*(lac|lakh|cr|crore)$",
        value
    )

    if match:
        number = float(match.group(1))
        unit = match.group(2)

        if unit in ["lac", "lakh"]:
            return number * 100000

        elif unit in ["cr", "crore"]:
            return number * 10000000

    return np.nan


# Create numerical target column
df["Target_Price"] = df["Amount(in rupees)"].apply(convert_price)

# Display results
print("\n========== CONVERTED PRICES ==========")
print(
    df[["Amount(in rupees)", "Target_Price"]]
    .head(20)
    .to_string(index=False)
)

# Conversion statistics
print("\n========== CONVERSION SUMMARY ==========")

print("Total records:", len(df))
print("Valid prices:", df["Target_Price"].notna().sum())
print("Missing prices:", df["Target_Price"].isna().sum())

print("\n========== TARGET PRICE STATISTICS ==========")
print(df["Target_Price"].describe())

# Check conversion failures
failed = df[
    df["Target_Price"].isna()
    & (df["Amount(in rupees)"].str.lower() != "call for price")
]

print("\n========== UNEXPECTED CONVERSION FAILURES ==========")
print(failed["Amount(in rupees)"].value_counts().head(20))

# Compare with original price column
print("\n========== PRICE COLUMN CORRELATION ==========")
print(
    df[["Target_Price", "Price (in rupees)"]]
    .corr()
)
