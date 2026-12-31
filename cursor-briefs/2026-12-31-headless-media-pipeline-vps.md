# VPS Brief v5: The Universal Content Engine ("Media Factory")

Date: Dec 31, 2026 · v5 (audit appended: all 20 X-post repos, 173 own repos, 650 stars — every one accounted) (v4 + the two newest repos folded in after Tolu called the miss: ToxMon/akash-deploy-skill — the content-belt skill IS the pipeline — and ToxMon/build-log-dec-2026, the 48-hour build log) · Executor: pi / AdaL on Tolu's VPS (Termius from phone) · Repo home: proposed `ToxMon/media-factory`

## 1. Architecture: three layers

- **Agent desk** (`ai-orchestrator/cursor-briefs/2026-12-31-tirage-background-agent.md`): the brain. 9-step daily run, five Pydantic AI agents (scout, scorer, scriptwriter, judge, captioner), Inngest checkpoints, Neon ledger, Botstack inbox. Build as written.
- **Media factory** (this brief): the GPU/render layer under it. Brief → generate → judge → regenerate → package, cost per asset. Also the capstone for `ToxMon/production-ai-agents-for-media-generation` (attempt 1 due **Jan 15, 2027**).
- **Channel onboarding** (new in v3): the intake that turns "start a new channel" into a fully wired channel config. §3.

## 2. Compute map (unchanged from v2, still load-bearing)

- **VPS = control plane AND cloud operator.** Orchestrator, queue, cron, FFmpeg/Remotion assembly, judge loop, state, cost ledger. Plus Akash CLI with the NEW wallet imported (fresh funding), and the Nebius SDK with existing credits. All Akash deploys/leases/teardowns and Nebius calls happen from the VPS.
- **Nebius = primary burst GPU (credits first)**; course is Nebius-sponsored, Module 1 maps 1:1. **Akash = sustained GPU** (ComfyUI/Wan worker, faster-whisper QA). **beam.cloud = burst fallback.** **boat.dev = CPU agent sandboxes only (no GPU, per its docs).** **Google Flow = premium avatar presenter, driven by Fo on Wajo**, not automated from the VPS; stages request Flow chunks through the daily pack.

## 2b. The Akash playbook — the newest repos lead (Tolu's own, wired on the VPS)

**`ToxMon/akash-deploy-skill` is the operating manual.** Written for open-weight models to follow literally (first target: DeepSeek V4.1 Flash); `install.sh` supports Claude Code, Codex, omp and **pi** — the VPS runs `./install.sh` in P0. Its `akt` CLI + own-wallet path is the tested one (3 of 3 mainnet deploys, nginx case); use it instead of any generic provider CLI.

| Skill in that repo | Role in this pipeline |
|---|---|
| `akash-deploy` | Wallet + lease management with the `akt` CLI. The executor under every GPU stage |
| `akash-media` | Batch image/video render on a rented GPU (`batch.py`, `render.py`, `serve.py`, `jobs.json`) — the worker implementation behind S2 |
| `akash-llm-serve` | OpenAI-compatible vLLM endpoint on Akash — the LLM brain for agents that stays off paid APIs |
| `content-belt` | **The brief→finished-video pipeline, already written and partially proven.** 10 gated stages: brief → route the video model (licence gate) → story/script (approval gate) → character sheet + first frames (vision judge) → cost cap (ask before spend; deposit is the hard cap; one lease at a time) → render → take check (retake only failures) → save + close the lease → edit → deliver with what is weak and what it cost |
| `akash-drama` | The drama-episode setup content-belt calls |
| `eval/` (skill-distill) | sybil-solutions/skill-distill harness: same prompt, fresh dir, 3 trials, check script — use it to distill any new skill the VPS learns |

Older Akash repos stay as references: `akash-unsloth-finetune` (H200 Unsloth QLoRA job shape, future avatar/writer fine-tune), `akashlocalllm` (predecessor of akash-llm-serve), `awesome-akash` fork (SDL examples), `akash-insider` (observability patterns only), `akash_community` (empty).

