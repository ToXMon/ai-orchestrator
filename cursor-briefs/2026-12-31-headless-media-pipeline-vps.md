# VPS Brief: Headless Generative Media Pipeline ("Media Factory")

Date: Dec 31, 2026 · Target executor: pi / AdaL running on Tolu's VPS (driven from phone via Termius) · Repo home: proposed `ToxMon/media-factory` (new; see §6)

## 1. Mission

Build one production pipeline that turns an idea into a finished, QA-gated social video without a human in the loop until the approval gate. First channel: **Tirage** (the daily IG/TikTok hero reel). Second: Tolu's personal accounts. After that, any channel is a config file ("headless channels"), not new code.

The architecture follows the Personalized Media Factory pattern from the course repo: **brief → agent plans + writes → GPU models generate → judge checks → regenerate → publish queue**, with cost-per-asset and evals treated as core requirements, not a bolted-on section.

## 2. Ground truth (what already exists — reuse, don't rebuild)

| Asset | Where | What to take from it |
|---|---|---|
| Reel system | `ToxMon/ai-avatar-reel-system` | 8-beat script format, 7/10 scoring gate, approval gate rules |
| UGC roadmap | `ToxMon/ugc-expert` | 30-day content calendar, posting cadence, QA checklist (Ideabrowser idea 8179 rubric) |
| Media factory course | `ToxMon/production-ai-agents-for-media-generation` (fork of DataTalksClub) | Module 1 (GPU jobs/endpoints, cost), Module 2 (agent loop, GPU tools over MCP, planner/generator/reviewer), Module 3 (fan-out, spot, cost per asset), Module 4 (evals, tracing, SLOs). **This pipeline doubles as the capstone — attempt 1 is due Jan 15, 2027** |
| Media director | `ToxMon/media-director-skill` | Skill file driving generation quality/taste |
| Agent briefs | `ToxMon/ai-orchestrator` | Background-agent brief pattern; this file lives there too |
| Assets today | Google Drive folder `10o0zavTZN6_5t0vdFX_o5W4LzIpvUytt` + Google Flow project `37ebcf35-8904-46f1-9893-a1072633397a` | Day-2 chunks 1-3 already rendered and QA'd |

## 3. Compute map (the load-bearing decision)

Different clouds do different jobs. Do not mix them.

