# TrueRoom: photo-first home visualizer — Android brief (Antigravity flow)

Date: 2026-12-30 | Origin: ideabrowser (idea BLD-34, from @quinton_ch quoting cabinetplanner.app) | Score 7.5
Platform: Android via Expo / React Native + TypeScript (shared core with the iOS and web briefs). Built with Google Antigravity: hand the agent this brief + the design system and let it run Gradle, emulator and adb itself.
Design system: `cursor-briefs/assets/truroom-design-system.md` (binding). Stitch mockups: https://stitch.google.com/projects/9678798755846992564
GTM plan: https://wajo.ai/d/89a36151-6175-422c-a1b6-6098f718e102

## Why this build
Every AI room-visualizer loses the room: walls drift, windows get replaced, the render stops being your room and users stop trusting it. TrueRoom's position is the opposite claim: the shell is provably untouched, every change carries a provenance chip, and the before/after slider proves it on screen. Consumer tier is the funnel; contractor preview seats ($49–99/mo) are the later revenue line; shop-the-look UCP checkout is v2.

## The one-line test
"An interior-design magazine that happens to be able to prove its claims." Photo-first editorial, warm neutrals (#F5F0E6 linen, #231E17 ink, #B4552D terracotta), Fraunces display serif, provenance chips as the signature interaction.

## Stack (Android side)
- Expo / React Native (TypeScript), Expo Router. Antigravity runs the build: agent reads the brief, scaffolds the Expo app, wires Gradle, builds, installs to an emulator/device via adb, and verifies screens itself before reporting.
- On-device trust layer (the moat, runs offline):
  - Segmentation: ML Kit Image Segmentation (Subject Segmenter) via expo ML module or a thin native module; MediaPipe Image Segmenter as the fallback.
  - Recolor + placement on-device: palette swap of masked surfaces; true-scale furniture placement preview via ARCore (Scene Viewer link-out acceptable for v1).
  - Determinism gate: SSIM of pixels outside the mask > 0.99 vs the original, computed on-device before any cloud call; a failing edit never reaches the cloud.
- Photoreal restyle: cloud via Surplus Intelligence API (`SURPLUS_API_KEY` env only, never committed). Teacher-tier edit models first (~$0.10/image, real masks); the $0.02 student distill loop is v2 behind the same API surface.
- Hold-to-talk v1: on-device STT (Vosk small model or whisper.cpp via whisper.rn), parses edit intent into structured edits. No streaming voice agent in v1.
- Backend: Supabase free tier (anon auth, storage, Postgres). No Google Play account in v1 (standing rule: store accounts only after social traction) — distribute the APK directly for testers.

## Screens (match the Stitch mockups)
1. **Proof View** (home): full-bleed room photo; provenance chips (walls → Chantilly Lace, sofa → moved left) tap-open a ledger; "shell untouched" badge; before/after drag compare; Studio critique card; footer Switch style / Save proof.
2. **Style Picker**: "Choose a room vocabulary" — six curated directions (Midcentury modern, Traditional, Boho, Memphis, Scandinavian, Organic modern) with one-line vocab captions.
3. **Capture**: viewfinder with room guides, hold-to-talk, single big shutter.
4. Saved rooms list (v1.1).

## Design-critic agent (<1¢/render)
System prompt carries: five CDJ pattern rules (find the tie that binds; contrast but don't compete; build in breaks; eye to rove; fearless but judicious), lighting taxonomy (ambient/task/accent, Kelvin, cardinal-direction daylight, paint last), six-style vocab, investment-piece checks, teaching voice. Runs on Surplus gpt-oss-120b (~$0.07/M in, $0.30/M out). Every render shows with its critique attached.

## Layer-4 rubric judge (eval gate)
Golden-set pytest harness; every rule is a preregistered check (architecture preserved, tie-that-binds present, pattern scale varies, warm/cool matches mood). Judge on a different model family than the generator. Gate order: style classifier → rubric judge → surfacing.

## Data model (3D-ready)
rooms, captures (originals verbatim; **per-room photo sets of 1–4 photos + optional panorama, Mundus's exact input, stored from day one**), edits (mask ref, layer, from→to), renders (model, version, cost, critique_id), critiques, waitlist. Store pre and post; never modify originals.

## Mundus v2 flag
3D walkthrough behind `truroom_3d` flag; v1 is flat edits + trust only. Capture flow already produces Mundus's input. Demo fuel: GPU-rented walkthrough clips of real redesigns, posted before v2.

## GTM hooks (build these in)
- Share-sheet proof card on every render: before/after strip with burned-in provenance chips + ledger line (the proven UGC format: same ugly room across six apps).
- Waitlist deep-link to the web form, pre-filled.
- Web app carries the shared core (web brief); the four GTM clips render there.

## Acceptance criteria
- [ ] [AI spec ship-blockers] every agent has a prompt brief + filled scorecard; golden set ≥25 labeled rooms pre-launch; CI eval gate red blocks deploy; nightly JSONL export running.
- [ ] APK builds and installs from the Antigravity agent run without manual steps.
- [ ] Shell-preservation gate passes on-device and demonstrably blocks a bad edit.
- [ ] Every surfaced change has a provenance chip that opens its ledger entry.
- [ ] Before/after compare on any render; failed gates show the original with an explanation.
- [ ] Critique card attached to every successful restyle, critique cost logged.
- [ ] Hold-to-talk parses ≥5 edit-intent phrasings on-device.
- [ ] Cold capture → restyled proof < 8s p95; trust layer < 2s on-device.
- [ ] Originals never modified; 1–4 photo sets + optional panorama persisted.

## Out of scope (v1)
Play Store listing, payments/contractor seats, conversational voice agent (v2, LiveKit when open), SFT/distill, 3D beyond the flag stub, UCP checkout.


## Evals, dataset curation, and the distill runway (v1)

Binding spec: `cursor-briefs/assets/truroom-ai-spec.md` (on-device gate + curator client). Agent contracts (intent parser, style classifier, critic, rubric judge) each ship with a prompt brief + filled pilot scorecard; background agents: nightly dataset curator, golden-set triage, CI eval runner. Ship-blockers live in that spec's section 6 and count in the acceptance criteria below.

Same spine as the web brief (binding, don't trim it): every teacher render logs the training triple (edit intent, mask ref, style vocab, input photo, teacher model + params, output, critic verdict, five rubric scores, SSIM outside mask, human keep/toss), exportable JSONL. Golden set of 25-50 real human-labeled rooms gates every pipeline change. Rubric judge stays the spine, never SFT fuel; judge on a different model family than the generator. Distill trigger: >=500 accepted teacher renders starts the v2 $0.02 student run on the logged triples. The ~$0.10/user/mo teacher subsidy is dataset acquisition, already budgeted.
## Money note
v1 free + waitlist; Surplus subsidy ≈ $0.10/user/mo at 3 renders/day, already in the GTM budget. No store fees until traction gate clears.
