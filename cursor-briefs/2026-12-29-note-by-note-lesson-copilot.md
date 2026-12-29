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

---

## Design reference + mock (added Dec 29, ~7:45am ET)

### The mock (Google Stitch, project "Note By Note Music Copilot")
Four iPhone screens + a design system were generated in Stitch; treat them as the visual target for v1:
- Stitch project: https://stitch.google.com/projects/3622641968235065676
- Live screens: Home https://3622641968235065676.stitched.dev/home/Home.html · Recorder https://3622641968235065676.stitched.dev/in-lesson-recorder/InLessonRecorder.html · Recap https://3622641968235065676.stitched.dev/lesson-recap/LessonRecap.html · Parent email https://3622641968235065676.stitched.dev/parent-email/ParentEmail.html

**Design tokens (from the Stitch design system):**
- Primary #312E81 (deep indigo), Primary container #E6E5F5; Secondary #55535E, Secondary container #EAE7E0
- Surface + Background #FAF9F6 (warm off-white), Surface container #EAE7E0, Surface bright #FFFFFF, Outline #84818C, Outline variant #DFDCD4
- Status: success #166534 / container #DCFCE7, warning #92400E, error #B91C1C / container #FEE2E2, inverse primary #C7D2FE, inverse surface #17171B
- Type: Display "Crimson Pro" 600 (warm serif for headlines), Body "Commissioner" 400, Timer/mono "Source Code Pro" 500
- Components: soft rounded cards with generous whitespace, status chips (Recording / Recap ready / Email sent), primary pill buttons in indigo
- Screen map: Home = today's lessons list (student, instrument, time, status chip) + prominent Start recording card; Recorder = live mono timer, subtle waveform, big stop control, pinned-note field ("Saved"); Recap = What we covered / Aha moment / editable Homework checklist with Add item / day-by-day Practice plan card ("15 min / day", Wed-Sat-Mon rows); Parent email = Warm/Concise tone toggle, To + Subject rows, pre-drafted body, Edit + Send footer

### Reference apps (beautiful, popular, and why each matters here)
Browse real screens of shipped apps on Mobbin before building: https://mobbin.com/explore/mobile (600k+ searchable real app screens; free tier available). Two flows are directly on point: recording audio/video screens https://mobbin.com/explore/mobile/flows/recording-audio-video and the music/audio category https://mobbin.com/explore/web/app-categories/music-audio. Mobbin also ships an MCP server for coding agents (https://mobbin.com/mcp) so Cursor can pull real reference screens mid-build.

Steal list (from Mobbin's 2026 best-designed set and adjacent apps):
1. Toggl Track — timer discipline: mono-digit tabular timer, one dominant action, minimal chrome during a running session → the in-lesson recorder.
2. Headspace — calm warmth: generous whitespace, warm neutrals, soft rounded cards, gentle type → recap screen and empty states.
3. Todoist — editable checklist patterns: tap-to-check, inline add, subtle strikethrough → Homework for this week.
4. Duolingo — streaks and daily practice plans: per-day assignment cards, progress ring, celebratory-but-restrained feedback → practice plan card.
5. Spotify — audio-native polish: waveform/scrubbing treatment, tight spacing on player controls → recorder waveform and any playback.

### Anti-slop guardrails for the build (from Tolu's inbox: the ui.sh invite)
The mailbox holds an early-access invite to ui.sh (Adam Wathan / Tailwind Labs): agent skills that steer coding agents away from AI-design smells (gradient hero + uppercase eyebrow sameness), teach typography/color discipline, concentric border radii, correct icon touch targets and wrap-safe icon centering. Install its skills into Cursor for this build: https://ui.sh (invite link in the Aug 6, 2026 email from support@ui.sh). Non-negotiables for v1 UI: one accent color (indigo), serif display + humanist sans body pairing as in the tokens, concentric corner radii on nested cards, 44pt minimum touch targets, no gradient overload, no centered-everything layouts.
