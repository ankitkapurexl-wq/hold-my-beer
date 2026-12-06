---
name: field-feedback
description: Turns friction found during a customer deployment into structured product feedback for a model or platform vendor, with the user problem, reproducible evidence, business impact, current workaround and a suggested direction, stripped of customer-identifying details. Use when a platform limitation, model behaviour, missing feature or documentation gap blocks or slows a customer, or when preparing a feedback summary at the end of an engagement.
license: MIT
argument-hint: "[short description of the gap]"
---

# Field feedback

Forward deployed work is the best source of product signal a vendor has, but only if it arrives as evidence, not anecdotes. This skill writes feedback a product team can act on.

## Steps

1. **Classify the gap:** model behaviour, API or platform limitation, missing feature, documentation, tooling, pricing or limits.
2. **State the user problem,** not the requested feature. "Users cannot cite page numbers from scanned PDFs" beats "add OCR".
3. **Reproduce.** Minimal steps, inputs and expected versus actual result. For model behaviour, include eval results (pass rate before and after a workaround) rather than a single example.
4. **Quantify impact:** customers or engagements affected, volume, time lost, revenue or deal at risk, safety or compliance exposure. Estimates are fine if labelled.
5. **Describe the workaround** and its cost (extra latency, tokens, engineering time, maintenance).
6. **Suggest a direction** if you have one, clearly marked as a suggestion.
7. **Strip identifying detail:** no customer names, personal data, confidential documents or internal URLs. Use a code name and generic examples.
8. Write `engagement/feedback/<YYYY-MM-DD>-<slug>.md` from `assets/feedback-template.md`, and add a one-line entry to `ENGAGEMENT.md` under risks or open questions if it blocks delivery.

## Rules

- One gap per feedback item.
- Evidence over opinion: steps, numbers, eval results.
- Check that the gap is real: confirm with current documentation and the latest model or API version before filing.

## Done when

- [ ] The item reproduces from the steps given
- [ ] Impact is quantified, even roughly
- [ ] It contains no customer-identifying or confidential information
