---
name: customer-handover
description: Prepares the handover of a deployed AI system to the customer's team, producing an ownership matrix, an operations guide covering what breaks and how to fix it, an eval and model-upgrade procedure, a training plan and a list of open items, so the customer can run the system without the delivery team. Use when an engagement is ending, before a team rotates off, or when ownership of a system changes.
license: MIT
disable-model-invocation: true
---

# Customer handover

A deployment is finished when the customer can run it without you. This skill packages everything their team needs to own the system: who does what, how to keep it healthy, and how to change it safely.

## Inputs

Read everything under `engagement/`: `ENGAGEMENT.md`, architecture, eval contract, threat model, cost model and runbook. Note anything missing; a missing artifact becomes an open item, not a silent gap.

## Steps

1. **Ownership matrix.** For every component and recurring task (monitoring, eval runs, prompt changes, model upgrades, access reviews, cost reviews, incident response): who is responsible, who approves, who is consulted.
2. **Operations guide.** For each likely failure, write symptom → probable cause → how to confirm → fix → who to call. Cover at least: model endpoint errors or rate limits, quality drop, retrieval returning stale or wrong content, cost spike, authentication failures, a tool or integration outage.
3. **Change procedures.** Step-by-step for: changing a prompt, upgrading the model version, adding documents or data sources, adding a tool. Every procedure runs the eval gates before release.
4. **Training plan.** Sessions by audience (operators, support, product owner), with what each must be able to do afterwards. Record sessions or write short guides.
5. **Open items.** Known issues, deferred features, accepted risks and their owners.
6. **Acceptance.** A short checklist the customer signs to confirm they have taken ownership.
7. Write `engagement/handover.md` from `assets/handover-template.md` and set `ENGAGEMENT.md` phase to `handover` (then `closed` after sign-off).

## Rules

- Write for the person who joins the customer's team in six months and never met the delivery team.
- Link to the source artifact rather than copying it, so there is one source of truth.
- Remove delivery-team credentials and personal access at handover, and record that you did.
- No secrets or personal data in the handover document.

## Done when

- [ ] Every component and recurring task has a named owner on the customer side
- [ ] The operations guide covers the failure modes above
- [ ] Model-upgrade and prompt-change procedures include the eval gates
- [ ] Training is delivered and recorded
- [ ] The customer has signed the acceptance checklist; delivery-team access is removed
