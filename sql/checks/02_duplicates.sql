-- Check 2: Possible duplicate events under different IDs
-- A pair counts as suspicious if two events are within 10 seconds,
-- 0.1 degrees of latitude and longitude, and 0.3 magnitude units of each other.

SELECT
    a.id                AS id_a,
    b.id                AS id_b,
    left(a.id, 2)       AS network_a,
    left(b.id, 2)       AS network_b,
    abs(extract(epoch FROM a.event_time - b.event_time)) AS seconds_apart,
    a.magnitude         AS mag_a,
    a.magnitude_type    AS type_a,
    b.magnitude         AS mag_b,
    b.magnitude_type    AS type_b,
    a.place
FROM earthquakes AS a
JOIN earthquakes AS b
    ON  a.id < b.id
    AND abs(extract(epoch FROM a.event_time - b.event_time)) <= 10
    AND abs(a.latitude  - b.latitude)  <= 0.1
    AND abs(a.longitude - b.longitude) <= 0.1
    AND abs(a.magnitude - b.magnitude) <= 0.3
ORDER BY seconds_apart;