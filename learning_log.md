# Learning Log: Surgical Robot MAUDE Project

## Entry 1: Setting up
- I created the project folder structure and a virtual environment. A virtual environment is a private toolbox, so this project's packages stay separate from everything else on my computer.
- PowerShell blocked my scripts with a "scripts disabled" error. I fixed it with `Set-ExecutionPolicy`.

## Entry 2: Getting and cleaning the data

### What I did
- Downloaded FDA adverse event reports (MAUDE) from the API and saved them as JSON files.
- Cleaned them with Python and pandas: removed duplicate records, standardized manufacturer names, and checked for missing values.

### What I found
- The robotic surgery group is only about 0.5% of all reports. That is interesting on its own, but raw counts can't say why. More reports can mean more devices in use, different reporting rules, or more real problems.

### What I learned
- The same company can be spelled many ways in raw data. Cleaning means standardizing names so the counts are right.
- Cleaning is a list of decisions, and each one needs to be written down. Blank text is not the same as missing, and names get standardized before counting.
- If an API gives the first 1,000 reports in a year, they might all be from January. That would hide seasonal patterns and skew results, so I need to check how a sample was chosen.
- Dates from the future or from 2001 are entry errors. I note them and don't silently drop them.

## Entry 3: What drove the 2025 jump?

### What I found
- Robot reports went from 12,872 in 2024 to 49,306 in 2025, an increase of 36,434.
- Almost all of it is one product family. EndoWrist alone rose by 34,677, about 95% of the increase. The da Vinci system names (Xi, 5, SP, X) each rose by only hundreds.
- One problem type explains most of it. "Material split, cut or torn" went from 694 to 26,867 reports, and "material frayed" went from 54 to 5,039. A report can list several problems, so these rows overlap and don't add up exactly to the total.
- By month, reports ran at about 1,100 in 2024, started 2025 at 1,169, peaked at 7,984 in March, and drifted down to about 3,300 by December. That is still about three times the 2024 pace, so it isn't only a one-time batch, though the March peak makes it look partly like one.

### What I learned
- I counted by `date_received`, the date the FDA got the report, not the date the event happened. A company filing a backlog of old events would look exactly like this spike. So would a real rise in instrument wear, or a change in what the company decides to report. The counts can't tell these apart, so I don't name a cause.
- What I can write is: reports of material damage to EndoWrist instruments rose sharply in 2025, peaking in March, and the data can't show whether that reflects more events, a change in reporting, or a filing backlog.

## Entry 4: Testing the backlog idea with event dates

### What I did
- Each report has a `date_of_event`. If the March 2025 reports describe events from many earlier years, that points to batch filing. If they are mostly 2025 events, that points to a real rise in events.
- Looked at a sample of 100 March 2025 reports (EndoWrist, "material split, cut or torn"), then counted all events by event date.

### What I found
- March 2025 had 4,204 reports for that combination, about half of the 7,984 total that month.
- In my sample of 100, 79 described events in 2025 and 21 described events in 2024. The sample isn't random (the API returns whichever it lists first), so this was only a rough hint.
- Counting all events by event date, 92.8% were dated 2025. That rules out a multi-year backlog as the main explanation. The few events from 2018 to 2023 are single-digit noise.
- The events ramp up, peak and fade. They climbed through late 2024, peaked in February and March 2025 at about 3,100 a month, and declined after that. A filing dump would show scattered event dates, and these are concentrated in a curve.
- The total counted was 26,706, close to the earlier 26,867. The gap is expected, because the earlier count included other brands and some reports have no event date.
- The narrative text is mostly boilerplate. Two of three samples open with the same legal wording, so word-count analysis would mostly measure template text. If I do text analysis later, I'll strip the repeated paragraphs first.

### What I learned
- A time window can cut off data at both ends, so I check which date I filtered on.
- After I fixed the cutoff, December 2025 went from 440 to 1,573, in line with October (1,676) and November (1,602). October 2024 went from 326 to 1,284. Filtering by event date gave a fairer picture than filtering by receipt date.
- The onset is sharp: 496 in September 2024, 1,284 in October, and 2,568 in November, about a fivefold jump in two months.
- It faded but did not return to normal. By late 2025 it was about 1,600 a month, roughly 15 times the early 2024 level.
- 35,077 events were dated 2024 to 2025, and 77.4% of them are 2025.
- Even with a recent-event pattern, the data can't tell "more tears" from "more reporting of tears." For example, a company could start filing a report for every returned instrument showing wear.

## Mistakes and fixes
- PowerShell blocked my scripts, and I fixed it with `Set-ExecutionPolicy`.
- My first counts used the report-received date, which cut off the end of the data. Switching to the event date fixed it.

## Questions I still have
- One narrative says a supplemental report will be filed after analysis, which suggests one event can create more than one report. My cleaning removes duplicates only by `report_number`, so I should check whether the same event appears more than once.
- Did the company change what it reports in 2025?
- Would the pattern look the same for other instrument types?

## Deliverables
- Tableau dashboard, written report, README, and a rebuilt data dictionary.