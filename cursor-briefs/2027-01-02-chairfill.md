# BLD 39 - ChairFill: waitlist auto-fill and no-show recall for solo practices

Date: 2027-01-02. Run 5 of the 2-a-day pipeline. Lane: SMB AI installs (lane 1, the Moluzo money engine), and it feeds the Local AI for Clinics service line directly.

## Problem and evidence
Solo and small practices (dental, primary care, med spa) leak real money through no-shows and unfilled last-minute cancellations. A front desk can't work the waitlist by hand at 7:45am when a hygienist calls out.

Evidence (live reads, Jan 2 2027):
- r/MedicalAssistant thread "Our front desk is drowning in calls" (reddit.com/r/MedicalAssistant/comments/1q13jtr), Jan 2026, 13 votes / 42 comments: recall and confirmation calls eat the entire front desk.
- ThreddIQ teardown of no-show economics in medical practices: a solo dental owner quotes "$1,400 direct loss in provider billings" from three Friday-morning cancellations; another "each empty dental chair costs us $250/hr"; another would "write a $200/mo check if software filled just 4 open slots a month."
- Failed workarounds owners already pay for: front-desk staff cold-calling the waitlist, robocalls patients block, deliberate overbooking. Existing spend = the litmus test passes.

## Target customer
Solo dentist / small group (2-4 chairs) or med spa. Buyer is the owner-practitioner or office manager. NOT a developer. Values: one tap, no new workflow, no staff retraining.

## MVP scope (screens, mobile-first)
1. Today: schedule gaps + at-risk list. One tap on a gap opens the blast composer.
2. Waitlist: entries with preferred windows, priority, channel (SMS default).
3. Blast composer: pick gap, preview matched segment, send.
4. Responses inbox: confirm/decline one tap; first accepting patient gets offered the slot; decline/no-reply cascades to the next in segment.
5. Recall: overdue-patient follow-up sweep.
6. Settings: hours, templates, onboarding.

## Data model
practices, providers, appointment_types, schedule slots, waitlist_entries (patient ref, windows, priority, channel), blasts (gap, segment, message, sends), responses, recalls, audit_log.

## APIs / integrations
- Schedule input v1: CSV import + manual entry. NO direct EHR/PMS integration in MVP (that's the 6-month trap).
- SMS via BAA'd Twilio. PHI minimization: messages carry slot time + generic provider language, never diagnoses.
- Hosting: BAA-covered managed Postgres (e.g. Supabase/Neon BAA) or PHI-off-cloud design for Akash later.

## Acceptance criteria
- Gap -> matched texts sent in < 60s.
- First accepting patient books with one tap; double-booking prevented.
- Decline/no-reply cascades automatically.
- Zero PHI beyond minimum necessary in any outbound message (asserted by eval suite).
- Every send lands in an audit log.

## AI/FDE core (not bolted on)
- Orchestrator: booking agent resolves the cascade (next-best patient per blast).
- Safety classifier agent: every outbound message checked for PHI leakage and tone before send.
- Background agents: nightly recall sweep; no-show pattern analyst scoring likely no-shows per slot type to pre-overbook safely.
- Evals (CI-gated): message-safety suite (zero PHI leakage, correct cadence), waitlist match quality, cascade resolution correctness.

## Money (Day 7 pricing ladder applied)
- Sell the outcome, not the software: filled chair = $250/hr.
- First 3 practices free/pilot for before-and-after numbers and testimonials (manufacture the portfolio).
- Entry price 10-40% below market: $99-149/mo flat (incumbents Weave/Artera run $300+/mo for bundles they don't need). 1,000 practices x $99 = $99k MRR ceiling.
- Risk removal: free demo, 30-day guarantee, pay-after-results option for the pilot cohort.

## Distribution (non-technical buyer)
NOT Product Hunt. Warm network first (2-5 customers), dental/medical local directories (Google Maps, state dental association lists), Loom demos with day-3/day-7 follow-ups, free 30-min workflow audit as the door-opener. One-page site + pitch deck + sample deliverable as the only launch assets.

## UGC / media hook
"Empty chair" reel: $250/hr counter ticking while a chair sits empty, then the texts fly and the chair fills. Fits the existing phone-driven media pipeline. Moluzo angle: this is the wedge case study for the Local AI for Clinics service line.

## Build order (solo, Cursor)
Day 1-2: data model + Today/Waitlist screens + CSV import. Day 3-4: blast composer + Twilio BAA send + responses inbox. Day 5: recall sweep + audit log. Day 6-7: eval suite (message safety, cascade), polish, TestFlight.
