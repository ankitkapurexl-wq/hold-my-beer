# Rubric: <metric name>

Use one rubric per judged metric. Keep the scale small; binary is easiest to calibrate.

## What is being judged
One sentence. Example: "Is every factual claim in the answer supported by the cited passages?"

## Inputs the judge sees
- The question / task
- The system's output
- The reference answer or source passages (if any)

## Scale
| Score | Meaning | Example |
|---|---|---|
| 1 | Meets the criterion fully | |
| 0 | Fails the criterion | |

## Rules for the judge
- Judge only this criterion; ignore style unless it is the criterion.
- Quote the evidence for the score before giving the score.
- If information needed to judge is missing, return "cannot_judge", not a guess.

## Output format
```json
{"evidence": "...", "score": 0, "cannot_judge": false}
```

## Calibration record
- Human-labelled sample size:
- Agreement with humans (accuracy / Cohen's kappa):
- Date calibrated, judge model and prompt version:
