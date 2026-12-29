# BUILD PLAN — AfterHours
*Generated Dec 28, 2026 · from ideabrowser research (AfterHours project) + the Get Customers plan (docs/afterhours-get-customers-plan.md) + cursor brief 2026-12-28-afterhours-landlord-triage.md (BLD-31) · founder: technical, agent-fleet operator, evenings + one weekend*

## THE WEDGE
Self-managing landlords and small PM shops (1-50 units) who just took a 2am maintenance call themselves and are currently paying a human call center $1.79-$3/min to take a message, or eating the call. *(research: community signals + incumbent review pages, BLD-31 Problem)*

## THE QUESTION
Will a self-managing landlord hand over their after-hours triage to the app and pay $19/mo when they see the lock-screen verdict, the one-line reasoning, and the vendor-ready dispatch note?

## THE ONE JOB MVP
**One job:** a maintenance report (text + photos) → AI triage (EMERGENCY / URGENT / DEFERRABLE) → vendor-ready dispatch note + lock-screen push. Nothing else is the product in week one.

**Walking skeleton (week one)** — already specced in the cursor brief, build in one shot:
| # | Feature | Proves what? |
|---|---|---|
| 1 | Onboarding: properties, vendor roster, quiet-hours + language picker (en/pt-PT) | The landlord can be onboarded without help |
| 2 | Intake form with photos/video | A real 2am report enters the system in under 30s |
| 3 | One LLM triage call with the strict rubric | The AI verdict is good enough to act on |
| 4 | Triage card + vendor-ready dispatch note, one-tap call/share | The verdict becomes action without typing |
| 5 | Lock-screen push with verdict + reasoning (expo-notifications, app closed) | The 2am moment actually works — the core promise |
| 6 | Log + per-property history + monthly summary card | There is a record landlords trust |
| 7 | Native pt-PT i18n (user-chosen at onboarding, localized triage + push) | The warmest first clients (in-laws) use it natively |

**Kill list (not yet — on purpose):**
| Feature | Why it waits | Cost if built now |
|---|---|---|
| Tenant-facing web intake | That is v1.5 and it answers a different question (PM-side vs tenant-side) | +2-3 days, delays the demand answer |
| Telephony / call answering | The wedge is triage, not voice; it also drags in compliance | +1-2 weeks, kills the one-shot |
| Calendar sync, rent collection | Not the 2am job | +1 week each |
| Team/multi-user accounts | One user per shop is enough to prove demand | +2 days of auth plumbing |
| Vendor portal/logins | Vendors get a share sheet, not an account | +1 week |
| Apple/Google store accounts | Local Expo builds until traction shows in social analytics | $124/yr + review delay |
| Custom backend | No server in v1; local-first | +3-4 days |
| Admin panel / analytics | Query local data directly | +1-2 days |

## THE STACK
**Call: Tier 3 (experienced developer + agent factory).** Tolu ships with autonomous coding agents; the stack is already fixed in the cursor brief and the build is one Cursor shot, so the plan does not re-open it.
| Tool | Role | Cost/mo |
|---|---|---|
| Cursor (one-shot brief) | Builds v1 iOS + Android from one codebase | already subscribed |
| React Native / Expo (SDK 52+), TypeScript | App frame, local builds, no store accounts yet | free |
| AsyncStorage / SQLite | Local-first data, no backend | free |
| AkashML or OpenRouter free tier | The one LLM triage call | free tier |
| expo-notifications + Expo push service | Lock-screen push | free |
| Stripe payment link | First dollars, manual, no billing infra | free until volume |

**Total: ~$0/mo incremental** (Cursor is sunk; the LLM runs on free tiers for week one).

