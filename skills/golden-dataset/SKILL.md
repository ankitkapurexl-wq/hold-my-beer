---
name: golden-dataset
description: Builds the labelled evaluation set with customer experts – sampling, labelling guide, slices, agreement checks and a fixed held-out split, with a checker. Use before writing evals or when labels are disputed.
license: MIT
argument-hint: "[path to golden.jsonl]"
---

# Golden dataset

Every quality claim rests on the golden set. If the cases are easy, the labels inconsistent or the split leaky, the eval passes and the system still fails in production. This skill builds the set with the customer's experts so the numbers mean something.

## Inputs

The use case and success metrics (`ENGAGEMENT.md`), a cleared sample of real inputs (`data-readiness-audit`), and time from two or more domain experts. The record format is the one `eval-contract` reads: see `assets/golden-format.md`.

## Steps

1. **Sample cases deliberately.** Start from real inputs, then fill gaps on purpose:
   - typical cases in proportion to real volume
   - hard cases experts know cause mistakes
   - edge cases: empty, very long, mixed language, attachments
   - cases where the right behaviour is to refuse, say "I don't know" or escalate
   - adversarial cases from `threat-model`
   Aim for 50–100 cases to start and 200–500 before go-live.
2. **Write the labelling guide** with the experts (`assets/labelling-guide-template.md`): what a correct answer must contain, what makes it wrong, how to handle ambiguity, and worked examples. Most label disagreements are gaps in this guide.
3. **Tag slices** on every case – language, type, difficulty, channel, risk – so results can be read per slice.
4. **Double-label a sample.** Have two experts label the same 20–30 cases independently. Where they disagree, fix the guide, not just the label. Record the agreement rate.
5. **Check and split the set:**
   ```bash
   python3 scripts/golden_check.py engagement/evals/golden.jsonl --min-per-slice 5 --heldout 0.2 --write-split
   ```
   The script checks required fields and duplicate IDs and inputs, counts cases per slice, warns about thin slices, compares double labels when cases carry `labels` from more than one labeller, and writes a stratified held-out split (`golden.dev.jsonl`, `golden.heldout.jsonl`) with a fixed seed so the split never changes by accident.
6. **Record provenance:** where each case came from, who labelled it and when, and any guide version it was labelled against.
7. **Keep it alive.** Add real production failures every week, re-label when policy changes, and never tune on the held-out file.

## Rules

- Expected answers come from the customer's experts, never from the model being evaluated.
- Golden sets often contain customer data: store them in the customer's repository with the same access controls as the source.
- Remove or mask personal data the evaluation does not need.

## Done when

- [ ] The labelling guide is agreed and versioned
- [ ] Every case has an ID, input, expected output, slices and a labeller
- [ ] Double-label agreement is measured and disagreements resolved
- [ ] No slice that matters has fewer than the agreed minimum cases
- [ ] A fixed held-out split exists and is excluded from tuning

## Next

`eval-contract` to set graders and gates on this set.
