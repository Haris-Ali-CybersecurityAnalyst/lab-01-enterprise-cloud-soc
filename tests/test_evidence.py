"""Recount the published results from the exported Sentinel records."""

import csv
import unittest
from collections import Counter
from pathlib import Path

DATA = Path(__file__).parents[1] / "evidence" / "data"


def rows(name):
    with open(DATA / name, newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


class EvidenceTest(unittest.TestCase):
    def test_incidents_and_alerts_agree(self):
        incidents = {r["incident"]: int(r["alerts"]) for r in rows("incidents.csv")}
        alerts = Counter(r["incident"] for r in rows("alerts.csv"))
        self.assertEqual(len(incidents), 6)
        self.assertEqual(sum(alerts.values()), 29)
        self.assertEqual(set(alerts), set(incidents))

    def test_each_operation_was_reported_two_or_three_times(self):
        reports = Counter(i for r in rows("alerts.csv") for i in r["operation_ids"].split())
        self.assertEqual(len(reports), 19)
        self.assertEqual(set(reports.values()), {2, 3})

    def test_automation_ran_twice_on_later_incidents(self):
        updates = Counter(r["incident"] for r in rows("automation-updates.csv"))
        self.assertEqual(sum(updates.values()), 27)
        self.assertEqual(updates, {"2": 3, "3": 6, "4": 6, "19": 6, "22": 6})


if __name__ == "__main__":
    unittest.main()
