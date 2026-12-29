# Wrenchnote — Cursor one-shot build brief (v1)

On-device voice copilot for field technicians. iOS + Android from one Expo codebase. Everything runs offline on the phone: hold-to-talk, transcribe with whisper.cpp, structure with a small on-device LLM, review, and push the finished note into whatever field-service app the shop already uses via copy/share. No accounts, no cloud, no API keys in v1.

## Why this build (evidence, keep in README)

- r/HVAC polls and threads put "filling out service reports or job notes after every job" at the top of techs' daily annoyances; techs describe typing 10-15 minutes of notes after the wrench work, and losing typed notes when the FSM app glitches (r/HVAC threads "Technician Notes For Jobs", "Good Bye Service Titan", "New ServiceTitan app is a downgrade" — 143 upvotes, "none of these service trackers give a shit about the mobile, technician-end experience").
- The report-only lane is TAKEN, do not build into it. JobScribe: HVAC Reports (App Store id6759304473, free app, Pro $19.99/mo or $149.99/yr per the App Store listing; jobscribe.tech markets $20/mo flat) already does voice + photos into polished PDF reports and claims offline capture. ServiceScribe: HVAC Reports (id6757128007) is on the same lane with refrigerant-tracking fields. Techpool (r/TechpoolApp) is doing photos + voice into structured field reports. None of them show enough App Store ratings to display a score, which cuts two ways: the space is early, and reaching techs is the unsolved problem, not the reports themselves.
- Wrenchnote's wedge is the lane none of them touch: FSM-agnostic write-back. Structured JSON + copy/share that lands in ServiceTitan, Jobber, Housecall Pro, FieldEdge forms in v1; deep links into Workiz/Jobber in v2. A report PDF is a deliverable a dispatcher re-keys; a structured note that lands in the tracker is something the shop's existing system never has to re-enter.
- Ideabrowser idea 8166 scores opportunity 9, pain 9; integration approval with FSM vendors is slow, so v1 deliberately ships without any vendor API.

## Stack (all free or free-to-monetize)

- Expo / React Native, TypeScript. Both app stores later; v1 runs via Expo Go / dev build.
- Speech: whisper.cpp through whisper.rn, model file bundled in the app (ggml base or small, ~150-500 MB). MIT license, fine for a closed app later. Record with expo-av, 16 kHz mono.
- Generation: llama.cpp through llama.rn with Liquid AI LFM2.5-2.6B Q4_K_M (~1.7 GB) or Qwen2.5-1.5B-Instruct Q4 as the smaller fallback. LFM Open License is free to monetize under $10M revenue. Ship the model as a bundled asset with a first-run "downloading model" screen if the store build is too big.
- Storage: expo-sqlite for jobs, notes, and settings. No server, no analytics.
- Optional (v2): Neuphonic 80 MB on-device TTS to read the customer summary back.

## Core flow

1. Jobs list: local SQLite, one row per job (customer name, address, timestamp, status).
2. Record screen: big hold-to-talk button sized for gloved hands. Recording continues if the screen locks or the app backgrounds. Show a live waveform so the tech sees it's hearing them.
3. Pipeline: transcript → on-device LLM with a strict JSON schema prompt:
   `{ "work_performed": string, "findings": string[], "parts_used": [{name, quantity}], "recommendations": string, "customer_summary": string, "follow_up_needed": bool }`
   One LLM pass, temperature 0.2, max 512 tokens. If JSON parse fails, retry once with the transcript truncated, then fall back to raw transcript in the work_performed field so nothing is ever lost.
4. Review screen: the structured note rendered as editable fields. Tech taps any field to fix it; edits are saved. Buttons: Copy note, Share (system share sheet), Save.
5. Job detail: full history of a job's notes, searchable by free text, exportable as plain text.

## Market and money (vetted Dec 29, 2026)

- Headcount: BLS OEWS counted 409,670 wage-and-salary HVAC techs (May 2025); the household survey counts ~561,000 including self-employed. Plumbers add ~510,000. Source: hvachires.com/hvac-industry-statistics (cites BLS).
- Firms: Orbital tracks 167,717 HVAC contractor companies, ~70% with under 10 employees, against a $152B US services market. Source: withorbital.com/data/hvac-industry-statistics (June 2026 snapshot).
- Pricing: $19-25/tech/mo. JobScribe undercuts at $20/mo, so do not price at $29. A 20-tech shop is $4,560-6,000/mo of churnable revenue; 1,000 paying techs is roughly $240-300k/yr.
- Wedge economics: write-back is the retention hook. A shop that pastes Wrenchnote output into ServiceTitan daily switches back at the cost of retraining every tech.

## Kill criterion

Two weeks of validation (r/HVAC, r/hvacpeople, TestFlight build in a few real shops). If techs won't pay for structured write-back — if copy/share PDFs are good enough for them — drop the build and pick the next brief. Do not iterate past the deadline on hope.

## Constraint budget

- Cold start to ready-to-talk under 3 s. Transcription of a 60 s note under 15 s on an A15-class phone. LLM structuring pass under 8 s on the same hardware. Show progress states for every stage; the app must never look frozen.
- Total on-disk models under 2.5 GB. Test on the oldest device you can get your hands on.
- Zero network calls in v1. Airplane mode is the demo, not the edge case.

## Edge cases that matter

- Noise: HVAC mechanical rooms are loud. Prompt the tech to hold the phone 20-30 cm from their mouth; test with fan noise playing.
- Interruptions: a phone call mid-recording must not lose audio captured so far.
- Model load failures: if the LLM fails to load, transcription still works and the note saves as raw transcript with a "structure later" badge.
- Battery: stop the waveform animation when not recording.

## Acceptance criteria

- Record, transcribe, structure, edit, and copy a complete note entirely in airplane mode.
- Kill the app mid-recording; on relaunch the partial recording survives.
- A note round-trips: structured JSON → edit → save → copy → paste renders cleanly as plain text with labeled sections a dispatcher can read.
- 100-job SQLite history stays fast (indexed search).

## Out of scope for v1

- ServiceTitan / Jobber / Housecall Pro API integrations (v2; vendor approval is the gate, keep the JSON schema stable so v2 is a serializer, not a rewrite).
- Accounts, sync, team features, photos, payments, store listing.

## Build-in-public hooks

- "Airplane-mode demo" screen-recording: hold-to-talk under a running shop-vac, note appears, copy-pasted into a ServiceTitan form. One take, no edits.
- Benchmarks post: model sizes, RAM, seconds per stage on iPhone 13 vs a cheap Android.
