# VPS Brief v2: Headless Generative Media Pipeline ("Media Factory")

Date: Dec 31, 2026 · v2 (deep pass: full Dec 31 RoundtableSpace X post, all 20 repos slugs-resolved, plus the last five days of build logs) · Executor: pi / AdaL on Tolu's VPS, driven from phone via Termius · Repo home: proposed `ToxMon/media-factory`

## 0. How this relates to what already exists

Two layers, one pipeline:

- **Agent desk** (already designed): `ai-orchestrator/cursor-briefs/2026-12-31-tirage-background-agent.md` — the 9-step daily run, five Pydantic AI agents (scout, scorer, scriptwriter, judge, captioner), Inngest checkpoints, Neon ledger, Botstack inbox. That brief is the brain. Build it as written.
- **Media factory** (this brief): the GPU/render layer the desk calls — brief → generate → judge → regenerate → package, with cost per asset. This is also the capstone for `ToxMon/production-ai-agents-for-media-generation` (attempt 1 due **Jan 15, 2027**).

This brief replaces the compute assumptions in the agent brief: generation no longer assumes Google Flow only; the VPS now owns Akash and Nebius directly.

## 1. Ground truth (reuse, don't rebuild)

| Asset | Take from it |
|---|---|
| `ai-avatar-reel-system` | 11-step production pipeline, 7/10 story gate, 8-beat scripts, chunk rules (4/6/8s, ≤18 words), test-batch-first, manifest per take, caption/caption-funnel specs, `script-packs/01-the-16gb-trap` as the worked example |
| `ugc-expert` | The wedge: one avatar → pipeline → $4-5/video → build in public → SEO/GEO. `docs/02-greg-isenberg.md` (system layer), `docs/01-peter-yang.md` + `07` (production layer), `docs/05` (prompt frameworks), `docs/06` (anti-slop craft), ideabrowser QA rubric doubles as judge rubric |
| `media-director-skill` (v3) | Typed judge verdicts PASS/RETRY/WEAK, fixtures, false-acceptance-first, pinned judge, caps in code, taste ledger, Muse 2 realism rules |
| `production-ai-agents-for-media-generation` | `examples/mediafactory/` is the reference implementation to copy: `applications/<app>/{application.yaml,prompts.yaml,rubric.yaml}`, `records.csv`, `config/models.yaml` + `lora_config.yaml`, brief.json, keyframe judge (RETRY regenerates, WEAK stops before video), persisted async tickets, Spot Job fan-out, cost per accepted asset |
| Day 1-2 build logs (Tirage) | Hard-won rules, §4 below |
| Drive folder `10o0zavTZN6_5t0vdFX_o5W4LzIpvUytt` | Asset home for Fo-driven work; VPS mirrors finished masters there |

## 2. Compute map (revised per Tolu, Dec 31)

- **VPS = control plane AND cloud operator.** Orchestrator, queue, cron, FFmpeg/Remotion assembly, judge loop, SQLite/Neon state, cost ledger. **Plus: Akash CLI with the NEW wallet imported (Tolu is creating a fresh wallet and funding it — P0), and the Nebius SDK with his existing credits.** Every Akash deploy/lease/teardown and every Nebius endpoint call happens from the VPS. pi and AdaL drive it all from Termius.
- **Nebius = primary burst GPU (credits; spend first).** Endpoints/Jobs per course Module 1; the course is Nebius-sponsored so its material maps 1:1. Track credit burn separately in the ledger.
- **Akash = sustained GPU.** SDL deployment of the long-running worker (ComfyUI/Wan for image+video, faster-whisper for QA). Funded by the new wallet; deploys from the VPS.
- **beam.cloud = burst fallback** when Nebius credits run dry or a burst needs a different model. Pay-per-second, fast cold start.
- **boat.dev = CPU agent sandboxes only (its docs: no GPU on any size).** Optional burst sandboxes for coding/research agents. Never the media GPU layer. EU regions.
- **Google Flow = premium avatar presenter.** Browser-bound (Google account + credits), needs supervised agent; stays driven by Fo on Wajo. The pipeline treats Flow as an external tool: a stage emits "request avatar chunk" into the daily pack and Fo renders, QAs (whisper) and drops the file in Drive.

## 3. The X post, mapped — all 20 repos

Post: x.com/RoundtableSpace/status/2138519269994606893 (Dec 31, 2026). Its own advice: pick one per step. Here is the pick per stage, everything else parked with a reason.

