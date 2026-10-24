import logging
from collections.abc import Iterator
from datetime import date, timedelta

from earthquake_frequency_analysis.clients.usgs import USGSClient
from earthquake_frequency_analysis.repository.events import EventRepository

logger = logging.getLogger(__name__)


def month_chunks(start: date, end: date) -> Iterator[tuple[date, date]]:
    current = start
    while current < end:
        next_month = (current.replace(day=1) + timedelta(days=32)).replace(day=1)
        chunk_end = min(next_month, end)
        yield current, chunk_end
        current = chunk_end


def load_events(
    client: USGSClient,
    repository: EventRepository,
    start: date,
    end: date,
    min_magnitude: float = 4.5,
) -> int:
    total = 0
    for chunk_start, chunk_end in month_chunks(start, end):
        events = client.fetch_events(chunk_start, chunk_end, min_magnitude)
        written = repository.upsert_events(events)
        total += written
        logger.info("%s to %s: %d events", chunk_start, chunk_end, written)
    return total
