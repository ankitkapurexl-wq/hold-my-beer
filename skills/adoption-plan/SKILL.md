---
name: adoption-plan
description: Plans how people will actually use the system – training, communication, champions, workflow changes and adoption metrics. Use before rolling out to real users, or when usage is low after launch.
license: MIT
---

# Adoption plan

A system nobody uses delivers nothing, however good its evals. Adoption fails for ordinary reasons: people were not told why, were not shown how, do not trust the output, or the new step does not fit their day. This skill plans for those reasons before launch.

## Inputs

`engagement/stakeholders.md` (users, managers, affected teams), `engagement/baseline.md` (the workflow today), the design, and the rollout stages from `deploy-runbook` if they exist.

## Steps

1. **Describe the change from the user's chair.** What they do today, what they will do tomorrow, what they stop doing, and what stays the same. Write it in their words, not the project's.
2. **Name what could make them say no:** extra clicks, distrust of the output, fear for their role, unclear accountability when the AI is wrong, a manager who still measures the old way. Plan an answer for each.
3. **Set who is accountable.** Make explicit that the person stays responsible for what they send or decide, and how to report a wrong output.
4. **Recruit champions:** two or three respected users per team who try the system first, shape it, and help their colleagues.
5. **Plan training by role:** short, hands-on sessions on real cases, including what the system is bad at and when not to use it. Provide a one-page guide.
6. **Plan communication:** why this is happening, what changes for whom, when, and where to get help – from the sponsor first, then managers, then the champions.
7. **Line up the measures and incentives** so managers do not penalise the time people spend learning, and team targets reflect the new workflow.
8. **Define adoption metrics** and targets per stage: active users, share of eligible work done with the system, suggestion acceptance or edit rate, feedback volume, and repeat use after the first week. Track them with `observability-setup`.
9. **Plan the feedback loop:** a visible channel, a weekly review of feedback with the product owner, and telling users what changed because of what they said.
10. Write `engagement/adoption.md` from `assets/adoption-plan-template.md`.

## Rules

- Never measure individual employees through the system's telemetry without the customer's HR and legal approval. Report adoption by team.
- Do not promise job outcomes the sponsor has not committed to.
- Low usage is information. Interview non-users before adding features.

## Done when

- [ ] The before-and-after workflow is written from the user's view
- [ ] Each likely objection has a planned answer
- [ ] Champions, training and communication have owners and dates
- [ ] Adoption metrics have targets per rollout stage and a data source

## Next

`deploy-runbook` aligns rollout stages with training; `exec-readout` reports adoption against targets.
