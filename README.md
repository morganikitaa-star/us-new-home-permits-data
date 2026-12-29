# US New Home Building Permits — Public Summary Data & Apify Actor

Weekly aggregated counts of newly issued **single-family residential building permits** across 17 US metros — including **Austin, TX**, **Collin County, TX (Frisco, McKinney, Plano, Allen, Celina)**, **San Antonio, TX**, **Fort Worth, TX**, **Dallas, TX**, **Denver, CO**, **Raleigh, NC**, **Orlando, FL**, and more.

Maintained by **[GetPermitDay](https://getpermitday.com/)**.

## What is included in this repository
- **`data/cities_summary.csv`** — latest 30-day permit count, unique builders count, builder phone coverage %, and last updated date per metro (no personal phone numbers, no private contact details).
- **`data/weekly_counts.csv`** — historical weekly new-home permit volume by metro.
- **`build_public_dataset.py`** — script that refreshes the CSV files from `https://getpermitday.com/teaser.json`.
- **Apify Actor (`src/main.py`, `.actor/`, `Dockerfile`)** — ready-to-run Apify Store actor returning live city summaries and optional sample permits.

## Need builder names and direct phone numbers?
Full Monday Excel/CSV spreadsheets and daily web feed (**91–94% direct builder phone coverage in Austin and Collin County**) are available at **[getpermitday.com](https://getpermitday.com/)** for **$49/month flat across all covered cities** (3-day free trial, cancel anytime).

## Related
- Coverage overview: [getpermitday.com/coverage](https://getpermitday.com/coverage/)
- Texas home builders list: [getpermitday.com/home-builders-list/texas](https://getpermitday.com/home-builders-list/texas/)
- Construction Monitor alternative: [getpermitday.com/guides/construction-monitor-alternative](https://getpermitday.com/guides/construction-monitor-alternative/)

## License
CC BY 4.0 — attribute to [GetPermitDay](https://getpermitday.com/).
