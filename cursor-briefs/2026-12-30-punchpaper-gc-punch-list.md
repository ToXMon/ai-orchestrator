# Punchpaper: photo-first punch list and closeout for solo general contractors

**Build ID:** BLD 33 (mobile pipeline, Wed Dec 30, 2026) | **Score: 8.5** | Status: queued for Tolu's pick

## Why now (verified this morning)
- Punch lists for solo GCs are still spreadsheets + camera roll + text threads. The most common "app" is a Smartsheet/Excel template they fill on-site and transcribe at the truck.
- Buildertrend / CoConstruct cover closeout but are priced and shaped for larger firms ($200-400/mo, onboarding calls). A solo builder on r/ConstructionManagers literally built their own internal punch-list app rather than pay for the bundle.
- A quality manager on the same sub says the two fields that make items actually get fixed are **location** and **responsible contractor**; lists that lack them rot. That's the product.

## Who it's for
Solo GCs and two-person builder crews (1-20 homes/year) doing walkthroughs, punch lists, and closeout handoffs to trades and homeowners.

## MVP scope (React Native/Expo, camera-first)
1. **Item creation = one photo.** Capture on-site; the app derives title, likely trade, and room/location tag from the photo draft; contractor confirms with two taps. Location and responsible-trade fields are mandatory by design.
2. **Per-contractor share links.** Filtered read-only links (or PDF) per trade: plumber sees only their items. Each item has due date, status, re-photo on closeout.
3. **Closeout mode.** Project flips to sign-off view: all items, all photos, homeowner sign line.
4. **Daily digest.** Morning push + email: items open, aging, per trade.

## AI/FDE layer (CORE requirements, not a bolt-on)
- **Orchestrator: fixed DAG, no agent framework.** capture-gate -> vision draft -> judge -> commit, typed TS + zod schemas end to end (per spec 13 in ToxMon/ai-orchestrator: typed pipeline beats Langchain on churn and control).
- **On-device capture-quality gate** (blur, lighting, framing) deciding accept/retry before any parse spend; reports a calibrated probability, threshold is a business dial (precision here = wasted spend).
- **Vision draft head** (open-weight via OpenRouter/Venice at volume): photo -> {item title, trade, location tag} JSON, schema-validated; invalid output = node failure, no silent fallback.
- **Rubric judge with abstain:** a second pass scores whether the photo actually evidences the claimed defect; below threshold -> abstain to "contractor writes it," never auto-commit. Precision on this judge is the trust-killer; measure FP rate on a golden set.
- **Evals:** golden set of ~50 annotated punch-list photos (defect type, trade, location); confusion matrix per class plus abstain row; nightly eval gate in CI before any prompt/model change ships.
- **Background agents (harness-owned):** nightly curator job (aged items, per-contractor recap emails, overdue nudges) on typed TS + Inngest-style durable runs with retries and decision limits. Judge/critic output stored per run for audit.

## Stack
Expo + Supabase (auth, storage, RLS), OpenRouter with open-weight vision at volume, Venice fallback; dashboard/API to Akash. Zero-cost posture per standing rules.

## Money
$19/mo per active project (unlimited items), free tier = 1 live project. Anchor: one avoided callback/return trip pays the month.

## Validation before build (Day 7 willingness-to-pay check)
"Do they already spend money on this problem?" Solo GCs already pay for Buildertrend-like bundles or burn hours on templates; that's existing spend. Pre-build: 5 DMs to solo GCs on r/ConstructionManagers with a 3-question screener; ship the free tier only if 3/5 say they'd share a per-trade link today.

## Sources
- r/ConstructionManagers 1fd5n8j (quality manager: location + responsible contractor fields; builder who built their own app)
- r/Homebuilding xamzq4, 18ru9by (walkthrough/punch pain, spreadsheet status quo)
- r/HomeImprovement t8wat2 (homeowner-side closeout disputes)
- smartsheet.com/free-punch-list-templates (the incumbent "app" is a template)
