---
name: exec-readout
description: Writes the executive read-out of an engagement or phase – outcomes against the baseline, quality, adoption, cost, risks and the decision needed. Use for a steering committee or when a sponsor asks what it delivered.
license: MIT
argument-hint: "[phase or date range]"
---

# Executive read-out

Executives read the first page and decide. The read-out leads with the outcome against the baseline, says plainly what did not work, and ends with one decision for them to make. Everything else is an appendix.

## Inputs

`engagement/baseline.md`, the latest eval results, `observability-setup` reports, adoption metrics, `engagement/cost-model.md`, and the risks and decision log in `ENGAGEMENT.md`.

## Steps

1. **State the decision needed** first, in one sentence: continue to the next phase, expand, change scope, pause or stop, and by when.
2. **Report outcomes against the baseline,** in the business's units: minutes per unit, cost per unit, error rate, cycle time, satisfaction. Show baseline, target and actual side by side, with the measurement period and source. If the after-launch measurement has not run yet, say so and give the date.
3. **Report quality and safety:** eval gate status, any incidents, red-team findings closed or accepted.
4. **Report adoption:** active users and share of eligible work against targets, by team.
5. **Report cost:** run cost per month and per outcome against the business case, and the main lever if it is over.
6. **Say what did not work** and what you changed because of it. One or two items, honestly. This is what makes the rest credible.
7. **List the top three risks** for the next phase, each with an owner and a mitigation.
8. **Ask for the decision again,** with the options and what each one costs.
9. Write `engagement/readout-<date>.md` from `assets/readout-template.md`: one page, then appendices. Keep slides, if the customer wants them, to the same structure.

## Rules

- Every number has a source and a period. No figure from a vendor, a benchmark or another customer stands in for the customer's own measurement.
- Separate measured results from projections, and label projections as such.
- No customer data or individual performance data in the read-out.

## Done when

- [ ] The decision needed is the first sentence
- [ ] Outcomes are shown against baseline and target, with sources
- [ ] Quality, adoption, cost and risks each have a short section
- [ ] At least one thing that did not work is reported with the change made
- [ ] The read-out fits on one page plus appendices

## Next

Record the decision in `ENGAGEMENT.md`. On "stop" or "expand", run `customer-handover` or `pattern-harvest`.
