#!/usr/bin/env python3
"""Check a golden evaluation set and write a stable, stratified held-out split.

Standard library only, offline. Input: JSON Lines with id, input, expected, slice, labelled_by.
Exit codes: 0 ok (warnings allowed), 1 errors found, 2 bad input.
"""
import argparse
import hashlib
import json
import os
import sys
from collections import Counter, defaultdict

REQUIRED = ("id", "input", "expected", "slice", "labelled_by")


def load(path):
    rows = []
    try:
        with open(path, encoding="utf-8") as f:
            for n, line in enumerate(f, 1):
                if not line.strip():
                    continue
                try:
                    obj = json.loads(line)
                except json.JSONDecodeError as e:
                    print(f"error: line {n}: {e}", file=sys.stderr)
                    sys.exit(2)
                if not isinstance(obj, dict):
                    print(f"error: line {n} is not a JSON object", file=sys.stderr)
                    sys.exit(2)
                obj["_line"] = n
                rows.append(obj)
    except OSError as e:
        print(f"error: {e}", file=sys.stderr)
        sys.exit(2)
    return rows


def stable_hash(text, seed):
    return int(hashlib.sha256(f"{seed}:{text}".encode()).hexdigest()[:12], 16)


def check(rows, min_per_slice):
    errors, warnings = [], []
    ids = Counter(r.get("id") for r in rows)
    for r in rows:
        missing = [k for k in REQUIRED if k not in r or r[k] in (None, "", [], {})]
        if missing:
            errors.append(f"line {r['_line']}: missing {', '.join(missing)}")
        if not isinstance(r.get("slice", []), list):
            errors.append(f"line {r['_line']}: slice must be a list")
    for i, c in ids.items():
        if c > 1:
            errors.append(f"id {i!r} appears {c} times")
    inputs = Counter(json.dumps(r.get("input"), sort_keys=True) for r in rows)
    dup_inputs = sum(c - 1 for c in inputs.values() if c > 1)
    if dup_inputs:
        warnings.append(f"{dup_inputs} cases repeat an identical input (they can leak across the split)")
    slices = Counter(s for r in rows for s in (r.get("slice") or []) if isinstance(r.get("slice"), list))
    for s, c in sorted(slices.items()):
        if c < min_per_slice:
            warnings.append(f"slice '{s}' has {c} cases (minimum {min_per_slice})")
    behaviours = sum(1 for r in rows if isinstance(r.get("expected"), dict) and "behaviour" in r["expected"])
    if rows and behaviours == 0:
        warnings.append("no refuse/escalate cases (expected.behaviour): add cases where the right answer is not to answer")
    agree = [r for r in rows if isinstance(r.get("labels"), dict) and len(r["labels"]) >= 2]
    agreement = None
    if agree:
        same = sum(1 for r in agree if len({json.dumps(v, sort_keys=True) for v in r["labels"].values()}) == 1)
        agreement = round(same / len(agree), 3)
        if agreement < 0.8:
            warnings.append(f"labeller agreement {agreement:.0%} on {len(agree)} double-labelled cases: fix the labelling guide")
    labellers = Counter(r.get("labelled_by") for r in rows)
    if rows and len(labellers) == 1:
        warnings.append("one labeller for every case: double-label a sample")
    return errors, warnings, slices, agreement, labellers


def split(rows, frac, seed):
    groups = defaultdict(list)
    for r in rows:
        key = (r.get("slice") or ["_none"])
        groups[tuple(sorted(key))].append(r)
    held = set()
    for g in groups.values():
        g.sort(key=lambda r: stable_hash(str(r.get("id")), seed))
        k = round(len(g) * frac)
        if len(g) >= 2 and k == 0 and frac > 0:
            k = 1
        held.update(str(r.get("id")) for r in g[:k])
    for r in rows:
        r["split"] = "heldout" if str(r.get("id")) in held else "dev"
    return rows


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("path")
    ap.add_argument("--min-per-slice", type=int, default=5)
    ap.add_argument("--heldout", type=float, default=0.2, help="share held out, 0 to 0.5")
    ap.add_argument("--seed", default="hold-my-beer")
    ap.add_argument("--write-split", action="store_true", help="write <name>.dev.jsonl and <name>.heldout.jsonl")
    a = ap.parse_args(argv)
    if not 0 <= a.heldout <= 0.5:
        print("error: --heldout must be between 0 and 0.5", file=sys.stderr)
        return 2
    rows = load(a.path)
    if not rows:
        print("error: no cases found", file=sys.stderr)
        return 2
    errors, warnings, slices, agreement, labellers = check(rows, a.min_per_slice)
    split(rows, a.heldout, a.seed)
    c = Counter(r["split"] for r in rows)
    print(f"cases: {len(rows)}  dev: {c['dev']}  heldout: {c['heldout']}  labellers: {len(labellers)}"
          + (f"  agreement: {agreement:.0%}" if agreement is not None else ""))
    print("| slice | cases |")
    print("|---|---|")
    for s, n in sorted(slices.items(), key=lambda x: -x[1]):
        print(f"| {s} | {n} |")
    for w in warnings:
        print(f"warning: {w}")
    for e in errors:
        print(f"error: {e}")
    if errors:
        return 1
    if a.write_split:
        base = a.path[:-6] if a.path.endswith(".jsonl") else a.path
        for name in ("dev", "heldout"):
            out = f"{base}.{name}.jsonl"
            with open(out, "w", encoding="utf-8") as f:
                for r in rows:
                    if r["split"] == name:
                        f.write(json.dumps({k: v for k, v in r.items() if k != "_line"}, ensure_ascii=False) + "\n")
            print(f"wrote {os.path.basename(out)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
