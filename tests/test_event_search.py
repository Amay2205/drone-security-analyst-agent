
from pathlib import Path
import sys
import unittest

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from src.database.event_search import EventSearch


class TestEventSearch(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        index_path = PROJECT_ROOT / "data" / "event_index.json"
        cls.search = EventSearch(index_path)

    def test_search_by_location(self):
        results = self.search.search_by_location("Main Gate")

        self.assertTrue(len(results) > 0)

        frame_ids = [event["frame_id"] for event in results]

        self.assertEqual(frame_ids, [1, 2])

    def test_search_by_description(self):
        results = self.search.search_by_description("motorcycle")

        self.assertTrue(len(results) > 0)

    def test_search_by_time(self):
        results = self.search.search_by_time(
            "2026-11-27T00:00:00",
            "2026-11-27T00:00:02"
        )

        self.assertTrue(len(results) > 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
