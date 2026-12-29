# Note By Note: AI lesson copilot for private music teachers
Date: 2026-12-29 | Origin: ideabrowser (idea 4844, saved) | Score: 8

## Problem
Private music teachers do their real admin after the last student leaves. The idea's opener: it's 9pm, the piano teacher finished three hours ago and is still writing Monday's scales, Tuesday's measures 5-8, the chord transition that keeps tripping him up — times 23 students — then the parent emails. Over 100,000 private music instructors in the US; most are capped by how many emails they can stomach, not by student slots (ideabrowser idea 4844: https://www.ideabrowser.com/hub/ideas/ai-lesson-summary-homework-generator-for-music-coaches-1689). Frequency: every single lesson, 20-40 a week. What they do instead: type recaps by hand, text parents ad hoc, or skip it — and a skipped recap is the churn signal at renewal.

## Target customer
One profile: the independent piano/violin/guitar teacher with 20-40 weekly students, teaching from a home studio or small music school. They gather in music-teacher Facebook groups and YouTube gear-review comment sections. Today they hand-write recaps or send nothing. They already pay for lesson scheduling tools, so $49/mo for the part they hate is an easy yes.

## MVP scope (one Cursor shot)
- Screens: Lesson (one big record button, timer, Stop), Recap review (three editable outputs: student recap, practice plan, parent email), Students (list + per-student history), Send (native share sheet, email/SMS prefilled)
- Data model: teachers, students, lessons(id, student_id, recorded_at, duration_s, transcript, outputs{recap, plan, parent_email}, edited_at, sent_at)
- APIs / services: expo-av recording (30-min cap in v1), Whisper API transcription, LLM pass with a music-instruction extraction prompt (mistakes corrected, techniques introduced, pieces assigned, tempo targets), Supabase Postgres + auth
- Out of scope for v1: billing and scheduling, sheet-music OCR, multi-teacher studios, auto-send (share sheet only), background recording guarantees

## Stack
React Native / Expo. Why this fits this app: the whole product is a record button plus editable text screens; expo-av records on both platforms and one codebase covers iOS + Android. Build target: iOS simulator + Android emulator / local device. No paid stores in v1.

## Acceptance criteria
1. A 30-minute lesson records, uploads and transcribes with zero interaction after Stop.
2. All three outputs render within 60 seconds of upload, each editable inline.
3. Each output cites lesson specifics (named piece, measure numbers, tempo), never generic advice.
4. Tap Send and the parent email opens prefilled in the native share sheet.
5. Per-student history shows every past recap and practice plan.
6. A recording survives the app backgrounding for the session length on both simulators.

## UGC / media hook
The clip is the before/after: screen-record the 9pm kitchen-table typing session, then the same lesson producing all three outputs in 60 seconds. The generative media pipeline (ToxMon media-director-skill + AI avatar) voices the "I got my evenings back" teacher testimonial. Post angle: "100,000 music teachers are still typing lesson recaps at 9pm."

## Go-to-market
Distribution wedge: teachers already trade tool recommendations in music-teacher Facebook groups and gear-review comments; the idea's math is ~850 subscribers = $500K ARR, so the first 30 teachers are the whole game. First 3 channels: (1) music-teacher Facebook groups with the before/after clip, (2) YouTube comments on teaching-gear videos, (3) studio-owner Discords and conservatory career offices. Build-in-public post angle: post the raw Whisper transcript next to the tuned output, plus the $0-infra cost breakdown (free Whisper tier + Supabase free tier) — cheap-stack posts travel well in those groups.
