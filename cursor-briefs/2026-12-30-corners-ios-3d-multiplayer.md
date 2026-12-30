# Corners (iOS): native 3D dice-and-chips game with real online multiplayer

Date: 2026-12-30 | Origin: Tolu's request (owner of the physical game is known to him) | Score: build for showcase + owner gift
Platform brief: **iOS, built with Cursor + Xcode.** The Android twin brief (Antigravity) is
`2026-12-30-corners-android-antigravity.md` in this folder; both share the same game service
("Game service: Convex" below), so iOS and Android players end up in the same rooms.

## v1 goal (updated 2026-12-30)

The first iOS build must be **really playable over the internet by 2-6 people on their own iPhones, installed
through TestFlight**: the game's owner, Tolu and invited players. Online multiplayer is the v1 mode. Pass-and-play
is not v1. Server: **Convex** (Section "Game service"). TestFlight steps and owner setup are near the end.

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
- Data model: `rooms`, `players`, `events` (see Game service).
- Services: Convex (free plan): database, server functions and live subscriptions. No login screen.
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

- **SwiftUI + SceneKit.** Apple has deprecated SceneKit (it still runs; `assets/3d` uses it). Moving to RealityKit later keeps the USDZ files. Xcode 16 project, iOS 17+ minimum,
  iPhone-first portrait. Cursor drives Xcode via the Xcode build tools; no third-party
  packages beyond the official Convex Swift SDK (`https://github.com/convex/convex-swift`).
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

## Game service: Convex (shared with the Android brief)

Why Convex: official Swift and Kotlin clients (so iOS and Android can share rooms), server functions in TypeScript,
live queries push every change to all players, `Math.random()` inside a mutation is a seeded strong generator, and the
free plan (1M function calls and 0.5 GB a month) is far more than this game needs.
Docs: https://docs.convex.dev/quickstart/swift , https://docs.convex.dev/functions/runtimes ,
https://docs.convex.dev/production/state/limits

Project layout: `convex/schema.ts`, `convex/rooms.ts`, `convex/game.ts`, `convex/rules.ts` (pure functions with
tests), and the iOS app in `ios/`.

**Tables**
- `rooms`: code (6 chars, indexed), hostSeat, phase (lobby | rolling | choosing | roundOver | matchOver), turnSeat,
  rollsLeft, dice[3], held[3], round, version, updatedAt.
- `players`: roomId, seat 0-5, secret (never returned by any query), name, emoji, hearts, keptHearts, board[9], lastSeenAt.
- `events`: roomId, seq, type (roll | place | remove | heart | pass | round | match), payload.

**Identity without accounts.** On first launch the app makes a random 128-bit `secret` and keeps it in the Keychain.
Every mutation sends it; the server maps it to a seat. A player can only act for their own seat, and rejoining with the
same secret restores the seat. Anyone with the room code can join an open lobby, which is fine for friends.

**Mutations** (all rules run here, never on the phone)
- `createRoom(secret, name, emoji)` -> code. `joinRoom(code, secret, name, emoji)`. `leaveRoom`.
- `startMatch` (host only, 2-6 players): pick the first roller at random.
- `roll(code, secret, held, version)`: reject unless it is your turn and `version` matches (stops double taps);
  roll the dice not held with `Math.random()`; write the `events` row and new state in the same transaction; apply
  all-same, free-roll and pass rules.
- `resolve(code, secret, choice, targetSeat, cell, version)`: the green / red / wild choice, validated against the board.
- `heartbeat(code, secret)` every 15s. If the active player is silent for 60s the server passes the turn (schedule the
  check with `ctx.scheduler.runAfter`), and writes a `pass` event.
- `rematch` (host): same code, state reset.

**Query** `roomState(code, secret)`: the room, players without secrets, the last 20 events, and `yourSeat`. The app
subscribes to it and renders only from it. On foreground or reconnect the subscription re-delivers current state.

**Server settings.** Keep separate dev and production deployments. The TestFlight build must point at the
**production** URL (`npx convex deploy`), set in a Release xcconfig. Delete rooms untouched for 7 days with a cron.

### First thing to build: a two-phone spike
Before any 3D: create room, join by code, roll, both screens show the same dice, kill and reopen the app and keep your
seat. Run it on two real devices against a Convex deployment. Only then build the table.

