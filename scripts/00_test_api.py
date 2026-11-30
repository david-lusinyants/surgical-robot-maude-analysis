import requests

BASE_URL = "https://api.fda.gov/device/event.json"

# Ask 1: how many surgical robot reports exist?
robot = requests.get(BASE_URL, params={
    "search": "device.device_report_product_code:NAY",
    "limit": 1
    
}).json()
print("Surgical robot reports (code NAY):", robot["meta"]["results"]["total"])

# Ask 2: how many reports exist in total, for all devices?
everything = requests.get(BASE_URL, params={"limit": 1}).json()

print("All device reports:", everything["meta"]["results"]["total"])

# Look at the fields in one report
one_report = robot["results"][0]

print("\nFields available in a report:")
print(list(one_report.keys()))