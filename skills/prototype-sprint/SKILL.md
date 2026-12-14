---
name: prototype-sprint
description: Plans and runs a time-boxed proof of concept – one question, a thin end-to-end slice, a daily eval, a demo script and a go/no-go read-out. Use when a customer needs to see feasibility before funding a build.
license: MIT
argument-hint: "[length in days]"
---

# Prototype sprint

A proof of concept exists to answer one question cheaply. Most never end because nobody wrote the question down, so every demo prompts a new feature. This skill fixes the question, the time box and the decision before any code is written.

## Inputs

The chosen use case, `ENGAGEMENT.md`, and any design or data work done so far. A sprint can run before full discovery, but it must say what it is not proving.

## Steps

1. **Write the one question** the sprint answers, with a pass mark. Examples: "Can the assistant answer 80% of the top 50 refund questions correctly with a citation, using only the public policy pages?" or "Can we extract the six key fields from supplier invoices at 95% field accuracy?"
2. **Set the time box:** usually one to three weeks, with a fixed end date and a decision meeting already in the sponsor's diary.
3. **Cut a thin end-to-end slice:** real inputs in, the core AI step, a visible output a user can judge. Skip login screens, admin panels and scale. Use sample or synthetic data unless real data is cleared for this purpose.
4. **Write what is out of scope** in the plan: production security, integration hardening, scale, full language coverage. This protects the team when the demo goes well.
5. **Build a small eval from day one:** 30–50 cases with expected answers, run daily. The pass mark is judged on these, not on a live demo.
6. **Write the demo script** (`assets/demo-script-template.md`): the story, three to five cases including one the system gets wrong or refuses, and what to say about it. Showing a failure honestly builds more trust than a perfect run.
7. **Hold the read-out:** results against the pass mark, what surprised you, the main risks to production, and a recommendation – go, go with conditions, pivot or stop – plus the cost and time to reach production.
8. Record the decision in `ENGAGEMENT.md` and write `engagement/prototype.md` from `assets/sprint-plan-template.md`.

## Rules

- No new scope inside the time box. New ideas go on a list for the read-out.
- Prototype code is throwaway unless decided otherwise. Say so to the customer.
- Never demo on data the audience should not see, and never with secrets visible on screen.

## Done when

- [ ] The question and pass mark are written and agreed
- [ ] The time box and decision meeting are fixed
- [ ] Eval results are reported against the pass mark
- [ ] The decision (go, conditions, pivot, stop) is recorded with the next step

## Next

On go: `solution-architecture` and `eval-contract`. On stop: `field-feedback` if a platform gap was the cause.
