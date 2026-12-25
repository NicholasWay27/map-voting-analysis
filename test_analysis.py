import json
import unittest
from analyze import ROOT, classify, rank, report, summarize, wilson


def event(score="3 to 1", choice="Diesel", second="Deisel"):
    return {"Map1": "Raid", "Map2": second, "Choice": choice, "MapVote": score}


class VoteTests(unittest.TestCase):
    def test_second_option_selected(self):
        self.assertEqual(classify(event("4 o 0")), ("decisive", ("diesel", "raid")))

    def test_exclusions(self):
        for score, reason in [("1 to 1", "tie"), ("0 to 0", "tie"),
                              ("", "missing"), ("2:1", "malformed")]:
            self.assertEqual(classify(event(score))[0], reason)
        self.assertEqual(classify(event(choice="Other"))[0], "inconsistent")
        self.assertEqual(classify(event(choice="Raid", second="Raid "))[0], "inconsistent")
        self.assertEqual(classify(event(choice="Raid", second="Collateral"))[0], "ambiguous_variant")

    def test_threshold_and_balance(self):
        data = summarize([event()] * 20)
        self.assertEqual(len(rank(data, 20)), 2)
        self.assertEqual(rank(data, 21), [])
        data["audit"]["decisive"] += 1
        with self.assertRaises(ValueError):
            rank(data, 1)

    def test_interval(self):
        self.assertEqual(wilson(5, 10), [0.2366, 0.7634])
        with self.assertRaises(ValueError):
            wilson(1, 0)

    def test_report(self):
        logs = json.loads((ROOT / "summary.json").read_text())
        self.assertEqual(report(logs), json.loads((ROOT / "results.json").read_text()))
        self.assertEqual(rank(logs["A"], 30)[0]["map"], "diesel")
