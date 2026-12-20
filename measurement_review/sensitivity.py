"""Aggregate certificate-label sensitivity; read only the four scenario fields."""
import argparse
import csv
import json
from collections import Counter
from pathlib import Path

FIELDS = ("historical_label", "scenario_label_low_altitude",
          "scenario_label_high_H1b_H1c_H2d", "conditional_2024_label")
AUDIT = Path(__file__).resolve().parents[1] / "stage_c_evidence_gate" / "DPE_TREATMENT_AUDIT.csv"
LABELS = frozenset("ABCDEFG")


def read_counts(path):
    counts = Counter()
    with Path(path).open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if not set(FIELDS).issubset(reader.fieldnames or ()):
            raise ValueError("Missing required audit columns")
        for index, row in enumerate(reader, 2):
            b, lo, hi, fixed = (row[k] for k in FIELDS)
            if any(v not in LABELS for v in (b, lo, hi)) or fixed not in {lo, hi, "UNRESOLVED"}:
                raise ValueError(f"Unknown or inconsistent scenario label at CSV line {index}")
            fg = {"F", "G"}
            counts[(b in fg, lo in fg, hi in fg,
                    None if fixed == "UNRESOLVED" else fixed in fg)] += 1
    if not counts:
        raise ValueError("No certificate rows")
    return counts


def summarize(counts, fix_observed=False):
    """Independent per-certificate assignments; not a geographic assignment."""
    pairs = {(0, 0)}
    start = sum(n for (b, _, _, _), n in counts.items() if b)
    for (b, lo, hi, fixed), n in counts.items():
        options = {fixed} if fix_observed and fixed is not None else {lo, hi}
        increments = {(int(b and not v), int(not b and v)) for v in options}
        for _ in range(n):
            pairs = {(x + dx, y + dy) for x, y in pairs for dx, dy in increments}
    totals = sorted({start - x + y for x, y in pairs})
    x_max, y_max = max(x for x, _ in pairs), max(y for _, y in pairs)
    return {
        "certificate_rows": sum(counts.values()), "historical_fg": start,
        "rows_held_at_conditional_prediction": sum(n for (*_, v), n in counts.items()
                                                   if fix_observed and v is not None),
        "fg_total_min_max": [totals[0], totals[-1]], "distinct_totals": len(totals),
        "exit_min_max": [min(x for x, _ in pairs), x_max],
        "entry_min_max": [min(y for _, y in pairs), y_max],
        "distinct_exit_entry_pairs": len(pairs),
        "fg_if_both_maxima_attainable": start - x_max + y_max if (x_max, y_max) in pairs else None,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--audit", type=Path, default=AUDIT)
    counts = read_counts(parser.parse_args().audit)
    print(json.dumps({label: summarize(counts, flag) for label, flag in
                      (("unrestricted", False), ("conditional", True))}, indent=2))


if __name__ == "__main__":
    main()
