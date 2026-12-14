---
name: observability-setup
description: Sets up tracing, metrics and alerts for an AI system and checks latency, cost per outcome and error targets from traces with a script. Use before go-live, or when a system is slow, costly or failing silently.
license: MIT
argument-hint: "[path to traces file]"
---

# Observability setup

AI systems fail quietly: answers get worse, costs creep up, a tool starts timing out, and nobody notices until a customer does. This skill decides what to record for every request, which targets matter, and checks them from the traces with a repeatable script.

## Inputs

`engagement/architecture.md` or `engagement/agent-spec.md` (the steps to trace), `engagement/evals/CONTRACT.md` (quality targets), `engagement/cost-model.md` (cost targets) and the customer's existing monitoring stack. Read `references/what-to-trace.md`.

## Steps

1. **Use the customer's stack** – their tracing, logging and alerting tools – so the owner after handover already knows them. Prefer open standards such as OpenTelemetry where the stack supports them.
2. **Trace every request end to end:** one trace per user request, with a span for each model call, retrieval, tool call and guardrail check. Record the fields in `references/what-to-trace.md`: model and version, tokens in and out, cached tokens, latency, cost, tool names, outcome, and a request ID that links to user feedback.
3. **Protect what you record.** Log sizes, IDs and outcomes by default. Log prompts and outputs only where the customer allows, with personal data masked, limited retention and restricted access.
4. **Set targets (service levels)** with the owner: latency p95, error rate, cost per request and per successful outcome, tool failure rate, and an online quality signal (user thumbs, corrections, escalations, sampled reviews). Write them in `assets/slo-example.json` format.
5. **Check traces against the targets:**
   ```bash
   python3 scripts/trace_report.py traces.jsonl --slo engagement/slo.json
   python3 scripts/trace_report.py traces.jsonl --slo engagement/slo.json --by model --format json
   ```
   The script reports request count, error rate, latency p50/p95/p99, tokens, cost per request and per successful outcome, tool failures, and a breakdown by model or any other field. It exits with code 1 when a target is missed, so it can run on a schedule or in CI.
6. **Build three views:** an operations dashboard (traffic, errors, latency, cost), a quality view (online signals, eval results over time, top failure reasons), and a cost view (by model, feature and customer segment).
7. **Alert on symptoms users feel,** not on every error: target breaches sustained over a window, cost spikes, a jump in escalations or refusals. Each alert names an owner and links to a runbook step.
8. Record the setup in `engagement/observability.md` and link it from `deploy-runbook`.

## Rules

- No secrets, tokens or full personal data in traces. Mask before export.
- Every alert has an owner and an action. Alerts nobody acts on get deleted.
- Keep the trace schema stable; changing field names breaks dashboards and reports.

## Done when

- [ ] Every request produces a trace with model, tokens, latency, cost, tools and outcome
- [ ] Logging of content is agreed with the customer and masked
- [ ] Targets are agreed and checked by `trace_report.py`
- [ ] Dashboards and alerts exist with named owners

## Next

`deploy-runbook` for go-live monitoring; `exec-readout` uses these numbers.
