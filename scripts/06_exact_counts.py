import os
import time
import requests
import pandas as pd
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("FDA_API_KEY")

if not API_KEY:
    raise SystemExit("No FDA_API_KEY found. Check your .env file.")

BASE_URL = "https://api.fda.gov/device/event.json"
ROBOT_CODE = "NAY"
YEARS = range(2019, 2026)

GROUPS = {
    "all_devices": "",
    "surgical_robot": f" AND device.device_report_product_code:{ROBOT_CODE}",
}

rows = []

for group_name, extra_filter in GROUPS.items():
    for year in YEARS:
        search = f"date_received:[{year}0101 TO {year}1231]{extra_filter}"
        params = {"search": search, "count": "event_type.exact", "api_key": API_KEY}

        response = requests.get(BASE_URL, params=params)

        if response.status_code == 404:
            continue
        response.raise_for_status()

        for item in response.json()["results"]:
            rows.append({
                "group": group_name,
                "year": year,
                "event_type": item["term"],
                "reports": item["count"],
            })

        print(f"{group_name} {year}: done")
        time.sleep(0.3)

counts = pd.DataFrame(rows)

wide = counts.pivot_table(
    index=["year", "event_type"],
    columns="group",
    values="reports",
    fill_value=0,
).reset_index()

wide["other_devices"] = wide["all_devices"] - wide["surgical_robot"]

print("\nExact reports per year:")
totals = wide.groupby("year")[["all_devices", "surgical_robot", "other_devices"]].sum()
print(totals)

print("\nExact event type shares, 2019-2025:")
by_type = wide.groupby("event_type")[["surgical_robot", "other_devices"]].sum()
print((by_type / by_type.sum()).round(3))

wide.to_csv("02_Cleaned_Data/exact_counts_by_year.csv", index=False)
print("\nSaved to 02_Cleaned_Data/exact_counts_by_year.csv")