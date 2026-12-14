---
name: data-readiness-audit
description: Profiles a sample of customer data for completeness, duplicates, freshness, formats and personal data, and reports what blocks an AI build. Use when data is first shared or before promising any accuracy figure.
license: MIT
argument-hint: "[path to sample file]"
---

# Data readiness audit

Most accuracy promises are broken by the data, not the model. This skill looks at a real sample before anyone commits to a number, and turns what it finds into a short list of blockers, fixes and owners.

## Inputs

A **sample** extract (CSV or JSON Lines) that the customer is allowed to share with the delivery team, and the use case it is for. Ask for the smallest sample that is still representative: a few thousand rows, across time periods and segments. Never ask for a full production dump.

## Steps

1. **Confirm handling first.** Where the sample may be stored, who may see it, whether it contains personal or regulated data, and when it must be deleted. Record this in `ENGAGEMENT.md` before opening the file.
2. **Profile the sample:**
   ```bash
   python3 scripts/profile_data.py sample.csv --key ticket_id --date created_at > engagement/data-profile.md
   python3 scripts/profile_data.py sample.jsonl --format json > engagement/data-profile.json
   ```
   The script reports per column: inferred type, missing share, distinct values, top values, text length, and patterns that look like personal data (emails, phone numbers, card-like numbers). With `--key` it counts duplicate keys; with `--date` it reports the date range and the newest record. It works offline and never prints raw values from columns flagged as personal data.
3. **Read the profile against the use case** with `references/readiness-checklist.md`:
   - Are the fields the solution needs present and filled?
   - Is there a label or outcome to evaluate against?
   - Is the text in the languages and formats expected?
   - Is the data fresh enough, and how will it stay fresh?
   - Which columns hold personal data that the model does not need?
4. **Classify each finding** as a blocker (no build until fixed), a risk (build, but track it) or a note. Give each blocker an owner on the customer side and a date.
5. **Recommend minimisation:** columns to drop or mask before any data reaches a model, logs or an eval set.
6. Write `engagement/data-readiness.md` from `assets/readiness-report-template.md` and add blockers to the risks table in `ENGAGEMENT.md`.

## Rules

- Work on the sample only, in the agreed location. Delete it on the agreed date and record the deletion.
- Never paste raw customer records into chat, tickets or reports; describe patterns and counts.
- Personal-data detection here is a pattern check, not a guarantee. The customer's privacy team decides what is personal data.

## Done when

- [ ] Handling rules for the sample are agreed and recorded
- [ ] A profile exists for every file in scope
- [ ] Every blocker has an owner and a date
- [ ] Columns to drop or mask are agreed with the data owner

## Next

`integration-map` for live access to the same sources; `golden-dataset` once a labelled sample exists.
