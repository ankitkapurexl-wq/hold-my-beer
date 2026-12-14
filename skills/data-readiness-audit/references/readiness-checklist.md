# Readiness checklist

Use with the profile output. Each "no" is a finding.

## Coverage
- Every field the design needs exists in the sample
- Required fields are filled in at least 95% of rows (or the gap is understood)
- The sample covers each segment, language and time period the solution will see

## Ground truth
- There is an outcome, label or human decision to evaluate against
- Labels were made by people who know the domain, with a known process
- Label distribution is not dominated by one class without reason

## Quality
- Duplicate keys are explained (re-opened tickets, versions) or removed
- Free text is long enough to carry the signal, and not truncated by an export limit
- Dates parse; the newest record is recent; there are no future dates
- Encodings are consistent (no mojibake such as "Ã©")

## Freshness and lineage
- Who owns each source, how often it updates, how the solution will receive updates
- Whether historical data reflects today's process (policy or system changes)

## Sensitivity
- Columns that look like personal data are confirmed with the privacy team
- Fields the model does not need are dropped or masked before use
- Retention and deletion rules for samples, logs and eval sets are agreed
