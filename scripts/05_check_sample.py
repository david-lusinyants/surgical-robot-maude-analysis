import pandas as pd

df = pd.read_csv("02_Cleaned_Data/cleaned_maude.csv", parse_dates=["date_received"])
df["month"] = df["date_received"].dt.month

print("Reports per month, by group and year:")
print(pd.crosstab([df["group"], df["year"]], df["month"]))

print("\nShare of each event type within each group:")
print(df.groupby("group")["event_type"].value_counts(normalize=True).round(3))