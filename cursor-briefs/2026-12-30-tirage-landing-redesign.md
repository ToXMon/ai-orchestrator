# Tirage landing redesign: from waitlist page to demo-first landing

Prepared Dec 30, 2026 ~2:10pm ET after Tolu deployed truroom-web and called it underwhelming.
Source material: ToXMon/build-log-dec-2026 (assets, videos, 3D files, licence notes) and the
current app (/demo, /pipeline, /pro, waitlist). Product name: **Tirage**. Tagline: "Your room, printed true."

## 0. Start here (updated Dec 30, ~4:10pm ET): the page and assets are built

Everything is on the **`tirage-assets` branch** of `ToXMon/truroom-web`, not on `main`. Nothing has been merged or deployed.

```
git clone -b tirage-assets https://github.com/ToXMon/truroom-web.git
cd truroom-web && npm ci && npm run build && npm start   # Node 20+, port 3000
```

- Code: https://github.com/ToXMon/truroom-web/tree/tirage-assets
- Assets: https://github.com/ToXMon/truroom-web/tree/tirage-assets/public/tirage (its README maps every file to a page section)
- One file directly: `https://raw.githubusercontent.com/ToXMon/truroom-web/tirage-assets/public/tirage/<path>`,
  for example `.../public/tirage/loop/morph.mp4` or `.../public/tirage/tour/room.sog`

Building in a different app or framework: copy `public/tirage/` as is. The parts to port are
`components/` (slider, sample picker, 3D tour with PlayCanvas), `app/api/sample` and `lib/guard.ts`.

**Deploying on another platform**
- Needs a Node server (`npm start`, or the `Dockerfile`, which has not been test-built).
- Waitlist emails and render logs are files in `data/`. Use a persistent disk. On Vercel or Netlify they
  are lost, so move them to a database first (Neon Postgres is the suggested path).
- Run one instance: the rate limit and daily cap are held in memory.
- Set `NEXT_PUBLIC_SITE_URL` before building. Every setting is listed in `.env.example`.
- Sample rooms serve seeded renders (free) unless `SAMPLE_LIVE=1` and the Surplus variables are set.

**Before turning on live renders:** the seeded mock pairs score only 0.57 to 0.72 on the shell gate, far below
its 0.99 threshold. That suggests a full restyle from an image model would mostly show "try again". Test with
the real edit model and tune the allowed-change areas in `lib/samples.ts` before setting `SAMPLE_LIVE=1`.

**Still open:** signup to save renders (Neon Auth), brand icon and cover art (not in the repos), merge to `main`.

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
- Keep Next.js app router; host is open (see section 0). Video is
  lazy-loaded, poster-first, <video muted loop playsinline>. The 3D room (12 MB) loads only on a button press.
- Slider: CSS clip-path + pointer events, no library. 3D: web component viewer for .sog, lazy.
- Landing media is committed under `public/tirage/` on the `tirage-assets` branch.
- Keep waitlist storage on the server disk for v1 (email capture only), note Neon Postgres as the
  upgrade path.

## 6. One-shot checklist
- [x] Brand bible copied to `docs/brand.md`
- [x] Assets in `public/tirage/`, labelled as AI-generated
- [x] Hero slider + autoplay fallback
- [x] Sample flow with rate limit, daily cap, queue, shell gate and watermark (seeded by default; live path tested against a stand-in model only)
- [x] 3D tour, loads on click (`NEXT_PUBLIC_TOUR_3D=0` hides it)
- [x] Proof strip, waitlist capture, pro page renamed
- [x] Mobile pass; local Lighthouse performance 95 mobile, 98 desktop
- [ ] Signup to save renders
- [ ] Live renders checked against the real edit model