### Servers considered (checked 2026-12-30)
| Option | Verdict |
|---|---|
| **Convex** | Chosen. Official Swift and Kotlin SDKs, $0 at this scale. |
| **SpacetimeDB** | Feasible, not first choice. It suits the game (server reducers, seeded `ctx.random`, live table sync) and its free plan (2,500 TeV, about 3M calls) pauses after a week idle but resumes by itself. But the official client SDKs are Rust, C#, TypeScript and Unreal: **no official Swift or Kotlin**. Community Swift SDKs exist, mainly https://github.com/ekscrypto/spacetimedb-swift-sdk (MIT, iOS 15+, self-described beta, one maintainer). Pro plan $25/month. https://spacetimedb.com/docs/clients , https://spacetimedb.com/pricing |
| Supabase | Works, official Swift SDK. Free projects pause after 7 quiet days and need a manual restore, bad for an occasional game night. Pro from $25/month. https://supabase.com/docs/guides/platform/free-project-pausing |
| Apple Game Center turn-based | No server to run, but Apple only (no Android) and the dice would be rolled on a player's phone. https://developer.apple.com/documentation/gamekit/gkturnbasedmatch |

Not in v1: push notifications (possible with the paid Apple account; show a "your turn" badge and a haptic while the
app is open), matchmaking, chat, accounts.

## Set up Convex with Tolu (he has no account yet; do this first)

**Coding agent:** walk Tolu through these one step at a time, wait for each to work, and explain it in plain words.
He creates the account and accepts Convex's terms himself. Never ask him to paste a password, code or key into chat.
Stay on the Free plan: add no card and start no upgrade.

1. **Check Node.js.** Run `node -v` and `npm -v`. If missing, have Tolu install the LTS release from https://nodejs.org.
2. **Install Convex** in the project root (run `npm init -y` first if there is no `package.json`): `npm install convex`
3. **Create the account and project.** Ask Tolu to run `npx convex dev` in his own Terminal, because it asks
   questions. He picks **log in / create an account** (not "without an account": a local backend can't be reached by
   other phones), signs up in the browser with GitHub, Google or email, and creates a project named `corners`.
4. **Confirm it worked.** `.env.local` now has the deployment name and `CONVEX_URL`; a `convex/` folder exists. Keep
   `.env.local` and any deploy key out of git. Leave `npx convex dev` running while building, and check the project
   shows at https://dashboard.convex.dev.
5. **Connect the app.** Add the `convex-swift` package and point Debug builds at the dev `CONVEX_URL`.
6. **Production, before the first TestFlight upload.** Run `npx convex deploy` (show Tolu what it will push and get
   his yes first). Point Release builds at the **production** URL, which differs from the dev one, then check a room
   can be created and joined from two phones.

Docs: https://docs.convex.dev/quickstart/swift and https://docs.convex.dev/understanding/workflow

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

## Also required

- `convex/rules.ts` has tests for: hold and reroll, the free-roll chain, all three same-colour outcomes, each wild
  option, all 8 winning lines, heart loss for every non-winner, elimination at 0, and round starting order.
- Haptics: light when dice land, medium on token placement, heavy on heart loss. VoiceOver labels on dice, hold
  toggles and board cells.

## TestFlight release and setup

**One-time, by Tolu (needs a Mac with Xcode):**
1. Join the Apple Developer Program, 99 USD a year: https://developer.apple.com/programs/enroll/
2. Convex account, project and production deployment: "Set up Convex with Tolu" above.
3. In App Store Connect create the app record with its bundle ID.

**Each release**
1. Point Release at the production Convex URL. Set `ITSAppUsesNonExemptEncryption` to `NO` if the app only uses
   standard HTTPS (confirm in the export compliance question).
2. Archive in Xcode, upload, then fill TestFlight "Test information" (description, feedback email).
3. Tolu: add yourself as an internal tester. Owner and other players: add them as **external** testers by email or a
   public link (up to 10,000). The first external build goes through Apple's Beta App Review, so allow time for it.
4. Each build can be tested for 90 days; upload a new one before it expires.
https://developer.apple.com/help/app-store-connect/test-a-beta-version/testflight-overview

**The owner and players only need to:** install Apple's TestFlight app, accept the invite, open Corners, type the
room code. Get the owner's OK before inviting others or showing the game publicly.

**Done means:** two or more people on different networks, each on a TestFlight install, finish a full match, and one
of them can close the app mid-turn and come back to their seat.

## Build-in-public angle

The post is the gift: "turned my friend's table game into a real 3D online multiplayer game
in one weekend — SwiftUI + SceneKit + Convex, friends playing it on TestFlight." 15s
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
