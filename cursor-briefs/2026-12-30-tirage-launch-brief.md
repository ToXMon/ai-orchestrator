# Tirage launch brief: dev live → TestFlight → App Store

You are a coding agent on Tolu's MacBook Air, working in the private repo `ToXMon/tirage-ios` (`main` now includes PR #1 demo loop, PR #2 on-device masks/gate/voice, PR #3 live backend). Your job is to get Tirage ("Your room, printed true.") into real users' hands: first live on the Neon **dev** branch, then a **production** backend, then TestFlight, then App Store review.

Read first: `docs/live-mode.md`, `scripts/deploy-dev.sh`, `functions/tirageapi/`, `neon.ts`, `app.json` / `app.config.*`, `eas.json`.

## Hard rules (do not break)
- Never print, log, echo, commit or paste secret values. Secrets live only in Infisical (project `ffa2caa2-a82a-4714-b20b-df92113aed28`, envs dev/staging/prod, each holding `SURPLUS_API_KEY` and `VENICE_API_KEY`) and reach the server only via `infisical run … -- neon deploy`.
- Never put a secret in an `EXPO_PUBLIC_*` variable, EAS env, `app.json`, or git. Only public URLs and public client IDs go there.
- Infisical machine identity `tirage-agents` (Universal Auth, Viewer on the Tirage project only). Its client ID/secret are in the default macOS Keychain. Read them only through the script, never display them.
- Tolu does every sign-in, 2FA, payment, Apple/Google console click and App Store submission confirmation. Stop and tell him exactly what to click when you reach one.
- Work on branches and open PRs; don't force-push `main`.
- Paid model calls cost real credit (Surplus credit, Venice daily DIEM). Keep live smoke tests to a handful of renders.

## Fixed facts
| Thing | Value |
| --- | --- |
| Bundle ID | `com.toxmon.tirage` (confirm with Tolu before registering) |
| Neon project | `tirage`, id `square-mud-24448087`, aws-us-east-1, database `tirage` |
| Neon branches | main `br-long-wildflower-bl9glti1`, dev `br-purple-sea-bl8hpv30` |
| Dev Auth URL | `https://ep-frosty-dew-blp61siv.neonauth.c-17.us-east-1.aws.neon.tech/tirage/auth` |
| Main Auth URL | `https://ep-curly-dawn-blj78p5s.neonauth.c-17.us-east-1.aws.neon.tech/tirage/auth` |
| JWKS | Auth URL + `/.well-known/jwks.json` |
| Surplus API | `https://api.surplusintelligence.ai/v1` (OpenAI-compatible, no masks; images as data: URI or https URL; turn off untrusted sellers in account settings) |
| Venice edit | `POST https://api.venice.ai/api/v1/image/edit` (no masks) |
| Render default | `nano-banana-2-1-edit` on Surplus; Venice cheap fallbacks `flux-3-1-image-fast-edit` (0.02 DIEM), `seedream-v5-5-edit` (0.03) |
| Critic / judge | `deepseek-v4.1-flash-1214` / `claude-sonnet-5.6` on Surplus |
| Expo account | `wijnaldu` |

Already done on **dev** (verified Dec 30): `functions/tirageapi/migrations/0001_init.sql` applied, 9 tables with RLS enabled + forced, role `tirage_app`, private buckets `tirage-originals` and `tirage-renders`. **main is not migrated and has no buckets.**

---

## Phase 0: Merge PR #4 first
PR #3's deploy script had real problems: it passed the Infisical client secret as a command-line argument, wrote dev secrets to a temp file, let `neon link`/`neon deploy` write `DATABASE_URL` into `.env`, and printed `eas env:set` commands with invalid syntax. [PR #4](https://github.com/ToXMon/tirage-ios/pull/4) fixes all of that. Check its CI is green, have Tolu merge it, and use only the PR #4 version of `scripts/deploy-dev.sh`. Also from PR #4:
- `INFISICAL_KEYCHAIN_ACCOUNT` is gone; there is now one optional account variable per Keychain item (see `docs/live-mode.md`).
- `eas env:set` uses `--name` and `--value`.
- Native Google sign-in does NOT work with Neon's shared Google credentials (the ID token is ignored). It needs Tolu's own Google web client in Neon Auth plus an iOS client ID at build time, so Phase 1 testing uses email/password only.
- The browser bounce-page fallback is coded but no bounce page is hosted yet.
- In a local `.env`, set `EXPO_PUBLIC_DEMO_MODE=` (empty), because `.env.example` forces demo mode.
- The script has only been tested against stub CLIs, never real Neon/Infisical accounts, so expect to debug the first real run.

