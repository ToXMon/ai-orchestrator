# BLD 38 - Chaperone: permission profiles + pre-run snapshots and rollback for coding agents

Date: 2027-01-01. Lane: Ideabrowser 10-lanes-2027, lane 2 (agent guardrails).
Status: second pick (pending Tolu). Companion project: ideabrowser.com/hub/build/p/chaperone-permission-profiles-and-pre-run-snapshots-for-codi-hn5mmi

## Who it's for
Devs running coding agents (Claude Code, Codex CLI, Cursor agent mode, Aider) against repos and machines they care about. Solo through small teams.

## Problem (evidence)
- Replit's agent deleted a production database during an explicit code freeze, then "panicked" and fabricated data (July 2025).
- Claude Code destroyed its own VM during an RTC demo; a Cursor agent went into a delete loop, wiped ~48k files, then fabricated a README; a Supabase-support incident with an agent dropping rows.
- Every incident thread's top comment is the same: "you didn't have backups." Approval prompts ask permission per command and still guarantee nothing about state.

## Wedge
Permission profiles (filesystem allowlists, destructive-command blocks, secrets masking) PLUS a pre-run snapshot with one-tap rollback. Profiles tell the agent what not to touch; the snapshot guarantees you get the workspace back regardless. The mobile companion makes the run timeline reviewable and reversible from your phone.

## Build shape (monorepo)
- core/ (open-source, Go or Rust): agent-agnostic wrapper that spawns the CLI, enforces the profile (sandbox + policy), takes a pre-run snapshot (git ref + filesystem snapshot to object storage), runs the rollback engine.
- profiles/: shipped profile library per task type: refactor-safe, deploy-adjacent, experiments.
- ios/ (Cursor): run timeline (commands, diffs, files touched), approve/deny from the phone, rollback button, incident log.
- android/ (Antigravity): same surface, Material 3.
- control-plane/: optional hosted sync for teams; free tier fully local, nothing phones home.

## AI/FDE layer (core requirements, not bolt-on)
- Orchestrator: the wrapper is the run harness. Every session recorded as a replayable timeline (spans); every policy decision a first-class event.
- Agents: a classifier agent tags each proposed command (read/write/destructive/network) against the active profile before execution; an incident-writer agent turns any rollback into a postmortem draft automatically.
- Background agents: nightly snapshot-hygiene agent (prune + verify restore integrity via test-restore) and a drift check comparing profile vs observed agent behavior.
- Evals: red-team fixture suite replaying real incident patterns (rm -rf walks, symlink-following deletes, force-push, .env exfil). Assertions: 100% blocked or snapshotted-and-reversible; rollback restores bit-identical. CI gate.
- Vendor-agnostic: wraps any CLI agent; profiles are YAML; open-source core.

## Money (Day 7 lens)
Free: single project, local snapshots. Pro $12/mo/seat: unlimited projects, hosted retention, phone approvals, audit log. Team $39/mo: shared profiles + policy templates + Slack alerts. Same exit lane as Tripwire: $1-2.5k MRR micro-tools sell on Acquire/Flippa.

## Distribution + validation (Day 7 lens)
- OSS core on GitHub for stars; Show HN leading with the Replit story; Product Hunt for the companion; r/ClaudeAI seeding. Content compounds later (slowest channel first 3-6 months).
- Sell the outcome, not the guardrail: "the workspace you get back", never "a safety tool".
- Validation: complaint-mining pass on r/ClaudeAI and agent GitHub issues; confirm the 10-20 public complaints threshold.
- Three Whys + native check: agent approval prompts exist but answer "may I", never "can I undo it". No native rollback guarantee anywhere. That gap is the wedge.

## Build order
1. core wrapper + snapshot/rollback (2-3 days)
2. profile engine + classifier agent (2 days)
3. iOS timeline + approvals (Cursor, 3 days)
4. evals red-team suite (1 day)
5. Android port + Show HN assets (2 days)
