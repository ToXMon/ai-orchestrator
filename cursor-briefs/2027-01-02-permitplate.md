# BLD 40 - PermitPlate: food-truck permit, commissary and inspection compliance autopilot

Date: 2027-01-02. Run 5 of the 2-a-day pipeline. Lane: vertical harness for a mobile SMB. Distribution is niche-community-first (the Day 7 material does not name food trucks specifically, so channels must be r/foodtrucks + FB operator groups, not dev launch pads).

## Problem and evidence
Food trucks juggle multiple permits across the jurisdictions they roam: city DOH mobile-vending license, state sales tax (e.g. NY DTF), a signed commissary agreement the health department asks for at inspection, plus zoning and event-day permissions. Missing or expired paperwork costs operating days.

Evidence (live reads, Jan 2 2027):
- r/foodtrucks threads (incl. reddit.com/r/foodtrucks/comments/1ru7311): "the permits are a headache" - operators describe tracking renewals by hand across cities and counties.
- NYC DOH Mobile Food Vending requirements + NYS DTF sales tax registration + signed commissary agreement asked for at inspection (verified on agency pages).
- No tool exists that treats "truck + jurisdictions it operates in" as one compliance record; spreadsheets and folders are the workaround.

## Target customer
Owner-operator food truck (1-5 trucks). Buyer is the operator, works from the truck, phone-native. NOT a developer.

## MVP scope (screens, mobile-first)
1. Garage: trucks + permits list with expiry countdowns.
2. Scan: photo the permit -> extraction agent reads type/jurisdiction/expiry -> confirm-edit.
3. Calendar: renewal timeline across jurisdictions.
4. Checklist: walking inspection checklist per jurisdiction.
5. Event pack: one-tap PDF export of permits + commissary agreement for event organizers.
6. Settings: jurisdictions.

## Data model
trucks, permits (type, jurisdiction, number, expiry, photo), commissary_agreements, checklists, events.

## APIs / integrations
- Vision extraction API for permit photos (cheap per-photo model, confirm-edit UI is the safety net).
- Jurisdiction rules store: per city/county permit requirements with source citations.
- PDF export; calendar reminders. Works offline in the truck.

## Acceptance criteria
- Photo -> parsed permit with 90%+ field accuracy on common permit types (measured by eval set).
- Renewal reminders at 90/60/30/14 days before expiry.
- Event pack exports in one tap.
- Offline-first: reads and reminders work without signal.

## AI/FDE core (not bolted on)
- Extraction agent: vision model parses permit photos; confirm-edit UI catches misses.
- Jurisdiction rules agent: research agent maintains the per-jurisdiction requirement encyclopedia WITH citations; a hallucinated requirement is a CI fail.
- Background agents: nightly expiry sweep.
- Evals (CI-gated): extraction accuracy across a 10-jurisdiction sample permit set; rules-agent claims must carry citations.

## Money (Day 7 pricing ladder applied)
- Sell the outcome: never miss a renewal, never fail an inspection, never lose an event day.
- First 5 trucks free for testimonials, then $9/mo per truck or $79/yr. 1,000 trucks = $9k MRR; a quieter ceiling than ChairFill but nearly zero support surface.

## Distribution (non-technical buyer)
r/foodtrucks + Facebook food-truck operator groups + event organizers (they already ask trucks for paperwork). Loom-style demo = 30s screen recording of the scan-to-calendar flow. Meta ads later, community posts first.

## UGC / media hook
"What the health dept asks for at inspection" checklist reel; POV scanning a permit and the countdown flipping green. Fits the media pipeline.

## Build order (solo, Cursor)
Day 1-2: data model + Garage/Scan screens + vision extraction. Day 3-4: jurisdiction rules store + calendar reminders. Day 5: checklist + event pack PDF. Day 6-7: evals (extraction, citation rule), offline mode, polish.
