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
    "date_received:[20250301 TO 20250331] "
    "AND device.device_report_product_code:NAY "
    'AND device.brand_name:"ENDOWRIST" '
    'AND product_problems:"MATERIAL SPLIT, CUT OR TORN"'
)
params = {"search": search, "limit": 100, "api_key": API_KEY}

response = requests.get(BASE_URL, params=params)
response.raise_for_status()
answer = response.json()

reports = answer["results"]
print("Reports pulled:", len(reports))
print("Total matching in March 2025:", answer["meta"]["results"]["total"])

event_years = pd.Series([(r.get("date_of_event") or "unknown")[:4] for r in reports])
print("\nYear the event happened (date_of_event):")
print(event_years.value_counts().sort_index())

print("\nHow the first 3 reports describe it (trimmed):")
for r in reports[:3]:
    texts = r.get("mdr_text", [])
    text = texts[0]["text"] if texts else "no narrative"
    print("-", text[:400].replace("\n", " "))