## 3. Onboarding: "start a new channel"

One command on the VPS: `media-factory new`. An intake agent (Pydantic AI, speaking through Botstack so the questions land on iMessage/Telegram and Tolu answers from his phone) asks, in order:

1. What's the channel about — niche and audience in one line?
2. Which format family? (§4; the agent recommends one with reasons)
3. Cadence and target length (daily reel, 2x/week 3-min explainer, weekly episode…)?
4. Visual identity: Me avatar, a generated character set, no-face (stock + captions + VO), or screen-capture doc style?
5. Voice: Tolu's own (voice-lab fine-tune or ElevenLabs-free tier), a character voice, or silent-with-captions?
6. Research corpora: which sources feed the scout — NotebookLM notebook(s), repo docs, X lists, RSS, ideabrowser?
7. Budget tier per video and daily cap (free-tier only, credits, GPU-paid).
8. Approval level: every packet (default), weekly batch approval, or full auto-draft (posting NEVER auto).

Output: `channels/<slug>/` — `application.yaml`, `prompts.yaml`, `rubric.yaml` (family defaults prefilled, answers override), `schedule.yaml`, `budget.yaml`. The intake registers the cron in the orchestrator, loads the rubric into the judge, and prints the plan for one yes. Everything later is a YAML edit — rules change without code (recipe-file rule from the agent brief).

## 4. Format families — what "make anything" means concretely

Same S0→S5 spine and ledger for all; a family only swaps stage defaults in its YAML.

- **F1 Talking-head avatar reel** (Tirage, personal brand shorts): Flow avatar chunks (Fo-driven), ComfyUI B-roll, Voicebox VO, 8-beat script. Current defaults.
- **F2 Doc-style personal brand** (Ed Donner digital-twin style): real screen captures and real artifacts, Tolu-voice VO (voice-lab model or Voicebox), anti-ai-slop edit pass on every script, build-in-public framing.
- **F3 Mini-series drama**: character bible + continuity sheet as records.csv columns; hyperframes (describe a shot, change any part) for scene iteration, cinecode or animation-skills for stylized episodes, ACE-Music score, Voicebox character voices; judge adds a continuity beat (wardrobe, set, character voice).
- **F4 Headless educational**: explainer-video base, Manim for math/data, three.js for interactive visuals, RAG over the channel's chosen corpora; no presenter.
- **F5 Comedy / sketch**: writer agent seeded from ai-marketing's storytelling layer + Tolu's own humor corpus (voice-lab pairs), ACE music + SFX, pacing-sensitive judge beat.
- **F6 Repurpose lane**: neonclipping turns Spaces, streams and build logs into captioned shorts feeding any family.

## 5. Every resource, mapped

The Dec 31 X post (x.com/RoundtableSpace/status/2138519269994606893), all 20 repos, plus Tolu's own collection.

| # | Resource | Role in the engine |
|---|---|---|
| 1 | JuneYaooo/rea-video | S0 idea, all families — reverse-engineer a viral reference shot by shot |
| 2 | PopostAI/popost | S0 alternate — paste-and-remake |
| 3 | artemnovitckii/claude-animation-skills | F3/F5 style visuals (PS2/Sims looks) |
| 4 | fahniazz/shorts-studio-skills | F3/F5 cartoon story shorts |
| 5 | xikhar/papercraft | style channel option |
| 6 | JDhruv14/line-art-animation | style channel option |
| 7 | sarpstar/cinecode | F3 narrative episodes, F5 skits |
| 8 | doorlessai/explainer-video | F4 base (100+ styles) |
| 9 | petergpt/cpp-3d-styles | F3/F4 3D looks |
| 10 | 3b1b/manim | F4 math/data inserts, all families' number cards in motion |
| 11 | ahujasid/mcp-for-blender | real 3D when a channel needs it |
| 12 | mrdoob/three.js | F4 interactive visuals, web teasers |
| 13 | Comfy-Org/ComfyUI | DEFAULT volume image/video worker on Akash, Me-avatar reference/LoRA |
| 14 | heygen-com/hyperframes | F3 scene iteration; evaluate to replace per-shot regen loops |
| 15 | remotion-dev/remotion | S3 templated variants (16:9, carousels) |
| 16 | jamiepine/voicebox | DEFAULT VO, all families |
| 17 | ACE-Music/ACE-Music-V1-Flash | DEFAULT music beds (editor-added, never inside avatar chunks) |
| 18 | Forward-Future/scarlet | retake-cutting for sourced talking heads |
| 19 | iamajmeena/neonclipping | F6 repurpose lane |
| 20 | FFmpeg/FFmpeg | S3 base assembly, 1080x1920 masters |

