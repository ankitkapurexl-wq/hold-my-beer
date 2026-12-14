---
name: value-baseline
description: Measures how the work is done today – volume, effort, cycle time, errors and cost – before anything is built, so impact can be proven later. Use before a pilot starts or when a business case needs real numbers.
license: MIT
---

# Value baseline

If nobody measured the work before the AI arrived, nobody can prove it got better. The baseline is the most skipped step in AI delivery and the first thing a sceptical finance team asks for. Measure it while the old way is still running.

## Inputs

The chosen use case, its success metrics (from `discovery-interview` or `ENGAGEMENT.md`), and access to whoever owns operational reporting.

## Steps

1. **Define the unit of work** exactly as the business counts it: a ticket, a claim, a contract, a report. Write down where one starts and ends.
2. **Choose four to six measures** that the success metrics depend on:
   - **volume** – units per week or month, and the peak
   - **effort** – minutes of human time per unit, split by step if you can
   - **cycle time** – elapsed time from start to done
   - **quality** – error rate, rework rate, escalations, complaints, audit findings
   - **cost** – fully loaded cost per hour × effort, plus tool and vendor costs
   - **experience** – satisfaction or effort scores, if the customer already collects them
3. **Pick a method per measure,** strongest first: system logs and reports; a timed sample (observe 20–30 units); a short diary study; interviews as a last resort, marked as estimates.
4. **Measure over a representative period** – at least two to four weeks, avoiding holidays and incidents, or note why not. Record the period, the source and who extracted the numbers.
5. **Segment** where the AI will behave differently: simple vs complex units, languages, channels. An average hides the segment the AI cannot help with.
6. **Write the measurement plan for later:** the same measures, same sources, same method, after go-live. Agree now who runs it and when.
7. Write `engagement/baseline.md` from `assets/baseline-template.md` and copy the headline numbers into the success-metrics table in `ENGAGEMENT.md`.

## Rules

- Never back-fill a baseline from the vendor's marketing or another customer's numbers.
- Label every figure as measured, sampled or estimated, with its source.
- If the customer will not let you measure, record that as a risk: impact claims will be estimates.
- Use aggregate figures. No individual employee performance data.

## Done when

- [ ] The unit of work and every measure are defined
- [ ] Each measure has a value, a method, a period and a source
- [ ] Results are split by the segments that matter
- [ ] The after-launch measurement plan has an owner and a date

## Next

`exec-readout` uses this baseline at the end of each phase; `cost-model` turns it into a business case.
