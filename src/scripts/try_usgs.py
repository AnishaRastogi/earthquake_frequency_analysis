import sys
from datetime import date, timedelta

from earthquake_frequency_analysis.clients.usgs import USGSClient

sys.stdout.reconfigure(errors="backslashreplace")

client = USGSClient()
end_date = date.today()
events = client.fetch_events(start=end_date - timedelta(days=30), end=end_date)
for event in events[0:4]:
    print(event.time, event.magnitude, event.place)
print(f"Fetched {len(events)} events")
