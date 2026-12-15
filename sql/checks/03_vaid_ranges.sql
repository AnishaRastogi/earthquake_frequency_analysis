-- Check 3: Values within physically possible ranges
-- Expectation: 0 violations in every column.
-- Depth can be slightly negative (events under mountains), so only below -10 km is invalid.
-- The deepest recorded earthquakes are around 700 km, so deeper than 800 km is suspicious.
-- The load asked USGS for magnitude >= 4.5, so anything below checks the pipeline itself.

SELECT
    count(*) FILTER (WHERE latitude  NOT BETWEEN -90  AND 90)   AS bad_latitude,
    count(*) FILTER (WHERE longitude NOT BETWEEN -180 AND 180)  AS bad_longitude,
    count(*) FILTER (WHERE depth_km < -10)                      AS bad_depth_negative,
    count(*) FILTER (WHERE depth_km > 800)                      AS bad_depth_too_deep,
    count(*) FILTER (WHERE magnitude NOT BETWEEN 0 AND 10)      AS bad_magnitude,
    count(*) FILTER (WHERE magnitude < 4.5)                     AS below_load_filter,
    count(*) FILTER (WHERE event_time > now())                  AS in_the_future
FROM earthquakes;