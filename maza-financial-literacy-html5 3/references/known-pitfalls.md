# Known Pitfalls

Every item here is a **real defect** caught in past MAZA content QA (Mangais quiz and game
sessions, June 2026). These are not hypothetical risks — they already happened, more than once,
across different files. Treat this list as "never do this again," not general advice.

- **Narration kept playing after the learner submitted an answer.** Narration must stop the
  instant an interaction is complete. Never let audio talk over the next screen.
- **Background image was slow to load,** even offline, because it was unnecessarily large.
  Keep embedded images as small as the visual actually requires.
- **No way to replay narration.** Add a visible, obvious replay/repeat button on any screen
  with narration — don't make the learner wait for it to happen again or miss it entirely.
- **Mixed narrator voices within the same quiz** — one voice on one question, a different voice
  on another. Every lesson uses exactly one narrator voice, start to finish.
- **Result-screen trophy icon rendered blank.** If a lesson has a win/completion state with an
  icon or badge, actually open the finished file and confirm the icon renders — don't assume
  the asset reference works.
- **Brazilian Portuguese or post-1990-orthography words appeared in visible text**, despite the
  standard being Mozambican, pre-1990 European Portuguese. See `portuguese-style.md` and check
  every visible string against it, not just the narration script.
- **Drag-and-drop did not work on touch devices**, only with a mouse. This is the most common
  and most damaging defect in past content — it makes an entire interaction unusable for anyone
  on a phone, which is most of the target audience. Build and test with Pointer Events, not
  mouse-only listeners, and actually test on a touchscreen before delivery, not just in a
  desktop browser with dev-tools touch emulation.
- **A game's timer ran out while narration for the last answer option was still playing,**
  cutting the learner off before they could even respond. This is why the skill's rule is no
  timers at all unless specifically pedagogically necessary — and if one is ever used, it must
  never be allowed to expire while something is still being read or narrated to the learner.
- **A selected character/avatar did not actually appear in the game** after being chosen. If a
  lesson lets a learner pick something that's supposed to represent them, confirm the choice
  visibly carries through the rest of the experience.
- **Scores persisted across different users on the same shared device**, instead of resetting
  per session/user. Given how common shared or borrowed phones are for this audience, never
  assume a device belongs to one learner. Do not persist scores in a way that a different
  person picking up the same phone would see someone else's result.
