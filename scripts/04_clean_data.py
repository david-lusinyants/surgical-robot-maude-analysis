import json
import re
import pandas as pd

ROBOT_CODE = "NAY"

with open("01_Raw_Data/maude_sample_v2.json") as f:
    data = json.load(f)

reports = data["results"]

MANUFACTURER_FIXES = {
    "INTUITIVE": "INTUITIVE SURGICAL",
}

def clean_manufacturer(name):
    if not isinstance(name, str):
        return None
    name = name.upper()
    name = re.sub(r"[^A-Z0-9 ]", " ", name)
    name = re.sub(r"\b(INC|LLC|LTD|CORP|CO)\b", "", name)
    name = re.sub(r"\s+", " ", name).strip()    
    if not name:
        return None
    return MANUFACTURER_FIXES.get(name, name)

def join_unique(items):
    if not isinstance(items, list):
        return None
    seen = []
    for item in items:
        if item and item not in seen:
            seen.append(item)
    return "; ".join(seen) if seen else None

rows = []

for report in reports:
    devices = report.get("device", [])
    first = devices[0] if devices else {}

    is_robot = any(
        d.get("device_report_product_code") == ROBOT_CODE for d in devices
    )

    rows.append({
        "report_number": report.get("report_number"),
        "date_received": report.get("date_received"),
        "event_type": report.get("event_type"),
        "pulled_for_group": report.get("pulled_for_group"),
        "n_devices": len(devices),
        "is_robot": is_robot,
        "product_code": first.get("device_report_product_code"),
        "brand_name": first.get("brand_name"),
        "generic_name": first.get("generic_name"),
        "manufacturer_raw": first.get("manufacturer_d_name"),
        "product_problems": join_unique(report.get("product_problems")),
    })

df = pd.DataFrame(rows)

rows_before = len(df)
df = df.drop_duplicates(subset="report_number")
print("Duplicate reports removed:", rows_before - len(df))

df["date_received"] = pd.to_datetime(df["date_received"], format="%Y%m%d")
df["year"] = df["date_received"].dt.year

df["event_type"] = (
    df["event_type"]
    .replace({"": "Unknown", "No answer provided": "Unknown"})
    .fillna("Unknown")
)

df["manufacturer"] = df["manufacturer_raw"].apply(clean_manufacturer)

for column in ["brand_name", "generic_name"]:
    df[column] = df[column].str.upper().str.strip()

df["group"] = df["is_robot"].map({True: "surgical_robot", False: "other_devices"})
df = df.drop(columns=["is_robot"])

print("\nRows:", len(df))

print("\nMissing values per column:")
print(df.isnull().sum())

print("\nGroup counts:")
print(df["group"].value_counts())

print("\nHow the download label compares to the real product code:")
print(pd.crosstab(df["pulled_for_group"], df["group"]))

print("\nEvent types:")
print(df["event_type"].value_counts())

print("\nUnique manufacturer names, before and after cleaning:")
print(df["manufacturer_raw"].nunique(), "->", df["manufacturer"].nunique())

print("\nTop 10 manufacturers after cleaning:")
print(df["manufacturer"].value_counts().head(10))

df.to_csv("02_Cleaned_Data/cleaned_maude.csv", index=False)
print("\nSaved to 02_Cleaned_Data/cleaned_maude.csv")