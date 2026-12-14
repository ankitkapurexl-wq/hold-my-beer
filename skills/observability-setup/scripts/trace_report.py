#!/usr/bin/env python3
"""Summarise AI request traces and check them against service-level targets.

Standard library only, offline. Input: JSON Lines traces (see references/what-to-trace.md).
Exit codes: 0 all targets met (or none given), 1 a target was missed, 2 bad input.
"""
import argparse
import json
import math
import sys
from collections import defaultdict


def fail(msg):
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(2)


def pct(vals, p):
    if not vals:
        return None
    s = sorted(vals)
    k = max(0, math.ceil(p / 100 * len(s)) - 1)
    return s[k]


def load(path):
    rows = []
    try:
        with open(path, encoding="utf-8") as f:
            for n, line in enumerate(f, 1):
                if line.strip():
                    try:
                        r = json.loads(line)
                    except json.JSONDecodeError as e:
                        fail(f"line {n}: {e}")
                    if not isinstance(r, dict) or "latency_ms" not in r:
                        fail(f"line {n}: each trace needs at least 'latency_ms'")
                    rows.append(r)
    except OSError as e:
        fail(str(e))
    if not rows:
        fail("no traces found")
    return rows


def summarise(rows, success_outcomes):
    n = len(rows)
    lat = [float(r["latency_ms"]) for r in rows]
    errors = sum(1 for r in rows if r.get("status") == "error")
    cost = sum(float(r.get("cost_usd") or 0) for r in rows)
    successes = sum(1 for r in rows if r.get("outcome") in success_outcomes)
    tool_calls = [t for r in rows for t in (r.get("tools") or [])]
    tool_fail = sum(1 for t in tool_calls if not t.get("ok", True))
    fb = [r.get("feedback") for r in rows if r.get("feedback")]
    tokens_in = sum(int(r.get("input_tokens") or 0) for r in rows)
    cached = sum(int(r.get("cached_input_tokens") or 0) for r in rows)
    return {
        "requests": n,
        "error_rate": round(errors / n, 4),
        "latency_p50_ms": pct(lat, 50), "latency_p95_ms": pct(lat, 95), "latency_p99_ms": pct(lat, 99),
        "input_tokens": tokens_in, "cached_share": round(cached / tokens_in, 3) if tokens_in else 0,
        "output_tokens": sum(int(r.get("output_tokens") or 0) for r in rows),
        "cost_total_usd": round(cost, 4),
        "cost_per_request_usd": round(cost / n, 6),
        "success_rate": round(successes / n, 4),
        "cost_per_success_usd": round(cost / successes, 6) if successes else None,
        "tool_calls": len(tool_calls),
        "tool_failure_rate": round(tool_fail / len(tool_calls), 4) if tool_calls else 0,
        "negative_feedback_rate": round(sum(1 for x in fb if x == "down") / len(fb), 4) if fb else None,
    }


CHECKS = [
    ("latency_p95_ms", "latency_p95_ms", "max"),
    ("error_rate_max", "error_rate", "max"),
    ("cost_per_request_max_usd", "cost_per_request_usd", "max"),
    ("cost_per_success_max_usd", "cost_per_success_usd", "max"),
    ("tool_failure_rate_max", "tool_failure_rate", "max"),
    ("negative_feedback_rate_max", "negative_feedback_rate", "max"),
    ("success_rate_min", "success_rate", "min"),
]


def evaluate(summary, slo):
    results = []
    for key, metric, kind in CHECKS:
        if key not in slo:
            continue
        actual, target = summary.get(metric), slo[key]
        if actual is None:
            ok = False
        else:
            ok = actual <= target if kind == "max" else actual >= target
        results.append({"target": key, "metric": metric, "actual": actual, "limit": target, "ok": ok})
    return results


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("traces")
    ap.add_argument("--slo", help="JSON file of targets")
    ap.add_argument("--by", help="field to break results down by, e.g. model or feature")
    ap.add_argument("--format", choices=["md", "json"], default="md")
    a = ap.parse_args(argv)
    rows = load(a.traces)
    slo = {}
    if a.slo:
        try:
            with open(a.slo, encoding="utf-8") as f:
                slo = json.load(f)
        except (OSError, json.JSONDecodeError) as e:
            fail(str(e))
    success = set(slo.get("success_outcomes", ["resolved"]))
    overall = summarise(rows, success)
    groups = {}
    if a.by:
        g = defaultdict(list)
        for r in rows:
            g[str(r.get(a.by, "(none)"))].append(r)
        groups = {k: summarise(v, success) for k, v in sorted(g.items())}
    checks = evaluate(overall, slo)
    missed = [c for c in checks if not c["ok"]]
    if a.format == "json":
        print(json.dumps({"overall": overall, "by": groups, "checks": checks}, indent=2))
    else:
        print("## Overall")
        for k, v in overall.items():
            print(f"- {k}: {v}")
        if groups:
            cols = ["requests", "error_rate", "latency_p95_ms", "cost_per_request_usd", "cost_per_success_usd", "success_rate"]
            print(f"\n## By {a.by}\n| {a.by} | " + " | ".join(cols) + " |")
            print("|---|" + "---|" * len(cols))
            for k, s in groups.items():
                print(f"| {k} | " + " | ".join(str(s[c]) for c in cols) + " |")
        if checks:
            print("\n## Targets\n| target | actual | limit | result |\n|---|---|---|---|")
            for c in checks:
                print(f"| {c['target']} | {c['actual']} | {c['limit']} | {'pass' if c['ok'] else 'MISS'} |")
    return 1 if missed else 0


if __name__ == "__main__":
    sys.exit(main())
