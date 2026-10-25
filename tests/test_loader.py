from datetime import date

import pytest

from earthquake_frequency_analysis.clients.usgs import UsgsClientError
from earthquake_frequency_analysis.services.loader import load_events, month_chunks


def test_month_chunks_splits_by_calendar_month():
    chunks = list(month_chunks(date(2026, 1, 15), date(2026, 3, 10)))

    assert chunks == [
        (date(2026, 1, 15), date(2026, 2, 1)),
        (date(2026, 2, 1), date(2026, 3, 1)),
        (date(2026, 3, 1), date(2026, 3, 10)),
    ]


def test_month_chunks_empty_when_start_equals_end():
    assert list(month_chunks(date(2026, 1, 1), date(2026, 1, 1))) == []


class FakeClient:
    def __init__(self, events_per_call: list) -> None:
        self.events_per_call = events_per_call
        self.calls = []

    def fetch_events(self, start, end, min_magnitude=4.5):
        self.calls.append((start, end, min_magnitude))
        return self.events_per_call


class FailingClient:
    def fetch_events(self, start, end, min_magnitude=4.5):
        raise UsgsClientError("USGS is down")


class FakeRepository:
    def __init__(self) -> None:
        self.saved = []

    def upsert_events(self, events: list) -> int:
        self.saved.extend(events)
        return len(events)


def test_load_events_fetches_each_month_and_saves_everything():
    client = FakeClient(events_per_call=["quake_a", "quake_b"])
    repository = FakeRepository()

    total = load_events(
        client, repository, date(2026, 1, 1), date(2026, 4, 1), min_magnitude=5.0
    )

    assert client.calls == [
        (date(2026, 1, 1), date(2026, 2, 1), 5.0),
        (date(2026, 2, 1), date(2026, 3, 1), 5.0),
        (date(2026, 3, 1), date(2026, 4, 1), 5.0),
    ]
    assert total == 6
    assert len(repository.saved) == 6


def test_load_events_stops_on_client_error():
    repository = FakeRepository()

    with pytest.raises(UsgsClientError):
        load_events(FailingClient(), repository, date(2026, 1, 1), date(2026, 3, 1))

    assert repository.saved == []
