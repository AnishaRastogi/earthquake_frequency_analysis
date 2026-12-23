# Data quality findings

Data: USGS earthquakes, M4.5+, 2021-01-01 to 2026-12-09, about 47,000 rows.

## Check 1: Completeness
No missing values in any optional column, and no blank place text.

## Check 2: Duplicates
10 pairs within 10 seconds, 0.1 degrees and 0.3 magnitude units.
- 6 pairs are 0 to 4 seconds apart, mostly reported by two networks (ak and us)
  or two USGS ID series: treated as one earthquake recorded twice.
- 4 pairs are 8 to 10 seconds apart, same network (us) and magnitude type (mb):
  treated as two real events (likely aftershocks or doublets).

Decision: events within 5 seconds count as duplicates. Keep the record with an
Mw-family magnitude; otherwise the us network record; otherwise the lower ID.
Applied in the silver view; the raw table stays unchanged.
Aftershocks are not duplicates and are handled by declustering in N1.

## Check 3: Valid ranges
0 violations: all latitudes, longitudes, depths and magnitudes are within
physical limits, no magnitude is below the 4.5 load filter, and no event
lies in the future. This confirms on all rows that parse_feature reads
coordinates and timestamps correctly.

## Check 4: Coverage
All 72 months from January 2021 to December 2026 have data; no gaps.
Typical month: about 480 to 700 events. December 2026 is partial (load ran
to 9 December, and USGS adds recent events with a delay).
Six months are well above typical: Jul 2025 (1,322), Aug 2021 (1,307),
Mar 2021 (1,262), Dec 2023 (1,117), Oct 2026 (928) and Feb 2021 (849).
Jul 2025 stays elevated for two more months (984, 802), the shape of a long
aftershock sequence. These peaks are real activity, not load errors.
Aftershock sequences will be removed by declustering in N1.
Open question: 2024 runs lower (mostly 450-550) than 2021-2022 (mostly
550-650). Natural variation or a catalogue change; not concluded.

## Check 5a: Magnitude types
mb (body-wave) is 80.6% of events but never exceeds 6.7; moment magnitudes
(mww, mwr, mw, mwb, mwc, mwp) are about 19% and cover all large events up to
8.8. mb saturates for large earthquakes.

## Check 5c: Moment magnitude share by magnitude
Share of events with an Mw-family magnitude: 6% at 4.5-5.0, 49% at 5.0-5.5,
89% at 5.5-6.0, 96% at 6.0-6.5, 99-100% from 6.5.
The catalogue switches from mb to Mw between 5.0 and 6.0.

Decision for N1: fit Gutenberg-Richter on Mw-family events from M6.0
(about 790 events), with M5.5 as a sensitivity check. Final threshold is the
higher of this and the magnitude of completeness.
Only 89 events of M7+ in six years worldwide, too few for regional rates:
load a longer history at a higher magnitude filter.

## Check 5b: Place text formats
66% follow "distance of town, region"; 28% have no comma (plain region names,
plus titled large events such as "2021 South Sandwich Islands Earthquake");
6% have other formats, such as "108km" without a space and US state
abbreviations ("CA") next to full names ("Alaska"). At least one place text
names the wrong country (Barishal labelled Pakistan).
Grouping by the text after the last comma shows "Japan" (2,441) and
"Japan region" (1,019) as two regions, and neighbouring islands on one
subduction zone (Guam, Northern Mariana Islands) separately.

Decision: place text is a display label only. Regions for N1 are derived
from latitude and longitude with a spatial join.

## Check 6: Event types
46,761 earthquakes, 9 volcanic eruptions and 3 landslides; no missing types.
Eruptions and landslides are real seismic events but not tectonic
earthquakes, so they don't follow Gutenberg-Richter.
Decision: the silver view keeps only event_type = 'earthquake'.

## Silver view: earthquakes_clean
Verified: 46,773 raw rows, 46,755 in the view. The 18 removed rows are exactly
the 6 duplicates (each dropped on the side the keep-rule predicts), 9 volcanic
eruptions and 3 landslides.

## Completeness magnitude (Mw events, 2021-2026)
Maximum curvature per year: 5.0 to 5.2; corrected (+0.2): 5.2 to 5.4.
Stable across years, so one threshold fits the whole period.
Threshold for N1: M6.0 on Mw events. It is the higher of the completeness
magnitude (5.4) and the scale switch (check 5c: only 49% of events have an Mw at
5.0-5.5, 89% at 5.5-6.0). Maximum curvature underestimates here because Mw
coverage fades in gradually; the Gutenberg-Richter curve confirms it, with the
Mw-only curve joining the straight line only at about 5.7-5.8.
M5.5 is kept as a sensitivity check.