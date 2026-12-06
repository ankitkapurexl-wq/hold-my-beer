# Evaluation contract: <use case>

- Version / date:
- Customer owner (sign-off):
- Engineering owner:

## What "done" means
One paragraph in plain language, linked to the success metric from discovery.

## Unit under test

## Golden set
- Location: engagement/evals/golden.jsonl
- Size (dev / held-out):
- Slices:
- Labelled by:
- Refresh cadence:

## Graders
| Metric | Grader | Calibration |
|---|---|---|
|  | exact / programmatic / reference / model judge / human |  |

## Gates
| Gate | Slice | Rule | Why this threshold |
|---|---|---|---|
|  |  |  |  |

## When gates run
- On every change to prompts, models, retrieval settings, tools
- Before every release
- Weekly on refreshed production samples

## Online evaluation
- Sampling rate and reviewers:
- Signals tracked:
- How failures flow back into the golden set:

## Sign-off
| Name | Role | Date |
|---|---|---|
|  |  |  |
