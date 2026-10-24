from datetime import date

from earthquake_frequency_analysis.services.loader import month_chunks


def test_month_chunks_splits_by_calendar_month():
    chunks = list(month_chunks(date(2026, 1, 15), date(2026, 3, 10)))

    assert chunks == [
        (date(2026, 1, 15), date(2026, 2, 1)),
        (date(2026, 2, 1), date(2026, 3, 1)),
        (date(2026, 3, 1), date(2026, 3, 10)),
    ]


def test_month_chunks_empty_when_start_equals_end():
    assert list(month_chunks(date(2026, 1, 1), date(2026, 1, 1))) == []
