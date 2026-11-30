import requests

BASE_URL = "https://api.fda.gov/device/event.json"

def top_values(field, search, how_many=10):
    """Ask the API to count the most common values of one field."""
    params = {
        "search": search,
        "count": field + ".exact",
        "limit": how_many,
    }
    response = requests.get(BASE_URL, params=params)
    response.raise_for_status()
    return response.json()["results"]

robot_search = "device.device_report_product_code:NAY"

for field in ["device.brand_name", "device.generic_name", "device.manufacturer_d_name"]:
    print("\nTop 10 values for", field)
    for row in top_values(field, robot_search):
        print(f"  {row['count']:>8}  {row['term']}")
        