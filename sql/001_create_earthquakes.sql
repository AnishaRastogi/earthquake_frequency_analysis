CREATE TABLE IF NOT EXISTS earthquakes (
    id  TEXT PRIMARY KEY,
    event_time  TIMESTAMPTZ NOT NULL,
    magnitude  DOUBLE PRECISION,
    magnitude_type  TEXT,
    place  TEXT,
    latitude  DOUBLE PRECISION NOT NULL,
    longitude DOUBLE PRECISION NOT NULL, 
    depth_km  DOUBLE PRECISION,
    status  TEXT,
    event_type  TEXT,
    loaded_at  TIMESTAMPTZ  NOT NULL DEFAULT now()

);


CREATE INDEX IF NOT EXISTS ids_earthquakes_event_time ON EARTHQUAKES (event_time);