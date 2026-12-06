---
name: cost-model
description: Estimates the running cost and capacity needs of an AI system per request and per month, across model tiers and vendors, including prompt caching, batch processing, model routing, retrieval and infrastructure, and checks peak throughput against rate limits, using a bundled offline calculator. Use for business cases, budget approvals, capacity planning, or when comparing design or vendor options.
license: MIT
argument-hint: "[scenario name]"
---

# Cost model

Customers approve budgets, not architectures. This skill turns the design into a cost per request, a monthly cost and a cost per business outcome, with the levers that change them.

## Inputs

Read `ENGAGEMENT.md` (volumes, success metric) and `engagement/architecture.md` (model calls per request, retrieval, tools). You need, per scenario:
- requests per month and peak requests per second
- model calls per request, and for each: input tokens, output tokens, share of input that is a cached prefix
- share of traffic routed to each model tier
- whether work can run as batch
- fixed monthly infrastructure (hosting, vector store, observability)
- vendor prices, taken from the vendor's **current** pricing page on the day you run the model. Never rely on remembered prices.

## Steps

1. Copy `assets/cost-inputs-example.json` to `engagement/cost-inputs.json`. Replace every value. The example prices are placeholders, not real prices.
2. Estimate tokens from real samples where possible (run 20 representative requests and measure). Otherwise state the assumption.
3. Run the calculator (standard library only, offline):
   ```bash
   python3 scripts/cost_model.py engagement/cost-inputs.json
   ```
   It prints cost per request, monthly cost per scenario, cost per successful outcome, and peak tokens per minute to compare with the account's rate limits.
4. Compare scenarios: baseline, with caching, with routing, with batch. Explain each saving in one line.
5. Add a sensitivity line: what happens to monthly cost at 2× volume and at 2× tokens per request.
6. Write `engagement/cost-model.md` from `assets/cost-model-template.md`, including assumptions, the date prices were checked, and the source page.

## Levers (see `references/cost-levers.md`)

- Cache long, repeated prompt prefixes (instructions, tool definitions, reference text).
- Route easy requests to a smaller model; escalate on low confidence.
- Run non-urgent work as batch jobs.
- Trim conversation history and retrieved context; retrieve fewer, better chunks.
- Constrain output length with structured outputs.
- Cache whole answers for repeated questions where freshness allows.

## Rules

- Every price has a source and a date. Every volume has an owner.
- Show cost per business outcome (per resolved ticket, per processed document), not only per request.
- Keep inputs free of customer secrets; volumes and token counts are fine.

## Done when

- [ ] At least two scenarios compared, with the chosen one justified
- [ ] Peak tokens per minute checked against rate limits
- [ ] Sensitivity at 2× volume and 2× tokens included
- [ ] `cost-model.md` lists assumptions, price sources and dates
