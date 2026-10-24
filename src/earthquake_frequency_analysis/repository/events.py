import psycopg

from earthquake_frequency_analysis.models import Earthquake

UPSERT_SQL = """
INSERT INTO earthquakes (
    id, event_time, magnitude, magnitude_type, place,
    latitude, longitude, depth_km, status, event_type, loaded_at
)
VALUES (
    %(id)s, %(time)s, %(magnitude)s, %(magnitude_type)s, %(place)s,
    %(latitude)s, %(longitude)s, %(depth_km)s, %(status)s, %(event_type)s, now()
)
ON CONFLICT (id) DO UPDATE SET
    event_time     = EXCLUDED.event_time,
    magnitude      = EXCLUDED.magnitude,
    magnitude_type = EXCLUDED.magnitude_type,
    place          = EXCLUDED.place,
    latitude       = EXCLUDED.latitude,
    longitude      = EXCLUDED.longitude,
    depth_km       = EXCLUDED.depth_km,
    status         = EXCLUDED.status,
    event_type     = EXCLUDED.event_type,
    loaded_at      = now()
"""


class EventRepository:
    def __init__(self, database_url: str) -> None:
        self.database_url = database_url

    def upsert_events(self, events: list[Earthquake]) -> int:
        if not events:
            return 0

        rows = [event.model_dump() for event in events]
        with psycopg.connect(self.database_url) as conn, conn.cursor() as cur:
            cur.executemany(UPSERT_SQL, rows)
        return len(rows)

    def count_events(self) -> int:
        with psycopg.connect(self.database_url) as conn:
            row = conn.execute("SELECT count(*) FROM earthquakes").fetchone()
        return row[0]
