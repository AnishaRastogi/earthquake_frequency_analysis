import logging
from datetime import UTC, date, datetime

import requests

from earthquake_frequency_analysis.models import Earthquake

logger = logging.getLogger(__name__)
USGS_URL = "https://earthquake.usgs.gov/fdsnws/event/1/query"


class UsgsClientError(Exception):
    """Raised when the USGS API cannot be reached or returns an error."""


class USGSClient:
    def __init__(self, base_url: str = USGS_URL, timeout: float = 30.0) -> None:
        self.base_url = base_url
        self.timeout = timeout

    def fetch_events(
        self, start: date, end: date, min_magnitude: float = 4.5
    ) -> list[Earthquake]:
        """Fetch earthquake events from the USGS API within the specified date range and minimum magnitude."""
        params = {
            "format": "geojson",
            "starttime": start.isoformat(),
            "endtime": end.isoformat(),
            "minmagnitude": min_magnitude,
            "orderby": "time-asc",
        }
        logger.info("Fetching USGS events %s to %s (M>=%s)", start, end, min_magnitude)

        try:
            response = requests.get(self.base_url, params=params, timeout=self.timeout)
            response.raise_for_status()
        except requests.RequestException as exc:
            raise UsgsClientError(f"USGS request failed: {exc}") from exc

        features = response.json().get("features", [])
        return [self.parse_feature(feature) for feature in features]

    @staticmethod
    def parse_feature(feature: dict) -> Earthquake:
        """Parse a single feature from the USGS API response into an Earthquake object."""
        props = feature["properties"]
        longitude, latitude, depth_km = feature["geometry"]["coordinates"]
        return Earthquake(
            id=feature["id"],
            time=datetime.fromtimestamp(props["time"] / 1000, tz=UTC),
            magnitude=props.get("mag"),
            magnitude_type=props.get("magType"),
            place=props.get("place"),
            latitude=latitude,
            longitude=longitude,
            depth_km=depth_km,
            status=props.get("status"),
            event_type=props.get("type"),
        )
