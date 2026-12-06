# Calibrating a model-based judge

A model judge is a measuring instrument. Check it before you trust it.

1. **Label a sample by hand.** 50–100 outputs, scored by the customer's experts using the same rubric the judge will use. Include clear passes, clear fails and borderline cases.
2. **Run the judge** on the same sample with a fixed prompt and model version.
3. **Measure agreement.** Report accuracy against human labels and Cohen's kappa. As a rule of thumb, treat kappa below about 0.6 as not yet reliable for gating.
4. **Read the disagreements.** Most fixes are rubric fixes: a vague criterion, a missing example, or two criteria mixed into one.
5. **Iterate** on the rubric and judge prompt using a development split; confirm on a separate split.
6. **Freeze and version** the judge prompt, model and rubric. Any change means recalibrating.
7. **Keep humans in the loop.** Re-check a small random sample every release, and always for gates that block deployment.

## Common failure modes
- Position or length bias: judges favour longer or first-listed answers. Randomise order in pairwise comparisons.
- Self-preference: a judge may favour outputs from its own model family. Use a different family where possible, or validate against humans.
- Rubric drift: the rubric changes but old scores are compared with new ones. Version everything.
- Leakage: the judge sees the reference answer when it should not, or vice versa. Decide explicitly.
