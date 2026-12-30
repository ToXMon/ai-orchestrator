# Corners (iOS): native 3D dice-and-chips game with real online multiplayer

Date: 2026-12-30 | Origin: Tolu's request (owner of the physical game is known to him) | Score: build for showcase + owner gift
Platform brief: **iOS, built with Cursor + Xcode.** The Android twin brief (Antigravity) is
`2026-12-30-corners-android-antigravity.md` in this folder; both share the same game service
(Section 4), so iOS and Android players end up in the same rooms.

## Problem / why this build

- The owner's physical game ("Let 'Em Roll" family: 6 player areas, 15 green + 10 red chips,
  3 dice green/red/yellow, 24 heart chips) is proven at real game nights; the ask is a proper
  mobile version, not a web toy: **real gameplay with real people** (online rooms) and **3D
  assets** (dice tumble, chips sit on the felt).
- Clean repo already exists: https://github.com/ToxMon/corners — `RULES.md` (rules spec),
  `assets/` (7 Gemini-generated style assets + `ASSETS.md` with verbatim regeneration
  prompts), `assets/web/` (web-optimized derivatives). Reuse them as the art direction and
  texture sources.

## MVP scope (one Cursor shot)

- Screens: Home (create room / join by 6-char code / rules), Lobby (players, round settings),
  **Table** (the 3D scene, below), Turn overlay (roll + hold), Resolution banner, Round win /
  elimination / match end, Rules panel, Rematch.
- Data model: `rooms`, `players`, `rounds`, `turns`, `events` (Section 4).
- Services: Supabase (free tier) — Postgres + Realtime + Edge Functions + anonymous auth.
  Out of scope: public matchmaking, accounts, AI opponents, chat, monetization.

## Game rules (authoritative for the build; locked defaults)

Full spec in repo `RULES.md`; the defaults below are LOCKED for v1, each flagged [OWNER] to
confirm with the game's owner before any store submission (they are playable as-is):

- 2-6 players, clockwise turns. Each player has a **3x3 grid** [OWNER: grid size].
- 24 hearts = 4 per player. 15 green + 10 red token pools (shared supply).
- 3 dice; each die uniform **2 green / 2 red / 2 yellow faces** [OWNER: face spread].
- Turn: up to **3 rolls**, Yahtzee-style hold between rolls.
- Any roll showing all three dice the same color resolves immediately:
  - **3 green** → place a green token on an empty cell of YOUR board.
  - **3 red** → place a red token on an empty cell of ANY OPPONENT's board (you pick).
  - **3 yellow = WILD** → pick one: green on your board / red on an opponent's / remove one
    red token from your own board [OWNER: wild reading].
- **Free roll:** an all-same FIRST roll resolves AND rolls again (chains).
- No all-same in 3 rolls → turn passes.
- Red tokens occupy a cell and **block green placement** there; only WILD's remove clears
  them [OWNER: blocking inferred].
