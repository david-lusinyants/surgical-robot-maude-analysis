import json
import pandas as pd

with open("01_Raw_Data/maude_sample.json") as f:
    data = json.load(f)

df = pd.DataFrame(data["results"])

print("Total reports:", len(df))

print("\nReports per group:")
print(df["pulled_for_group"].value_counts())

df["year"] = df["date_received"].str[:4]
print("\nReports per year and group:")
print(pd.crosstab(df["year"], df["pulled_for_group"]))

print("\nEvent types:")
print(df["event_type"].value_counts(dropna=False))

print("\nHow many devices per report:")
print(df["device"].apply(len).value_counts())

print("\nFields inside one device exntry:")
print(list(df["device"].iloc[0][0].keys()))

print("\nProduct problems, first 5 rows:")
print(df["product_problems"].head(5))