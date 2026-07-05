---
name: maza-financial-literacy-html5
description: Build offline, self-contained, gamified HTML5 lessons and activities for UNICEF Mozambique's MAZA financial literacy course, delivered through the Learning Passport. Use whenever the user asks to create, build, generate, or update an HTML5 lesson, game, quiz, simulator, or interactive activity for MAZA, references a Module/Sub-Module from the Financial Literacy Competency Framework, or asks to turn a competency statement into an interactive exercise. Also use when reviewing or QA-checking an existing MAZA HTML5 file against quality standards.
---

# MAZA Financial Literacy HTML5 Lessons

Builds interactive HTML5 lessons for Mozambican youth (15-24), a large share of whom are in
rural areas or living in extreme poverty, on low-end Android phones with unreliable data.
Every lesson must work with zero internet connection, after the file is downloaded once.

## Non-negotiables (apply to every lesson, no exceptions)

- **100% offline.** No external URLs, no CDNs, no iframes, no fonts/images/audio loaded from
  the network. All assets embedded in the single HTML file (audio as base64 in a JS `audios: {}`
  object, matching the existing MAZA lesson pattern).
- **No timers or time-based scoring**, unless the lesson is specifically teaching urgency
  (e.g. simulating a real deadline) — and even then, never let a timer expire mid-narration.
  This has been a repeat real-world defect (see `references/known-pitfalls.md`).
- **Touch-first.** Build all drag/interaction with Pointer Events (`pointerdown/move/up`), not
  mouse-only events. Touch-only failures are the single most common defect in past MAZA content.
- **Minimal JS, no heavy libraries, no frameworks.** Plain HTML/CSS/JS only.
- **Large tap targets, high contrast, simple graphics.** Alt text on every image/icon.
- **Use the SVG illustration library (`assets/illustrations/`) over embedded photos.** SVG is
  plain text with near-zero file-size cost; a base64-embedded photo commonly adds 50–200KB+
  per image. Reserve raster/base64 images for the rare case that genuinely needs a real
  photo (e.g. an actual bank card), not as the default for making a lesson visually rich.
- **Mozambican Portuguese, pre-1990 European orthography** (not Brazilian, not post-1990
  Acordo Ortográfico). See `references/portuguese-style.md` before writing any visible text.
- **Immediate feedback** after every interaction (correct/incorrect + short explanation), never
  only at the end.
- **Narration must stop the instant an answer is submitted** — do not let it keep talking over
  the next screen.

## Workflow

1. **Get the competency.** Ask for (or look up) the exact Sub-Module title and "Competência
   Adquirida" text from the Financial Literacy Framework. The interaction should teach *that*
   competency, not a generic version of the topic.
2. **Pick the interaction type.** Use the decision table below. If more than one type fits,
   propose your pick and reasoning to the user before building — don't silently choose for them
   on a module they haven't seen this pattern applied to before.
3. **Start from a component, don't build from scratch.** Copy the closest matching file from
   `assets/components/` and adapt its content/text — these already handle touch support, offline
   constraints, and the standard visual language correctly. Reinventing the mechanic per lesson
   is exactly how consistency breaks down across a multi-person team.
4. **Use `assets/boilerplate.html`** as the outer shell (nav, header, results/trophy screen,
   audio-embedding pattern) if the component file doesn't already include it.
4b. **Add visuals from `assets/illustrations/`** (characters and icons) rather than embedding
   photos — see `references/illustrations.md`. Pick one character per lesson and keep it
   consistent across screens; only the pose changes. SVG keeps file size near zero, unlike
   base64-embedded photos.
5. **Write in Mozambican Portuguese** per `references/portuguese-style.md`.
6. **Run the validator**: `python3 scripts/validate_lesson.py <file.html>` before handing off
   the file. Fix everything it flags — it encodes the mechanical parts of
   `references/quality-standards.md` and every recurring defect in `references/known-pitfalls.md`.
7. **State what still needs human/device QA** — the validator cannot check actual touch
   behaviour on a real phone, audio tone/clarity, or pedagogical fit. Say so explicitly rather
   than implying the file is fully signed off.

## Interaction type decision table

| Competency asks the learner to... | Use this pattern | Component file |
|---|---|---|
| Tell two categories apart (Needs/Wants, Fixed/Variable, ESSD/GPGD choices) | Sorting / categorization | `sorter.html` |
| Recall a definition, term, or pairing (SMART letters, vocabulary like Xitique/NUIT) | Matching pairs | `matching.html` |
| Make a judgment call under social/financial pressure (peer pressure, predatory lenders, insurance claims) | Branching scenario | `branching.html` |
| Allocate a limited amount across purposes (budgeting, ESSD split) | Budget/allocation slider | `budget-slider.html` |
| Compute something from their own numbers (interest, capital + fees, savings targets) | Interactive calculator | `calculator.html` |
| Diagnose what's wrong or missing (weak goals, missing SMART letter) | Spot-the-error | `spot-error.html` |
| Say something out loud (goal commitment, vocabulary practice, reflection) | Record & playback (no grading) | `record-playback.html` |
| Check retention at the end of a module | Randomized quiz, mixed question types | `quiz.html` |

Avoid: typing-heavy input, multi-touch gestures beyond a single drag, anything that only makes
sense online, and — per the mic guardrail below — anything that grades spoken answers.

## The microphone component, specifically

Only ever build **record-and-playback**, never speech-recognition/grading. Browser speech-to-text
requires a network connection, breaking the offline requirement, and its Mozambican Portuguese
accuracy is unreliable anyway — this would frustrate learners for reasons unrelated to whether
they understood the lesson. The value is the learner hearing themselves say something out loud;
the app should never judge it.

Every use of the mic component must:
- Let the learner skip it if mic permission is denied, unavailable, or they simply don't want to
  record — never block progression.
- Make explicit, on-screen, that nothing is uploaded, stored beyond the session, or graded.
- Degrade gracefully inside embedded Learning Passport/MAZA webviews, which can handle
  `getUserMedia` permission prompts differently than a normal mobile browser — test this early
  on the actual target wrapper, not after several lessons are already built on the assumption
  it works the same as a browser.

## When something doesn't fit the table

If a competency doesn't map cleanly to one of the eight patterns, say so and propose a variation
rather than forcing it into the nearest existing pattern — but keep any new pattern to the same
constraints (offline, touch-first, no timer, immediate feedback) and add it to
`references/interaction-patterns.md` once it's approved, so it becomes reusable rather than a
one-off.
