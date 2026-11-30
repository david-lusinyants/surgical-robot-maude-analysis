import pandas as pd

exact = pd.read_csv("02_Cleaned_Data/exact_counts_by_year.csv")

exact["event_type"] = (
    exact["event_type"]
    .fillna("Unknown")
    .replace({"No answer provided": "Unknown"})
)

long = exact.melt(
    id_vars=["year", "event_type"],
    value_vars=["surgical_robot", "other_devices"],
    var_name="device_group",
    value_name="reports",
)

long["reports"] = long["reports"].astype(int)

long = long.groupby(["year", "device_group", "event_type"], as_index=False)["reports"].sum()

long.to_csv("04_Dashboard/reports_by_year.csv", index=False)

print(long.head(12).to_string(index=False))
print("\nRows:", len(long))