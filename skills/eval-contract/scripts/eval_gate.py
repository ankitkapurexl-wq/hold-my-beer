#!/usr/bin/env python3
"""Evaluation gate: fail the build when any agreed gate fails.

Standard library only. No network access. Safe to run in CI.

results.jsonl  one JSON object per evaluated case, for example:
  {"id": "c-001", "slice": ["en", "hard"], "metrics": {"correct": 1, "grounded": 1, "latency_s": 2.1, "cost_usd": 0.004}}

gates.json
  {"gates": [
    {"name": "Answer accuracy", "metric": "correct", "aggregate": "mean", "op": ">=", "threshold": 0.90},
    {"name": "Accuracy on hard cases", "metric": "correct", "aggregate": "mean", "op": ">=", "threshold": 0.80, "slice": "hard"},
    {"name": "Latency p95", "metric": "latency_s", "aggregate": "p95", "op": "<=", "threshold": 6.0}
  ]}

Aggregates: mean, pass_rate (share of cases where the metric is truthy), p50, p95, max, min.
Exit code 0 when every gate passes, 1 when any gate fails, 2 on bad input.
"""
import argparse
import json
import math
import sys


def load_results(path):
    rows = []
    with open(path, encoding="utf-8") as f:
        for n, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            try:
                row = json.loads(line)
            except json.JSONDecodeError as e:
                raise SystemExit(f"error: {path} line {n} is not valid JSON: {e}")
            if "metrics" not in row:
                raise SystemExit(f"error: {path} line {n} has no 'metrics' object")
            rows.append(row)
    if not rows:
        raise SystemExit(f"error: {path} has no results")
    return rows


def percentile(values, p):
    vals = sorted(values)
    k = max(0, math.ceil(p / 100 * len(vals)) - 1)
    return vals[k]


def aggregate(values, how):
    if how == "mean":
        return sum(values) / len(values)
    if how == "pass_rate":
        return sum(1 for v in values if v) / len(values)
    if how == "p50":
        return percentile(values, 50)
    if how == "p95":
        return percentile(values, 95)
    if how == "max":
        return max(values)
    if how == "min":
        return min(values)
    raise SystemExit(f"error: unknown aggregate '{how}'")


def in_slice(row, name):
    s = row.get("slice", [])
    if isinstance(s, str):
        s = [s]
    return name in s


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--results", required=True)
    ap.add_argument("--gates", required=True)
    ap.add_argument("--json", action="store_true", help="print machine-readable output")
    args = ap.parse_args()

    rows = load_results(args.results)
    with open(args.gates, encoding="utf-8") as f:
        gates = json.load(f).get("gates", [])
    if not gates:
        print("error: no gates defined", file=sys.stderr)
        return 2

    ops = {">=": lambda a, b: a >= b, "<=": lambda a, b: a <= b, ">": lambda a, b: a > b, "<": lambda a, b: a < b}
    report, failed = [], 0
    for g in gates:
        subset = [r for r in rows if not g.get("slice") or in_slice(r, g["slice"])]
        values = [r["metrics"][g["metric"]] for r in subset if g["metric"] in r["metrics"]]
        if not values:
            status, value = "NO DATA", None
            failed += 1
        else:
            value = aggregate(values, g.get("aggregate", "mean"))
            ok = ops[g.get("op", ">=")](value, g["threshold"])
            status = "PASS" if ok else "FAIL"
            failed += 0 if ok else 1
        report.append({"gate": g.get("name", g["metric"]), "slice": g.get("slice", "all"), "n": len(values),
                       "value": value, "op": g.get("op", ">="), "threshold": g["threshold"], "status": status})

    if args.json:
        print(json.dumps({"passed": failed == 0, "gates": report}, indent=2))
    else:
        w = max(len(r["gate"]) for r in report)
        print(f"{'Gate'.ljust(w)}  {'Slice':<10} {'N':>5}  {'Value':>9}  Rule        Status")
        for r in report:
            v = "-" if r["value"] is None else f"{r['value']:.4g}"
            rule = f"{r['op']} {r['threshold']}"
            print(f"{r['gate'].ljust(w)}  {str(r['slice']):<10} {r['n']:>5}  {v:>9}  {rule:<10}  {r['status']}")
        print(f"\n{len(report) - failed}/{len(report)} gates passed across {len(rows)} cases.")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