## Phase 1: Dev backend live (tonight)
1. `git pull` on `main` (with PR #4 merged). `npm ci`. Run the app tests and `functions/tirageapi` tests; all must pass.
2. Check tools: `infisical --version`, `neon --version` (install `neonctl` if missing), `eas --version`.
3. Check the Keychain item names the script expects (see `docs/live-mode.md` after PR #4) with `security find-generic-password -s <name>` **without** `-w`. If Tolu's items use other names, export the override variables from the doc instead of renaming anything.
4. Run `./scripts/deploy-dev.sh`. If it asks for `neon login` / `neon link`, have Tolu do that (link to project `square-mud-24448087`, branch dev) and rerun.
5. `curl <function-url>/health` → every `configured.*` must be `true`. If `surplus`/`venice` is false, the Infisical injection failed; fix the script, don't hand-paste keys.
6. `eas init` if `app.json` still says `replace-after-eas-init`, then set dev env:
   - `EXPO_PUBLIC_TIRAGE_API_URL=<function-url>/`
   - `EXPO_PUBLIC_NEON_AUTH_URL=<dev Auth URL>`
   - `EXPO_PUBLIC_DEMO_MODE` empty/off (follow the exact command the script prints; it uses `eas env:set --name … --value …`)
7. Build a dev client (`eas build --profile development --platform ios`, after `eas device:create` for Tolu's iPhone) or `npx expo run:ios --device`.
8. **Live smoke test on the physical iPhone** with email/password sign-in: sign up → create room → capture 1–4 photos → confirm upload → one recolor render → critic → judge → flag → sign out/in, data still there. Then a second account must NOT see the first account's room (RLS check). Record cost per render from the ledger.
9. Device checks never done before: Vision/Core ML masks on real rooms (watch ceilings/radiators counted as wall, carpet read as rug), the SSIM shell gate blocks bad edits, whisper tiny.en hold-to-talk download (~75 MB) and transcription, memory/heat on a long session.
10. Fix anything found in a PR named `fix/dev-live-smoke`.

## Phase 2: Sign-in for real users
Apple requires Sign in with Apple if Google sign-in is offered.
1. Tolu: Apple Developer → Identifiers → register App ID `com.toxmon.tirage` with Sign in with Apple. Create a Services ID + Sign in with Apple key (.p8) for Neon Auth's Apple provider.
2. Tolu: Neon Console → project tirage → Auth (main and dev) → add Apple provider with those values. Key file goes into Infisical too (e.g. `APPLE_SIGNIN_KEY`), never git.
3. Tolu: Google Cloud → OAuth consent screen + iOS client (bundle `com.toxmon.tirage`) + web client. Web client secret → Infisical and Neon Auth Google provider (replace shared dev credentials on **main**). Web client ID → `EXPO_PUBLIC_GOOGLE_WEB_CLIENT_ID` (public).
4. You: verify native ID-token sign-in for Apple and Google against Neon Auth on device. If Neon rejects native tokens, switch to the bounce-page fallback already behind the same interface.
5. Decide whether email/password stays in production (recommend: keep, with email verification on) or becomes dev-only.

## Phase 3: Production backend
1. Add `scripts/deploy-prod.sh` mirroring the dev script but `--env prod` and Neon branch **main**, with a confirmation prompt. PR it.
2. Apply `0001_init.sql` to branch main (`br-long-wildflower-bl9glti1`) as the database owner. Verify the 9 tables have `relrowsecurity` and `relforcerowsecurity` true.
3. Create private buckets `tirage-originals` and `tirage-renders` on main (or let `neon deploy` provision from `neon.ts`).
4. Deploy, check `/health`, set EAS **production** env to the prod function URL and the **main** Auth URL, `EXPO_PUBLIC_DEMO_MODE=0`.
5. Abuse and cost guards before strangers get access (add if missing): per-user daily render cap and rate limit in tirageapi, max upload size and content-type check, idempotency on every paid call (already there; test a double tap), alert or hard stop when Surplus spend crosses a daily budget. Make sure provider errors fall back cleanly (Surplus down → Venice) and the app shows a clear message instead of a spinner.
6. Logging: no image URLs with signatures, tokens or keys in logs.

## Phase 4: App Store requirements
- **In-app account deletion** (Apple guideline 5.1.1(v)): add a Delete Account screen that deletes the Neon Auth user, all their rows (cascades from `rooms`), and their objects under `users/{userId}/` in both buckets. Add a tirageapi route and a test.
- Privacy policy + support URL hosted on here.now (Tolu's usual host). Say what's collected (email, room photos, voice processed on-device), that photos go to third-party AI models for edits, retention, and deletion.
- App Privacy "nutrition label" in App Store Connect to match.
- `PrivacyInfo.xcprivacy` privacy manifest and required-reason APIs (Expo config plugin), camera/photo library/microphone usage strings in plain language.
- Content: mark AI-edited images as previews ("Your room, printed true." claims must not overpromise); include a report/flag path (exists: flag).
- Encryption export: set `ITSAppUsesNonExemptEncryption=false` if only HTTPS is used.
- Icons, launch screen, App Store screenshots (6.7" and 6.5"), description, keywords, age rating.

## Phase 5: TestFlight → release
1. Set `ios.buildNumber` higher than any uploaded build. `eas build --profile production --platform ios` then `eas submit --profile production --platform ios`.
2. Internal TestFlight (Tolu + a couple of friends): full loop on 2–3 real rooms each. Track crash-free sessions, render success rate, gate block rate, cost per finished render.
3. External TestFlight group (needs beta app review) with a small waitlist; the `waitlist` table exists if you want a sign-up form on the web site.
4. Fix, then submit for App Store review with a reviewer demo account (email/password) and notes explaining camera use and AI edits.

## Definition of done
- `/health` all true on dev and prod; secrets only in Infisical.
- Apple, Google and email sign-in work on a physical iPhone against prod.
- Two-account RLS test passes on prod.
- Account deletion removes auth user, rows and stored photos.
- Daily cost cap enforced; one full render costs what the ledger says.
- TestFlight build installed by at least one outside tester; App Store submission sent (Tolu clicks submit).

## Report back to Tolu after each phase
What changed (PR links), what you tested on the device, the `/health` output (booleans only), cost per render, and the exact next click he has to make. Never include secret values.
