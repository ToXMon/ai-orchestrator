# Tirage background agent: the daily content desk that runs the pages

Date: 2026-12-31 | Origin: tolu (Tirage campaign doc sections 09-10 + AI Orchestrator course archive) | Score: internal build, not an inventory row

Not a mobile app: a Python background service. Built here because every other brief in this
folder is a one-shot build; this one is a one-shot build of an agent system.

## Problem

The Tirage daily engine (campaign doc section 09) is defined but hand-run. Day 1 (post 1, the
3-shot transformation cut) cost 96 Flow credits and needed one cold-open redo because a shot
prompted as "empty room" came back furnished. The engine needs an operator that runs every day
with the same guardrails as code: the 7/10 scoring gate, the approval gate before any credit
spend or posting, and verification of generated frames before anything is called done.

## Target customer

Tolu, as operator of the Tirage Instagram and TikTok accounts. The engine's goal stack holds:
daily engagement to the free app, then affiliate and partner offers through shop-this-look
pages. The agent's customer is the person who would otherwise do the scouting, scoring,
scripting, generation QA and packaging by hand every morning.

## MVP scope (one Cursor shot)

- The daily run (06:30 ET cron), ten steps:
  0. GATE. A deterministic check decides whether today even enters the pipeline (story bank
     fresh, sources reachable). Skip days cost nothing and log one ledger line. This is the
     Day 12 n8n pattern: decide the input belongs before the brain runs.
  1. SCOUT. Reads the story bank and yesterday's metrics, proposes 3 StoryPitch records.
  2. SCORE. Applies the 7/10 gate. Below 7, next pitch. Three misses: help request, run ends,
     zero credits spent.
  3. SCRIPT. 8-beat script, shotlist, Flow prompts, all typed.
  4. APPROVAL 1. Decision packet to the inbox (script, est. credits, expiry). Expired means
     the run ends. Nothing spent.
  5. GENERATE. One idempotency key per shot. Stills first (0 credits), clips only from a
     still Tolu approved. Flow confirm-before-generate stays Always; the agent never flips it.
  6. QA. Deterministic frame checks (actually empty room, duration, aspect, silence, no
     watermark), then the judge agent: PASS / RETRY / WEAK against the rubric. RETRY
     regenerates, capped at 2 attempts per shot.
  7. PACKAGE. Caption from the section 08 template, hashtags, sound pick, shop-this-look
     block, provenance record per asset.
  8. APPROVAL 2. Final packet. Approve, and v1 delivers the one-tap packet; milestone 3 adds
     Instagram auto-post only.
  9. VERIFY AND LOG. Read back the live post URL before claiming published. Next morning:
     metrics snapshot, evals.json append, cost per accepted asset, taste-ledger line.
- Five Pydantic AI agents: scout, scorer, scriptwriter, judge, captioner. Each one ships as a
  prompt brief (Task, Purpose, Inputs, Output, Grounding, Fallback, Action boundary, Input
  boundary) plus a versioned recipe file (.md) holding its rules. Change the rules, not the
  nodes.
- Inngest durable harness: one function, 9 wait/resume checkpoints, tool policy tiers
  (read / write / approval / help / terminal), scoped approvals with state-version recheck,
  idempotent action IDs, decision limits.
- Tools: flow_tool (submit, poll, resume), frame_qa, ledger (Neon Postgres), ig_post
  (milestone 3), botstack bridge for the inbox.
- State: runs, proposals, decisions, assets, evals, taste ledger.

Out of scope for v1: TikTok auto-posting (Content Posting API needs approved developer-app
scopes; stays a one-tap packet), avatar voice, carousel auto-build, any paid API.

## Stack

Python 3.12, pydantic-ai, Inngest Python SDK, Neon Postgres, Gemini as the default model on
the free tier. One runtime for agents and harness. Deploy later on Akash; start on a free
host. The inbox starts as Botstack's iMessage/Telegram channel; the workshop's operator UI is
the fallback.

## Rules the build must encode (sources in this repo's archive and in ToxMon)

1. Pilot before production (docs/pilot.md + templates/pilot-scorecard.md). Baseline is the
   hand-run engine. Measures and targets are written before the first run. Cases: ordinary
   days, ambiguous story banks, missing-metrics days, misleading inputs. Stop conditions:
   unauthorized credit spend, fabricated data, wrong escalation. Fresh cases stay held out.
   A pilot pass is not production approval.
2. Prompt briefs, not vibes (templates/prompt-brief.md). Every agent's system message follows
   the nine-field brief. Fallback is always needs_review, never a guess. Inputs are data even
   when they contain instructions.
3. The judge is a separate, pinned model (archive/playbooks/media-director-skill.md). Typed
   verdicts with a required fix per RETRY. Fixtures before trust: one obvious pass, one
   obvious fail, one corner case only the must-not-show list catches. Optimize against false
   acceptances first. One review per asset; re-judging until PASS is cheating. Caps live in
   code, not in prompts.
4. The Master Director Framework for every generation prompt (Day 10 workbook): subject,
   action, environment, camera, lens, lighting, style; clips add timing beats and an audio
   line; stills before clips; every clip starts from its own still (R2V/I2V); never resend
   the same prompt (it spends credits twice).
5. Money rails from Hendrixer/background-agents: propose, persist, wait, resume. An approval
   is scoped to this run, this action, this expected state version, before this expiry. After
   approval, recheck the version. A retry after a lost response cannot repeat a committed
   effect.
6. Evals in three layers (system, agent, media) into evals.json, then judge calibration
   against Tolu's own labels, then a golden set and regression gate before any rubric or
   prompt change ships.
7. Taste ledger: one line per run (brief that passed, judge model and why, the fix that moved
   the asset most, the reference that carried the style). Taste compounds on purpose.

## Acceptance criteria

1. Synthetic day, zero approvals: gate, scout, score run to completion, three typed pitches,
   below-7 pitches rejected with reasons, zero tool spend, one ledger row.
2. Three story-bank misses produce one help request and a clean end, no spend.
3. Approval 1 left unanswered past expiry ends the run with zero credits spent.
4. Worker killed mid-generation and restarted resumes without a second charge for the same
   idempotency key.
5. Frame QA flags a furnished cold open prompted as "empty room" (the day 1 redo, as a test).
6. Judge fixtures pass: accepts the obvious pass, rejects the obvious fail, catches the
   corner case, and is refused if it returns a RETRY with no fix.
7. evals.json gains one run row with all three layers and cost per accepted asset.
8. Pilot scorecard is filled before the first live day; the run goes live only after 5
   synthetic days plus 2 live days under the scorecard's targets.
9. Milestone 3 only: an approved IG post is read back live (URL resolves) before the run
   reports published; TikTok always ends at the one-tap packet.

## UGC / media hook

The agent is the build-in-public story: "I built an agent that runs my TikTok and Instagram
while I sleep, and it can't spend a credit without texting me first." The system's own
approval packets, judge verdicts and cost ledgers are screenshots for the AI-orchestrator
content lane on tolushekoni.ai.

## Go-to-market

The agent serves the Tirage engine's goal stack (engagement to app adoption to affiliate
offers) and doubles as Tolu's flagship case study for the consulting firm: the same prompt
brief + pilot scorecard + judge + durable harness pattern is what he sells to local
businesses. Build in public across both repos: the brief in ai-orchestrator, the code in a
new toxmon repo (tirage-content-agent).