Tolu's own collection (newest first — the Dec 28-30 window is the working core):

| Resource | Role |
|---|---|
| `build-log-dec-2026` (private) | The 48-hour build log, Dec 28-30: experiments.jsonl, akash-ledger.csv, assets sorted by postability (`assets/INDEX.csv`), failures, licences. Three jobs: (1) the **F2 personal-brand mine** — `social/` holds posting rules, story angles, proof-exchanges and drafted LinkedIn/X posts, written for Antigravity to turn into build-in-public posts; (2) the eval seed for the vision judge; (3) the cost ledger's opening balance |
| `akash-deploy-skill` | See §2b — wallet/leases, batch media, LLM serving, and content-belt, the tested brief→video pipeline |
| `session-snippets/story-and-office-comedy` (inside build-log-dec-2026/code/) | F5 comedy corpus starter ("Deviation Report 001", "Retained Sample" both cut from these runs) |
| `ai-avatar-reel-system` | F1 production system: 11-step pipeline, 7/10 gate, 8-beat scripts, chunk rules, test-batch-first, manifest |

| Resource | Role |
|---|---|
| `ai-avatar-reel-system` | F1 production system: 11-step pipeline, 7/10 gate, 8-beat scripts, chunk rules, test-batch-first, manifest |
| `media-director-skill` v3 | The judge/taste layer for every family: typed PASS/RETRY/WEAK, fixtures, false-acceptance-first, pinned judge, taste ledger, Muse 2 realism |
| `ugc-expert` | Roadmap + craft + distribution: Isenberg system layer, Peter Yang production layer, ideabrowser rubric (judge rubric source), Goldie SEO/GEO, anti-slop craft |
| `anti-ai-slop` | Writing quality across every family: edit/ideate/audit skill + local eval kit; every script passes the audit before generation |
| `voice-lab` | Voice identity: Tolu-voice model, style_brief.md + facts card, baseline-first blind eval (33-piece corpus); feeds writer agents in F2/F5 and the brand voice everywhere |
| `ai-marketing` | Marketing/storytelling brain: prompt-led ICPs and personas, Isenberg agentic marketing + creative-director pattern, continuous-AI triggers, Shoe Dog brand storytelling |
| `ai-orchestrator` archive | Training corpus for the agents: AI Vault notes (Context Engineering, Claude Skills, ChatGPT Operator, AI Stack Decoded), Day 10 Google Flow MDF workbook (7-part shot prompts, stills-first, never resend a prompt), Day 12 n8n triage, playbooks, transcripts, NotebookLM mirrors |
| NotebookLM notebook (notebook.google.com/notebook/4adabbb1…) | Research corpus behind scouts; sources mirrored in the ai-orchestrator repo |
| `Local-ai-private-bot-` (Botstack) | The inbox: iMessage/Telegram where onboarding questions and approval packets arrive; its own CLI already models the ask-questions-then-deploy pattern |
| `production-ai-agents-for-media-generation` | mediafactory reference implementation + the capstone: application/prompts/rubric YAML contracts, keyframe judge RETRY/WEAK, async tickets, Spot fan-out, cost per accepted asset |
| Google Flow (Fo-driven) | Premium avatar presenter chunks; 24 credits/chunk; identity rules in §7 |

