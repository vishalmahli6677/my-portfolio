
import pandas as pd
import json
import os

df = pd.read_csv("data/house_price_features.csv")

categorical_columns = [
    "location",
    "Transaction",
    "Furnishing",
    "facing",
    "Ownership"
]

options = {}

for column in categorical_columns:
    values = sorted(
        df[column].dropna().astype(str).unique().tolist()
    )

    options[column] = values

    print(f"\n{column}: {len(values)} options")
    print(values)

os.makedirs("backend", exist_ok=True)

with open("backend/form_options.json", "w") as file:
    json.dump(options, file, indent=4)

print("\nForm options saved to backend/form_options.json")
