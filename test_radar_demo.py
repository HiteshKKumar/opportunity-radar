import unittest
from dataclasses import replace

from radar_demo import SAMPLE, classify, process


class RadarTests(unittest.TestCase):

    def setUp(self):
        self.record = SAMPLE[0]

    def test_confirmed_match(self):
        self.assertEqual(
            classify(self.record), "matched"
        )

    def test_uncertain_eligibility(self):
        record = replace(
            self.record, eligibility="uncertain"
        )
        self.assertEqual(classify(record), "review")

    def test_closed_application(self):
        record = replace(
            self.record, application_status="closed"
        )
        self.assertEqual(classify(record), "excluded")

    def test_unpaid_opportunity(self):
        record = replace(
            self.record, funding="unpaid"
        )
        self.assertEqual(classify(record), "excluded")

    def test_unverified_opportunity(self):
        record = replace(
            self.record, verification="unverified"
        )
        self.assertEqual(classify(record), "review")

    def test_duplicate_normalization(self):
        duplicate = replace(
            self.record,
            title="  AI RESEARCH internship  "
        )
        result, duplicates = process(
            [self.record, duplicate]
        )
        self.assertEqual(duplicates, 1)
        self.assertEqual(len(result["matched"]), 1)

    def test_conflicting_duplicates(self):
        conflict = replace(
            self.record, eligibility="ineligible"
        )
        result, duplicates = process(
            [self.record, conflict]
        )
        self.assertEqual(duplicates, 1)
        self.assertEqual(len(result["review"]), 1)
        self.assertEqual(len(result["matched"]), 0)

    def test_distinct_cycles(self):
        record = replace(self.record, cycle="2028")
        result, duplicates = process(
            [self.record, record]
        )
        self.assertEqual(duplicates, 0)
        self.assertEqual(len(result["matched"]), 2)

    def test_empty_input(self):
        result, duplicates = process([])
        self.assertEqual(duplicates, 0)
        self.assertEqual(
            result,
            {
                "matched": [],
                "review": [],
                "excluded": []
            }
        )

    def test_sample_report(self):
        result, duplicates = process(SAMPLE)
        self.assertEqual(duplicates, 1)
        self.assertEqual(
            [
                len(result["matched"]),
                len(result["review"]),
                len(result["excluded"])
            ],
            [2, 2, 1]
        )


if __name__ == "__main__":
    unittest.main()
