from datetime import datetime

from pydantic import BaseModel


class Earthquake(BaseModel):
    id: str
    time: datetime
    magnitude: float | None
    magnitude_type: str | None
    place: str | None
    latitude: float
    longitude: float
    depth_km: float | None
    status: str | None
    event_type: str | None
