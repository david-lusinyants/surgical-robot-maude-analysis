import sqlite3
import pandas as pd

connection = sqlite3.connect("03_SQL_Analysis/maude.db")

query = """
    SELECT
        year,
        SUM(CASE WHEN event_type = 'Malfunction' THEN surgical_robot ELSE 0 END) AS malfunction,
        SUM(CASE WHEN event_type = 'Injury' THEN surgical_robot ELSE 0 END) AS injury,
        SUM(CASE WHEN event_type = 'Death' THEN surgical_robot ELSE 0 END) AS death,
        SUM(surgical_robot) AS total
    FROM exact_counts
    GROUP BY year
    ORDER BY year
"""

print("Robot reports by year and event type (exact):")
print(pd.read_sql(query, connection).to_string(index=False))

connection.close()