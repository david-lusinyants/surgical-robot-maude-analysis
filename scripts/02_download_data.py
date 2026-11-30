import calendar
import json
import os
import time
import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("FDA_API_KEY")

if not API_KEY:
    raise SystemExit("No FDA_API_KEY found. Check your .env file.")

BASE_URL = "https://api.fda.gov/device/event.json"
ROBOT_CODE = "NAY"
YEARS = range(2019, 2026)
RECORDS_PER_WINDOW = 25

GROUPS = {
    "all_devices": "",
    "surgical_robot": f" AND device.device_report_product_code:{ROBOT_CODE}",
}

def make_windows(years):
    """Split every month into four date windows: days 1-7, 8-14, 15-21, 22-end."""
    windows = []
    for year in years:
        for month in range(1, 13):
            last_day = calendar.monthrange(year, month)[1]
            for start_day, end_day in [(1, 7), (8, 14), (15, 21), (22, last_day)]:
                start = f"{year}{month:02d}{start_day:02d}"
                end = f"{year}{month:02d}{end_day:02d}"
                windows.append((start, end))
    return windows

windows = make_windows(YEARS)
total_requests = len(windows) * len(GROUPS)
print("Date windows:", len(windows), "| Total requests:", total_requests)

all_reports = []
done = 0

for group_name, extra_filter in GROUPS.items():
    for start, end in windows:  
        search = f"date_received:[{start} TO {end}]{extra_filter}"
        params = {"search": search, "limit": RECORDS_PER_WINDOW, "api_key": API_KEY}

        response = requests.get(BASE_URL, params=params)
        done += 1

        if response.status_code == 404:
            continue

        if not response.ok:
            print("Status:", response.status_code)
            print(response.text)
        response.raise_for_status()

        batch = response.json()["results"]

        for report in batch:
            report["pulled_for_group"] = group_name

        all_reports.extend(batch)

        if done % 50 == 0:
            print(f"{done}/{total_requests} requests done, {len(all_reports)} reports so far")

        time.sleep(0.3)

output_path = "01_Raw_Data/maude_sample_v2.json"
with open(output_path, "w") as f:
    json.dump({"results": all_reports}, f)

print(f"\nSaved {len(all_reports)} reports to {output_path}")