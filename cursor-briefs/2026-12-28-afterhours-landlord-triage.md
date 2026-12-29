# AfterHours: after-hours maintenance triage for self-managing landlords

Date: 2026-12-28 | Origin: reddit listening (r/PropertyManagement) + incumbent mining | Score: 8

## Problem
Self-managing landlords and small property managers eat after-hours maintenance
calls themselves or pay a human call center $1.79-$3 per minute and say the value
isn't there. In r/PropertyManagement (Sep 2025 thread, 16 votes/64 comments) PMs
describe paying an answering service that just forwards and texts back details,
and ask whether AI could triage instead. The calls are mostly NOT emergencies,
but the landlord can't tell at 2am, so they either wake up for every call or risk
a flood. Nobody sells software triage to the small landlord; call centers are the
incumbent and they bill per minute.

## Target customer
The self-managing landlord with 2-20 units, or a 1-3 person property-management
shop without a call center. They already gather in r/PropertyManagement,
r/Landlord, and BiggerPockets forums. They currently "solve" it with their own
cell phone, a rotating on-call staff member, or a $1.79/min answering service.

## MVP scope (one Cursor shot)
- Onboarding: add properties (address, unit count), vendor list (name, trade,
  phone, after-hours yes/no), quiet-hours window (e.g. 9pm-7am). First
  onboarding step: the language picker (English / Português (Portugal)),
  pre-selected from the device locale; the chosen language is stored and
  wins over the device locale from then on.
- Intake (PM-side, v1): new report form: property picker, tenant contact, what
  happened (text or voice-to-text), photos/video from camera or gallery.
- Triage (the core): one OpenAI-compatible LLM call (key in .env, e.g. AkashML)
  with a strict rubric: classify EMERGENCY (active water/fire/safety/no-heat in
  winter/lockout), URGENT (will become damage by morning), DEFERRABLE; return
  verdict, one-line reason, and a vendor-ready dispatch note naming the matching
  vendor and exactly what to tell them.
- Action: PM reviews the triage card, taps Call vendor (tel:) or shares the
  dispatch note via Messages/Mail/WhatsApp share sheet. Mark resolved + cost.
- Log: every report with verdict, timestamps and resolution; simple per-property
  history screen; "this month: X reports, Y emergencies caught, $0 call-center
  minutes" summary card.
