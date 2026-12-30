# Tirage landing redesign: from waitlist page to demo-first landing

Prepared Dec 30, 2026 ~2:10pm ET after Tolu deployed truroom-web and called it underwhelming.
Source material: ToXMon/build-log-dec-2026 (assets, videos, 3D files, licence notes) and the
current app (/demo, /pipeline, /pro, waitlist). Product name: **Tirage**. Tagline: "Your room, printed true."

## 1. Diagnosis (why it feels underwhelming)
- The site sells a promise. Nothing on it shows a photo becoming a render. For this product the
  landing IS the demo; the visitor should see a room transform in the first 3 seconds.
- Waitlist-first framing asks for commitment before proof. Flip it: proof first, capture after.
- The /demo and /pipeline POC exist but are buried; the landing doesn't route into them.

## 2. Asset inventory and licence gates (from build-log-dec-2026)
| Asset | Where | Licence status | Landing use |
|---|---|---|---|
| dec30-tr_before.png / tr_after.png / truroom_before_after.mp4 | assets/check-licence-first/truroom/ | Generated mock rooms; see posting rules | Hero before/after slider + autoplay fallback. Label "AI-generated demo room" |
| dec30-truroom_furniture_turntables.mp4 | same | Generated mocks | Proof strip loop |
| mundus-3d stills + emberglass_film.mp4 | assets/check-licence-first/mundus-3d/ | Tolu reports Sperid approval in hand (Dec 30). Keep the written OK on file | Hero 3D stills + film loop |
| room_before/after_draft, room_after_walkable, world_landing_walkable (.sog) | assets/check-licence-first/3d-files/ | Approved per Tolu (Dec 30); written OK on file | The 3D "step inside your render" tour. SHIPS UNgated |
| Golden-hour backyard walkthrough (7 stills + 20s) | assets/ok-to-post/backyard/ | CC0 Poly Haven + own code, clean | Ambient background at most; not product proof |
| Tirage icon x2 + cover hero | Flow project 37ebcf35 (already downloaded) | Made for the brand | Logo, hero art |
| Mini dramas, MAGI-2 clips, bedtime story, comedy | ok-to-post / personal-only / private | MAGI-2 needs written agreement; private is face/voice/family | NEVER on the landing. These are build-in-public content, not product proof |

Rule of thumb: mock before/afters may appear only with a visible "AI-generated demo room" label,
and nothing claims "nothing else changed" until the real pipeline proves it on a real photo.

## 3. Target structure (one page, top to bottom)
1. **Hero = the transformation.** Draggable before/after slider (tr_before vs tr_after), muted
   autoplay of before_after.mp4 underneath for mobile. Headline + tagline, one line. Primary CTA:
   "Try a sample room" (NOT "Join waitlist").
2. **In-page sample (the hook).** No signup: visitor picks one of 3 seeded sample rooms, sees a
   watermarked render from the real pipeline. FDE layer as core, not bolt-on:
   - rate limit per IP, daily cost cap, queue;
   - eval gate: a render scoring below the quality threshold shows a retry state, never a bad output;
   - every render logged for the eval harness; prompt sets versioned;
   - signup only to save renders or unlock more rooms (Neon Managed Better Auth).
3. **The 3D moment (APPROVED, ships in v1).** Walkable room_after_walkable.sog as an in-page 3D
   tour, a full section: "Step inside your render." Preferred: regenerate a polished walkable room
   (the Dec 30 files are drafts) on the 3D model. Fallback if the regen slips: ship the draft
   walkable file now, polish later.
4. **Proof strip.** Furniture turntable loops + "built in 48 hours" line linking the build log
   (public framing only; use ToXMon/build-log-dec-2026 README-level facts, no private assets).
5. **Waitlist capture.** After the demo. One field, one button, same email path as today.
6. **Pro page** stays, restyled to match.

## 3a. New assets to generate for the landing (Dec 30 add, Tolu requested)
Priority order, with the tool for each:
1. **The Pull card (highest brand value).** A certificate-style render card: "Tirage No. 001 of
   your room," numbered edition motif, paper texture, serif numerals. This ties the name to the
   product visually. Generate on Flow (credits) or the built-in image gen; static PNG, one hero + one in-demo variant.
2. **Morph loop (5-8s).** One photo transforming into the finished room, cutting between style
   variants. Generate with LTX-2.5 (commercial-OK under $10M revenue, licence confirmed Dec 28);
   NOT MAGI-2. Hero background for desktop.
3. **Sample-room set (4 rooms, licence-clean).** The current set is one living room. Generate 3
   more before-photos + rendered afters (bedroom, kitchen, home office) so the demo picker feels
   real. Image gen on Flow or built-in; label AI-generated demo rooms.
4. **Polished walkable room + furniture turntables.** Regenerate room_after_walkable and the
   sofa/table (both Dec 30 files are flawed) at higher quality on the 3D model.
5. **Style grid.** Same room, four finishes (warm oak, modern, industrial, coastal) as a 2x2, to
   show the style picker before anyone signs up. Image gen, cheap.
6. **OG/share card.** 1200x630 before/after + tagline for links shared to X/LinkedIn.
Skip: anything MAGI-2 (commercial needs written agreement), anything from private-do-not-post.

## 4. Design system (unchanged, taste bar holds)
Paper `#F5F0E6` / elevated `#FBF8F1` / sunken `#ECE5D6`, ink `#231E17` (muted #6B6257, faint
#A39A8C), lines #E2D9C8/#C9BFA9, clay `#B4552D` (deep #8F4021). Fraunces + Instrument Sans.
Provenance tokens for section accents. No gradient slop, no glassmorphism, no AI-slop copy.

## 5. Tech notes
- Keep Next.js app router; deploy stays on Akash (0.5 CPU / 1.5 GB, ~$1.18/mo is enough; video is
  lazy-loaded, poster-first, <video muted loop playsinline>, total added media ~10 MB).
- Slider: CSS clip-path + pointer events, no library. 3D: web component viewer for .sog, lazy.
- Commit the landing media into the repo under /public so the build is self-contained.
- Keep waitlist storage on the server disk for v1 (email capture only), note Neon Postgres as the
  upgrade path.

## 6. One-shot checklist
- [ ] Copy brand bible from truroom-brand.md
- [ ] Pull truroom assets from build-log repo into /public (with the label requirement)
- [ ] Hero slider + autoplay fallback
- [ ] Sample flow wired to pipeline POC with rate limit + eval gate + watermark
- [ ] 3D tour component behind flag
- [ ] Proof strip + waitlist capture + pro restyle
- [ ] Mobile pass + Lighthouse >= 90
