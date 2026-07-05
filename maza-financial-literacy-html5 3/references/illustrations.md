# Illustration Library

Flat SVG characters and icons, built to the MAZA colour palette and grounded in Mozambican
daily life, for use inside any lesson. SVG instead of embedded photos/raster images on
purpose — see "Why SVG" below.

Open `gallery.html` (in this same folder) directly in a browser to see the whole library
at a glance before picking pieces for a lesson.

## Characters — `assets/illustrations/characters/`

Four character identities, each with three poses. Same anatomy and pose mechanics across
all four (built from `scripts/generate_characters.py`) — only skin tone, hair, and
expression differ, so they read as a consistent cast rather than mismatched clip art.
Every character's shirt carries a simple capulana-inspired diamond trim band near the
collar — a geometric nod to Mozambican wax-print fabric, not a copy of a specific real print.

| Character | Hair | Notes |
|---|---|---|
| Nelson | Short crop | |
| Baraka | Fuller/rounder hair | |
| Ana | Ponytail | |
| Fátima | Capulana headwrap | Headwrap colour is fixed to the character (not pose-driven), with its own small diamond-trim accent |

| Pose | Shirt colour | Use for |
|---|---|---|
| Neutral | Blue | Default narrator/host presence on any screen |
| Thinking | Orange | Prompts, questions, "what would you do?" moments |
| Celebrating | Green | Correct answers, lesson completion, results screens |

**Pose → shirt colour is fixed across all characters on purpose.** Keep this mapping when
adding new characters — it's what makes the whole set read as one system.

**Pick a character per lesson, not per screen.** A given lesson should use one character
throughout, swapping only the pose to match what's happening. Switching characters mid-lesson
breaks continuity for no benefit.

## Icons — `assets/illustrations/icons/`

| File | Depicts | Typical use |
|---|---|---|
| `coin.svg` | Coin | Money, savings, earnings |
| `phone.svg` | Mobile phone | Mobile money, USSD, digital tools |
| `house.svg` | House | Needs, fixed costs, household budget |
| `piggy-bank.svg` | Piggy bank | Saving, emergency funds |
| `market-basket.svg` | Market basket | Spending, needs vs wants, small business |
| `bank-card.svg` | Bank card | Formal banking, BCI-related content |
| `calendar.svg` | Calendar | Deadlines, time-bound goals, due dates |
| `notebook.svg` | Notebook with a checkmark | Goal-setting, SMART goals, planning |
| `warning.svg` | Warning triangle | Risk, over-indebtedness, predatory lending |
| `checkmark.svg` | Checkmark badge | Correct answers, completion states |
| `capulana-swatch.svg` | Capulana-style fabric swatch | Generic "goods/value" motif, market/trade contexts |
| `chapa.svg` | Chapa (shared minibus) | Transport costs, fixed vs variable expenses |
| `machamba.svg` | Small farm plot | Income sources, seasonal/agricultural earning |
| `solar-panel.svg` | Solar panel | Asset ownership, investment, off-grid households |
| `water-can.svg` | Water jerry can | Household needs, daily costs |
| `id-card.svg` | Bilhete de Identidade | Bank account opening, formal ID requirements |
| `xitique-circle.svg` | Xitique (rotating savings circle) | Informal saving/credit, community-based finance |
| `fishing-boat.svg` | Fishing boat | Coastal income sources |

## How to use these in a lesson

Copy the `<svg>...</svg>` contents of the file directly into the lesson's HTML at the point
you need it — these are plain, self-contained SVG markup, no linking or embedding step
required (unlike raster images, there's no base64 conversion, no separate file reference).

Control size with CSS on a wrapping element, since the SVGs use `width="100%"` and scale
to their container:

```html
<div style="width:120px;">
  <!-- paste nelson-neutral.svg contents here -->
</div>
```

To recolour or add a new character (e.g. a fifth identity, or a new pose), prefer editing
`scripts/generate_characters.py` and re-running it over hand-editing the SVG files directly
— that keeps every character mechanically consistent as the library grows. New icons don't
have a generator (each is custom-drawn); just follow the existing files' style (flat shapes,
MAZA palette hex values, viewBox `0 0 90 100`, no negative coordinates).

## Why SVG instead of embedded photos

- **Near-zero file-size cost.** The entire library (12 characters + 18 icons) is about
  15KB combined. A single base64-embedded photo at reasonable quality is commonly
  50–200KB+ once encoded — SVG avoids that entirely since it's just text, not an encoded
  binary image.
- **Scales perfectly to any screen**, since it's vector math, not a fixed pixel grid — no
  blur or pixelation on the range of phone screens this audience actually uses.
- **Limitation, not a gap to work around**: SVG is for flat illustration, not photorealism.
  If a lesson genuinely needs a real photo (an actual bank card, an actual phone menu
  screenshot), that's a legitimate exception — use a small, compressed base64 image for
  that specific case rather than forcing it into an SVG, but keep it the exception, not
  the default.
- **A note on cultural specificity**: these icons/characters aim for recognisable, generic
  Mozambican context (capulana-inspired trim, chapas, machambas, xitique) rather than a
  precise, literal depiction of any specific real textile pattern, vehicle, or place —
  treat them as a starting point to refine further with real Mozambican colleagues' input,
  not a finished, authoritative representation.

