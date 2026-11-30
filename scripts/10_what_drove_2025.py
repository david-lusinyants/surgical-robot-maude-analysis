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
ROBOT = "device.device_report_product_code:NAY"


def count_field(field, start, end, limit=1000):
    """Ask the API to tally one field for robot reports between two dates."""
    search = f"date_received:[{start} TO {end}] AND {ROBOT}"
    params = {"search": search, "count": field, "limit": limit, "api_key": API_KEY}
    response = requests.get(BASE_URL, params=params)
    if response.status_code == 404:
        return pd.DataFrame(columns=["term", "count"])
    response.raise_for_status()
    time.sleep(0.3)
    return pd.DataFrame(response.json()["results"])


def top_terms(field, year):
    """Count a field for one year, merging spelling variants like EndoWrist/ENDOWRIST."""
    df = count_field(field, f"{year}0101", f"{year}1231")
    df["term"] = df["term"].str.upper()
    return df.groupby("term")["count"].sum()


# Part 1: robot reports per month in 2025
daily = count_field("date_received", "20250101", "20251231")
daily["month"] = daily["time"].str[:6]
print("Robot reports per month, 2025 (exact):")
print(daily.groupby("month")["count"].sum().to_string())

# Part 2: top brands and top problems, 2024 vs 2025
fields = [
    ("Brand name", "device.brand_name.exact"),
    ("Product problem", "product_problems.exact"),
]

for title, field in fields:
    table = pd.concat(
        [top_terms(field, 2024).rename("2024"), top_terms(field, 2025).rename("2025")],
        axis=1,
    ).fillna(0).astype(int)
    table["change"] = table["2025"] - table["2024"]
    table = table.sort_values("change", ascending=False).head(10)
    print(f"\n{title}: the 10 biggest increases, 2024 to 2025 (exact)")
    print(table.to_string())