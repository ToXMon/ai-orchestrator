# The daily mobile app pipeline (worked end to end, Dec 28, 2026 trial)

Goal: two build-worthy mobile app ideas a day, each with a Cursor-ready one-shot
brief, one proposed pick, and a media plan to ship and market what gets built.
Targets both iOS and Android from day one; paid stores only after traction.

## The loop

1. LISTEN (social listening, in people's own words). Reddit complaints in 2-3
   niches, App Store / incumbent reviews of the niche's popular tools, job
   posts, and the Day 7 "Make Money with AI" buyer-sources (AI Orchestrator
   notebook, queried directly). This run's listening: r/smallbusiness +
   r/AiForSmallBusiness (invoicing: loud, but taken - BLD 21 Velvet),
   r/PropertyManagement (after-hours calls: call centers bill $1.79-$3/min,
   PMs say the value isn't there), r/airbnb_hosts + r/ShortTermRentals
   (consistent cleaners are the hardest part; incumbent field apps 3.2-3.8
   stars), plus Breezeway/Turno/Properly review mining.
2. CURATE (ideabrowser). The two survivors become saved projects with
   evidence attached (this trial: AfterHours project 0593ab11, TurnKit
   ca95a603).
3. DEDUPE + SCORE (Build inventory in The Hub). Every idea is checked against
   existing BLD rows first, then scored: problem realness x factory fit x solo
   distribution, 0-10.
4. BRIEF (cursor-briefs/ in this repo). One Cursor-ready .md per idea following
   cursor-briefs/TEMPLATE.md: problem + evidence links, customer profile,
   one-shot MVP scope, stack (React Native/Expo default), acceptance criteria,
   UGC/media hook, go-to-market. This trial: iOS verified first, Android right
   behind, no store fees.
5. PICK (Fo proposes, Tolu decides). One pick with a short justification.
6. BUILD (Cursor + Xcode toolchain). The picked brief is pasted into Cursor;
   the app is built in one shot, run in the iOS simulator / device.
7. MEDIA + SHIP. The generative media pipeline (media-director-skill, AI
   avatar) turns the app's own usage into launch clips and posts.
8. TRACTION GATE. Social analytics decide whether the app earns paid store
   accounts; no traction, next idea.

## Trial results, Dec 28, 2026

- Listened: 6+ threads across 4 communities + 3 incumbent review pages.
- Curated 2: BLD 31 AfterHours (score 8) and BLD 32 TurnKit (score 7.5),
  both saved as ideabrowser projects, both deduped against 30 existing rows.
- Briefed both: cursor-briefs/2026-12-28-afterhours-landlord-triage.md and
  cursor-briefs/2026-12-28-turnkit-str-turnovers.md.
- Proposed pick: AfterHours (see the trial note in the Build inventory).

Sources for this run's evidence:
- r/PropertyManagement after-hours calls:
  https://www.reddit.com/r/PropertyManagement/comments/1nbunow/
- r/airbnb_hosts on Breezeway:
  https://www.reddit.com/r/airbnb_hosts/comments/1lely2y/
- r/ShortTermRentals cleaner pain:
  https://www.reddit.com/r/ShortTermRentals/comments/1v076y8/
- Breezeway mobile-app rating (3.2/5, Aug 2026):
  https://www.bnbcalc.com/reviews/breezeway-review
- Properly app rating + Turno host-only (Oct 2026):
  https://housematters.app/learn/best-cleaning-business-software/
- Day 7 buyer-sources (AI Orchestrator notebook, 26 sources):
  notebook.google.com/notebook/4adabbb1-b6a4-488a-b2de-e5e4c1b3f72b
