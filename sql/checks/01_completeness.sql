-- Check 1: Completeness of optional columns
-- Expectation: magnitude is never missing, because the load filtered on magnitude >= 4.5.
-- Blank text ('' or spaces) counts as missing too, because it is not NULL but carries no information.

SELECT
    count(*)                                              AS total_rows,
    count(*) FILTER (WHERE magnitude IS NULL)             AS missing_magnitude,
    count(*) FILTER (WHERE magnitude_type IS NULL)        AS missing_magnitude_type,
    count(*) FILTER (WHERE place IS NULL)                 AS missing_place,
    count(*) FILTER (WHERE trim(place) = '')              AS blank_place,
    count(*) FILTER (WHERE depth_km IS NULL)              AS missing_depth,
    count(*) FILTER (WHERE status IS NULL)                AS missing_status
FROM earthquakes;