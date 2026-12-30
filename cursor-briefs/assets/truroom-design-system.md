# TrueRoom design system v1 ("The Proof Issue")

Locked direction Dec 29-30, 2026, from Tolu: photo-first editorial, warm neutral palette,
serif display type, provenance chips as the signature interaction. Sources folded in:
taste-skill 2.5 house rules, Peter Yang shared-style-paragraph consistency play (ugc-expert
doc 07), the day-7 marketplace read, and the Corey Damen Jenkins MasterClass companion rules
(vet page sections 10-12). The one-line test for any screen: **it should look like an
interior-design magazine that happens to be able to prove its claims, not like an AI app.**

## 0. The shared style paragraph (paste into EVERY image/UI generation prompt)

> TrueRoom app UI, photo-first editorial layout, warm linen paper background (#F5F0E6),
> warm charcoal ink (#231E17), one terracotta accent (#B4552D), serif display type
> (Fraunces, optical size, tight leading), clean humanist sans for UI text (Instrument Sans),
> generous white space, equal left/right margins, real interior photographs filling most of
> the frame, small matte pill-shaped provenance chips with 1px warm-brown outline sitting
> on the photo, soft realistic shadows, no gradients, no neon, no glassmorphism, no purple,
> no illustration or 3D render style, matte and paper-like, magazine spread feel.

Every generated asset carries this paragraph verbatim (Peter Yang's consistency trick:
same paragraph every time, style never drifts). Any asset that needed the paragraph changed
is a broken asset; regenerate, do not retouch.

## 1. Design principles (the nine house rules, adapted to a photo app)

1. **Photos are the interface.** The user's own room photographs are the largest element on
   every screen. UI chrome stays thin (≤ 72 px of chrome above and below the photo). No
   stock illustration of rooms, ever; no 3D renders, no mood boards, no AI-generated "example
   rooms" on marketing surfaces - real rooms (Tolu's, the design partner's, user-submitted
   with permission) or blank state.
2. **No caption under any photo.** Alt text and credits live in one line (Settings >
   photo credits; web: one footer line). The provenance chip is not a caption; it is state.
3. **Every visual renders, never an empty ground,** at 1440, 1024, 768 and 390. The before/
   after viewer must render with no photo at all (empty-state art is typography, not image).
4. **One section per screen.** One job per screen: capture, choose style, render, prove.
   The only multi-part screen is the proof view (before/after + chips + critique), and it is
   one composition, not a dashboard.
5. **Equal edges.** Left and right content edges align on every screen; grid is 4-col at 390,
   8-col at 768, 12-col at 1440, gutter 16/24/32.
6. **Quiet motion.** Hero and photos enter once on load (fade + 8 px rise, 240 ms,
   ease-out-expo). Provenance chips fade in staggered (40 ms apart, 180 ms) only AFTER the
   render settles - they are the moment, dealt once. A linked card lifts 2 px on hover; the
   before/after handle follows the finger 1:1; no parallax, no tilt, no carousels, no shaders,
   no gradients. App is a photographs product, not a tech-demo product.
7. **Real photos, one action per screen,** buttons step on hover and press on click,
   underlines draw. Text 16 px minimum for body, 15 px for chip labels.
8. **Provenance is always on.** Any pixel the model changed carries a chip. If a region has
   no chip, it is by definition untouched - the absence is a claim and must be true.
9. **No invented pixels, ever.** Segmentation masks are deterministic and on-device; the UI
   never claims a change the pipeline did not make. (This is a design rule, not just an
   engineering one: the design's job is to make the trust layer visible.)

## 2. Color tokens (warm neutrals, CSS variables)

```css
:root {
  /* surfaces */
  --bg:            #F5F0E6;  /* linen, default page ground */
  --bg-elevated:   #FBF8F1;  /* cards, sheets */
  --bg-sunken:     #ECE5D6;  /* trays, wells, empty states */
  --ink:           #231E17;  /* warm charcoal, primary text */
  --ink-muted:     #6B6257;  /* secondary text, captions */
  --ink-faint:     #A39A8C;  /* timestamps, metadata */
  --line:          #E2D9C8;  /* hairlines, 1px */
  --line-strong:   #C9BFA9;

  /* one accent */
  --clay:          #B4552D;  /* primary action, "changed" state, active chip */
  --clay-deep:     #8F4021;  /* pressed */

  /* provenance chip semantic hues (matte, never neon) */
  --prov-paint:    #B4552D;  /* paint / wall color changes */
  --prov-floor:    #A0722F;  /* flooring */
  --prov-furnish:  #6E5A3E;  /* furniture & decor moved or placed */
  --prov-light:    #8A6A1F;  /* lighting layer changes */
  --prov-keep:     #5F6F52;  /* preserved / measured-true regions */
  --prov-note:     #7A6F63;  /* critique annotation, neutral */

  /* state */
  --ok:            #5F6F52;
  --warn:          #C08A2E;
  --fail:          #9C3B2E;

  /* dark surfaces (evening mode, optional v1.1) */
  --dk-bg:         #17130F;
  --dk-elevated:   #211B15;
  --dk-ink:        #EFE8DB;
  --dk-line:       #3A322A;
}
```

Rules: no gradients anywhere. One accent only (clay); chip hues are semantic state, not
decoration, and never appear outside chips and their cards. Text always ink on linen,
never white-on-photo without a scrim (photo overlays use a 0-40% warm-black scrim bottom-up).

## 3. Type

- **Display: Fraunces** (Google Fonts variable; SOFT=0, WONK=1 allowed on the wordmark only).
  Uses: screen titles, the before/after verdict line, style names, the wordmark "TrueRoom".
  Optical sizing on; tight leading (0.95-1.05); tracking -1%.
- **UI and body: Instrument Sans.** Uses: everything else, 15-16 px body, 13-14 px meta.
- **Tabular figures** (Instrument Sans tabular axis) for prices, measurements, costs.
- Scale (mobile): 34/22/17/15/13. Desktop adds 56 display. No all-caps headings; small caps
  only in chip micro-labels (11 px, +8% tracking).
- Fallback stack: Fraunces, Georgia, serif; Instrument Sans, system-ui, sans-serif.

## 4. Spacing, radius, elevation

- Space scale: 4/8/12/16/24/32/48/72.
- Radius: photos and cards 12 px; chips pill (999); buttons 10 px; sheets top corners 16.
- Elevation is flat: 1px --line borders and 8% warm-black shadows only on true overlays
  (sheets, provenance cards floating over photos). Nothing else casts a shadow.
- Touch targets ≥ 44 px; the drag handle on before/after ≥ 48 px wide.

## 5. The signature interaction: provenance chips

**The chip.** A matte pill (999 radius, 1px outline in its semantic hue at 55% opacity,
hue-filled dot 6 px, label in Instrument Sans 13 px, ink on 92% linen). Attached with a
2 px leader line to the centroid of the edit region it describes. Max 5 chips visible per
photo; the rest collapse into a "+N changes" chip that opens the ledger.

Chip label grammar: `<layer> → <result>`, e.g. "walls → Chantilly Lace", "floor → white oak
wide plank", "sofa → moved 40 cm left". State suffixes: "measured" (dimension came from the
depth/segmentation pass), "preserved" (touched nothing), "AI render".

**Tap → the provenance card** (bottom sheet, 16 px radius top corners, bg-elevated):
1. What changed (one line, the chip text expanded)
2. What was untouched (enumerated: "window frame, baseboards, ceiling height - 0 px changed")
3. How (model + version + confidence, in 13 px meta)
4. The why (2-3 sentences in the critic agent's teaching voice, e.g. "White walls earn their
   place in a north-facing room: they lift the cool light instead of fighting it.")
5. What it costs to actually do (price band for paint/floor/furniture, tabular figures)
6. Buttons: Keep / Undo this region.

**The ledger.** Every edit is a row in a vertical timeline; each row reuses its chip hue.
Undo is per-row. Export shares a "proof sheet": the after photo with chips burned in plus the
ledger, one image, brandable for the contractor preview seat.

**The shell badge.** On every rendered screen, top-right, small: "shell untouched - [n] px
changed" (n = exact changed-pixel count from the mask). This badge is the product.

## 6. Core components

- **Before/after viewer:** full-bleed photo, center drag handle (vertical hairline, clay),
  labels "before"/"after" set in Fraunces italic 13 px in the top corners. 1:1 same-frame
  comparison only; never cross-fade, never side-by-side miniatures.
- **Style picker:** six cards (midcentury modern, traditional, boho, Memphis, Scandinavian,
  organic modern), each a real-photo card (crop 4:3) with the style name in Fraunces and a
  one-line "know it when you see it" vocab line in 13 px ("low profile, walnut, splayed
  legs"). Selected card gets a 2px clay outline and a check dot; nothing else changes.
- **Critique card:** the design critic agent's read of the finished render, two columns on
  wide: "What's holding up" / "What I'd change", each 2-4 bullets, teaching voice, no
  star ratings, no scores shown to the user.
- **Capture screen:** camera viewfinder, thin chrome, one shutter, one gallery-import
  button. A quiet live hint ("step back until the window fits the frame").
- **Hold-to-talk mic:** bottom-center circle, 64 px, press-and-hold, waveform ring in clay;
  the transcript preview is editable text before submit (reuse the Wrenchnote review field).
- **Waitlist/landing:** full-bleed real-room hero, Fraunces headline, one CTA (email field +
  button), the Mundus 3D-walkthrough demo clip autoplay-muted. No pricing on the consumer
  landing; contractor seat pricing lives on its own quiet panel (/pro).

## 7. Voice

The guide's teaching voice: plain sentences, the why under the picture, designer's terms
explained in the same breath ("an eight-way hand-tied seat - springs tied by hand in eight
directions - keeps its shape for decades"). No hype adjectives ("stunning", "dream"), no
emoji in product copy, no exclamation marks. The critic never flatters; it explains.

## 8. Tokens-as-rubric (how the design ships gated)

The design critic agent (vet page section 11: system prompt carries the five pattern rules,
the lighting taxonomy and the six-style vocab; <1¢/critique on gpt-oss-120b via Surplus) and
the Layer-4 design-rubric judge gate the UI itself before any screen ships:

1. One accent only (clay); no gradient, no neon, no purple anywhere in the build.
2. Every render screen shows the shell badge; chips present for every mask region.
3. Display type is Fraunces on every screen title; body never below 15 px (13 px meta floor).
4. Copy passes the voice rules (no hype adjectives; the why appears in every provenance card).
5. Every visual renders at 390/768/1440 with no empty ground; one section per screen.
6. Before/after is same-frame 1:1; no cross-fade, no miniature comparison.

## 9. Rendered reference

Stitch generated a v1 mockup set from this spec (project: "TrueRoom AI Interior Visualizer",
https://stitch.google.com/projects/9678798755846992564): proof view, style picker, capture,
plus a design-system overview page. Stitch stood in Cabin for the body face; the spec's
Instrument Sans governs the build. Provenance chips, before/after compare, studio-critique
card and the six-style picker all match this spec in the generated screens.
