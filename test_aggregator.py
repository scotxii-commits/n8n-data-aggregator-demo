import unittest
from aggregator import SYNTHETIC_SOURCES, aggregate, dedupe, schema_drift


class TestAggregator(unittest.TestCase):
    def test_dedupe_normalises_case_and_spacing(self):
        listings = [
            {"title": "Python Dev", "company": "Example", "location": "Amman", "url": "https://example.com/1"},
            {"title": " python  dev ", "company": "EXAMPLE", "location": "Amman", "url": "https://example.com/1/"},
        ]
        self.assertEqual(len(dedupe(listings)), 1)

    def test_drift_reports_missing_and_extra(self):
        drift = schema_drift([{"title": "Agent", "company": "Demo", "salary": "x", "source": "board_b"}])
        self.assertEqual(drift["board_b"]["missing"], ["location", "url"])
        self.assertEqual(drift["board_b"]["extra"], ["salary"])

    def test_aggregate_synthetic_sources(self):
        result = aggregate(SYNTHETIC_SOURCES)
        self.assertEqual(result["input_count"], 4)
        self.assertEqual(len(result["listings"]), 3)

    def test_empty_title_is_skipped(self):
        self.assertEqual(dedupe([{"title": "", "company": "Demo"}]), [])


if __name__ == "__main__":
    unittest.main()
