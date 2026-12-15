-- Check 5a: Magnitude types
SELECT
    magnitude_type,
    count(*)                                            AS events,
    round(100.0 * count(*) / sum(count(*)) OVER (), 1)  AS pct,
    min(magnitude)                                      AS min_mag,
    max(magnitude)                                      AS max_mag
FROM earthquakes
GROUP BY magnitude_type
ORDER BY events DESC;


-- Check 5b: Place text formats
SELECT
    CASE
        WHEN place ~ '^[0-9]+ km [NSEW]+ of .+, .+$' THEN 'distance, town, region'
        WHEN place LIKE '%,%'                         THEN 'other, with comma'
        ELSE                                               'no comma (region only)'
    END            AS place_format,
    count(*)       AS events,
    min(place)     AS example
FROM earthquakes
GROUP BY 1
ORDER BY events DESC;


-- Check 5c: Share of moment magnitudes per half-magnitude step
SELECT
    floor(magnitude * 2) / 2                                        AS mag_bin,
    count(*)                                                        AS events,
    round(100.0 * count(*) FILTER (WHERE magnitude_type LIKE 'mw%')
          / count(*), 1)                                            AS pct_mw
FROM earthquakes
GROUP BY 1
ORDER BY 1;