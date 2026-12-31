# Source audit: everything swept for the media-factory brief (v5)

Date: Dec 31, 2026. This is the accounting Tolu asked for: every repo considered, from the X post, from his own repos, and from his stars, with a verdict each. Nothing silently dropped.

## 1. The X post: all 20 repos, verdicts in the brief

All 20 are in §5 of the brief with one pick per stage and parked-with-reason rows. Verdicts: 12 folded as stage defaults/options (rea-video, popost, claude-animation-skills, shorts-studio-skills, papercraft, line-art-animation, cinecode, explainer-video, cpp-3d-styles, manim, mcp-for-blender, three.js), ComfyUI as the volume worker, hyperframes as the scene-iteration evaluation, remotion for variants, voicebox as default VO, ACE-Music for beds, scarlet for retake-cutting, neonclipping as the F6 lane, FFmpeg as assembly. Every one has a role line; none was skipped.

## 2. His own repos: 173 total

### Read and folded (19)

| Repo | Folded as |
|---|---|
| `ToxMon/akash-deploy-skill` | operating manual: akt/wallet/leases, akash-media, akash-llm-serve, content-belt, akash-drama (§2b) |
| `ToxMon/build-log-dec-2026` | F2 mine + judge fixtures + cost ledger opening balance (§5,§6) |
| `ToxMon/ai-avatar-reel-system` | F1 production system (§5) |
| `ToxMon/media-director-skill` | judge/taste layer, every family (§5) |
| `ToxMon/production-ai-agents-for-media-generation` | mediafactory contracts + capstone (§5) |
| `ToxMon/ugc-expert` | roadmap+craft+distribution, judge rubric source (§5) |
| `ToxMon/anti-ai-slop` | script quality gate (§5) |
| `ToxMon/voice-lab` | voice identity + brand voice (§5) |
| `ToxMon/ai-marketing` | marketing/storytelling brain (§5) |
| `ToxMon/ai-orchestrator` | agent training corpus + archive (§5) |
| `ToxMon/Local-ai-private-bot-` | approval inbox, ask-then-deploy pattern (§5) |
| `ToxMon/akash-unsloth-finetune` | H200 Unsloth QLoRA job shape (§2b) |
| `ToxMon/akashlocalllm` | vLLM predecessor of akash-llm-serve (§2b) |
| `ToxMon/awesome-akash` | SDL examples library (§2b) |
| `ToxMon/akash-insider` | observability patterns only (§2b) |
| `ToxMon/akash_community` | empty, noted (§2b) |
| `ToxMon/agents-from-scratch` | interview-judge-lessons method -> writer/judge agent design (§7) |
| `ToxMon/my-pi-setup` | pi harness setup reference for P0 (§9) |
| `ToxMon/skillguard` | security scan gate for any third-party skill the pipeline adopts (§10) |

### Read, judged, parked (with reasons)

- `euphoria-mirror` — not a media resource (v3 noted, excluded)
- `strand-rust-coder-akash-deploy` — Akash-deploy coding assistant, not media; superseded by akash-deploy-skill
- `FlueAkash` — older Akash deploy experiment, superseded by akash-deploy-skill
- `biodecision-akash` — clinical-decision scoring experiment, different lane
- `agent-zero / agent-zero-launch / 3clyp50-star (agent0ai/a0lite)` — agent harness alternatives; VPS runs pi + Akash agent, not Agent Zero
- `forge / forge-agent / harness-engineering / sentient / soulbound / space-agent` — agent/harness experiments, not in this pipeline
- `avatar-arena / dont-click-that / Devvit-hack-inspo / anti-bullying-game-mvp` — games/apps, separate lanes
- `production-rag / production-ai-agents-for-media-generation companion repos` — course-side, only mediafactory is folded
- `pharma-opex-ai-linkedin-kit` — F2-adjacent asset (carousel/video kit) but campaign-specific, parked
- `halo` — LLM training framework, overkill for this pipeline

### Swept by name/description, out of pipeline scope

These were swept and classified but not deep-read: they are other lanes (web3/games, PMP/databricks studies, career kits, one-off client apps). Full list in the appendix with categories; if any should be in the pipeline, say which.

**3d/design (1):** `tolu-cowork-web`

**agents/skills (33):** `adal-bootcamp-2`, `agent-from-scratch_TAS`, `agent-workflows`, `agentbond`, `agentrust`, `agenttrust`, `agentzero-launch`, `ai-era-job-kit`, `attest-eval-gym`, `autoresearch`, `chainpilot`, `chatbot`, `coding-setup`, `condor`, `decomp.wtf`, `docforge-agent`, `fine-tuning-fieldguide`, `firstmate`, `fitagent`, `gemini-charm-esp32-eink`, `guildpost`, `local-llm-lab`, `nebula-starter_TAS`, `parkinsons-dry-lab`, `pmp-content-agent`, `rise-of-data-engineer-databricks`, `robinhood-eliza-agent`, `solana-rust-dev-companion`, `swigpay-complete`, `tolu`, `tolu-cowork`, `trustclaw`, `vouch`

**crypto/web3 (11):** `amm-homework`, `bounded-payments`, `catecoin-scanner`, `crypto-edge-watch`, `cryptoball`, `flashloan-base`, `free-glassnode`, `penn-conf-companion`, `remittance-stablecoin`, `spl-nft-q326`, `web3-portfolio`