| # | Repo | Stage | Verdict |
|---|---|---|---|
| 1 | JuneYaooo/rea-video | S0 idea | **DEFAULT** — reverse-engineer a viral reel shot by shot; feeds the story bank |
| 2 | PopostAI/popost | S0 idea | Alternate — paste-and-remake when no reference video exists |
| 3 | artemnovitckii/claude-animation-skills | S2 visual | Parked for style channels (PS2/Sims looks) — not the Tirage avatar format |
| 4 | fahniazz/shorts-studio-skills | S2 visual | Parked (cartoon/Minecraft shorts) |
| 5 | xikhar/papercraft | S2 visual | Parked (style channel) |
| 6 | JDhruv14/line-art-animation | S2 visual | Parked (style channel) |
| 7 | sarpstar/cinecode | S2 visual | Alternate for narrative one-offs; skip for daily avatar reels |
| 8 | doorlessai/explainer-video | S2 visual | Alternate — Vox-style explainers if a channel pivots to education |
| 9 | petergpt/cpp-3d-styles | S2 visual | Parked |
| 10 | 3b1b/manim | S2 visual | **Keep for data/math inserts** — animated charts beat generated text (replaces "editor-built number cards" when motion is needed) |
| 11 | ahujasid/mcp-for-blender | S2 visual | Parked until a channel needs real 3D |
| 12 | mrdoob/three.js | S2/S3 | Parked; useful later for web-embed teasers |
| 13 | Comfy-Org/ComfyUI | S2 visual | **DEFAULT volume worker** — self-hosted on Akash, Me-avatar LoRA/reference for consistency |
| 14 | heygen-com/hyperframes | S2 visual | Watch — describe-then-edit video could replace per-shot regen loops; evaluate in P3 |
| 15 | remotion-dev/remotion | S3 assemble | **DEFAULT for templated variants** (16:9 cutdowns, carousels); FFmpeg for plain cuts |
| 16 | jamiepine/voicebox | S2 audio | **DEFAULT VO** — local/self-hosted; keeps avatar voice off paid APIs |
| 17 | ACE-Music/ACE-Music-V1-Flash | S2 audio | **DEFAULT music beds** — prompt-to-song; music always added in the editor, never inside avatar chunks |
| 18 | Forward-Future/scarlet | S4 edit | Alternate — retake-cutting for talking-head sourcing; Tirage assembles from chunks instead |
| 19 | iamajmeena/neonclipping | S4 repurpose | **Keep for lane 2** — long streams (Spaces, build logs) → captioned shorts |
| 20 | FFmpeg/FFmpeg | S3 assemble | **DEFAULT base** — 1080x1920 masters, caption burns, mux |

## 4. Build-log rules, encoded as hard requirements (Dec 27-31)

1. **Identity lock is Flow's weak point.** Day 2: one chunk failed with NO avatar attached (bearded white man), and beat 3 failed even WITH the Me avatar chip attached. Rules: never submit without the Me avatar ingredient; verify the first frame before polling to completion; one resubmission max per chunk, then human review; never resend an identical failed prompt (Day 10 MDF rule — vary or stop).
2. **Stills before clips.** Day 1's "empty room" came back furnished (96-credit day). Lock the still, then animate.
3. **Chunk discipline:** 4/6/8s, ≤18 spoken words, numbers spelled out, locked presenter block verbatim, wardrobe rotation noted per day (navy day 2).
4. **Cost model:** 24 credits per Flow chunk; a day-1 3-shot cut cost 96 credits. Budget lines go in the ledger per asset.
5. **QA:** faster-whisper transcription must match the scripted line; frame checks for identity, duration, aspect, silence, watermark. Muted watch (captions alone must carry it).
6. **Real products get real screen captures** — never generated screens. Text-critical graphics are editor-built (or Manim), never model-generated.
7. **Security:** a live-looking OpenAI key sits in the Day 12 n8n workbook — Tolu rotates it; nothing from that file ever gets copied into the VPS or any repo. Secrets live only in `/etc/media-factory.env`, never in git.

## 5. Pipeline spec (mediafactory contracts)

- Input: `channels/<channel>.yaml` (application.yaml + prompts.yaml + rubric.yaml per channel) + `records.csv` (one row per video: story id, hook variant, source links).
- Stages: S0 idea (Rea Video/Popost) → S1 script (8-beat, three hooks) → S2 generate (Nebius/Akash GPU: ComfyUI/Wan stills→clips; Voicebox VO; ACE bed; Manim data inserts; Flow hero chunks via Fo) → S3 assemble (FFmpeg base, Remotion variants) → S4 judge (media-director typed verdicts + ideabrowser rubric; RETRY ≤ 2, WEAK → human) → S5 publish queue (hard approval gate; IG Graph API only at milestone 3; TikTok stays one-tap).
- Every generation call carries an idempotency key; async tickets persist across restarts; Spot interruption = checkpoint + retry.

## 6. AI/FDE layer (core, per standing preference)

Job ledger (stage, tool, GPU seconds, cash vs Nebius-credits, outcome); cost per accepted asset; agent-loop tracing; the judge IS the eval (prompts + scores versioned); taste ledger line per accepted asset; daily cost cap in code ($2/day cash; Nebius credits reported at $0 cash + burn rate).

## 7. Repo layout

```
media-factory/
  orchestrator/   workers/   tools/   channels/   evals/   docs/
```
Workers hold Akash SDL files (deployed by the VPS's CLI) and beam function defs; channels holds tirage.yaml first, personal.yaml second.

## 8. Phases

- **P0 · Day 0.** Tolu: create NEW Akash wallet, fund it; beam account; Nebius API key; all secrets into `/etc/media-factory.env` on the VPS; confirm Termius SSH. VPS: install Akash CLI, import the new wallet from env, verify balance; install Nebius SDK, read credit balance; clone mediafactory + the reel-system skill.
- **P1 · Day 1-2 (vertical slice).** One Tirage reel end to end: story → script → 3 GPU shots → VO → FFmpeg cut → judge ≥ 7 → `publish-queue/`. Zero spend before approval. Acceptance: a real MP4 Tolu would post.
- **P2 · Week 1.** 06:30 ET cron (aligned with the agent desk); Akash ComfyUI worker up via SDL from the VPS; Nebius endpoints for bursts; ledger live; judge wired.
- **P3 · Week 2+.** Fan-out (Spot, retries, cost per asset), `channels/` beyond Tirage, neonclipping repurpose lane, hyperframes evaluation, capstone packaging for Jan 15.

## 9. Guardrails

No credit spend and no posting without Tolu's explicit yes (both gates). Daily cap in code. Secrets env-only. Never automate Flow from the VPS. Original stories only; every claim traces to a named primary source; generated footage disclosed per platform rules.
