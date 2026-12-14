#!/usr/bin/env python3
"""Check that skill descriptions are distinct enough not to fire on the same request.

Standard library only, offline. Two checks:
1. Pairwise TF-IDF cosine similarity of descriptions. Above --fail the pair is an error;
   above --warn it is a warning.
2. A lexical routing proxy: each "should" prompt in evals/triggers.json is matched to the
   skill whose name and description share the most weighted words. This is a rough proxy
   for overlap, not a measure of how a real model routes; use it to find confusable pairs.
Exit codes: 0 ok, 1 a pair is above --fail.
"""
import argparse
import json
import math
import pathlib
import re
import sys
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
STOP = set("""a an and or the of to for in on with by from at as is are be it its this that these those when
use used using before after into any every each per what who how which where while can not no only than then
so if one two their them they your you our we customer customers ai system systems skill""".split())


def tokens(text):
    words = re.findall(r"[a-z][a-z0-9]+", text.lower().replace("-", " "))
    out = []
    for w in words:
        if w in STOP:
            continue
        for suf in ("ing", "ies", "es", "s"):
            if w.endswith(suf) and len(w) - len(suf) >= 4:
                w = w[: -len(suf)] + ("y" if suf == "ies" else "")
                break
        out.append(w)
    return out


def load_skills():
    skills = {}
    for d in sorted((ROOT / "skills").iterdir()):
        f = d / "SKILL.md"
        if not f.exists():
            continue
        m = re.search(r"^description:\s*(.+)$", f.read_text(encoding="utf-8"), re.M)
        skills[d.name] = (m.group(1) if m else "")
    return skills


def tfidf(docs):
    df = Counter(w for toks in docs.values() for w in set(toks))
    n = len(docs)
    vecs = {}
    for k, toks in docs.items():
        tf = Counter(toks)
        v = {w: (c / len(toks)) * math.log((1 + n) / (1 + df[w]) + 1) for w, c in tf.items()} if toks else {}
        norm = math.sqrt(sum(x * x for x in v.values())) or 1.0
        vecs[k] = {w: x / norm for w, x in v.items()}
    return vecs, df, n


def cos(a, b):
    return sum(x * b.get(w, 0.0) for w, x in a.items())


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--warn", type=float, default=0.30)
    ap.add_argument("--fail", type=float, default=0.55)
    a = ap.parse_args(argv)
    skills = load_skills()
    docs = {k: tokens(k + " " + v) for k, v in skills.items()}
    vecs, df, n = tfidf(docs)
    names = sorted(vecs)
    pairs = sorted(((cos(vecs[x], vecs[y]), x, y) for i, x in enumerate(names) for y in names[i + 1:]), reverse=True)
    errors = [(s, x, y) for s, x, y in pairs if s >= a.fail]
    warns = [(s, x, y) for s, x, y in pairs if a.warn <= s < a.fail]
    print(f"{len(names)} skills, {len(pairs)} pairs. Most similar descriptions:")
    print("| similarity | skill A | skill B |\n|---|---|---|")
    for s, x, y in pairs[:8]:
        print(f"| {s:.2f} | {x} | {y} |")

    trig = ROOT / "evals" / "triggers.json"
    if trig.exists():
        t = json.loads(trig.read_text(encoding="utf-8"))
        idf = {w: math.log((1 + n) / (1 + df[w]) + 1) for w in df}
        total = hits = 0
        confusions = Counter()
        for skill, entry in t.items():
            for prompt in entry.get("should", []):
                pt = set(tokens(prompt))
                scores = {k: sum(idf.get(w, 0) for w in pt & set(docs[k])) for k in docs}
                best = max(scores, key=lambda k: (scores[k], k == skill))
                total += 1
                if best == skill or scores[best] == 0:
                    hits += 1
                else:
                    confusions[(skill, best)] += 1
        print(f"\nLexical routing proxy: {hits}/{total} 'should' prompts match their own skill best ({hits / total:.0%}).")
        if confusions:
            print("Most confused pairs (prompt's skill → matched skill):")
            for (s, b), c in confusions.most_common(8):
                print(f"- {s} → {b}: {c}")
    for s, x, y in warns:
        print(f"warning: '{x}' and '{y}' descriptions are similar ({s:.2f}); make their 'Use when' clauses more distinct")
    for s, x, y in errors:
        print(f"error: '{x}' and '{y}' descriptions are too similar ({s:.2f})")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
