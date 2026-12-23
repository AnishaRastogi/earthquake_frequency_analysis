# Earthquake frequency analysis

How often do earthquakes of a given size happen worldwide? This project loads about 47,000 events (magnitude 4.5+, January 2021 to December 2026) from the public USGS catalogue into PostgreSQL, checks the data with SQL, and studies how the number of earthquakes falls as magnitude rises.

![Number of earthquakes at or above each magnitude](docs/gutenberg_richter.png)

*Each point counts the events at or above that magnitude. The near-straight line on a log scale is the Gutenberg-Richter law: each step up in magnitude is many times rarer.*

## Key findings

- **The download has no gaps.** There are no missing values, no out-of-range values and no months without events.
- **The way magnitude is measured changes with size.** Only 6% of events between M4.5 and M5.0 have a moment magnitude (Mw), compared with 96% between M6.0 and M6.5. Mixing the two scales could bias a fit, so the fit will use Mw events from M6.0.
- **Place names can't be used to group regions.** For example, "Japan" and "Japan region" appear as separate places. Regions will come from coordinates instead.
- **18 of 46,773 records were excluded:** 6 duplicates, 9 volcanic eruptions and 3 landslides.

The full reasoning is in [FINDINGS.md](sql/checks/FINDINGS.md).

## How it works

```
USGS API  ->  Python loader  ->  PostgreSQL raw table  ->  cleaned SQL view  ->  notebook
```

- **Loading:** data is fetched month by month. Running it again updates existing events instead of duplicating them.
- **Cleaning:** the raw table is never changed. The rules for duplicates and event types are in a [SQL view](sql/002_create_earthquakes_clean.sql).
- **Quality checks:** completeness, duplicates, valid ranges, coverage and profiles are in [`sql/checks`](sql/checks).
- **Testing:** pytest and ruff run on every pull request, followed by a Docker build.

**Tools:** Python, PostgreSQL, SQL, pandas, Matplotlib, Docker, GitHub Actions

## Run it yourself

You need Docker and [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/AnishaRastogi/earthquake_frequency_analysis.git
cd earthquake_frequency_analysis
cp .env.example .env
docker compose up -d
uv sync
uv run python src/scripts/backfill.py
uv run jupyter lab notebooks/n1_frequency.ipynb
```

Run the tests with `uv run pytest`.

## Limitations and next steps

- Aftershocks are still included, so the counts are not rates of independent earthquakes.
- Six years contain only 89 events of M7 or above, too few for reliable regional rates.
- Next: fit the Gutenberg-Richter b-value with an uncertainty, remove aftershocks, and compare regions.

This project describes past earthquakes. It does not predict when or where one will happen.

## Data source

[USGS Earthquake Catalog](https://earthquake.usgs.gov/fdsnws/event/1/)
