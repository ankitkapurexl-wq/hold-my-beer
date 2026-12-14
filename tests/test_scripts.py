"""Unit tests for the scripts bundled with the skills. Standard library only.

Run: python3 -m unittest discover -s tests -v
"""
import json
import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = os.path.join(ROOT, "skills")


def run(script, *args, cwd=None):
    p = subprocess.run([sys.executable, os.path.join(S, script), *args], capture_output=True, text=True, cwd=cwd)
    return p.returncode, p.stdout, p.stderr


def write(path, text):
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


class UseCaseScorecard(unittest.TestCase):
    SCRIPT = "use-case-scorecard/scripts/score_use_cases.py"
    EXAMPLE = os.path.join(S, "use-case-scorecard/assets/use-cases-example.json")

    def test_example_ranks_quick_win_first_and_blocks_missing_data(self):
        code, out, _ = run(self.SCRIPT, self.EXAMPLE, "--format", "json")
        self.assertEqual(code, 0)
        rows = json.loads(out)
        self.assertEqual(rows[0]["id"], "UC1")
        self.assertEqual(rows[0]["quadrant"], "quick win")
        self.assertEqual(rows[-1]["id"], "UC4")
        self.assertIn("data readiness 1", rows[-1]["blocked"])

    def test_rejects_out_of_range_score(self):
        with tempfile.TemporaryDirectory() as d:
            p = write(os.path.join(d, "c.json"), json.dumps({"candidates": [
                {"id": "A", "value": 6, "feasibility": 3, "data_readiness": 3, "risk": 3, "time_to_value": 3}]}))
            code, _, err = run(self.SCRIPT, p)
            self.assertEqual(code, 2)
            self.assertIn("1 to 5", err)

    def test_rejects_duplicate_ids(self):
        c = {"id": "A", "value": 3, "feasibility": 3, "data_readiness": 3, "risk": 3, "time_to_value": 3}
        with tempfile.TemporaryDirectory() as d:
            p = write(os.path.join(d, "c.json"), json.dumps({"candidates": [c, c]}))
            self.assertEqual(run(self.SCRIPT, p)[0], 2)

    def test_csv_output_has_header(self):
        code, out, _ = run(self.SCRIPT, self.EXAMPLE, "--format", "csv")
        self.assertEqual(code, 0)
        self.assertTrue(out.startswith("rank,id,score"))


class DataProfile(unittest.TestCase):
    SCRIPT = "data-readiness-audit/scripts/profile_data.py"
    SAMPLE = os.path.join(S, "data-readiness-audit/assets/sample-tickets.csv")

    def test_flags_duplicates_missing_and_personal_data(self):
        code, out, _ = run(self.SCRIPT, self.SAMPLE, "--key", "ticket_id", "--date", "created_at", "--format", "json")
        self.assertEqual(code, 0)
        p = json.loads(out)
        self.assertEqual(p["rows"], 11)
        self.assertEqual(p["duplicates"]["extra_rows"], 1)
        cols = {c["name"]: c for c in p["columns"]}
        self.assertIn("email", cols["customer_email"]["pii_flags"])
        self.assertIn("card_like", cols["body"]["pii_flags"])
        self.assertGreater(cols["customer_email"]["missing_share"], 0.5)
        self.assertEqual(p["dates"]["newest"], "2026-10-07")

    def test_never_prints_raw_personal_values(self):
        code, out, _ = run(self.SCRIPT, self.SAMPLE)
        self.assertEqual(code, 0)
        self.assertNotIn("@example.com", out)
        self.assertNotIn("4242", out)

    def test_jsonl_input(self):
        with tempfile.TemporaryDirectory() as d:
            p = write(os.path.join(d, "s.jsonl"), '{"id": 1, "text": "hello"}\n{"id": 2, "text": null}\n')
            code, out, _ = run(self.SCRIPT, p, "--format", "json")
            self.assertEqual(code, 0)
            self.assertEqual(json.loads(out)["rows"], 2)

    def test_missing_key_column_is_bad_input(self):
        self.assertEqual(run(self.SCRIPT, self.SAMPLE, "--key", "nope")[0], 2)


class GoldenCheck(unittest.TestCase):
    SCRIPT = "golden-dataset/scripts/golden_check.py"
    EXAMPLE = os.path.join(S, "golden-dataset/assets/golden-example.jsonl")

    def test_example_passes_and_split_is_stable(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "golden.jsonl")
            write(p, open(self.EXAMPLE, encoding="utf-8").read())
            code, out, _ = run(self.SCRIPT, p, "--min-per-slice", "3", "--write-split")
            self.assertEqual(code, 0, out)
            first = open(os.path.join(d, "golden.heldout.jsonl"), encoding="utf-8").read()
            run(self.SCRIPT, p, "--min-per-slice", "3", "--write-split")
            self.assertEqual(first, open(os.path.join(d, "golden.heldout.jsonl"), encoding="utf-8").read())
            dev = open(os.path.join(d, "golden.dev.jsonl"), encoding="utf-8").read().splitlines()
            held = first.splitlines()
            self.assertEqual(len(dev) + len(held), 30)
            self.assertTrue(0 < len(held) < len(dev))
            ids_dev = {json.loads(x)["id"] for x in dev}
            ids_held = {json.loads(x)["id"] for x in held}
            self.assertFalse(ids_dev & ids_held)

    def test_reports_agreement(self):
        _, out, _ = run(self.SCRIPT, self.EXAMPLE, "--min-per-slice", "3")
        self.assertIn("agreement: 83%", out)

    def test_duplicate_ids_and_missing_fields_fail(self):
        with tempfile.TemporaryDirectory() as d:
            p = write(os.path.join(d, "g.jsonl"),
                      '{"id": "a", "input": {"q": 1}, "expected": {"x": 1}, "slice": ["en"], "labelled_by": "qa"}\n'
                      '{"id": "a", "input": {"q": 2}, "expected": {}, "slice": ["en"], "labelled_by": "qa"}\n')
            code, out, _ = run(self.SCRIPT, p)
            self.assertEqual(code, 1)
            self.assertIn("appears 2 times", out)
            self.assertIn("missing expected", out)


