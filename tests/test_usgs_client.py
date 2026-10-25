from datetime import UTC, date, datetime
from unittest.mock import Mock, patch

import pytest
import requests

from earthquake_frequency_analysis.clients.usgs import USGSClient, UsgsClientError

SAMPLE_FEATURE = {
    "id": "us7000abcd",
    "properties": {
        "mag": 5.4,
        "place": "10 km SW of Somewhere",
        "time": 1700000000000,
        "magType": "mww",
        "status": "reviewed",
        "type": "earthquake",
    },
    "geometry": {"type": "Point", "coordinates": [142.5, 38.3, 10.0]},
}


def test_parse_feature_maps_fields():
    quake = USGSClient.parse_feature(SAMPLE_FEATURE)

    assert quake.id == "us7000abcd"
    assert quake.magnitude == 5.4
    assert quake.longitude == 142.5
    assert quake.latitude == 38.3
    assert quake.depth_km == 10.0
    assert quake.time == datetime(2023, 11, 14, 22, 13, 20, tzinfo=UTC)


def test_parse_feature_handles_missing_magnitude():
    feature = {
        **SAMPLE_FEATURE,
        "properties": {**SAMPLE_FEATURE["properties"], "mag": None},
    }

    quake = USGSClient.parse_feature(feature)

    assert quake.magnitude is None


GET_PATH = "earthquake_frequency_analysis.clients.usgs.requests.get"


def make_response(payload: dict):
    response = Mock()
    response.json.return_value = payload
    response.raise_for_status.return_value = None
    return response


def test_fetch_events_returns_parsed_events():
    fake = make_response({"features": [SAMPLE_FEATURE]})

    with patch(GET_PATH, return_value=fake) as mock_get:
        events = USGSClient().fetch_events(
            date(2026, 10, 1), date(2026, 10, 8), min_magnitude=5.0
        )

    assert len(events) == 1
    assert events[0].id == "us7000abcd"
    params = mock_get.call_args.kwargs["params"]
    assert params["starttime"] == "2026-10-01"
    assert params["endtime"] == "2026-10-08"
    assert params["minmagnitude"] == 5.0


def test_fetch_events_returns_empty_list_when_no_events():
    fake = make_response({"features": []})

    with patch(GET_PATH, return_value=fake):
        events = USGSClient().fetch_events(date(2026, 10, 1), date(2026, 10, 8))

    assert events == []


def test_fetch_events_raises_on_network_error():
    with patch(GET_PATH, side_effect=requests.ConnectionError("network down")):
        with pytest.raises(UsgsClientError):
            USGSClient().fetch_events(date(2026, 10, 1), date(2026, 10, 8))


def test_fetch_events_raises_on_http_error():
    fake = make_response({})
    fake.raise_for_status.side_effect = requests.HTTPError("500 Server Error")

    with patch(GET_PATH, return_value=fake), pytest.raises(UsgsClientError):
        USGSClient().fetch_events(date(2026, 10, 1), date(2026, 10, 8))
