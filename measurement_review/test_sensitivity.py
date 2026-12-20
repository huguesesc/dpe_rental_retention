import csv
from collections import Counter
from itertools import product
from pathlib import Path
import tempfile
import unittest

from sensitivity import AUDIT, FIELDS, read_counts, summarize


class SensitivityTests(unittest.TestCase):
    def test_pinned_input(self):
        counts = read_counts(AUDIT)
        for fixed, lo, exits, pairs, nfix, both in [
            (False, 72, 34, 351, 0, 84), (True, 73, 33, 338, 3, 85)
        ]:
            with self.subTest(fixed=fixed):
                r = summarize(counts, fixed)
                self.assertEqual((r["certificate_rows"], r["historical_fg"]), (318, 106))
                self.assertEqual(r["fg_total_min_max"], [lo, 110])
                self.assertEqual(r["distinct_totals"], 111-lo)
                self.assertEqual(r["exit_min_max"], [8, exits])
                self.assertEqual(r["entry_min_max"], [0, 12])
                self.assertEqual((r["distinct_exit_entry_pairs"], r["rows_held_at_conditional_prediction"],
                                  r["fg_if_both_maxima_attainable"]), (pairs, nfix, both))

    def test_against_brute_force_including_nonmonotone_scenarios(self):
        rows = [(0, 1, 0, None), (0, 1, 0, None), (1, 0, 1, 1), (1, 1, 1, None)]
        for fixed in (True, False):
            support = set()
            choices = [[v] if fixed and v is not None else [lo, hi] for b, lo, hi, v in rows]
            for state in product(*choices):
                exits = sum(b and not s for (b, *_), s in zip(rows, state))
                entries = sum(not b and s for (b, *_), s in zip(rows, state))
                support.add((exits, entries))
            r = summarize(Counter(rows), fixed)
            self.assertEqual(r["distinct_exit_entry_pairs"], len(support))
            totals = [2-x+y for x, y in support]
            self.assertEqual(r["fg_total_min_max"], [min(totals), max(totals)])

    def test_invalid_and_empty_are_not_reclassified_as_non_fg(self):
        header = list(FIELDS)
        for rows in ([header], [["historical_label"], ["G"]],
                     [header, ["", "A", "A", "UNRESOLVED"]],
                     [header, ["A", "B", "C", "D"]]):
            with self.subTest(rows=rows), tempfile.TemporaryDirectory() as d:
                p = Path(d) / "check.csv"
                with p.open("w", newline="") as f:
                    csv.writer(f).writerows(rows)
                with self.assertRaises(ValueError):
                    read_counts(p)


if __name__ == "__main__":
    unittest.main()