**evals/safety (4):** `audithawk`, `ironclaw`, `percolator-cli-audit`, `percolator-stake-audit`

**finance (5):** `buidl-portfolio`, `finance_case_studies`, `jev-trader`, `portfolio-T3-stack`, `tolu-portfolio`

**infra/llm (8):** `arbitrage-platform`, `city-dashboard`, `gemma-llamaedge`, `messy-books-ai-lab`, `percolator-launch-audit`, `receipt-run`, `solana-bootcamp`, `taskflow-saas`

**job/career (2):** `career-pivot`, `interview-prep-kit`

**marketing/ugc (2):** `Juneteenth_Social`, `signal30`

**other (66):** `AI-generalist`, `Accountability-app`, `Babyapp`, `Calendar`, `DOT`, `DOT_Final`, `FE`, `FL`, `KryptoKidsAPI`, `ML_Zero2Hero`, `PCHS`, `PWA_Immigration`, `Personal-Website-Buidl`, `Private_NotebookLM`, `Resolution-Autopilot`, `Rust_Wasm_Editor`, `Test`, `Tier`, `Tier_Pulse`, `ToXMon`, `Todo`, `Trust`, `US_Citizenship_App`, `Voting_Dapp`, `backerzero-strk20`, `bridge-swift`, `browsrgemma`, `camp-buidl-starter-2025`, `chat-demo`, `data-engineer-handbook-Tolu`, `databricks-lakebase-app-day-3-Tolu`, `escrow-q3-26`, `gauntlet-demo`, `gumroad`, `gumroad-cli`, `intentjournal`, `java-tron`, `llamaedge-chat`, `memevault`, `mytodo`, `neurodatasets`, `parkinsons-discovery`, `particle-life-pyscript`, `petvision-mvp-product`, `phone-free-night`, `pixel-perfect-submission`, `pmp-prep-setup`, `pre-req-vault-tolu-task1`, `primer-bullynothubv1`, `quickchops`, `register`, `rural-practice-monitoring-review`, `shipfeed`, `shop-counter`, `sipoc-template-transfer`, `snow_2`, `software-factory`, `stacksgenie`, `taxfile`, `tino-trucking`, `todoos`, `trial-scout`, `truroom-web`, `vc`, `vibepost`, `yt-downloader`

**video/media (5):** `open-design`, `phi-3-mini-4k-llamaedge`, `quick_chops`, `system-design-skills`, `trust-watch`

## 3. His stars: 650 swept

### Wired into the brief (29)

| Star | Role |
|---|---|
| `kunchenguid/reav` | S0 second lens: reverse-engineers any video (hook, pacing, edit, camera, look, text) beside rea-video |
| `TubeLabHQ/youtube-research-skills` | onboarding + weekly scouts: outlier videos, niche finding, competitor validation |
| `ericosiu/ai-marketing-skills` | F2/F6 hooks and angles library |
| `boringmarketer/boring-marketing-skills` | marketing skills, same lane as ai-marketing |
| `0xSero/storyboard-to-video-system` | F3/F5 planning: storyboard-to-video system (tool use only, not identity) |
| `anomalyco/bloodshot` | F3 candidate: code-first film studio |
| `anomalyco/baku` | F4/3D lane: agent-first headless Blender (CLI+MCP) |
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
| `Workday/seal` | eval platform reference (Scoring, Evaluation, Analysis of LLM apps) |
| `rasbt/local-coding-agent-evals` | evals for local coding agents (the VPS builders) |
| `slavingia/mote` | agent-desk pattern reference: soul+memory+skills, token-frugal |
| `milesdeutscher/3-skills-2027` | decision-calibration skills so agents stop re-asking (approval-gate tuning) |
| `heydamir/unslop` | design layer: turns vibecoded UI into designed UI |
| `Lightricks/LTX-Desktop` | LTX desktop client — LTX is the proven video model |
| `sybil-solutions/canvi` | canvas for a tailnet: agents publish, people edit |
| `tonychang04/bloodbox` | sandbox option: Firecracker microVM sandboxes for agents |
| `Hendrixer/background-agents` | backbone source (Inngest+Neon), already wired §6b |
| `ComposioHQ/botstack` | already wired via Local-ai-private-bot- (§5) |
| `sybil-solutions/skill-distill` | already wired via akash-deploy-skill eval/ (§2b) |

### Everything else, by category (appendix has every name)

- **3d/design (22)**
- **agents/skills (270)**
- **crypto/web3 (27)**
- **evals/safety (12)**
- **finance (18)**
- **infra/llm (38)**
- **job/career (9)**
- **marketing/ugc (7)**
- **video/media (91)**
- **other (156)** — generic utilities, dotfiles, misc

## 4. What this changes in the brief
Stars wired in as a new subsection of §5 (see commit history): reav + youtube-research-skills on S0/scouts, the marketing skills on F2/F6, bloodshot + the Blender/3D cluster on F3/F4, video-use + VideoRAG on F6/research, cloudroom + bloodbox + spool + pgboxdb as compute/orchestration alternatives, the eval stack on §7, unslop on the design layer, mote + 3-skills-2027 + canvi as agent-desk patterns. Nothing in the tested path changed: content-belt, akash-media, akash-llm-serve and the Inngest+Neon backbone stand.

