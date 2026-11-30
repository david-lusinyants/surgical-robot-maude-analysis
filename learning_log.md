## Nov 16, 2026
- Created the project folder structure and a virtual environment.
- Virtual environment = a private toolbox so this project's packages stay separate.
- Fixed a PowerShell "scripts disabled" error with Set-ExecutionPolicy. 

So the robotics group is about 0.5% of everything. That’s actually an interesting finding on its own, though it comes with a caveat: more reports can mean more devices in use, more reporting rules, or more actual problems, so raw counts can’t tell us which. A good analyst says that out loud, and it’s the kind of thing hiring managers like to see you notice. Write it in your learning log.

Same company can be spelled many ways in raw data; cleaning means standardizing names so counts are right

Cleaning is a list of decisions, and each one needs to be written down. Blank text isn’t the same as missing. Standardize names before counting

If the API gave us the first 1,000 reports in the year, they might all be from January. That would hide seasonal patterns and could skew results

Downloading data from an API.
Working with JSON files.
Cleaning data with Python and pandas.
Removing duplicate records.
Standardizing manufacturer names.
Checking missing values.
Comparing categories



what drove the 2025 jump in robot malfunction reports? It’s a real question, and you can answer part of it with exact counts. Three possible patterns, which the data can help separate:

One-time batch: a pile of reports filed in a few months, meaning a spike in the monthly counts.
One instrument or problem type: the jump is concentrated in a single brand or problem category.
Broad growth: every month and every category rose together.

What the data shows

Almost all of the increase is one product family. Robot reports went up by 36,434 from 2024 to 2025 (12,872 to 49,306). The EndoWrist brand alone went up by 34,677, which is about 95% of it. The da Vinci system names (Xi, 5, SP, X) rose by only hundreds each.

One problem type explains most of it. “Material split, cut or torn” went from 694 reports to 26,867, an increase of 26,173. “Material frayed” went from 54 to 5,039. Those two together account for most of the jump in malfunction reports. A report can list several problems, so these rows overlap and won’t add up to the total exactly.

The monthly pattern is a spike that fades. Reports ran at about 1,100 a month in 2024, started 2025 low at 1,169, peaked at 7,984 in March, and then drifted down to about 3,300 by December. That’s still about 3 times the 2024 monthly pace, so it isn’t only a one-time batch, but the March peak makes it look partly like one.

What we can and can’t say:

I counted by date_received, the date the FDA got the report, not the date the event happened. A manufacturer filing a backlog of older events all at once would look exactly like this spike. So would a real rise in instrument wear. The counts can’t distinguish between those, or from a change in how the company decides what to report.. so should not pick a cause. My report can say: “reports of material damage to EndoWrist instruments rose sharply in 2025, peaking in March, and the data can’t show whether that reflects more events, a change in reporting, or a filing backlog.”

The next test:

The data does have a clue. Each report carries a date_of_event. If the March 2025 reports describe events from many earlier years, that points to batch filing. If they’re mostly 2025 events, it points to a real rise in events. The report’s narrative text (the mdr_text field) also says what the company wrote.


March 2025 had 4,204 reports for EndoWrist instruments with the “material split, cut or torn” problem. Total robot reports that month were 7,984, so this one combination is about half of March.
The events are recent. Of the 100 reports we pulled, 79 describe events in 2025 and 21 describe events in 2024. If this spike were a company dumping years of old events at once, we’d see event dates spread across many years. We don’t, so a multi-year backlog isn’t the main story.
This still doesn’t prove events became more frequent. A company can change what it reports. For example, if it started filing a report for every returned instrument showing wear, instead of only for some, recent events would pile up exactly like this. The data can’t tell “more tears” from “more reporting of tears.”
The narratives are mostly boilerplate. Two of the three open with the same legal wording about the instrument not having been analyzed yet, and the second says a monopolar curved scissors instrument was found with a broken grip cable. Any word-count analysis of narratives would mostly measure template text. If you do text analysis later, strip the repeated paragraphs first.

Two cautions about this check itself. The 100 reports aren’t a random slice of the 4,204, since the API hands back whichever it lists first, so the 79/21 split is a rough hint, not a measurement. Also, one narrative mentions that a supplemental report will be filed after analysis. That suggests one event can generate more than one report. Our cleaning removes duplicates by report_number only, so we should check

92.8% of these reports describe events dated 2025. That rules out a multi-year backlog as the main explanation. The few events from 2018 to 2023 are single-digit noise.
The events themselves ramp up, peak, and fade. They climb through late 2024, peak in February and March 2025 (about 3,100 a month), and decline steadily after that. A one-time filing dump would show up as a spike in the receipt dates, but the event dates would be scattered. These are concentrated and shaped like a curve.
Total counted was 26,706, close to the 26,867 problem count from before. The small gap is expected, because that earlier count included other brands and some reports have no event date.

A time window can cut off the data at both ends. Check which date you filtered on. Dates from the future or from 2001 are entry errors, and I should note them.

What the new numbers show:
The censoring is fixed. December 2025 went from 440 to 1,573, in line with October and November (1,676 and 1,602). The 2024 months also grew a lot, like October 2024 from 326 to 1,284. Filtering by the event date gave a fairer picture than filtering by the receipt date.
The onset is sharp. The monthly count was in the low hundreds through mid-2024, then went 496 (Sep), 1,284 (Oct), 2,568 (Nov). That’s about a fivefold jump in two months, then a peak of about 3,100 in March 2025.
It faded but never went back to normal. By late 2025, it’s about 1,600 a month, still roughly 15 times the early-2024 level.
Counts: 35,077 total events dated 2024 to 2025, of which 77.4% are 2025.

Stopping investigation on this to find and build the deliverables. Already got a strong story: a 4x jump found, traced to one product family and one problem type, one explanation ruled out, and the limits stated clearly. Going to proceed to Dashboard (Tableau or Power BI), Written report, README and a rebuilt data dictionary 