# Quality Standards (from CRIV Quality Standards checklist)

Source: `Quality_Standards_-_CRIV_12062026.xlsx`, "Characteristics Reference" tab.
This is the authoritative checklist. The validator script mechanically checks what's
checkable in code; everything else here still needs human review before delivery.

## Quiz / Assessment Characteristics

- Every question links to a specific learning outcome from the competency it's teaching —
  no filler questions with no clear connection.
- Use a **variety of question types** across a quiz: multiple-choice, true/false, short answer,
  matching, drag-and-drop. Never one type for an entire quiz.
- Cover multiple assessment levels: **Recall, Understanding, Application** — not just memory.
- Must work fully offline. Test with the device's network disabled, not just assumed.
- Randomize the question bank where possible — different learners should not always see the
  same questions in the same order.
- **No time-based penalties**, unless the timing is itself part of what's being taught. Let
  learners answer at their own pace; never reduce a score for taking too long.
- Write short, simple questions in Mozambican Portuguese — no long or confusing phrasing, no
  double negatives.

## HTML5 Interactive Content Characteristics

- Must support **active** learning through interaction — drag-and-drop, quizzes, animations,
  simulations. Passive content (just reading/watching with no interaction) does not meet
  the standard.
- Progression must follow the national curriculum / competency sequence.
- **Immediate feedback** after each interaction — correct/incorrect shown right away with a
  brief explanation, not saved up for the end.
- Fully compliant with Learning Passport and MAZA HTML5 standards: **minimum JS, avoid
  iframes**, no heavy JS libraries or code that could break inside the LP wrapper.
- **Offline-capable** — bundle all assets inside the module; no links to other pages or
  external content of any kind.
- Simple navigation: clear Next/Back buttons and instructions visible on every screen — no
  hidden or unlabelled controls.
- **Consistent visual style across modules** — same fonts, colours, and layout every time.
  This is why lessons should be built from the shared boilerplate/components, not from scratch.
- Large clickable/tappable areas, simple graphics, strong text contrast.
- **Alt text on every image and icon** — never a blank alt or just the file name.
- Avoid excessive motion or heavy animation. Simple fades only; every animation must serve
  a learning purpose. No autoplay, no flashing.

## File and delivery constraints

- File format/size: keep the finished HTML file lightweight — no large embedded video, and
  compress any embedded audio. (The video-specific 50MB/720p rules in the source checklist
  apply to video deliverables, not HTML5 files, but the same "won't load on weak connections"
  principle applies — keep embedded media as small as reasonably possible.)
- On-screen text must be readable on a small phone screen: large, clear fonts, no tiny text.

## Audio (when a lesson includes narration)

- No strange, broken, or missing audio — listen to the full file before delivery.
- Audio and any matching visuals/subtitles must stay in sync, especially after any cut or
  screen change.
- **One consistent narrator voice throughout a given lesson.** Mixing voices between screens
  or questions is a real, previously-flagged defect — see `known-pitfalls.md`.
