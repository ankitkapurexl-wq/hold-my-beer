# Scoring anchors (1–5)

Use the anchor that fits best; when between two, pick the lower and say why.

## value
1. Nice to have; under one person-week saved per year, or no measurable outcome
2. Saves a small team a few hours a week
3. Saves or earns a clear, measurable amount for one department
4. Material impact on a business line's cost, revenue or risk
5. Changes a strategic metric the executive team tracks

## feasibility
1. Needs capabilities no current model shows reliably (long multi-step reasoning with no checks, perfect recall)
2. Possible in demos, unreliable on real inputs
3. Works with a known pattern (retrieval, extraction, classification) and careful evaluation
4. A well-trodden pattern with public reference implementations
5. Already solved by an off-the-shelf feature the customer owns

## data_readiness
1. Data does not exist, or access is legally blocked
2. Exists but scattered, unlabelled, or access needs months of approvals
3. Accessible with effort; quality issues are known and fixable
4. Accessible, reasonably clean, with an owner
5. Clean, documented, already used by another system

## risk (higher is riskier)
1. Internal draft that a person always edits
2. Internal decision support with human review
3. Customer-facing with human review, or internal with partial automation
4. Automated action affecting customers, money or records
5. Regulated decision (credit, health, employment, legal) or safety impact

## time_to_value (higher is faster)
1. More than 12 months to first real user
2. 6–12 months
3. 3–6 months
4. 1–3 months
5. Under 4 weeks

## Ease

The scorer combines feasibility, data readiness, inverted risk and time to value into an **ease** score, and plots it against **value**:

| | Ease ≥ 3 | Ease < 3 |
|---|---|---|
| **Value ≥ 3** | Quick win | Strategic bet |
| **Value < 3** | Fill-in | Park |
