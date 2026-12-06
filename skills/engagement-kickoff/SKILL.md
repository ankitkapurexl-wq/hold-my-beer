---
name: engagement-kickoff
description: Starts or resumes a customer AI engagement by creating or loading engagement/ENGAGEMENT.md, the shared state file every hold-my-beer skill reads and updates, then recommends the next skill to run. Use at the start of a new customer engagement, when returning to one after a break, or when unsure what to do next on a deployment.
license: MIT
---

# Engagement kickoff

The engagement file is the memory of the whole deployment. Every other skill in this pack reads it first and writes back to it. Keep it short, current and free of secrets.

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

| If the engagement… | Run next |
|---|---|
| has no agreed problem statement or success metrics | `discovery-interview` |
| has metrics but no design | `solution-architecture` |
| has a design but no definition of "done" | `eval-contract` |
| will touch production or customer data | `threat-model` |
| needs a business case, budget or capacity plan | `cost-model` |
| is ready to move to the customer's environment | `deploy-runbook` |
| is ending, or ownership is moving to the customer | `customer-handover` |
| is blocked by a gap in the platform or model | `field-feedback` |
| has finished and repeated a pattern worth keeping | `pattern-harvest` |

## Rules

- Redact before writing: no API keys, passwords, tokens, personal data or raw customer records in `ENGAGEMENT.md`. Refer to systems and datasets by name only.
- One fact per line. Dates in ISO format (YYYY-MM-DD).
- Decisions are append-only. To change a decision, add a new entry that supersedes the old one.
- If the user is not the customer, mark facts the customer has not confirmed with `(unconfirmed)`.

## Done when

- [ ] `engagement/ENGAGEMENT.md` exists and every section has content or an explicit `TBD (owner, date)`
- [ ] Phase, sponsor and post-handover owner are filled
- [ ] The next skill is named, with the reason