- Notifications (in v1): the moment a triage completes, the PM gets a push
  notification on the lock screen, even with the app closed, with the verdict and
  the one-line reasoning as the body (e.g. "URGENT: leak will spread overnight -
  seal it today, vendor out by morning"). Tapping it deep-links straight to that
  triage card. expo-notifications with Expo's free push service, push token
  registered on first launch; no custom backend in v1.
- Out of scope for v1: tenant-facing portal, telephony/call-answering,
  calendar sync, rent collection. (Tenant web-intake form is v1.5.)

## Stack
React Native / Expo (SDK 52+), TypeScript, AsyncStorage/SQLite for local data,
one LLM API call for triage (OpenAI-compatible endpoint; AkashML or OpenRouter
free tier). No backend server in v1. Camera via expo-image-picker, share via
React Native Share API, push via expo-notifications (Expo push service, free). Localization: expo-localization (device
locale) + i18n-js (offline string bundles), pt-PT ships in v1 (see i18n
section).
Build target for this trial: iOS first (Cursor + Xcode toolchain: iOS simulator
and local device run), Android emulator right behind it from the same Expo code.

## Acceptance criteria
1. Cold start to a submitted report with 2 photos in under 30 seconds.
2. A burst-pipe photo + description returns verdict EMERGENCY with a
   water-vendor dispatch note; a "garbage disposal hums" report returns
   DEFERRABLE, queued for morning.
3. Quiet-hours reports outside the window are labeled for morning review;
   in-window EMERGENCY verdicts show a red card and a one-tap Call.
4. Vendor matching: a plumbing report proposes the plumbing vendor by trade
   tag; no matching vendor returns "no on-call vendor for this trade" prompt.
5. Share sheet sends the dispatch note as plain text to Messages and Mail.
6. Kill the API key and the app still records the report (marked untriaged).
7. History shows per-property counts and last 30 days of verdicts.
8. No crash on empty states (no vendors, no properties, no reports).
9. With the app closed or backgrounded, a completed triage arrives as a
   lock-screen notification carrying the verdict and the one-line reasoning;
   tapping it opens that triage card.
10. Switch the device language to Portuguese (pt-PT): every screen renders in
    European Portuguese from the string bundles, a report triages with verdict
    EMERGÊNCIA plus the one-line reasoning in Portuguese, the dispatch note is
    Portuguese, and the lock-screen push arrives in Portuguese; English stays
    the fallback for anything untranslated (build must not crash on a
    missing key). The language is chosen at onboarding (defaulting to the
    device locale), stored, switchable in Settings, and survives a restart.

## i18n: European Portuguese (pt-PT) ships in v1
Why: Tolu's in-laws (European Portuguese speakers) are the warmest first
clients. They get free founding accounts, so the app must be native in their
language, not machine-translated marketing talk. Locale: pt-PT (European
Portuguese), never pt-BR copy; any pt-* device locale resolves to pt-PT,
English is the fallback.

- Libraries: expo-localization for device locale detection + i18n-js for
  string lookup. TypeScript string keys. Rule for the build: NO hardcoded UI
  strings anywhere, from the first component on - extract strings as you
  write them; retrofitting extraction later is the expensive version. This
  adds ~30-45 min to the same-day build if done from component one.
- The language is the user's choice at download, not just the device's: the
  first launch opens a bilingual picker (Language / Idioma: English,
  Português (Portugal)) pre-selected from the device locale. The stored
  choice (AsyncStorage) overrides the device locale on every later launch
  and is switchable in Settings; the picker screen itself is rendered
  bilingually so it works before any locale is known.
- Locales live in i18n/locales/en.json and i18n/locales/pt-PT.json, bundled
  offline in the JS bundle so strings are available with the app closed
  (push bodies localize at schedule time).
- The LLM triage call must speak the app's locale: the triage prompt carries
  the active locale and requires the verdict label, the one-line reasoning
  and the vendor-ready dispatch note in that language (labels: EMERGÊNCIA /
  URGENTE / PODE ESPERAR). Store the language each report was triaged in so
  history renders it faithfully later.
- Dates, times, numbers via the active locale (Intl + i18n-js interpolation).
- Acceptance test: device in Portuguese, run the burst-pipe scenario end to
  end (form, photos, verdict EMERGÊNCIA, Portuguese dispatch note,
  Portuguese lock-screen push, share sheet intact).
- Seed glossary for the domain strings (Cursor translates the rest as it
  extracts; final copy gets reviewed by the in-laws before launch):
  landlord -> senhorio; property manager -> gestor de propriedade; tenant ->
  arrendatário; property -> propriedade; apartment unit -> fração; vendor ->
  fornecedor; maintenance -> manutenção; report -> ocorrência; water leak ->
  fuga de água; after-hours -> fora de horas; quiet hours -> período de
  silêncio; dispatch note -> nota de despacho; vendor roster -> lista de
  fornecedores; resolved -> resolvido; emergency -> emergência; urgent ->
  urgente; deferrable -> pode esperar.

## UGC / media hook
The 2am demo: tenant's burst-pipe photo arrives, the phone buzzes on the lock
screen with "EMERGENCY: burst pipe, water running" + the reasoning, one tap on
the notification opens the card and calls the plumber. That clip is the ad. Build-in-public
angle: "I built the $1.79/min call-center killer in one Cursor session" - the
per-minute billing receipt vs the $19/mo app is the hook for X, r/PropertyManagement
and landlord Facebook groups.

## Go-to-market
First 3 channels: r/PropertyManagement and r/Landlord comment threads on
after-hours call threads (answer first, tool second); BiggerPockets landlord
forum; local landlord associations (NJ: NJPOA chapters) via direct outreach.
Pricing: $19/mo solo landlord (up to 10 units), $49/mo small PM shop. No store
fees in v1: distribute via Expo local build + TestFlight-free device runs until
traction shows up in social analytics, then paid Apple/Google accounts.

## Launch path: v1 -> showcase -> revenue (from Day 7 "make money with AI" + ideabrowser)
1. BUILD v1 in one Cursor shot from this brief; run it on your phone the same
   day (Expo local build; Android is the same codebase the next evening).
2. SHOWCASE while building: the 2am lock-screen demo clip is the ad. Document
   every build in Day 7's client case-study format: who it was for, what we
   found, what we built, what changed ("call center cost $1.79/min, this app
   triaged the same report in 9 seconds and flagged it deferrable").
3. REVENUE from day one, no free pilots: $19/mo solo (up to 10 units), $49/mo
   small shop, sold manually via Stripe payment link inside v1. First buyers
   come from Day 7's ladder: your own network first, then warm intros one step
   from an owner, then r/PropertyManagement + r/Landlord comment threads in
   their own words, then local landlord associations (NJPOA chapters) and
   BiggerPockets. The call-center per-minute receipt is the price anchor in
   every outreach message. One exception Tolu set: his in-laws (European Portuguese
   speakers) get free founding accounts from day one as the launch cohort,
   the pt-PT copy reviewers, and the first testimonial source; everyone
   else pays from day one.
4. PRODUCTIZE on evidence: when ~10 paying landlords use it weekly, add the
   tenant web-intake form (v1.5), then paid Apple/Google store accounts and a
   self-serve signup. Until then every upgrade is a build-in-public episode.