- **VPS = control plane AND Akash/Nebius operator.** Orchestrator, job queue, cron, FFmpeg/Remotion assembly, judge loop, state (SQLite is enough), cost ledger. pi and AdaL run here; Tolu drives them from his phone via Termius. The VPS also runs the Akash CLI with Tolu's wallet imported, so every Akash deploy, lease and teardown happens from the VPS — same for the Nebius SDK/API with Tolu's existing credits.
- **boat.dev = CPU agent sandboxes only. Its own docs say there is no GPU on any size.** Use it (optional) as burst sandboxes for coding/research agents — never as the media GPU layer. EU-only regions; fine for orchestration work.
- **Nebius = primary burst GPU (Tolu's credits; spend them first).** Endpoints/Jobs per course Module 1 — the course is Nebius-sponsored, so its material maps 1:1. Use credits before paying Akash or beam.
- **beam.cloud = burst GPU fallback.** Serverless, pay-per-second, fast cold start. Takes over when Nebius credits run dry or a burst needs a different model. Trial credit on signup.
- **Akash = sustained GPU.** SDL deployment of a long-running worker (e.g. ComfyUI/Wan image+video, faster-whisper for QA transcription). Cheapest for daily volume; Tolu funds the wallet once. Deploys come from the VPS (see above). He already has `ToxMon/akash-*` repos for reference.
- **Google Flow = premium avatar video.** Browser-bound (Google account + credits), proven to need a human-supervised agent; it stays driven by Fo on Wajo, not automated from the VPS. The pipeline treats Flow as an external tool: a stage can emit "request hero shot" to the daily pack and Fo renders it.

## 4. Pipeline spec

One stage, one default tool, one alternate. Exact repo slugs from the Dec 31 post (x.com/RoundtableSpace/status/2138519269994606893) — pull them from the post when cloning.

- **S0 Idea research.** Default: Rea Video (reverse-engineers a viral reference shot by shot). Alternate: Popost (paste a viral post, remake it). Output: shot sheet + hook.
- **S1 Script.** 8-beat format from `ai-avatar-reel-system`, written by the VPS LLM. Output: `script.yaml` (beats, VO lines, b-roll notes).
- **S2 Generate.**
  - Visual: Akash worker (ComfyUI/Wan) as default; beam function for bursts. Character consistency via the Me avatar reference images.
  - Voice: Voicebox (local on VPS GPU or beam) for VO; ACE-Step for music beds.
  - Premium avatar shots: routed to Fo/Flow (see §3).
- **S3 Assemble.** FFmpeg (9:16 master). Remotion when a channel wants template-driven variants (16:9 cutdowns, carousels).
- **S4 QA gate.** The 7/10 scoring gate from `ai-avatar-reel-system`, implemented as a multimodal judge per course Module 4: separate judge passes for face/identity match, hook strength, audio sync, caption correctness. Score < 7 → regenerate the failed beat, max 2 loops, then human review.
- **S5 Publish queue.** Nothing posts automatically. Assets land in a `publish-queue/` folder + a notification; Tolu (or Fo) approves and posts. **Approval gate before posting is a hard rule.**

## 5. AI/FDE layer (core, not bolted-on)

- Job ledger: every generation call logged with stage, tool, GPU seconds, cost, outcome (SQLite).
- Cost-per-asset computed per run and surfaced in the daily pack.
- Tracing on the agent loop (the course repo's Module 4 tooling).
- Evals: the judge IS the eval; keep prompts + scores in the ledger so regressions are visible.
- Spot-interruption design on Akash/beam bursts: checkpoint + retry per course Module 3.

## 6. Proposed repo layout

```
media-factory/
  orchestrator/      # queue, agent loop, scheduler
  workers/           # Akash SDL files + beam function defs
  tools/             # MCP wrappers for GPU models, voice, music
  channels/          # tirage.yaml, personal.yaml, ...
  evals/             # judge prompts, scoring rubric, examples
  docs/              # runbook, cost model
```

## 7. Phone control plane

Tolu's existing loop stays: Termius → VPS → pi/AdaL. **Everything Akash and Nebius is now the VPS's job too**: Akash CLI + wallet import (P0), SDL files in `workers/`, deploy/lease/teardown, Nebius endpoints and credit-burn tracking. Add a thin Telegram bot (status, approve, trigger, cost) only if it earns its keep. Fo on Wajo keeps: Flow rendering, daily 9am pack, QA transcription checks — and hands day-2+ asset generation over to the VPS pipeline as soon as P1 passes.

## 8. Phased plan with acceptance criteria

- **P0 · Day 0:** Tolu's side (~30 min): fund Akash wallet; create beam account; put keys (LLM API, beam token, Nebius API key, Akash mnemonic, image-model endpoint) in `/etc/media-factory.env` (never in git). VPS side: install the Akash CLI and import the wallet from the env mnemonic (nodes: `rpc.akashnet.io`; verify balance + key with `provider-services keys list`), install the Nebius SDK, and confirm the credit balance before the first deploy.
- **P1 · Day 1-2 (vertical slice):** one Tirage reel end to end: brief in → script → 3 generated shots on GPU → VO → FFmpeg cut → judge score ≥ 7 → file in `publish-queue/`. Zero spend before the approval gate. Acceptance: a real MP4 Tolu would post.
- **P2 · Week 1:** daily 9am cron; Akash ComfyUI worker deployed via SDL **from the VPS**; Nebius endpoints tried first for bursts while credits last; cost ledger tracks Akash spend and Nebius credit burn separately; judge wired to the 7/10 gate.
- **P3 · Week 2+:** fan-out per Module 3 (spot, retries, cost per asset), `channels/` configs beyond Tirage, capstone packaging for Jan 15.

## 9. Guardrails

- No credit spend and no posting without Tolu's explicit yes (existing standing rule).
- Daily GPU cost cap enforced in the orchestrator (config value; start at $2/day). Nebius credits burn against the same cap, reported as $0 cash / credits remaining.
- Secrets in env only; no keys, mnemonics or tokens in any file that could be committed.
- Do not attempt to automate Google Flow from the VPS.
