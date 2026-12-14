#!/usr/bin/env python3
"""Rank candidate AI use cases from a JSON file. Standard library only, offline.

Input: {"weights": {...}, "candidates": [{"id", "name", "value", "feasibility",
        "data_readiness", "risk", "time_to_value", "reasons": {...}}]}
Scores are integers 1-5; risk is "higher is riskier" and is inverted.
Exit codes: 0 ok, 2 bad input.
"""
import argparse
import csv
import json
import sys

CRITERIA = ("value", "feasibility", "data_readiness", "risk", "time_to_value")
DEFAULT_WEIGHTS = {"value": 0.35, "feasibility": 0.2, "data_readiness": 0.2, "risk": 0.15, "time_to_value": 0.1}


def fail(msg):
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(2)


def score(c, weights):
    for k in CRITERIA:
        v = c.get(k)
        if not isinstance(v, int) or not 1 <= v <= 5:
            fail(f"{c.get('id', '?')}: '{k}' must be an integer from 1 to 5")
    adj = dict(c)
    adj["risk"] = 6 - c["risk"]  # invert: low risk scores high
    total = sum(weights[k] * adj[k] for k in CRITERIA) / sum(weights.values())
    ease = (c["feasibility"] + c["data_readiness"] + (6 - c["risk"]) + c["time_to_value"]) / 4
    if c["value"] >= 3 and ease >= 3:
        quadrant = "quick win"
    elif c["value"] >= 3:
        quadrant = "strategic bet"
    elif ease >= 3:
        quadrant = "fill-in"
    else:
        quadrant = "park"
    blocked = []
    if c["risk"] == 5:
        blocked.append("risk 5: needs a risk owner's approval before any build")
    if c["data_readiness"] == 1:
        blocked.append("data readiness 1: fix data access first")
    missing = [k for k in CRITERIA if not (c.get("reasons") or {}).get(k)]
    return {"id": c.get("id", "?"), "name": c.get("name", ""), "score": round(total, 2), "ease": round(ease, 2),
            "value": c["value"], "quadrant": quadrant, "blocked": "; ".join(blocked), "missing_reasons": ", ".join(missing)}


def rank(data):
    if not isinstance(data, dict) or not isinstance(data.get("candidates"), list) or not data["candidates"]:
        fail("input needs a non-empty 'candidates' list")
    weights = {**DEFAULT_WEIGHTS, **(data.get("weights") or {})}
    if set(weights) - set(CRITERIA):
        fail(f"unknown weight keys: {sorted(set(weights) - set(CRITERIA))}")
    if any(not isinstance(w, (int, float)) or w < 0 for w in weights.values()) or sum(weights.values()) == 0:
        fail("weights must be non-negative numbers with a positive sum")
    ids = [c.get("id") for c in data["candidates"]]
    if len(ids) != len(set(ids)):
        fail("candidate ids must be unique")
    rows = [score(c, weights) for c in data["candidates"]]
    rows.sort(key=lambda r: (bool(r["blocked"]), -r["score"], -r["value"]))
    for i, r in enumerate(rows, 1):
        r["rank"] = i
    return rows


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("path")
    ap.add_argument("--format", choices=["table", "csv", "json"], default="table")
    a = ap.parse_args(argv)
    try:
        with open(a.path, encoding="utf-8") as f:
            data = json.load(f)
    except (OSError, json.JSONDecodeError) as e:
        fail(str(e))
    rows = rank(data)
    cols = ["rank", "id", "score", "value", "ease", "quadrant", "blocked", "name"]
    if a.format == "json":
        print(json.dumps(rows, indent=2))
    elif a.format == "csv":
        w = csv.DictWriter(sys.stdout, fieldnames=cols + ["missing_reasons"], extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    else:
        print("| " + " | ".join(cols) + " |")
        print("|" + "---|" * len(cols))
        for r in rows:
            print("| " + " | ".join(str(r[c]) for c in cols) + " |")
        for r in rows:
            if r["missing_reasons"]:
                print(f"warning: {r['id']} has scores without reasons: {r['missing_reasons']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
