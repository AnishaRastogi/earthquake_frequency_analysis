-- Silver layer: earthquakes with the Block 6 decisions applied.
-- 1. Only event_type = 'earthquake'.
-- 2. Duplicates (within 5 seconds, 0.1 degrees, 0.3 magnitude units) are dropped.
--    Of each pair, keep the Mw-family record, else the 'us' network, else the lower id.
-- 3. is_mw flags moment magnitudes (mww, mwr, mw, mwb, mwc, mwp) for N1.
-- The raw table earthquakes is never changed.

CREATE OR REPLACE VIEW earthquakes_clean AS
WITH ranked AS (
    SELECT
        e.*,
        CASE WHEN e.magnitude_type LIKE 'mw%' THEN 0 ELSE 1 END AS mw_rank,
        CASE WHEN left(e.id, 2) = 'us'       THEN 0 ELSE 1 END AS net_rank
    FROM earthquakes AS e
    WHERE e.event_type = 'earthquake'
)
SELECT
    r.id,
    r.event_time,
    r.magnitude,
    r.magnitude_type,
    r.magnitude_type LIKE 'mw%' AS is_mw,
    r.place,
    r.latitude,
    r.longitude,
    r.depth_km,
    r.status
FROM ranked AS r
WHERE NOT EXISTS (
    SELECT 1
    FROM ranked AS o
    WHERE o.id <> r.id
      AND o.event_time BETWEEN r.event_time - interval '5 seconds'
                           AND r.event_time + interval '5 seconds'
      AND abs(o.latitude  - r.latitude)  <= 0.1
      AND abs(o.longitude - r.longitude) <= 0.1
      AND abs(o.magnitude - r.magnitude) <= 0.3
      AND (o.mw_rank, o.net_rank, o.id) < (r.mw_rank, r.net_rank, r.id)
);