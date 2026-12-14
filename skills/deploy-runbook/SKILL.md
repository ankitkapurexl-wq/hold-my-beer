---
name: deploy-runbook
description: Writes a production runbook for an AI system in a customer's environment – customer-only steps, pre-flight checks, staged rollout, rollback and incident response. Use when moving a pilot into production.
license: MIT
disable-model-invocation: true
argument-hint: "[environment or release name]"
---

# Deployment runbook

Deployments in a customer's environment fail on the steps nobody wrote down: an approval, a firewall rule, a secret only one admin can create. This skill writes those steps down, in order, with who does each one and how to undo it.

## Inputs

Read `ENGAGEMENT.md`, `engagement/architecture.md`, `engagement/threat-model.md` and `engagement/evals/CONTRACT.md`. Do not start a production runbook if the eval gates have not passed or high threats are still open; say what is missing instead.

## Steps

1. **Inventory.** List every component, its environment (dev, staging, production), where it runs, and its owner.
2. **Customer-only steps.** List actions the delivery team cannot do itself: create service accounts, approve app registrations, open network paths, create secrets in the customer vault, grant data access, change DNS. For each: who, how long approval usually takes, and the exact request to send.
3. **Secrets and configuration.** Name every secret and setting, where it lives, and who rotates it. Values never appear in the runbook.
4. **Pre-flight checks.** Connectivity to each dependency, identity works end to end, model endpoint reachable from the runtime, rate limits sufficient, eval gates passing on the release candidate, dashboards and alerts live.
5. **Rollout plan.** Shadow mode or internal users first, then a small percentage, then everyone. For each stage: entry criteria, how long to watch, metrics that trigger a stop.
6. **Rollback.** Exact steps, how long they take, and what data or state needs cleaning up. Test rollback in staging before production.
7. **Day-one monitoring.** Which dashboards and alerts to watch, who is on call, and the escalation path.
8. **Incident response.** Define severity levels for AI-specific incidents (harmful or wrong outputs at scale, data exposure, runaway cost, tool misuse), the first actions for each – switch to fallback mode, disable a tool, roll back the model or prompt version, pause the feature – who can take them, and how customers and users are told. Link each alert from `observability-setup` to an action.
9. Write `engagement/runbook.md` from `assets/runbook-template.md`. For customer-only steps, also produce a short checklist the customer's administrator can follow without the delivery team present.

## Rules

- Every step has an owner, an expected duration and a verification ("how do we know it worked").
- No secret values, tokens, internal hostnames that are not needed, or personal data in the runbook.
- Never run destructive commands on a customer system without the customer's explicit approval at that moment.

## Done when

- [ ] All customer-only steps have owners and request text ready to send
- [ ] Pre-flight checks and rollback were rehearsed in staging
- [ ] Rollout stages have stop criteria
- [ ] On-call and escalation are named for go-live
- [ ] Incident severities have first actions, owners and a kill switch that was tested
