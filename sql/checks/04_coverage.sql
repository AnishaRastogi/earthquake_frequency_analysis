-- Check 4: Coverage over time
-- Expectation: every month from Jan 2021 to now has events, at a fairly steady level.
-- A month with 0 or very few events points to a failed load.
-- The current month is partial. Months are counted in UTC.

WITH months AS (
    SELECT generate_series(
        date '2021-01-01',
        date_trunc('month', now() AT TIME ZONE 'UTC')::date,
        interval '1 month'
    )::date AS month
),
counts AS (
    SELECT
        date_trunc('month', event_time AT TIME ZONE 'UTC')::date AS month,
        count(*) AS events
    FROM earthquakes
    GROUP BY 1
)
SELECT
    m.month,
    coalesce(c.events, 0) AS events
FROM months AS m
LEFT JOIN counts AS c USING (month)
ORDER BY m.month;