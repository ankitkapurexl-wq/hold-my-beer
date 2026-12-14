#!/usr/bin/env python3
"""Profile a CSV or JSON Lines sample for AI data readiness. Standard library only, offline.

Prints a Markdown report (default) or JSON. Never prints raw values from columns
that look like personal data. Exit codes: 0 ok, 2 bad input.
"""
import argparse
import csv
import datetime as dt
import json
import re
import sys
from collections import Counter

PII = {
    "email": re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"),
    "phone": re.compile(r"(?:\+\d{1,3}[\s-]?)?(?:\d[\s-]?){9,13}\d"),
    "card_like": re.compile(r"\b(?:\d[ -]?){13,19}\b"),
}
DATE_FORMATS = ("%Y-%m-%d", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%d %H:%M:%S", "%d/%m/%Y", "%Y-%m-%dT%H:%M:%SZ")


def fail(msg):
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(2)


def load(path):
    try:
        if path.endswith((".jsonl", ".ndjson")):
            rows = []
            with open(path, encoding="utf-8") as f:
                for n, line in enumerate(f, 1):
                    if line.strip():
                        obj = json.loads(line)
                        if not isinstance(obj, dict):
                            fail(f"line {n} is not a JSON object")
                        rows.append({k: ("" if v is None else v if isinstance(v, str) else json.dumps(v)) for k, v in obj.items()})
            return rows
        with open(path, encoding="utf-8", newline="") as f:
            return list(csv.DictReader(f))
    except (OSError, json.JSONDecodeError, UnicodeDecodeError, csv.Error) as e:
        fail(str(e))


def parse_date(s):
    for fmt in DATE_FORMATS:
        try:
            return dt.datetime.strptime(s[:19] if "T" in s or " " in s else s, fmt)
        except ValueError:
            continue
    return None


def infer_type(vals):
    if not vals:
        return "empty"
    def all_match(fn):
        return all(fn(v) for v in vals)
    def is_int(v):
        return re.fullmatch(r"-?\d+", v) is not None
    def is_float(v):
        try:
            float(v)
            return True
        except ValueError:
            return False
    if all_match(is_int):
        return "integer"
    if all_match(is_float):
        return "number"
    if all_match(lambda v: parse_date(v) is not None):
        return "date"
    avg = sum(len(v) for v in vals) / len(vals)
    return "text" if avg > 40 else "category"


def luhn_ok(digits):
    total, alt = 0, False
    for d in reversed(digits):
        n = int(d)
        if alt:
            n *= 2
            if n > 9:
                n -= 9
        total += n
        alt = not alt
    return total % 10 == 0


def pii_hits(vals):
    hits = Counter()
    for v in vals:
        if PII["email"].search(v):
            hits["email"] += 1
        for m in PII["card_like"].finditer(v):
            digits = re.sub(r"\D", "", m.group())
            if 13 <= len(digits) <= 19 and luhn_ok(digits):
                hits["card_like"] += 1
                break
        else:
            if PII["phone"].search(v):
                hits["phone"] += 1
    return dict(hits)


def profile(rows, key=None, date=None):
    if not rows:
        fail("no rows found")
    cols = list(rows[0].keys())
    n = len(rows)
    out = {"rows": n, "columns": []}
    for c in cols:
        raw = [str(r.get(c) or "").strip() for r in rows]
        vals = [v for v in raw if v]
        t = infer_type(vals)
        hits = pii_hits(vals)
        col = {"name": c, "type": t, "missing_share": round(1 - len(vals) / n, 3), "distinct": len(set(vals)),
               "pii_flags": hits}
        if t in ("text", "category"):
            lens = sorted(len(v) for v in vals) or [0]
            col["length"] = {"min": lens[0], "median": lens[len(lens) // 2], "max": lens[-1]}
        if t == "category" and not hits:
            col["top_values"] = Counter(vals).most_common(5)
        if t in ("integer", "number") and vals:
            nums = sorted(float(v) for v in vals)
            col["range"] = {"min": nums[0], "median": nums[len(nums) // 2], "max": nums[-1]}
        out["columns"].append(col)
    if key:
        if key not in cols:
            fail(f"key column '{key}' not found")
        counts = Counter(r.get(key) for r in rows)
        dups = {k: v for k, v in counts.items() if v > 1}
        exact = n - len({json.dumps(r, sort_keys=True) for r in rows})
        out["duplicates"] = {"key": key, "duplicate_keys": len(dups), "extra_rows": sum(v - 1 for v in dups.values()),
                             "exact_duplicate_rows": exact}
    if date:
        if date not in cols:
            fail(f"date column '{date}' not found")
        ds = [d for d in (parse_date(str(r.get(date) or "")) for r in rows) if d]
        out["dates"] = {"column": date, "parsed_share": round(len(ds) / n, 3),
                        "oldest": min(ds).date().isoformat() if ds else None,
                        "newest": max(ds).date().isoformat() if ds else None,
                        "future_dated": sum(1 for d in ds if d > dt.datetime.now())}
    out["findings"] = findings(out)
    return out


def findings(p):
    f = []
    for c in p["columns"]:
        if c["missing_share"] >= 0.2:
            f.append(f"{c['name']}: {c['missing_share']:.0%} missing")
        if c["pii_flags"]:
            f.append(f"{c['name']}: looks like personal data ({', '.join(f'{k} in {v} rows' for k, v in c['pii_flags'].items())})")
        if c["distinct"] == 1 and p["rows"] > 1:
            f.append(f"{c['name']}: a single value in every row")
    d = p.get("duplicates")
    if d and (d["extra_rows"] or d["exact_duplicate_rows"]):
        f.append(f"{d['key']}: {d['duplicate_keys']} duplicated keys, {d['extra_rows']} extra rows ({d['exact_duplicate_rows']} exact copies)")
    dd = p.get("dates")
    if dd and dd["parsed_share"] < 1:
        f.append(f"{dd['column']}: {1 - dd['parsed_share']:.0%} of dates do not parse")
    if dd and dd["future_dated"]:
        f.append(f"{dd['column']}: {dd['future_dated']} future-dated rows")
    return f


def markdown(p, path):
    lines = [f"# Data profile: {path}", "", f"Rows: {p['rows']}  Columns: {len(p['columns'])}", "",
             "| Column | Type | Missing | Distinct | Length (min/median/max) | Personal-data flags | Top values |",
             "|---|---|---|---|---|---|---|"]
    for c in p["columns"]:
        ln = c.get("length")
        lens = f"{ln['min']}/{ln['median']}/{ln['max']}" if ln else ""
        flags = ", ".join(f"{k}:{v}" for k, v in c["pii_flags"].items())
        top = "; ".join(f"{v} ({k})" for v, k in c.get("top_values", []))
        lines.append(f"| {c['name']} | {c['type']} | {c['missing_share']:.0%} | {c['distinct']} | {lens} | {flags} | {top} |")
    if "duplicates" in p:
        d = p["duplicates"]
        lines += ["", f"Duplicates on `{d['key']}`: {d['duplicate_keys']} keys, {d['extra_rows']} extra rows, {d['exact_duplicate_rows']} exact copies"]
    if "dates" in p:
        d = p["dates"]
        lines += [f"Dates in `{d['column']}`: {d['oldest']} to {d['newest']}, {d['parsed_share']:.0%} parsed, {d['future_dated']} in the future"]
    lines += ["", "## Findings"] + ([f"- {x}" for x in p["findings"]] or ["- none"])
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("path")
    ap.add_argument("--key", help="column that should be unique, e.g. ticket_id")
    ap.add_argument("--date", help="date column to check range and freshness")
    ap.add_argument("--format", choices=["md", "json"], default="md")
    a = ap.parse_args(argv)
    p = profile(load(a.path), a.key, a.date)
    print(json.dumps(p, indent=2) if a.format == "json" else markdown(p, a.path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
