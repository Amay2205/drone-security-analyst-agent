
import json
from pathlib import Path


class EventSearch:

    def __init__(self, index_path):
        self.index_path = Path(index_path)
        self.events = self._load_events()

    def _load_events(self):
        with open(self.index_path, "r", encoding="utf-8") as file:
            return json.load(file)

    def search_by_location(self, location):
        return [
            event for event in self.events
            if event["location"]
            and location.lower() in event["location"].lower()
        ]

    def search_by_description(self, keyword):
        return [
            event for event in self.events
            if keyword.lower() in event["description"].lower()
        ]

    def search_by_time(self, start_time, end_time):
        results = []

        for event in self.events:
            timestamp = event["timestamp"]

            if timestamp and start_time <= timestamp <= end_time:
                results.append(event)

        return results


if __name__ == "__main__":

    project_root = Path(__file__).resolve().parents[2]

    index_path = project_root / "data" / "event_index.json"

    search = EventSearch(index_path)

    print("\n--- Search: Main Gate ---")
    for event in search.search_by_location("Main Gate"):
        print(event)

    print("\n--- Search: Motorcycle ---")
    for event in search.search_by_description("motorcycle"):
        print(event)

    print("\n--- Search: Time Range ---")
    for event in search.search_by_time(
        "2026-11-27T00:00:00",
        "2026-11-27T00:02:00"
    ):
        print(event)
