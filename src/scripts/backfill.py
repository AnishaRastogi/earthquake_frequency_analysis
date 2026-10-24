import logging
from datetime import date

from earthquake_frequency_analysis.clients.usgs import USGSClient
from earthquake_frequency_analysis.config import Settings
from earthquake_frequency_analysis.repository.events import EventRepository
from earthquake_frequency_analysis.services.loader import load_events

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

settings = Settings()
client = USGSClient()
repository = EventRepository(settings.database_url)

total = load_events(client, repository, start=date(2021, 1, 1), end=date.today())

print(f"Upserted {total} events")
print(f"Rows in table: {repository.count_events()}")
