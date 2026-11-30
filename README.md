# Surgical Robot Adverse Event Reports, 2019–2025: What Changed, and What the Data Can't Say

An analysis of FDA MAUDE adverse event reports for surgical robots (product code NAY, almost entirely Intuitive Surgical's da Vinci system), compared with all other medical devices.

**Interactive dashboard:** [Tableau Public](https://public.tableau.com/app/profile/david.lusinyants/viz/MAUDEProject/Surgicalrobotreportswhatchangedandwhatwecantsay)
**Written report:** [05_Final_Report/Surgical_Robot_Report.pdf] 

(05_Final_Report/Surgical_Robot_Report.pdf)

## Key findings

- Surgical robot reports received by the FDA grew from 1,154 in 2019 to 49,306 in 2025. Their share of all device reports rose from 0.09% to 1.71%.
- Most of the 2025 jump is malfunction reports (959 in 2019 to 47,369 in 2025). Injury reports rose far less (176 to 1,833), and death reports ranged from 17 to 100 a year.
- About 95% of the increase from 2024 to 2025 came from one instrument, the EndoWrist, and mostly from "material split, cut or torn" reports.
- Those reports started rising in September to November 2024 (by the month the event happened), peaked in March 2025, and have declined since. That is a real change in what was reported, not a late backlog of old events.

## What this data can't say

- These are counts of **reports**, not incidents or failure rates. There is no denominator: no data on how many surgeries or instruments were in use.
- A rise in reports can reflect more events, a change in what companies report, or both. This data cannot separate them.
- Surgical robot reports include instruments and accessories, not just the robot itself.
- The most recent months may still be filling in as reports arrive.

## Method

1. Counted exact reports per year and event type with the openFDA API (these power every chart).
2. Downloaded a stratified sample (25 reports per weekly window, 2019–2025) to study what the reports describe. Samples are used only for "what kinds of reports," never for counts.
3. Cleaned the sample with Python and pandas (dates, event types, manufacturer name variants, duplicates).
4. Analyzed in SQL (SQLite), then built the dashboard in Tableau Public.

## Folder guide

| Folder / file | What it holds |
|---|---|
| `scripts/` | Numbered Python scripts, run in order |
| `02_Cleaned_Data/` | Cleaned sample and exact counts by year |
| `03_SQL_Analysis/` | SQLite database used for the SQL analysis |
| `04_Dashboard/` | The two CSV files behind the Tableau dashboard |
| `05_Final_Report/` | Written report (PDF) |
| `learning_log.md` | Notes on what I learned along the way |

## How to re-run

1. Get a free API key at open.fda.gov and save it in a file named `.env` in the project root: `FDA_API_KEY=your_key_here`
2. Install the packages: `pip install requests pandas python-dotenv`
3. Create an empty folder named `01_Raw_Data` (the raw download is not stored in this repo because it is over 100 MB).
4. Run the scripts in `scripts/` in numeric order, starting with `02_download_data.py`.

## Tools

Python (requests, pandas), SQL (SQLite), Tableau Public, openFDA API.

Data source: FDA MAUDE via openFDA, 2019–2025.