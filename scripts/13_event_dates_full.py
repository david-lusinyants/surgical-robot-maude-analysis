import os
import requests
import pandas as pd
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("FDA_API_KEY")

if not API_KEY:
    raise SystemExit("No FDA_API_KEY found. Check your .env file.")

BASE_URL = "https://api.fda.gov/device/event.json"

search = (
     "date_of_event:[20240101 TO 20251231] "
    "AND device.device_report_product_code:NAY "
    'AND device.brand_name:"ENDOWRIST" '
    'AND product_problems:"MATERIAL SPLIT, CUT OR TORN"'
)
params = {"search": search, "count": "date_of_event", "limit": 1000, "api_key": API_KEY}

response = requests.get(BASE_URL, params=params)
response.raise_for_status()

days = pd.DataFrame(response.json()["results"])
days["month"] = days["time"].str[:6]

by_month = days.groupby("month")["count"].sum()

print("EndoWrist 'material split, cut or torn' reports, by the month the EVENT happened:")
print(by_month.to_string())

print("\nTotal counted:", by_month.sum())
print("Share of events dated 2025:", round(by_month[by_month.index >= "202501"].sum() / by_month.sum(), 3))

out = by_month.reset_index()
out.columns = ["event_month", "reports"]
out["event_month"] = pd.to_datetime(out["event_month"], format="%Y%m")
out.to_csv("04_Dashboard/endowrist_events_by_month.csv", index=False)
print("\nSaved 04_Dashboard/endowrist_events_by_month.csv")