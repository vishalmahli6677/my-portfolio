
import pandas as pd
import numpy as np
import re

# Load cleaned dataset
df = pd.read_csv("data/house_price_cleaned.csv")

print("Original shape:", df.shape)

# ==========================================
# 1. EXTRACT BHK FROM TITLE
# ==========================================

def extract_bhk(title):
    if pd.isna(title):
        return np.nan

    match = re.search(r"(\d+)\s*BHK", str(title), re.IGNORECASE)

    if match:
        return int(match.group(1))

    return np.nan


df["BHK"] = df["Title"].apply(extract_bhk)

# ==========================================
# 2. EXTRACT FLOOR INFORMATION
# ==========================================

def extract_floor(value):
    if pd.isna(value):
        return pd.Series([np.nan, np.nan])

    text = str(value).strip().lower()

    # Example: 10 out of 22
    match = re.search(r"(\d+)\s*out of\s*(\d+)", text)

    if match:
        return pd.Series([
            int(match.group(1)),
            int(match.group(2))
        ])

    # Handle named floors
    floor_mapping = {
        "ground": 0,
        "stilt": 0,
        "lower basement": -2,
        "upper basement": -1,
        "basement": -1
    }

    for name, number in floor_mapping.items():
        if name in text:
            return pd.Series([number, np.nan])

    return pd.Series([np.nan, np.nan])


df[["Floor_Number", "Total_Floors"]] = df["Floor"].apply(
    extract_floor
)

# ==========================================
# 3. CONVERT BATHROOM AND BALCONY
# ==========================================

def convert_count(value):
    if pd.isna(value):
        return np.nan

    value = str(value).strip()

    if value.startswith(">"):
        return 11

    match = re.search(r"\d+", value)

    if match:
        return int(match.group())

    return np.nan


df["Bathroom"] = df["Bathroom"].apply(convert_count)
df["Balcony"] = df["Balcony"].apply(convert_count)

# ==========================================
# 4. EXTRACT PARKING INFORMATION
# ==========================================

def extract_parking(value):
    if pd.isna(value):
        return pd.Series([np.nan, np.nan])

    text = str(value)

    covered = re.search(r"(\d+)\s*covered", text, re.IGNORECASE)
    open_parking = re.search(r"(\d+)\s*open", text, re.IGNORECASE)

    covered_count = int(covered.group(1)) if covered else 0
    open_count = int(open_parking.group(1)) if open_parking else 0

    return pd.Series([covered_count, open_count])


df[["Covered_Parking", "Open_Parking"]] = df["Car Parking"].apply(
    extract_parking
)

# Keep missing parking information as missing
missing_parking = df["Car Parking"].isna()

df.loc[missing_parking, ["Covered_Parking", "Open_Parking"]] = np.nan

# ==========================================
# 5. DROP UNNECESSARY ORIGINAL COLUMNS
# ==========================================

df.drop(
    columns=["Title", "Floor", "Car Parking", "Status"],
    inplace=True
)

# ==========================================
# 6. SAVE FEATURE-ENGINEERED DATASET
# ==========================================

df.to_csv("data/house_price_features.csv", index=False)

# ==========================================
# 7. DISPLAY RESULTS
# ==========================================

print("\n========== FEATURE ENGINEERING SUMMARY ==========")

print("Final shape:", df.shape)

print("\nFinal columns:")
print(df.columns.tolist())

print("\nMissing values:")
print(df.isnull().sum())

print("\nSample engineered data:")
print(df.head(10).to_string(index=False))

print("\nFeature engineering completed successfully!")