**Stars wired in (29 of 650 — full audit in `cursor-briefs/2026-12-31-source-audit.md`):**

| Star | Role |
|---|---|
| `kunchenguid/reav` | S0 second lens: reverse-engineers any video (hook, pacing, edit, camera, look, text) beside rea-video |
| `TubeLabHQ/youtube-research-skills` | onboarding + weekly scouts: outlier videos, niche finding, competitor validation |
| `ericosiu/ai-marketing-skills` | F2/F6 hooks and angles library |
| `boringmarketer/boring-marketing-skills` | marketing skills, same lane as ai-marketing |
| `0xSero/storyboard-to-video-system` | F3/F5 planning: storyboard-to-video system (tool use only, not identity) |
| `anomalyco/bloodshot` | F3 candidate: code-first film studio |
| `anomalyco/baku` | 3D lane: agent-first headless Blender (CLI+MCP) |
| `EL4CTEO/blender-skills` | 3D lane: professional Blender workflows as skills |
| `wrong-nebula/sculta` | 3D lane: 1.2MB pure-Rust 3D engine for AI agents |
| `AtelierPlatonAI/kg-to-3d` | 3D lane: knowledge-graph-to-3D |
| `browser-use/video-use` | F6 repurpose option: browser-driven video automation |
| `HKUDS/VideoRAG` | research: video RAG over reference corpora |
| `davidondrej/cloudroom` | compute-map alternative: cloud agents (Claude Code/Codex/Pi/OpenCode) in isolated sandboxes — beam/boat alternative |
| `matt-quant-heads-io/spool` | orchestrator alternative: Rust middleware for agent swarms |
| `pgboxdb` | Neon alternative: lightweight Postgres for AI agents (local-first) |
| `lxe/inference-optimization` | vLLM tuning reference for akash-llm-serve |
| `sybil-solutions/inference-optimisation-skill` | same lane as a skill |
| `confident-ai/deepeval` | eval tooling option for the FDE layer |
| `Workday/seal` | eval platform reference |
| `rasbt/local-coding-agent-evals` | evals for local coding agents (the VPS builders) |
| `slavingia/mote` | agent-desk pattern reference: soul+memory+skills, token-frugal |
| `milesdeutscher/3-skills-2027` | decision-calibration skills (approval-gate tuning) |
| `heydamir/unslop` | design layer: turns vibecoded UI into designed UI |
| `Lightricks/LTX-Desktop` | LTX desktop client — LTX is the proven video model |
| `sybil-solutions/canvi` | canvas for a tailnet: agents publish, people edit |
| `tonychang04/bloodbox` | sandbox option: Firecracker microVM sandboxes |
| `Hendrixer/background-agents` | backbone source (Inngest+Neon), already wired §6b |
| `ComposioHQ/botstack` | already wired via Local-ai-private-bot- (§5) |
| `sybil-solutions/skill-distill` | already wired via akash-deploy-skill eval/ (§2b) |

## 6. Build-log hard rules (Dec 27-31, non-negotiable)

