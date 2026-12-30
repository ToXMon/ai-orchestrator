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
