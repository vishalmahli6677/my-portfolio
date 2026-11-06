
import pandas as pd

df = pd.read_csv("data/house_price_cleaned.csv")

print("\n========== DUPLICATE INVESTIGATION ==========")

print("Total rows:", len(df))
print("Exact duplicate rows:", df.duplicated().sum())

print("\nRepeated titles:")
print(df["Title"].value_counts().head(10))

print("\n========== UNIQUE VALUES ==========")

columns = [
    "location",
    "Status",
    "Transaction",
    "Furnishing",
    "facing",
    "Bathroom",
    "Balcony",
    "Ownership",
    "Car Parking"
]

for col in columns:
    print(f"\n{col}:")
    print("Unique values:", df[col].nunique())
    print(df[col].value_counts(dropna=False).head(15))

print("\n========== TITLE EXAMPLES ==========")
print(df["Title"].head(20).to_string(index=False))

print("\n========== FLOOR EXAMPLES ==========")
print(df["Floor"].dropna().sample(
    min(20, df["Floor"].notna().sum()),
    random_state=42
).to_string(index=False))
