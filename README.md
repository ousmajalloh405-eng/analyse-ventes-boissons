# Beverage Sales Analysis

An audit of a Power BI dashboard covering 10 Coca-Cola group brands, 20 countries and 4 sales channels from 2022 to 2024. I found and fixed five calculation errors, then checked the results in Python and SQL.

[![Dashboard demo](images/demo.gif)](docs/demo.mp4)

*Recorded before the corrections described below, so some figures have changed.*

## Problem

A dashboard can look right and still mislead. This one showed the least profitable sales as the best ones and hid every sale made at a loss.

## My work

I started from an existing dashboard. My contribution:

- checked the calculations and fixed five errors
- rewrote the DAX measures and the Power Query preparation
- converted the report to a text format, so GitHub shows every change
- added a Python and SQL analysis with automated tests

## Errors found and fixed

| Problem | Effect | Fix |
|---|---|---|
| March was assigned to Q2 | Wrong quarterly changes | Quarter computed with `RoundUp(Month / 3)` |
| 174 sales without profit were removed | $3.9M of sales missing, margin overstated | All sales are kept |
| Margin rate was computed as cost / sales | The least profitable sales looked best | Margin / sales, on totals |
| Q1 was compared with Q4 of the same years | Comparison with a future quarter | Continuous quarter index |
| Unit prices were summed | Meaningless total | Average price weighted by quantity |

| Indicator | Before | After |
|---|---|---|
| Total sales | $48.87M | **$52.78M** |
| Margin / sales | 58.5% | **51.5%** |
| Sprite cost, Q3 vs Q2 | -52.17% | **-26.53%** |

## Results

- **Q3 is the weakest quarter:** $11.74M, 14% less than Q2
- **Coca-Cola Zero** leads sales with $5.95M
- **Powerade** has the best margin rate (54.2%), **Fuze Tea** the lowest (43.7%)
- **Peru** is the most profitable country (61.0%), **Colombia** the least (41.9%)
- **174 sales without profit** represent a loss of $1.41M

## Technologies

Power BI, DAX, Power Query (M), Python (pandas), SQL (SQLite), pytest

## Installation and usage

```bash
git clone https://github.com/ousmajalloh405-eng/analyse-ventes-boissons.git
cd analyse-ventes-boissons
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python -m src.preparer      # prepare the data and create the SQLite database
python -m src.analyser      # run the SQL queries
python -m src.comparer      # compare figures before and after the fixes
python -m pytest            # run the 6 tests
```

To open the dashboard, follow the [Power BI guide (in French)](docs/GUIDE_POWER_BI.md).

## Project structure

```
dashboards/   Power BI report (.pbip), DAX measures and Power Query code
data/         original Excel file
src/          preparation, analysis and comparison in Python
sql/          control queries
tests/        automated tests
docs/         guide and demo video
```

## Limitations

- The display and DAX measures of the corrected report still need a final check in Power BI Desktop.
- The demo shows the version before the corrections.
- I have not confirmed whether the dataset is real or fictional, so the figures say nothing about the actual company.

## Credits

The original dashboard layout and the dataset are not mine. The reference to their author will be added here. This is a learning project with no link to The Coca-Cola Company.

## Author

Ousmane Diallo: [LinkedIn](https://www.linkedin.com/in/ousmane-diallo-b8a2b83b9/) | [GitHub](https://github.com/ousmajalloh405-eng)
