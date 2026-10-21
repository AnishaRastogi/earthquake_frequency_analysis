from datetime import UTC, datetime

from earthquake_frequency_analysis.clients.usgs import USGSClient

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
