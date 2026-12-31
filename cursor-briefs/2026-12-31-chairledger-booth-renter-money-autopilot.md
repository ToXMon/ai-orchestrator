# BLD 35 - ChairLedger: booth-renter money autopilot for solo beauty pros
**Date:** 2026-12-31 | **Origin:** tolu (complaint-mined) | **Score:** 8.0
**Type:** mobile (iOS + Android, Expo/React Native) | **Status:** Idea
**Ideabrowser project:** chairledger-booth-renter-money-autopilot-for-solo-beauty-pro-jsv2jd

## Problem
Solo booth renters (stylists, barbers, estheticians, nail techs) run a one-person business out of a chair they rent, and the software they can afford treats them like a salon. Documented, repeated complaints with money attached:
- Vagaro charges per-feature add-ons (forms cost $10/mo extra on top of the base plan) - r/hairstylist 1tpicaw
- GlossGenius runs $56/mo; Fresha/Mango Mint are liked but over budget; Booky/Booksy confusion for cash/Zelle clients - r/hairstylist 1tpicaw, r/Barber 1tkapjo
- No-shows: Square No-Show Protection is the most-requested feature in r/Barber (thread 1tgs2ij); card-on-file policies are confusing for cash-first clients
- Tax season: booth rent ($2,100-2,500/mo in hot markets), supplies, tools, and quarterly estimates are tracked in a shoebox - r/hairstylist 1re33n4, 1snxalz (appointment + color-formula record keeping is adjacent)
- Estheticians jury-rig deposits through their own Stripe (ClientHaus pattern) because platforms gate it

Day 7 check (Uttam's willingness-to-pay): they ALREADY spend - $20-56/mo on booking suites, plus a bookkeeper at tax time. The pain is monthly and the money line is visible (rent + product cost is a fixed number they know).

## Wedge
The money layer ONLY. Not a booking suite: a booth renter's accountant. Snap receipts, auto-tag booth rent / supplies / tools into the right Schedule C buckets, weekly tax set-aside nudge, quarterly estimate tracker, no-show fee policy enforcement (write the policy once, charge the card or send the collection text per their state's rules), 1099-ready export. Flat $15/mo - one line, no add-on pricing, which is exactly the Vagaro wound.

## Build shape (cursor-ready)
- Expo/React Native app: Home (week snapshot: net after booth rent + tax set-aside), Capture (camera), Money (buckets, quarterly), Clients (no-show policy).
- Receipt capture: camera -> on-device image -> cloud OCR (any OpenAI-compatible vision endpoint; vendor-agnostic, key via Infisical-style env, never baked into client build) -> structured {merchant, amount, date, bucket, confidence}.
- Categorization agent: rules first (booth rent is a fixed monthly memo the user confirms once), model for the tail; low-confidence items queue for one-tap confirm. Fixed DAG per capture, no agent framework.
- No-show policy engine: pure config + Stripe (or Square) charge attempt / reminder text. Tenant-scoped rules; legal-language template per state stays a static asset, not generated advice.
- Data: Postgres, per-user row isolation, receipts as signed URLs.
- Deploy: cheap container host (Akash or Fly.io hobby tier); the app is a thin client.
- Offline-first capture: queue and sync.

## AI/FDE layer (CORE, not bolt-on)
- Evals: golden set of 100 receipt photos spanning crumpled thermal paper, screenshots, Venmo/Zelle recaps; OCR-extraction accuracy gate >= 92% field-level F1 before any prompt change ships; categorization accuracy gate >= 90% on a labeled transaction set.
- Capture gate: if OCR confidence or required fields missing -> abstain to manual entry, never guess an amount. An amount is a money fact; wrong guesses are never shown as filled.
- Judge: a second pass scores the extraction against the image for the eval harness only.
- Regression suite runs on every prompt/model change; results logged to a CSV artifact.
- Weekly digest agent: deterministic math, LLM only writes the 3-sentence summary; numbers come from SQL, never the model.

## Money
$15/mo flat, all features, no add-ons (the anti-Vagaro wedge IS the pricing page). Own Stripe deposits for no-show fees, platform never touches the money. CAC plan: the buyer lives on IG/TikTok under #boothrenter #hairstylistsoftiktok - short-form content shows the weekly tax set-aside number, which is inherently postable. Solo distribution: high (a niche that self-identifies, talks publicly, and hates its current vendor).

## Day 7 buyer-source shortlist fit
Day 7 says follow "repeated complaints with a budget attached" and check "do they already spend money on this problem" - yes: Vagaro/GlossGenius/Square subscriptions + bookkeepers. 15+ documented public complaints found across r/Barber and r/hairstylist before any code.

## Risks
- Tax advice boundary: product does bookkeeping + set-aside math, never advice; copy says "track", not "deduct".
- Piggyback risk: a booking suite adds bookkeeping faster than a bookkeeper adds booking - counter: stay flat-priced and bookkeeping-deep, integrate WITH their booking calendar rather than replace it.
- Card-on-file resistance from cash-first clients: no-show enforcement ships as policy + text first, charge second.
