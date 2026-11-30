import sqlite3
import pandas as pd

connection = sqlite3.connect("03_SQL_Analysis/maude.db")

def run(title, query):
    print("\n" + title)
    print(pd.read_sql(query, connection).to_string(index=False))

run("1. Robot share of all reports, by year", """
    SELECT
        year,
        SUM(surgical_robot) AS robot_reports,
        SUM(all_devices) AS all_reports,
        ROUND(100.0 * SUM(surgical_robot) / SUM(all_devices), 2) AS robot_pct
    FROM exact_counts
    GROUP BY year
    ORDER BY year
""")

run("2. Injury share by year, robots vs other devices", """
    SELECT
        year,
        ROUND(100.0 * SUM(CASE WHEN event_type = 'Injury' THEN surgical_robot ELSE 0 END)
              / SUM(surgical_robot), 1) AS robot_injury_pct,
        ROUND(100.0 * SUM(CASE WHEN event_type = 'Injury' THEN other_devices ELSE 0 END)
              / SUM(other_devices), 1) AS other_injury_pct
    FROM exact_counts
    GROUP BY year
    ORDER BY year
""")

run("3. Top 10 manufacturers in the sample, other devices", """
    SELECT manufacturer, COUNT(*) AS reports
    FROM reports
    WHERE device_group = 'other_devices'
      AND manufacturer IS NOT NULL
    GROUP BY manufacturer
    ORDER BY reports DESC
    LIMIT 10
""")

connection.close()