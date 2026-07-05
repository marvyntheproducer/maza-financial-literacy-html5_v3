# maza-financial-literacy-html5

A Claude/Antigravity Agent Skill for building offline, gamified HTML5 lessons for UNICEF
Mozambique's MAZA financial literacy course. See `SKILL.md` for what it does and how it
decides what to build.

## Folder contents

```
maza-financial-literacy-html5/
├── SKILL.md                     ← the skill itself (read this first)
├── references/
│   ├── quality-standards.md     ← from the CRIV checklist
│   ├── known-pitfalls.md        ← real defects already caught in past content
│   ├── portuguese-style.md      ← Mozambican, pre-1990 orthography rules
│   ├── interaction-patterns.md  ← detailed spec for each interaction type
│   └── illustrations.md         ← how to use the character/icon SVG library
├── assets/
│   ├── boilerplate.html         ← base shell (nav, styles, audio pattern, results screen)
│   ├── components/              ← 8 working, touch-tested interaction patterns
│   │   ├── sorter.html
│   │   ├── matching.html
│   │   ├── branching.html
│   │   ├── budget-slider.html
│   │   ├── calculator.html
│   │   ├── spot-error.html
│   │   ├── quiz.html
│   │   └── record-playback.html
│   └── illustrations/           ← flat SVG characters + icons, near-zero file size
│       ├── gallery.html         ← open in a browser to preview the whole library
│       ├── characters/          ← 4 identities × 3 poses (neutral/thinking/celebrating)
│       └── icons/                ← 18 icons, incl. chapa, machamba, xitique, capulana
└── scripts/
    ├── validate_lesson.py       ← mechanical QA gate, run before every delivery
    └── generate_characters.py   ← regenerate/extend the character library
```

## Install — Claude Code

Copy (or clone, if this becomes its own git repo) this whole folder into:

```
<your-project>/.claude/skills/maza-financial-literacy-html5/
```

Commit it to your repo so every intern gets it automatically on `git pull` — no per-person
setup. Claude Code auto-detects the skill from its description; you don't invoke it by name,
just describe the lesson you want ("build a lesson for Sub-Module 5, teaching...") and it loads.

## Install — Google Antigravity

Same folder, different location — check your installed Antigravity version for the exact
expected path (it's been `.agent/skills/` or `.agents/skills/` depending on version):

```
<your-project>/.agents/skills/maza-financial-literacy-html5/
```

If you're keeping one canonical copy (recommended — see below), symlink this folder into
Antigravity's expected location rather than maintaining two separate copies.

## Keeping one source of truth

If you put this folder in its own GitHub repo, each person pulls it into both tools' skill
folders. To avoid the two copies drifting apart as the skill improves:

- Simplest: `git pull` in both locations whenever you update the skill repo.
- Cleaner: symlink one location to the other so there's only ever one real copy on disk.
- Antigravity also has a `/learn` command that can pull a skill directly from a git repo —
  worth checking if that covers your Antigravity-side install instead of a manual clone.

## Before you build the first real lesson

1. Read `SKILL.md` end to end once — it's intentionally short.
2. Open a couple of the `assets/components/*.html` files directly in a browser to see the
   patterns working (matching, sorter, and quiz are the quickest to get a feel for).
3. Run `python3 scripts/validate_lesson.py assets/components/matching.html` to see what a
   clean validation report looks like before you're comparing it against a real lesson.

## Every lesson, before it's considered done

```
python3 scripts/validate_lesson.py path/to/your-lesson.html
```

Fix every blocking failure. Review every warning — some are real, some are false positives
from the validator's own conservative pattern-matching (it will happily flag its own code
comments; that's expected and fine, just confirm). Then still do a real human pass on an
actual phone — the script cannot check touch feel, audio quality, or whether the lesson
actually teaches the competency it was built for.
