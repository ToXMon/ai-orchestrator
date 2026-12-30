# Hauskeep: photo-to-maintenance-calendar autopilot for homeowners

**Build ID:** BLD 34 (mobile pipeline, Wed Dec 30, 2026) | **Score: 7.5** | Status: queued for Tolu's pick

## Why now (verified this morning)
- Homeowners are drowning in recurring maintenance they can't remember: HVAC filters, water heater flush, gutters, smoke batteries. r/HomeImprovement has a thread about a ~$900 repair traced straight back to a forgotten filter; r/Homeowners threads repeat the same "I always forget until something breaks" complaint.
- Calendar/reminder apps solve scheduling, not knowledge: nobody knows the right interval for THEIR unit, so they pile generic "check furnace" to-dos and ignore them.

## Who it's for
First-time homeowners (the r/FirstTimeHomeBuyer crowd) who bought in the last 2-3 years and inherit zero maintenance history.

## MVP scope (React Native/Expo)
1. **Onboarding = photos.** Snap each equipment label (HVAC, water heater, fridge filter, sump); AI reads make/model/serial and builds a personalized maintenance calendar with model-appropriate intervals and plain-English how-tos. Unreadable label -> ask for the data-plate shot, never guess.
2. **Push reminders tied to the thing**, not the date: "It's 30 degrees, flush-ready, here's the 10-minute water heater flush." Skip-anytime; season-aware.
3. **Home doc vault.** Manuals, filter sizes, warranty receipts in one place; filter-size re-order links (affiliate).

## AI/FDE layer (CORE requirements, not a bolt-on)
- **Label-vision parse head:** photo -> {make, model, serial, equipment class} JSON, zod-validated; abstain on unreadable plates instead of hallucinating a model number (a wrong model = wrong intervals = a broken product promise).
- **Interval knowledge with citations:** model-appropriate intervals come from manufacturer docs/manual lookup, each stored with its source URL; the agent never invents an interval. No source -> conservative default + flag.
- **Capture gate:** on-device blur/readability check before OCR spend; calibrated probability, threshold is a dial.
- **Evals:** golden set of ~60 label photos across brands; per-class precision/recall + abstain row; eval gate runs before any model or prompt change.
- **Background agents:** nightly job checks upcoming 14-day reminders, seasonal triggers (first-freeze flush, spring gutter), composes digest; durable runs with retries and decision limits on the typed-TS + Inngest shape (spec 13). No agent framework in the request path.

## Stack
Expo + Supabase, OpenRouter open-weight vision, Venice fallback, Akash for the API. Free core keeps consumer CAC sane.

## Money
Free core + filter-delivery affiliate + $29/yr premium (equipment profiles beyond 5, doc vault, export).

## Validation before build (the weak leg, named)
Consumer + reminders = weaker willingness-to-pay evidence than Punchpaper; the niche also has incumbent reminder apps. The wedge is photo-to-calendar automation plus per-model knowledge, not another to-do list. Pre-build: 3 r/Homeowners posts testing the photo-onboarding demo; a 200-person waitlist before any build sprint. If the waitlist doesn't convert, Punchpaper wins the slot.

## Sources
- r/HomeImprovement 1ryqt37 ($900 repair from a forgotten filter), 1u8bwck
- r/Homeowners 1m6tk8r, 1kswnoi, 1plph45 (forgetting maintenance, filter cadence)
- r/HomeMaintenance 1mluhie; r/FirstTimeHomeBuyer 1r17mlf (first-time buyer gap)