- **Round win:** first player with 3 green in a row on their own board (row/col/**diagonal**)
  keeps all their hearts; every other player loses one heart. 0 hearts = out [OWNER].
- **Match win:** last player holding ≥1 heart. Alternative long match: first to 4 kept round
  hearts wins [OWNER].
- New round: boards clear, hearts carry over, player left of the winner starts.
- FIRST ROLLER of the match: random pick, shown as flavor ("longest middle name" at the
  physical table — keep the flavor line, pick randomly).

## Stack

- **SwiftUI + SceneKit (RealityKit optional).** Xcode 16 project, iOS 17+ minimum,
  iPhone-first portrait. Cursor drives Xcode via the Xcode build tools; no third-party
  packages beyond the Supabase Swift SDK (MIT).
- **3D:** SceneKit scene. Felt table = plane textured with `assets/web/board.jpg`
  (1200px); 6 player areas arranged around it (each a 3x3 grid of low cells); chips =
  low-poly cylinders (rounded bevel) with `token-green.jpg` / `token-red.jpg` /
  `heart-chip.jpg` as texture maps; dice = rounded cubes with `die.jpg`-derived face
  materials (green/red/yellow pips drawn procedurally on top of the style). Dice physics:
  scripted tumble (SCNAction rotation + arc) that always settles on the server's result —
  NEVER a physics-simulated outcome. Camera: tilted 30-40°, pinch to zoom (bounded), one
  light + soft shadow, no baked lighting (keeps assets Mundus/3D-upgrade ready per
  `ASSETS.md`).
- **Sound:** none in v1 (optional SystemSoundID ticks on roll).

## Shared game service (identical in both platform briefs)

- Supabase project (free tier): anonymous auth, tables `rooms(code, state jsonb, phase)`,
  `players(room_id, seat, name, emoji, hearts, board jsonb, kept_hearts)`,
  `turns(room_id, player, rolls jsonb, holds jsonb)`, `events(room_id, type, payload, ts)`.
- **Server-authoritative rolls:** an Edge Function `roll` generates dice with
  `crypto.getRandomValues`-equivalent (server RNG), writes the result to `events` BEFORE the
  client ever sees it, advances state. The client only animates. This is the fairness core:
  no device ever computes an outcome.
- **Realtime:** one Realtime channel per room; state broadcast on every commit; client
  renders from state, never from local mutation.
- Reconnect: client re-reads full room state on resume; a disconnected player's turn waits
  (grace timer 60s, then auto-pass with a "passed" event).
- Turn notification: **Android gets FCM push from an Edge Function ("your roll"). iOS v1
  ships WITHOUT remote push** (APNs needs the paid Apple developer account; store accounts
  wait for traction) — iOS instead: local notifications only while the app is backgrounded
  with the room open, plus a live "your turn" badge on open. Note the gap in the README.

## Core flow

1. Home: display name + emoji avatar (no accounts), Create room (code + share sheet) or
   Join code. 2-6 seats, filled live in the lobby.
2. Table: the 3D scene is the whole game. Active player's area lifts and glows faintly
   (clay accent, no neon). Roll button (44px+) and hold toggles; dice tumble 0.8-1.2s to the
   server result; resolution banner slides once; chips animate placement with a soft drop.
3. Turn passes with a 300ms camera-free UI handoff (no camera moves between turns —
   motion sickness and disorientation rule).
4. Round win: banner + heart chips animate off the losers' stacks; match end: podium card,
   rematch button (same room code, state reset).

## Acceptance criteria

1. Two devices (or simulator + device) in one room see identical state after every roll;
   a forced reconnect mid-turn resumes correctly.
2. Dice animation ALWAYS settles exactly on the server's `events` row (log-verified).
3. Full match of 3 rounds with 6 simulated seats runs without desync or deadlock; the
   free-roll chain resolves correctly (resolve + fresh turn).
4. Elimination at 0 hearts removes the player from rotation and their board dims (not
   removed from the scene).
5. 60 fps dice tumble on an A15-class device; join-to-table under 5s on wifi.
6. Rules panel matches `RULES.md` line for line, with the six [OWNER] questions listed
   under "confirming with the owner".

## Build-in-public angle

The post is the gift: "turned my friend's table game into a real 3D online multiplayer game
in one weekend — SwiftUI + SceneKit + Supabase, no store account needed to play it." 15s
clip: physical dice on a table cuts to the phone's 3D tumble landing on the same faces.

## 3D assets (ready, added 2026-12-30)

Build the Table screen with the finished assets in the Corners repo (private): `assets/3d/`
(https://github.com/ToXMon/corners/tree/master/assets/3d). Read `assets/3d/README.md` first.

- `usdz/`: die, green and red tokens, heart chip, 3x3 player tray, felt table. Use these instead of building the
  primitives described under Stack.
- `CornersAssets.swift`: loader, die face-up rotations, scripted roll that lands on the server's result, seat and
  cell positions, camera, lights. Not yet compiled.
- `mundus/`: room backdrops made with Mundus (`*_pano.jpg`, 2:1). Set one as `scene.background.contents`. Splat
  files are not readable by SceneKit; do not add a package for them.
- The die has 2 faces each of green, red and yellow on opposite sides. The server picks the colour; the client only
  calls `roll(_:to:at:)`.

**Approval, as stated by Tolu on 2026-12-30:** approval to ship Mundus output has been granted, and it covers the
third-party models inside Mundus.
