#!/usr/bin/env python3
"""Self-test for the bundled scripts. Standard library only."""
import json
import os
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GATE = os.path.join(ROOT, "skills", "eval-contract", "scripts", "eval_gate.py")
GATES = os.path.join(ROOT, "skills", "eval-contract", "assets", "gates-example.json")


def run(results):
    with tempfile.NamedTemporaryFile("w", suffix=".jsonl", delete=False) as f:
        for r in results:
            f.write(json.dumps(r) + "\n")
        path = f.name
    try:
        return subprocess.run([sys.executable, GATE, "--results", path, "--gates", GATES], capture_output=True, text=True).returncode
    finally:
        os.unlink(path)


def case(i, slices, correct, grounded=1, latency=2.0, cost=0.004):
    return {"id": f"c{i}", "slice": slices, "metrics": {"correct": correct, "grounded": grounded, "latency_s": latency, "cost_usd": cost}}


good = [case(i, ["en", s], 1) for i, s in enumerate(["typical", "hard", "abstain", "adversarial"] * 10)]
bad = good[:-1] + [case(99, ["en", "adversarial"], 0)]

assert run(good) == 0, "all-passing results should exit 0"
assert run(bad) == 1, "a failing adversarial case should exit 1"
print("selftest passed")
