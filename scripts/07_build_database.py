import sqlite3
import pandas as pd

reports = pd.read_csv("02_Cleaned_Data/cleaned_maude.csv")
exact = pd.read_csv("02_Cleaned_Data/exact_counts_by_year.csv")

# "group" is a reserved word in SQL, so rename that column
reports = reports.rename(columns={"group": "device_group"})
exact.columns.name = None

connection = sqlite3.connect("03_SQL_Analysis/maude.db")

reports.to_sql("reports", connection, if_exists="replace", index=False)
exact.to_sql("exact_counts", connection, if_exists="replace", index=False)

connection.close()
print("Built 03_SQL_Analysis/maude.db")
print("reports:", len(reports), "rows | exact_counts:", len(exact), "rows")