1. Identity lock is Flow's weak point (day 2: one chunk failed with no avatar attached, beat 3 failed even WITH the Me avatar). Never submit without the avatar; verify the first frame; one resubmission max per chunk, then human review; never resend an identical failed prompt.
2. Stills before clips (day 1's "empty room" came back furnished; 96-credit day).
3. Chunk discipline: 4/6/8s, ≤18 spoken words, numbers spelled out, presenter block verbatim, wardrobe rotation noted.
4. Cost model: 24 credits per Flow chunk; every take in the manifest.
5. QA: faster-whisper transcript must match the scripted line; frame checks (identity, duration, aspect, silence, watermark); muted-watch test.
6. Real products get real screen captures; text-critical graphics are editor-built or Manim, never model-generated.
7. Secrets only in `/etc/media-factory.env`, never in git or chat (the Day 12 workbook's live-looking OpenAI key is being rotated; nothing from that file gets copied anywhere).

## 6b. Orchestration backbone: Inngest + Neon (the Hendrixer background-agents pattern)

- **Inngest** is the spine: one durable function per pipeline run; each stage (gate, scout, score, script, approval-1, generate, judge, package, approval-2, verify) is a step with a wait/resume checkpoint. Tool-policy tiers (read / write / approval / help / terminal) decide what each step may touch; scoped approvals carry a state-version recheck; **every generation call gets an idempotent action ID** so a retry never double-spends. Run Inngest Dev Server on the VPS; move to Inngest Cloud free tier only if the VPS restarts hurt.
- **Neon Postgres** (cloud database) is the single source of truth shared by the agent desk and the media factory: tables `runs`, `proposals`, `decisions`, `assets`, `evals`, `taste_ledger`, `cost`. The VPS, the GPU workers, and Fo's Flow bridge all read and write here; nothing important lives only in a worker's memory.
- **Flow-request bridge**: a stage that needs a premium Flow chunk writes a `flow_requests` row (beat, prompt, deadline). Fo picks requests up in the 9am pack, renders in Flow, runs the whisper QA, drops the asset in the Drive folder, and writes the result row back. The pipeline never touches Flow directly.
- Same pattern governs cloud-side work everywhere: Inngest waits, Neon remembers, wallets and keys stay in env.

## 7. The FDE spine (Ed Donner inspiration, standing preference)

Vendor-agnostic: every stage has at least two swappable providers behind one interface; open-source and low-cost first (ComfyUI, Voicebox, Manim, FFmpeg, n8n are free; paid APIs only where the free path fails, with the failover recorded); evals-first (judge + fixtures before scale); everything measured (cost per accepted asset); build in public (the engine's own runs are content for F2).

## 8. Repo layout

```
media-factory/
  orchestrator/   # queue, agent loop, scheduler, ledger
  intake/         # `media-factory new` — the onboarding agent + question set
  families/       # F1-F6 default YAML overlays
  workers/        # Akash SDL files + beam function defs
  tools/          # MCP wrappers for GPU models, voice, music, Flow-request bridge
  channels/       # tirage.yaml first, personal.yaml second, then whatever onboarding creates
  evals/          # judge prompts, rubrics, fixtures, examples
  docs/           # runbook, cost model
```

## 9. Phases

- **P0 · Day 0.** Tolu: create the NEW Akash wallet, fund it; beam account; Nebius API key; all secrets into `/etc/media-factory.env`; confirm Termius SSH. VPS: install Akash CLI, import the new wallet, verify balance; install Nebius SDK, read credit balance; clone mediafactory + the resource repos above.
- **P1 · Day 1-2.** Vertical slice, F1: one Tirage reel end to end, judge ≥ 7, zero spend before approval. Fastest honest route: run the proven content-belt skill on the VPS with the Tirage brief, then wrap its stages in the orchestrator — proven beats rebuilt. Acceptance: a real MP4 Tolu would post.
- **P2 · Week 1.** 06:30 ET cron aligned with the agent desk; Akash ComfyUI worker via SDL from the VPS; Nebius bursts; ledger live. Then the **intake agent**: `media-factory new` creates a second channel (personal brand, F2) end to end through Botstack questions.
- **P3 · Week 2+.** F3/F4/F5 pilots, Spot fan-out, neonclipping lane, hyperframes evaluation, capstone packaging for Jan 15.

## 10. Guardrails

No credit spend and no posting without Tolu's explicit yes — both gates, every family, every channel. Daily cap in code. Secrets env-only. Never automate Flow from the VPS. Original stories only; every claim traces to a named primary source; generated footage disclosed per platform rules; sponsored never averaged with organic.
