# TrueRoom: photo-first home visualizer — iOS brief (Cursor flow)

Date: 2026-12-30 | Origin: ideabrowser (idea BLD-34, from @quinton_ch quoting cabinetplanner.app) | Score 7.5
Platform: iOS via Expo / React Native + TypeScript (shared core with the Android and web briefs)
Design system: `cursor-briefs/assets/truroom-design-system.md` (binding). Stitch mockups: https://stitch.google.com/projects/9678798755846992564
GTM plan: https://wajo.ai/d/89a36151-6175-422c-a1b6-6098f718e102

## Why this build
Every AI room-visualizer loses the room. Users compare six apps on the same photo and the shell (walls, windows, floor, doors) drifts or gets replaced, so the render is fiction and they stop trusting it. TrueRoom's entire position is the opposite claim: the shell is provably untouched, every change carries a provenance chip, and a before/after slider proves it on screen. Consumer tier is the funnel; contractor preview seats ($49–99/mo) are the revenue line later; shop-the-look UCP checkout is v2.

## The one-line test
"An interior-design magazine that happens to be able to prove its claims." Photo-first editorial, warm neutrals (#F5F0E6 linen, #231E17 ink, #B4552D terracotta), Fraunces display serif, provenance chips as the signature interaction.

## Stack (iOS side)
- Expo / React Native (TypeScript), Expo Router. Run under the existing Cursor flow: agent edits, Metro bundler, Xcode + simulator verification, TestFlight when ready.
- On-device trust layer (the moat, runs offline):
  - Segmentation: Apple Vision `VNGenerateForegroundInstanceMaskRequest` (iOS 17+) wrapped in a thin native module; MediaPipe Image Segmenter as fallback for iOS 16.
  - Recolor + placement execute on-device: palette swap of masked surfaces, true-scale furniture placement via ARKit plane estimation (preview overlay, not photoreal).
  - Determinism guarantee: SSIM of pixels outside the mask must exceed 0.99 vs the original. This check runs on-device before any cloud call and blocks the render if it fails.
- Photoreal restyle: cloud, via Surplus Intelligence API (key in `SURPLUS_API_KEY` env, never committed). Teacher-tier edit models first (Nano Banana 2.1 class, ~$0.10/image) with real masks; the distill loop (student Flux Edit-class at $0.02) is v2 — same API surface, swap model id.
- Hold-to-talk dictation v1: on-device STT (whisper.cpp via whisper.rn), parses edit intent ("make the cabinets white") into structured edits. No streaming voice agent in v1.
- Backend: Supabase free tier (anon auth, storage for originals, Postgres for rooms/edits/renders).

## Screens (match the Stitch mockups)
1. **Proof View** (home): full-bleed room photo; provenance chips (walls → Chantilly Lace, sofa → moved left) that tap-open a ledger; "shell untouched" badge; before/after drag compare; Studio critique card (What's holding up / What I'd change); footer: Switch style, Save proof.
2. **Style Picker**: "Choose a room vocabulary" — six curated directions (Midcentury modern, Traditional, Boho, Memphis, Scandinavian, Organic modern), each with its one-line vocab caption; selecting a style is selecting a vocabulary, not a filter.
3. **Capture**: viewfinder with room guides, hold-to-talk button, single big shutter.
4. Saved rooms list (minimal, v1.1).

## Design-critic agent (folded into the pipeline, <1¢/render)
System prompt carries: the five CDJ pattern rules (find the tie that binds; contrast but don't compete; build in breaks; eye to rove; fearless but judicious), a lighting taxonomy (ambient/task/accent, Kelvin, cardinal-direction daylight, paint last), the six-style vocab, investment-piece checks for shop-the-look receipts, teaching voice. Runs on Surplus gpt-oss-120b (~$0.07/M in, $0.30/M out ≈ under $0.01/critique). Every render shows with its critique attached (the Studio critique card).

## Layer-4 rubric judge (eval gate)
Golden-set harness (pytest) where every pattern rule becomes a preregistered check: architecture preserved, tie-that-binds present, pattern scale varies, warm/cool matches mood. Judge runs on a different model family than the generator. A render that fails the rubric is never shown. Gate order: style classifier (keyed to the six-style vocab) → rubric judge → surfacing.

## Data model (3D-ready now, Mundus later)
rooms, captures (originals kept verbatim; **per-room photo sets of 1–4 photos + optional panorama — Mundus's exact input, stored from day one so v2 3D has its data for free**), edits (mask ref, layer, from→to), renders (model id, version, cost, critique_id), critiques, waitlist. Never destroy originals; store both pre/post.

## Mundus v2 flag
The 3D walkthrough (mundus dev open weights: 1–4 photos or a panorama → explorable 3D scene with real geometry, one 24GB card) ships as `truroom_3d` behind a feature flag. v1 does nothing 3D; the data model and capture flow are already its input. Demo fuel before v2: rent a GPU, render walkthrough clips of real redesigns, post them.

## GTM hooks (build these in)
- Every render produces a **share sheet proof card**: before/after strip with burned-in provenance chips + ledger line. UGC format is proven ("I tested 6 apps on the same ugly room").
- Waitlist deep-link: web waitlist form, mobile app opens it pre-filled.
- Web app carries the same shared core (see web brief) — the four GTM clips (brother-in-law ×2, living room, kitchen) get rendered there.

## Acceptance criteria
- [ ] [AI spec ship-blockers] every agent has a prompt brief + filled scorecard; golden set ≥25 labeled rooms pre-launch; CI eval gate red blocks deploy; nightly JSONL export running.
- [ ] Shell-preservation gate passes on-device (SSIM > 0.99 outside mask) and demonstrably blocks a bad edit.
- [ ] Every surfaced change has a provenance chip that opens its ledger entry.
- [ ] Before/after compare works on any render, including failed-gate blocks (show original).
- [ ] Critique card renders with every successful restyle; cost of critique logged.
- [ ] Hold-to-talk parses ≥5 edit-intent phrasings into correct structured edits on-device.
- [ ] Cold capture → restyled proof view < 8s p95 on cloud render; trust layer < 2s on-device.
- [ ] Style picker's six vocab captions match the design system exactly.
- [ ] Originals never modified; per-room photo set (1–4 + optional panorama) persisted.

## Out of scope (v1)
Payments/contractor seats, conversational voice agent (engagement-gated v2, LiveKit default when it opens), SFT/distill training, 3D mode beyond the flag stub, UCP shop-the-look checkout.


## Evals, dataset curation, and the distill runway (v1)

Binding spec: `cursor-briefs/assets/truroom-ai-spec.md` (on-device gate + curator client). Agent contracts (intent parser, style classifier, critic, rubric judge) each ship with a prompt brief + filled pilot scorecard; background agents: nightly dataset curator, golden-set triage, CI eval runner. Ship-blockers live in that spec's section 6 and count in the acceptance criteria below.

Same spine as the web brief (binding, don't trim it): every teacher render logs the training triple (edit intent, mask ref, style vocab, input photo, teacher model + params, output, critic verdict, five rubric scores, SSIM outside mask, human keep/toss), exportable JSONL. Golden set of 25-50 real human-labeled rooms gates every pipeline change. Rubric judge stays the spine, never SFT fuel; judge on a different model family than the generator. Distill trigger: >=500 accepted teacher renders starts the v2 $0.02 student run on the logged triples. The ~$0.10/user/mo teacher subsidy is dataset acquisition, already budgeted.
## Money note
v1 is free + waitlist (no store account until social traction justifies it — standing rule). Surplus teacher-tier ≈ $0.10/user/mo at 3 renders/day; the subsidy line is already budgeted in the GTM plan.

## V1 pass (Dec 30 2026 ~11:30am ET): name verdict + competitor landscape + FDE notebook pass + auth

### Name verdict: TrueRoom COLLIDES — rename before any public listing
Live US App Store scan (iTunes Search API, Dec 30 2026):
- "TrueRoom" — Wyatt Shaw (com.crucible.movescan), 0 ratings, exact name.
- "TrueRoom: Virtual Staging" — Quyen Ngo (com.quyenngo.trueroom), 1 rating, exact name AND same category.
- TruRooms Inc. — furniture e-commerce, 27,000+ customers, trurooms.com (ZoomInfo).
- truroom.com resolves (302). truroom.app / truroom.ai show no DNS (registration unconfirmed).
- Roomie AI already brands "Home Visualizer AI": the generic descriptor is contested too.
Ship-blocker: no public listing under a colliding name. Rename touches repo names (truroom-web), the Notion row, GTM clips, and the design-system doc title.
Candidates checked live against the US App Store (Dec 30): RoomProof TAKEN (4 apps, rental/inspection adjacent); Proofroom TAKEN; Plinth TAKEN and in-category (3D room scan & design); Shellmark TAKEN; Trueform TAKEN (fitness); RoomLedger — one adjacent move-in inspection app, crowded. Shortlist for Tolu to pick (USPTO check required before commitment): RoomLedger, Plumb (plumb line = true vertical; construction-provenance resonance), Gesso, Camber.

### Competitor landscape (US App Store, live counts Dec 30 2026, iTunes Search API)
- Redecor - Home Design Game | 272,010 ratings | 4.71
- Home AI - AI Interior Design | 161,625 | 4.53
- Home Planner AI: Room Design 3D | 47,030 | 4.60
- AI Home Design: Interior DecAI | 36,035 | 4.57
- AI Remodel — Interior Design | 26,615 | 4.57
- Remodel AI - Home Design | 15,402 | 4.70
- AI Home Decor-Interior Design | 7,736 | 4.75
- RoomGPT: AI Interior Design | 6,235 | 4.60
- Home Style AI: Interior Design | 3,347 | 4.52
- AI Home Design - Ruma | 3,224 | 4.62
- Roomly - AI Interior Design | 324 | 4.25
- Reimagine Home AI | 95 | 3.49
- Roomie AI - Home Visualizer AI | 31 | 1.48
Positioning check: none of the above sells the shell-preservation proof wedge; the category competes on "make it pretty." Ideabrowser: RoomReveal (idea 1137) is the closest idea — AR decor + affiliate, no proof layer; OfficeSnap (2728) is office-space. Tolu's own Space-design shopping project (d9aa7801) is the shop-the-look sibling.
Wedge survives the landscape: the moat is the proof layer (SSIM gate + provenance chips + critique), not the restyle. Marketing must lead with the proof because the restyle alone is a commodity the 161k-rating incumbents already own.

### FDE pass (Ed Donner FDE notebook, queried Dec 30 — binding additions)
1. Rationale-before-verdict in every agent contract (Week 1 Day 2): the rationale field precedes the decision field in the critic, judge, style head and intent parser schemas (Pydantic + zod).
2. Side-effect isolation + idempotency keys (Week 2 Day 3): the paid Surplus render call is its own node behind the approval gate, carries an idempotency key (room_id + edit-set hash), and re-checks the ledger before firing — no double-charge on retry.
3. In-app "flag this render" button (lethal-trifecta guardrails, Week 3): every proof view carries it, wired to the trace id; the nightly curator converts flags into regression cases.
4. Scorecards add Cohen's κ and the asymmetric cost-of-mistakes matrix alongside precision/recall (Week 2); judge/critic evals run N≥3 repeats.
5. Unit tests use stub models only — no live LLM or Surplus calls in the CI unit tier; live calls live in the nightly eval runner (ADLC gates, Week 1/3).
6. Context-Used surface: the provenance chips stay; add a pipeline stage strip on the proof view showing which gates ran (segment → SSIM → style → judge → critic) so the demo shows the machinery that builds trust.
7. Model pinning: Surplus model ids pinned with version and an explicit fallback policy (OpenRouter-style discipline, Week 2).
8. Demo-ready bar (Week 2 Day 1 / Capstone playbook): one measurable problem (shell drift), deterministic checks in code (SSIM gate, already), visible reasoning (chips + stage strip), approval-first boundary on irreversible actions (renders cost money), context quality over framework complexity (confirms spec §13: no framework in v1).

### Auth (v1): Neon Managed Better Auth — pending Tolu's yes
- Tolu's Neon account already carries 6 products including Managed Auth (Neon welcome email, Oct 25 2026). Neon Managed Better Auth stores users/sessions in his own Postgres under the neon_auth schema, is RLS-compatible, and every database branch gets an isolated auth environment — the dev branch doubles as the CI eval branch (Neon docs, Dec 2026; AWS regions only today).
- Expo path verified: Better Auth expoClient (Expo SDK 55, expo-secure-store, social idToken flows) works against any Better Auth backend; Neon managed IS Better Auth (better-auth.com/docs/integrations/expo).
- Sign in with Apple ships in v1 (App Store requirement whenever third-party login exists) plus Google; Microsoft later.
- Server verifies JWTs via JWKS; only publishable config in Expo env; all secrets (Neon connection string, SURPLUS keys, OAuth client secrets) live in Infisical per spec §15 — no keys in mobile config (FDE notebook, Week 1/3 hygiene).
- Backend revision: the brief's Supabase free-tier line is superseded by the Neon stack Tolu already holds (Neon Postgres + Managed Auth + Object Storage for originals). The FDE notebook's Supabase auth pattern maps 1:1 (publishable key only in client, JWKS verify on backend) — the pattern carries, the vendor becomes Neon.
- Fallbacks (recorded): self-host Better Auth on Akash if a needed plugin is missing from Neon's managed set; Clerk for Expo if the Neon RN client path fights back — Clerk is Peter Yang's prescribed route (his Lovable + Clerk + Supabase build guide) and has a free tier with prebuilt UI, at the cost of a third vendor.
- Open item: confirm the Neon Managed Auth React Native client path against neon.com/docs/auth before wiring (their examples skew web; the Better Auth expoClient speaks the same protocol).