## THE 7-DAY SHIP PLAN
Deviation from the default skill shape, stated on purpose: Day 1 is the app, not a landing page. This GTM is network-first, revenue from day one, no free pilots (per the launch path); the 2am demo clip is the landing page until Landing Page Architect runs. In-laws are the one free exception as founding accounts.
| Day | Deliverable (exists or doesn't) | Time | Tool |
|---|---|---|---|
| 1 Mon Dec 29 | v1 runs on the iPhone: cold start → report → verdict → dispatch note → lock-screen push (acceptance criteria 1-10 of the brief) | one Cursor shot, ~2-3h | Cursor + brief |
| 2 Tue Dec 30 | The 2am lock-screen demo clip recorded and posted: X + comment threads on r/PropertyManagement and r/Landlord in their own words; 200-row outreach list started from the get-customers research prompt | ~1-2h | phone camera + Reddit/X |
| 3 Wed Dec 31 | Android emulator run from the same codebase; fix what the iOS run surfaced | ~1-2h | Cursor |
| 4 Thu Jan 1 | 5 warm-network conversations with the 5-question script; verbatim pain logged | ~1-2h across days | phone |
| 5 Fri Jan 2 | In-laws live on free founding accounts; their pt-PT copy review done; copy fixes shipped | ~1h | the app |
| 6 Sat Jan 3 | Triage rubric hardened on 20 real scraped reports (ai-orchestrator harness eval); $19/$49 Stripe payment links created | ~2-3h | harness + Stripe |
| 7 Sun Jan 4 | Full stranger-journey test pass; v1 shipped to the first 10 via device runs; first direct asks with the payment link | ~1-2h | the app + Stripe link |

## THE VALIDATION DESIGN
**Demand test:** the 2am clip, posted where landlords already complain. The required action is a reply/DM asking to see the app or a payment-link click. Compliments are not data.
| Gate | Metric | Pass | Kill | By when |
|---|---|---|---|---|
| Demand | Of the first 10 named targets (get-customers list), ask to see the app | ≥5 | <3 after the clip + 20 thread touches | Day 10 |
| Conversation | 2am stories with confirmed pain | ≥5 stories, ≥3 paying a call center or eating the calls today | 5 convos, no confirmed pain | Day 10 |
| Money | Real payment on the Stripe link | ≥1 × $19/mo | 0 paid after 10 direct asks | Day 21 |

**First 10 users come from** (already ranked in docs/afterhours-get-customers-plan.md): warm network one step from an owner → r/PropertyManagement + r/Landlord threads in their own words → BiggerPockets landlord forum → NJPOA chapters. In-laws are founding accounts, not part of the 10 paid.
**The 5 questions:** 1) Walk me through the last 2am call you took. 2) What did you do about it? 3) What have you tried before — what happened? 4) If 2am triage vanished tomorrow, what changes for you? 5) Would you pay $19/mo for the verdict + dispatch note? Can I put you down?

## THE MONEY CHECK
**Launch price:** $19/mo solo landlord (≤10 units), $49/mo small PM shop. Evidence: call centers bill $1.79-$3/min per call and PMs call the value poor; Turno charges per-clean fees plus a paid yearly badge *(research: pricing signals)*.
**First dollar happens via:** a manual Stripe payment link sent after the demo clip or a conversation reply — no billing infrastructure in v1.
**Week-one money proof:** one real $19 charge on the link. That flips the Day 21 decision to double down.

## DAYS 8-21: THE DECISION
- **DOUBLE DOWN if** the money gate passes: un-kill tenant web-intake (v1.5), run Landing Page Architect on the clip traffic, then Email Wizard. Productize on ~10 paying weekly users.
- **PIVOT THE WEDGE if** traffic shows up but the pain lands elsewhere (most likely: small PM shops want tenant self-serve intake more than triage): re-run the wedge against the get-customers list; the codebase survives.
- **KILL if** 0 payments after 10 asks by Day 21: write the two-paragraph post-mortem (what the research predicted vs what reality said), save it as a learning, pick the next build — the inventory has BLD-32 TurnKit and BLD-30 BeforeYouList waiting. Killing on schedule is a win.

## DO THIS TODAY (under 60 minutes)
Kick off the Cursor one-shot on the brief tonight: the brief is cursor-ready (push notifications + pt-PT i18n included), and v1 running on the iPhone is Day 1's artifact.
