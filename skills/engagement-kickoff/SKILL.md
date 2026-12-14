---
name: engagement-kickoff
description: Opens or resumes a customer AI engagement: creates or loads engagement/ENGAGEMENT.md and names the next skill to run. Use at the start of an engagement, on returning to one, or when unsure what to do next.
license: MIT
---

# Engagement kickoff

The engagement file is the memory of the whole deployment. Other skills in this pack read it when it exists and add their results to it, but every skill also works without it. Keep it short, current and free of secrets.

## Where things live

- State file: `engagement/ENGAGEMENT.md` in the **customer's working repository or a private workspace**. Never inside this skill pack, never in a public repo.
- Artifacts produced by other skills go next to it under `engagement/` (for example `engagement/architecture.md`, `engagement/evals/`).

## Steps

1. Look for `engagement/ENGAGEMENT.md`.
   - **Found:** read it, then go to step 4.
   - **Not found:** copy `assets/ENGAGEMENT-TEMPLATE.md` to `engagement/ENGAGEMENT.md`.
2. Fill what you can from what the user has already said. Ask only for what is missing and essential to start:
   - customer and business unit (a code name is fine)
   - the problem in one sentence, in the customer's words
   - who sponsors the work and who will own it after handover
   - hard constraints already known: data residency, regulated data, deadlines, mandated vendors
3. Set `Phase` to `discovery` and add a dated entry to the decision log: "Engagement opened".
4. Check the file for staleness: phase still accurate, open questions answered, risks with owners, eval status current. Fix what is out of date with the user.
5. Recommend the next skill using the routing table, and say why in one sentence.

## Routing table

This is advice for the person, not automation: nothing runs the next skill on its own.

| Phase | If the engagement… | Suggest |
|---|---|---|
| Frame | does not know who decides, approves or could block | `stakeholder-map` |
| Frame | has many candidate use cases and no agreed first one | `use-case-scorecard` |
| Frame | has a chosen use case but no measurement of today's process | `value-baseline` |
| Discover | has no agreed problem statement or success metrics | `discovery-interview` |
| Discover | has data that nobody has looked at yet | `data-readiness-audit` |
| Discover | touches customer systems whose access is not arranged | `integration-map` |
| Design | has metrics but no design | `solution-architecture` |
| Design | must answer from customer documents or data | `retrieval-design` |
| Design | needs multi-step actions or tool calls | `agent-design` |
| Design | has not tested which model fits each task | `model-selection` |
| Build and prove | needs to show feasibility before funding | `prototype-sprint` |
| Build and prove | needs agent tools for a customer system | `mcp-server-scaffold` |
| Build and prove | has no labelled cases to evaluate against | `golden-dataset` |
| Build and prove | has a design but no definition of "done" | `eval-contract` |
| Build and prove | has a threat model that nobody has tested | `red-team-run` |
| Ship | will touch production or customer data | `threat-model` |
| Ship | needs a business case, budget or capacity plan | `cost-model` |
| Ship | has no tracing, targets or alerts | `observability-setup` |
| Ship | is ready to move into the customer's environment | `deploy-runbook` |
| Ship | is about to reach real users | `adoption-plan` |
| Hand over | is ending, or ownership is moving to the customer | `customer-handover` |
| Hand over | needs to report results to a sponsor or steering group | `exec-readout` |
| Hand over | is blocked by a gap in the platform or model | `field-feedback` |
| Hand over | repeated a pattern worth keeping | `pattern-harvest` |

## Rules

- Redact before writing: no API keys, passwords, tokens, personal data or raw customer records in `ENGAGEMENT.md`. Refer to systems and datasets by name only.
- One fact per line. Dates in ISO format (YYYY-MM-DD).
- Decisions are append-only. To change a decision, add a new entry that supersedes the old one.
- If the user is not the customer, mark facts the customer has not confirmed with `(unconfirmed)`.

## Done when

- [ ] `engagement/ENGAGEMENT.md` exists and every section has content or an explicit `TBD (owner, date)`
- [ ] Phase, sponsor and post-handover owner are filled
- [ ] The next skill is named, with the reason
