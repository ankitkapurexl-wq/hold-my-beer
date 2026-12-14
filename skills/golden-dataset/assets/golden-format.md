# Golden case format (JSON Lines, one case per line)

Required fields:
- `id` – unique string
- `input` – object with whatever the system receives (question, document reference, ticket text)
- `expected` – object describing a correct result (answer must contain, fields and values, behaviour such as `abstain_or_escalate`)
- `slice` – list of tags, for example `["en", "refund", "hard"]`
- `labelled_by` – role of the expert who labelled it

Optional fields:
- `labels` – for double-labelled cases: `{"<labeller role>": <expected object>, ...}`; the checker reports agreement
- `source` – where the case came from (`ticket-export-2026-10`, `expert-written`, `red-team`)
- `guide_version` – version of the labelling guide used
- `split` – written by the checker: `dev` or `heldout`

Example:
```json
{"id": "g-001", "input": {"question": "Can I return a sale item?"}, "expected": {"answer_contains": ["30 days"], "must_cite": true}, "slice": ["en", "refund", "typical"], "labelled_by": "support-qa-lead", "source": "ticket-export-2026-10", "guide_version": "1.1"}
```
