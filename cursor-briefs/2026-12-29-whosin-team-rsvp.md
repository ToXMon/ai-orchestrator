# Whosin: free one-tap RSVP and ride sheet for rec-league teams
Date: 2026-12-29 | Origin: tolu (Reddit + App Store review sweep; ideabrowser project created) | Score: 7.5

## Problem
Rec-league coordination runs on an app parents despise plus a group chat nobody reads. In their own words:
- "I've grown to despise TeamSnap. Very slow and ads (that you can't X out of) at all the wrong times." — coach, r/CoachingYouthSports, where coaches also report parents missing changes and just texting instead (https://www.reddit.com/r/CoachingYouthSports/comments/1rs03bu/quick_question_for_coaches_do_your_parents/)
- r/basketballcoach: coaches juggle "parents missing changes – too many apps – last-minute chaos"; the free tool they actually praise is Spond (https://www.reddit.com/r/basketballcoach/comments/1quaw4m/team_communication/)
- Google Play: TeamSnap sits at 2.9 stars across 30,148 reviews (https://play.google.com/store/apps/details?id=com.teamsnap.teamsnap&hl=en_US); Trustpilot 1.1 across 692 reviews: "The average parent does not have the time or the desire to figure out TeamSnap" (https://ca.trustpilot.com/review/teamsnap.com)
- The forced TeamSnap ONE migration made it worse (3.2 stars, 114 reviews): "This app does not let the coach add more than one contact per child which is useless for divorced families"; "Coaches can't create schedules from desktop computers"; "Why do I need both apps?"
Who has it: every volunteer rec-league coach (soccer, baseball, basketball, hockey, ages 5-14), every week: who's in for Saturday, who's driving, snack duty, last-minute field flips.

## Target customer
One profile: the volunteer rec-league coach who got handed a roster and a TeamSnap invite they never opened. They live in the team's WhatsApp/iMessage group, pay nothing today, and the club is the later buyer. Today they run everything through the group chat and hope.

## MVP scope (one Cursor shot)
- Screens: Team setup (name + roster paste), Events (list), Event detail (RSVP tally, duty slots), Share (link + QR + prefilled group-chat message), Roster (player with MULTIPLE contacts)
- Data model: teams, players, contacts(player_id, name, phone, is_primary), events(id, team_id, starts_at, location, note), rsvps(event_id, contact_id, status), duties(event_id, label, claimed_by_contact_id)
- APIs / services: Supabase (coach auth only; RSVP links are anon-token writes), edge function that validates the RSVP token and pushes the tally to the coach via Expo push; Expo web build hosts the no-install RSVP page
- Out of scope for v1: chat, payments/registration, league schedule import, live video, auto-reminders beyond a schedule-change push

## Stack
React Native / Expo (default). Why this fits: the decisive feature is an RSVP link that opens on any phone with no install — Expo's web output covers that from the same codebase, and coach push notifications are one SDK. Build target: iOS simulator + Android emulator / local device. No paid stores in v1.

## Acceptance criteria
1. Coach creates a team, pastes a roster and shares an RSVP link in under 60 seconds.
2. Parent opens the link in any phone browser with no account, taps In / Out / Late, and the coach's tally updates within 5 seconds.
3. Two or more contacts per child each get the link and RSVP separately (the divorced-family case TeamSnap ONE broke).
4. Coach edits an event time; every previously shared link shows the new time and already-RSVP'd parents get the change.
5. Duty board: claiming a snack/ride slot updates for the whole team view.
6. Zero ads and zero upsell prompts anywhere in the app.

## UGC / media hook
Screen-record the 60-second team setup and the group-chat message collecting RSVPs while the coach is still on the field. ToxMon media-director-skill + AI avatar cut the "TeamSnap went to 1.1 stars, so I built the 60-second replacement" launch clip. Post angle: side-by-side of the TeamSnap ONE review wall against one clean RSVP tally.

## Go-to-market
Distribution wedge: reply in the exact threads where coaches already complained (r/CoachingYouthSports, r/basketballcoach), ride the TeamSnap ONE review exodus, and let one team seed the next (15 parents per team become next season's coaches). First 3 channels: (1) the two subreddit threads above, (2) local rec-league Facebook groups, (3) TeamSnap ONE Trustpilot reviewers invited to switch. Build-in-public post angle: "I read 30,000 one-star reviews so you don't have to," posted day-by-day in the ugc-expert 30-day cadence.
