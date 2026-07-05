# Interaction Patterns — Detailed Specs

Each pattern below has a working example in `assets/components/`. Copy the file, keep the
mechanic, replace the content. Do not rebuild these mechanics from scratch per lesson — that's
the single biggest lever for both speed and cross-lesson consistency.

## Sorting / categorization — `sorter.html`
**Use for:** telling two (or more) categories apart — Needs vs Wants, Fixed vs Variable costs,
the four ESSD/GPGD choices.
**Mechanic:** learner drags or taps items into labelled buckets. Tap-to-select-then-tap-bucket
is offered as an alternative to dragging, since drag-and-drop on touch is the most fragile
mechanic in past content — always ship the tap fallback, not drag alone.
**Feedback:** immediate per item (correct bucket = stays with a check; wrong = bounces back
with a one-line explanation), not just a final score.

## Matching pairs — `matching.html`
**Use for:** recall of definitions or vocabulary — SMART letters to their meaning, terms like
Xitique/NUIT to their definition.
**Mechanic:** tap one card, then tap its pair. No dragging required at all — this is the safest
pattern for low-end touchscreens since it avoids drag entirely.
**Feedback:** correct pairs lock in place with a brief confirmation; incorrect taps un-highlight
and let the learner try again, no penalty.

## Branching scenario — `branching.html`
**Use for:** judgment calls under pressure — peer pressure to spend savings, predatory lending,
whether to take on debt for a "want," how to react to an insurance claim situation.
**Mechanic:** a short story presents a decision point with 2-3 options. Each choice leads to a
consequence screen, which either continues to the next decision or wraps with a reflection.
**Feedback:** every path gets an explanation of *why* that outcome happened, not just
right/wrong — the point is judgment-building, not one memorized correct answer.
**Note:** no timer on the choice screen, even if the fictional scenario is time-pressured —
represent urgency through the story text, not a real countdown (this exact failure mode is in
`known-pitfalls.md`).

## Budget/allocation slider — `budget-slider.html`
**Use for:** distributing a limited amount across purposes — My First Budget, the four ESSD
choices in practice.
**Mechanic:** a fixed total (in MT) is split across labelled categories using sliders or
+/- steppers; the remaining unallocated amount is always visible. Steppers are the safer
default for touch; sliders are acceptable if the drag handle is large.
**Feedback:** live-updating remainder, and a short reaction when the split is unrealistic
(e.g. nothing left for savings) rather than only validating the total sums to 100%.

## Interactive calculator — `calculator.html`
**Use for:** computing something from the learner's own numbers — total repayment (capital +
interest + fees), a savings target broken into weekly amounts.
**Mechanic:** learner enters their own numbers (via steppers/number pads, not free typing where
avoidable) and sees the calculation happen step by step, not just a final number — this is
what makes it teach the *mechanism*, not just produce an answer.
**Feedback:** show the formula/steps alongside the result so the learner can connect their
input to the outcome.

## Spot-the-error — `spot-error.html`
**Use for:** diagnostic skill practice — Fix Weak Goals, Spot the missing SMART letter.
**Mechanic:** present a flawed example (a goal, a budget, a decision) and ask the learner to
identify what's wrong/missing from a short set of tappable options, before optionally asking
them to fix it.
**Feedback:** explain why the flaw matters in practice, not just "correct."

## Record & playback — `record-playback.html`
**Use for:** goal commitment, vocabulary pronunciation practice, reflection prompts.
**Mechanic:** learner taps record, speaks, taps stop, can play back their own recording. No
transcription, no grading, no upload. Must have a visible skip option at all times.
**Never:** connect this to speech recognition or any scoring of what was said — see `SKILL.md`
for why.

## Randomized quiz — `quiz.html`
**Use for:** end-of-module checkpoints.
**Mechanic:** question bank with mixed types (multiple-choice, true/false, matching), randomized
order/selection per attempt, no timer, immediate per-question feedback, results screen with
trophy/completion state at the end.
**Feedback:** explanation shown immediately after each answer, in addition to the final summary
— never withhold all feedback until the end.
