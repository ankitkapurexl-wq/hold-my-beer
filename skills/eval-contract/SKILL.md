---
name: eval-contract
description: Turns a customer's success metrics into an evaluation contract that defines when an AI system is done, made of a golden set, graders and rubrics, a calibrated model-based judge where needed, and pass/fail gates that run in CI on every prompt, model or retrieval change. Use before building, when a customer asks how quality will be proven, or when a model or prompt change needs a go/no-go decision.
license: MIT
argument-hint: "[use case]"
---

# Eval contract

The eval contract is the acceptance test for the deployment. The customer agrees to it before the build, so "done" is a number, not an opinion. It is also what makes model upgrades safe later.

## Inputs

Read `engagement/ENGAGEMENT.md`, `engagement/discovery.md` and `engagement/architecture.md` if present. You need the primary metric, guardrails and the cost of a wrong answer. If they are missing, recommend `discovery-interview` first.

## Steps

1. **Define the unit under test.** One input and its expected output or behaviour (an email to classify, a question to answer, a document to extract from, a task an agent must finish).
2. **Build the golden set** in `engagement/evals/golden.jsonl` (format: `assets/golden-example.jsonl`).
   - Start with 50–100 real cases, growing to 200–500. Include typical cases, hard cases, edge cases, adversarial cases, and cases where the right answer is "I don't know" or "escalate".
   - Tag every case (`slice`) so results can be broken down: language, document type, customer segment, difficulty.
   - Expected answers come from the customer's experts, not from the model. Record who labelled them.
   - Keep 20% as a held-out set that is not used while tuning prompts.
3. **Choose graders per metric**, cheapest reliable first:
   - **Exact or programmatic:** string match, JSON schema validity, numeric tolerance, unit tests, SQL result equality.
   - **Reference-based:** field-level precision and recall for extraction; retrieval hit rate at k.
   - **Model-based judge with a rubric** (`assets/rubric-template.md`) only where judgement is needed. Calibrate it first, following `references/llm-judge-calibration.md`.
   - **Human review** for a sample, to keep the judge honest.
4. **Set the gates** in `engagement/evals/gates.json`. Each gate has a metric, an aggregate (mean, pass rate or p95), a threshold and an optional slice. Include:
   - the primary quality metric, overall and for the riskiest slice
   - safety guardrails (for example: no unsupported claims, correct escalation)
   - latency p95 and cost per case
5. **Write the contract** `engagement/evals/CONTRACT.md` from `assets/contract-template.md` and get the customer's named sign-off on thresholds.
6. **Wire it into CI.** The eval runner writes `results.jsonl`; the gate script fails the build when any gate fails:
   ```bash
   python3 scripts/eval_gate.py --results engagement/evals/results.jsonl --gates engagement/evals/gates.json
   ```
   The script is standard-library Python, works offline and prints a gate table. Run it on every change to prompts, models, retrieval settings or tools.
7. **Plan online evaluation:** sample production traffic for review, track user corrections and escalations, and add real failures back to the golden set each week.

## Rules

- Never tune prompts on the held-out set.
- A metric without a threshold is not a gate.
- Report results per slice, not only overall. Averages hide the failures customers notice.
- Golden-set files may contain customer data: keep them in the customer's repo, with the same access controls as the source data.

## Done when

- [ ] `golden.jsonl` has at least 50 labelled cases with slices, plus a held-out split
- [ ] Every metric has a grader; any model judge is calibrated against human labels
- [ ] `gates.json` exists and `eval_gate.py` runs in CI
- [ ] `CONTRACT.md` is signed off by a named customer owner
- [ ] `ENGAGEMENT.md` eval status is updated
