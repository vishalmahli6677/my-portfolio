
import pandas as pd
from pathlib import Path

# Locate the dataset
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "house_price.csv"

# Load dataset
df = pd.read_csv(DATA_PATH)

# 1. Dataset dimensions
print("\n========== DATASET SHAPE ==========")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

# 2. First five records
print("\n========== FIRST FIVE ROWS ==========")
print(df.head())

# 3. Column names
print("\n========== COLUMN NAMES ==========")
print(df.columns.tolist())

# 4. Data types
print("\n========== DATA TYPES ==========")
print(df.dtypes)

# 5. Missing values
print("\n========== MISSING VALUES ==========")
print(df.isnull().sum())

# 6. Duplicate records
print("\n========== DUPLICATES ==========")
print("Duplicate rows:", df.duplicated().sum())

# 7. Statistical summary
print("\n========== STATISTICAL SUMMARY ==========")
print(df.describe(include="all").T)

# 8. Memory usage
print("\n========== MEMORY USAGE ==========")
print(f"{df.memory_usage(deep=True).sum() / (1024**2):.2f} MB")


print("\n========== AMOUNT VALUES ==========")
print(df["Amount(in rupees)"].head(20).to_string(index=False))

print("\n========== PRICE VALUES ==========")
print(df["Price (in rupees)"].head(20).to_string(index=False))

print("\n========== PRICE STATISTICS ==========")
print(df["Price (in rupees)"].describe())

print("\n========== AMOUNT VALUE FREQUENCIES ==========")
print(df["Amount(in rupees)"].value_counts().head(20))

print("\n========== SAMPLE AREA VALUES ==========")
print("Carpet Area:")
print(df["Carpet Area"].dropna().head(10).to_list())

print("\nSuper Area:")
print(df["Super Area"].dropna().head(10).to_list())