class McpScaffold(unittest.TestCase):
    SCRIPT = "mcp-server-scaffold/scripts/scaffold_mcp.py"
    SPEC = os.path.join(S, "mcp-server-scaffold/assets/tools-spec-example.json")

    def test_generates_server_whose_tests_pass(self):
        with tempfile.TemporaryDirectory() as d:
            out = os.path.join(d, "srv")
            code, _, err = run(self.SCRIPT, self.SPEC, "--out", out)
            self.assertEqual(code, 0, err)
            for f in ("tools.py", "server.py", "test_tools.py", "README.md", "pyproject.toml"):
                self.assertTrue(os.path.exists(os.path.join(out, f)), f)
            compile(open(os.path.join(out, "server.py")).read(), "server.py", "exec")
            p = subprocess.run([sys.executable, "-m", "unittest", "-q"], cwd=out, capture_output=True, text=True)
            self.assertEqual(p.returncode, 0, p.stderr)
            self.assertIn("confirm", open(os.path.join(out, "tools.py")).read())

    def test_refuses_unbounded_string(self):
        spec = {"server_name": "x-api", "tools": [{"name": "do_thing", "kind": "read", "description": "Does a thing for testing purposes.",
                                                   "parameters": {"q": {"type": "string", "required": True}}}]}
        with tempfile.TemporaryDirectory() as d:
            p = write(os.path.join(d, "s.json"), json.dumps(spec))
            code, _, err = run(self.SCRIPT, p, "--out", os.path.join(d, "o"))
            self.assertEqual(code, 2)
            self.assertIn("bound", err)

    def test_refuses_non_empty_output(self):
        with tempfile.TemporaryDirectory() as d:
            write(os.path.join(d, "keep.txt"), "x")
            self.assertEqual(run(self.SCRIPT, self.SPEC, "--out", d)[0], 2)


class TraceReport(unittest.TestCase):
    SCRIPT = "observability-setup/scripts/trace_report.py"
    TRACES = os.path.join(S, "observability-setup/assets/traces-example.jsonl")
    SLO = os.path.join(S, "observability-setup/assets/slo-example.json")

    def test_example_meets_example_targets(self):
        code, out, _ = run(self.SCRIPT, self.TRACES, "--slo", self.SLO, "--by", "model", "--format", "json")
        self.assertEqual(code, 0)
        r = json.loads(out)
        self.assertEqual(r["overall"]["requests"], 200)
        self.assertEqual(set(r["by"]), {"large-model-2026-09", "small-model-2026-07"})
        self.assertTrue(all(c["ok"] for c in r["checks"]))

    def test_missed_target_exits_1(self):
        with tempfile.TemporaryDirectory() as d:
            slo = write(os.path.join(d, "slo.json"), json.dumps({"latency_p95_ms": 10}))
            code, out, _ = run(self.SCRIPT, self.TRACES, "--slo", slo)
            self.assertEqual(code, 1)
            self.assertIn("MISS", out)

    def test_percentiles(self):
        with tempfile.TemporaryDirectory() as d:
            t = write(os.path.join(d, "t.jsonl"), "".join(json.dumps({"latency_ms": i, "status": "ok", "outcome": "resolved", "cost_usd": 0.01}) + "\n" for i in range(1, 101)))
            code, out, _ = run(self.SCRIPT, t, "--format", "json")
            r = json.loads(out)["overall"]
            self.assertEqual((r["latency_p50_ms"], r["latency_p95_ms"], r["latency_p99_ms"]), (50.0, 95.0, 99.0))
            self.assertAlmostEqual(r["cost_per_success_usd"], 0.01)

    def test_bad_trace_is_bad_input(self):
        with tempfile.TemporaryDirectory() as d:
            t = write(os.path.join(d, "t.jsonl"), '{"status": "ok"}\n')
            self.assertEqual(run(self.SCRIPT, t)[0], 2)


class ExistingScripts(unittest.TestCase):
    def test_cost_model_example_runs(self):
        code, out, _ = run("cost-model/scripts/cost_model.py", os.path.join(S, "cost-model/assets/cost-inputs-example.json"))
        self.assertEqual(code, 0)
        self.assertTrue(out.strip())


if __name__ == "__main__":
    unittest.main()
