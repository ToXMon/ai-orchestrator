# Corners (Android): native 3D dice-and-chips game with real online multiplayer

Date: 2026-12-30 | Origin: Tolu's request (owner of the physical game is known to him) | Score: build for showcase + owner gift
Platform brief: **Android, built with Google Antigravity** (agent-mode Kotlin build). The iOS
twin brief (Cursor) is `2026-12-30-corners-ios-3d-multiplayer.md`; both share the same game
service (Section 4), so iOS and Android players end up in the same rooms.

## Problem / why this build

- Same game, proper mobile version: real online rooms with real people, real 3D dice and
  chips on a 3D felt table. Art direction and rules live in https://github.com/ToxMon/corners
  (`RULES.md`, `assets/` + `ASSETS.md` regeneration prompts, `assets/web/` derivatives) —
  reuse them as the texture and style source; do not restyle.

## MVP scope (one Antigravity shot)

- Screens: Home (create room / join by 6-char code / rules), Lobby, **Table** (3D scene),
  Turn overlay (roll + hold), Resolution banner, Round win / elimination / match end, Rules
  panel, Rematch.
- Data model and service: identical to the iOS brief's Section 4 (Supabase free tier:
  anonymous auth, `rooms`/`players`/`turns`/`events`, Edge Function `roll` = server RNG
  writing to `events` before the client sees it, one Realtime channel per room, 60s
  reconnect grace then auto-pass).
- Out of scope: public matchmaking, accounts, AI opponents, chat, monetization.

## Game rules

Identical to the iOS brief's locked ruleset (restate it verbatim in the implementation):
2-6 players, 3x3 boards, 24 hearts = 4 each, 3 dice with 2 green/2 red/2 yellow faces,
3 rolls with hold, all-same resolves immediately (3 green on own board / 3 red on any
opponent / 3 yellow wild incl. remove-red), first-roll all-same chains a free roll,
red blocks green and only wild-remove clears, round win = 3 green in a row (diagonals count,
that's why it's called Corners), losers lose a heart, 0 hearts = out, match = last with a
heart (alt: first to 4 kept hearts), boards clear each round with hearts carrying over.
The six [OWNER] confirm-with-owner flags carry over; list them in the rules panel.

## Stack

- **Kotlin + Jetpack Compose for UI, Filament for the 3D scene** (Google's open-source PBR
  renderer, Apache-2.0; drive it through the maintained `com.google.android.filament`
  artifacts, or SceneView's Filament binding if it saves glue code). Min SDK 26, phone-first
  portrait. Gradle KTS, no paid store account needed — build installs via Android Studio /
  adb; FCM is available without a Play listing.
- **3D:** same scene graph as the iOS brief: felt plane (board.jpg texture), 6 player areas
  with 3x3 cell grids, chips as beveled cylinders textured with token-green/token-red/
  heart-chip, dice as rounded cubes with green/red/yellow pip materials in the asset kit's
  style. Dice outcome is ALWAYS the server's — animate a tumble (arc + rotation, 0.8-1.2s)
  onto the known result; never simulate the result locally. One directional light + soft
  shadow, no baked lighting.
- **Notifications:** FCM push on "your roll" (Edge Function → FCM HTTP v1), free, works
  sideloaded. This is the one netcode advantage over iOS v1 — keep it, it's the demo.

## Core flow

Identical to the iOS brief's Section 5: home → lobby → 3D table → roll/hold → resolve →
pass → round/match end → rematch. Same motion rules: no camera moves between turns, chips
drop softly, banners slide once.

## Acceptance criteria

1. An Android device and the iOS simulator (or two Android devices) share one room with
   identical state after every roll; reconnect resumes correctly.
2. Dice settle exactly on the server's events row (log-verified).
3. 3-round, 6-seat simulated match with no desync; free-roll chain correct.
4. Elimination dims the board; round-win hearts animate; rematch resets.
5. 60 fps tumble on a mid-range device (Pixel 6a class); join-to-table < 5s on wifi.
6. Cross-platform proof: a move made on Android appears on iOS within 1s (Realtime).

## Build-in-public angle

Same story, Android side: "the same game service, two native 3D clients — one written with
Cursor on iOS, one with Antigravity on Android, playing each other live." Cross-device
clip beats any pitch.
