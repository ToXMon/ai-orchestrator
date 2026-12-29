# TurnKit: turnover ops + photo evidence pack for STR hosts

Date: 2026-12-28 | Origin: reddit listening (r/airbnb_hosts, r/ShortTermRentals) + App Store / incumbent mining | Score: 7.5

## Problem
Short-term-rental hosts name consistent cleaners as the single hardest part of
STR operations (r/ShortTermRentals, Jul 2026: "finding consistent cleaners are
the hardest thing", turnovers $80-150 each). The tools they'd pay for fail on
mobile: Breezeway's field app is 3.2/5 on the App Store (cleaners can't see the
team calendar, photo uploads stall on weak signal, BNBCalc Aug 2026), Turno is
host-favoring with per-clean fees plus a paid yearly background badge (its
Cleaners app is 3.8/5, "set up to support hosts only"), Properly's app is 3.8/5
("the app crashes and doesn't save your photos"), and hosts report same-day
turnover chaos and cleaning-cancelation glitches on Breezeway (r/airbnb_hosts,
Jun 2025). Small hosts don't need an operations suite per unit at $12.99-$20/mo;
they need the turnover itself to not fail.

## Target customer
Host with 1-10 units who already HAS their own cleaner (outside any marketplace)
and coordinates them by text right now. They gather in r/airbnb_hosts,
r/ShortTermRentals and host Facebook groups. They currently juggle Airbnb
messages, a notes-app checklist and trust.

## MVP scope (one Cursor shot)
- Properties: add each unit (name, address, default cleaner, default checklist).
- Turnovers: create a turnover (property, date, cleaner, check-in time); v1 is
  manual entry, no iCal sync.
- Checklist: run-sheet with required-photo steps (linens, surfaces, trash,
  locks, thermostat); each step needs a photo to complete.
- Evidence pack (the core): every turnover auto-compiles a timestamped,
  per-step photo PDF in the app; one-tap share to iCloud/Drive/Messages. This
  is what settles "the cleaner says they cleaned / the guest says they didn't"
  disputes and documents damage.
- Cleaner link: share a read-only run-sheet for the day to the cleaner via
  Messages/WhatsApp (they don't need the app to see the list; v1 is share-text).
- Flags: missed/late turnover shows red on today's board; host gets a
  next-morning review list.
- Out of scope for v1: payments, marketplace, iCal/Airbnb sync, push
  infrastructure, multi-team calendars.

## Stack
React Native / Expo (SDK 52+), TypeScript, AsyncStorage/SQLite local-first,
expo-image-picker + expo-media-library, PDF build with react-native-html-to-pdf
or expo-print, share sheet. No backend in v1.
Build target for this trial: iOS first (Cursor + Xcode toolchain: iOS simulator
and local device run), Android emulator right behind it from the same Expo code.

## Acceptance criteria
1. Create a property + a 12-step checklist with 5 photo-required steps.
2. Complete a turnover end-to-end: steps checked with photos attached.
3. A missing photo blocks step completion (required steps are enforced).
4. Evidence pack exports a PDF with property name, date, cleaner, and every
   photo timestamped and labeled by step; opens in Files and shares via sheet.
5. The daily run-sheet shares as plain text to Messages for the cleaner.
6. Late flag: a turnover past its check-in-minus-2h mark shows red on today.
7. Works fully offline through an entire turnover (no network calls in v1).
8. No crash with 0 turnovers, 0 properties, or a deleted cleaner.

## UGC / media hook
The turnover time-lapse: checklist completion with the evidence pack assembling
itself at the end. Build-in-public angle: "Breezeway charges $20/unit/month and
its cleaner app is 3.2 stars; I shipped the turnover run-sheet + evidence pack
hosts actually need in one session, $9/mo flat, no per-clean fee."

## Go-to-market
First 3 channels: r/airbnb_hosts and r/ShortTermRentals threads on cleaner
no-shows and turnover chaos (answer first, tool second); host Facebook groups;
cleaner-side word of mouth (the evidence pack protects the cleaner too, so
cleaners hand it to hosts). Pricing: $9/mo flat, unlimited turnovers, no
per-clean fee, no marketplace cut. No store fees in v1: Expo local build +
device runs until social-analytics traction, then paid Apple/Google accounts.
