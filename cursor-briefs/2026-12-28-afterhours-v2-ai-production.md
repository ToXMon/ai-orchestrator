# AfterHours v2 follow-up prompt: production-grade AI triage
*Dec 28, 2026 · companion to cursor-briefs/2026-12-28-afterhours-landlord-triage.md (BLD-31 v1) · grounded in the Ed Donner "AI FDE & Agentic AI Architect" course notebook (week/day citations inline) · paste the body below into Cursor on the v1 codebase as one follow-up shot*

---

## The prompt (paste from here)

v1 is done: a React Native/Expo app where a landlord submits a maintenance report (text + photos), one LLM call returns EMERGENCY/URGENT/DEFERRABLE with a reasoning line and a vendor-ready dispatch note, localized en/pt-PT, with a lock-screen push. Now build v2 on top of it. v2's job is not more features. v2's job is to make the ONE call trustworthy enough to bill for: production-grade AI with measurable business value and visible customer value. Work from the existing codebase; change only what this prompt names.

### 1. Structured output: reasoning before verdict
- Convert the triage call to a strict schema where the reasoning field comes BEFORE the verdict (LLMs are autoregressive; rationale-first forces evidence-through before committing). TS: zod schema { reasoning: string, severity: "EMERGENCY" | "URGENT" | "DEFERRABLE", dispatch_note: string, confidence: number } passed as json_schema on OpenRouter; keep the existing rubric text in the system prompt.
- Keep the output close to natural text (no heavy escaping gymnastics); give the model enough room to reason before committing.
- Verify the provider you pin actually supports structured outputs: some OpenRouter providers return empty or reject schemas. Test the pinned provider against the exact schema, then pin it: order, quantization, allow_fallbacks: false, require_parameters: true. (Week 1 Day 2 + Day 4)

### 2. Guardrails: break the lethal trifecta by design
The app combines private data (landlord/tenant records) with untrusted content (tenant-typed text + photos) and an external side effect (vendor dispatch). That combination is the classic failure pattern (Week 3 Day 2; Simon Willison). v2 layers defenses, none of them fancy:
- Input validation in code before any model call: text length cap, photo count/type/size caps, strip obvious injection scaffolding ("ignore previous instructions", role-play wrappers) into a flagged field rather than silently passing them.
- One cheap pre-model check pass on tenant-submitted text: a small LLM call with a strict schema that classifies the input as clean / injection-suspect. Benchmark its false-alarm rate on benign reports before you trust it; log-only mode first. (Week 3 Day 2)
- Deterministic policy layer in code, never in the prompt: quiet-hours rules, per-property vendor routing, cost thresholds, repeated-report dedupe. Exact rules and thresholds live in TypeScript, not in prompt text. (Week 2)
- Per-action autonomy matrix, in code (Week 2 Day 3 / Week 3 Day 1): triage + dispatch-note drafting = AUTOMATIC. Sending the dispatch to a vendor = APPROVAL FIRST (the landlord taps send; the note is pre-filled). Anything that charges money = PROHIBITED in v2.
- PII minimization: the context window goes to the model provider, so send the minimum (address unit + issue text + photos metadata, no lease documents, no tenant contact details) and never send anything to a free endpoint that may train on prompts. (Week 1 Day 1 / Week 3 Day 1)

### 3. Evaluation: the app earns its verdicts
- Build the triage eval set from real-world-shaped reports: seed it with the 20 scraped real reports already in the ai-orchestrator harness plus edge cases (ambiguous "water near the breaker panel", sarcasm, panic without urgency, multi-issue reports) and adversarial injection cases. Split three ways: dev set you tune against, held-out validation set the prompt improver never sees, untouched final test set. Never tune on the test set. (Week 2 Day 5)
- Three evaluation methods together: (1) labeled ground truth: you + the in-laws label each report's correct bucket; (2) LLM-as-judge with an explicit rubric, run on a different model family than the triage model; (3) human review on a sample. (Week 2 Day 1/5)
- Report precision, recall and Cohen's kappa, not accuracy: DEFERRABLE is the majority class, so raw accuracy flatters. Run each eval N>=3 (model noise) and track the noise floor before claiming improvement. (Week 2 Day 1)
- CI stays model-free: unit tests >=80% coverage with a stubbed model client (recorded fixtures), never live LLM calls in tests. (Week 1 Day 3)
- Gate: a prompt/rubric/model change ships only if held-out kappa improves beyond the noise floor without regressing another metric. Record every eval run in the repo (evals/runs/*.md).

### 4. Prompt + config versioning
- Move the system prompt, rubric, escalation rules and model IDs into versioned config files in the repo (prompts/triage.v1.yaml, etc.), referenced by the app, with a one-line changelog per version. Rollback = point at the previous file. Prompts stay in the app repo, not in a gateway. (Week 2 Day 5, Week 3 Day 2)
- Tag every policy file with provenance: source, owner, last-reviewed date. (Week 3 Day 3)

### 5. Architecture discipline: still one call
- v2 stays a single structured-output call plus deterministic code. No agent loop, no multi-agent. If lease/SLA context is ever needed, add one lookup tool (traditional RAG shape) evaluated on found-fact and query count, not an agent that decides to search. Sub-agents only if evals prove a win. (Anthropic, Week 1 Day 2, Week 2 Day 1)

### 6. Cost and latency
- Route by complexity: the pinned cheap fast model handles routine reports; ambiguous or low-confidence cases (confidence < threshold) escalate to a stronger model. Measure the crossover on your own eval set, not vibes. (Week 1 Day 2, Anthropic)
- Trim the prompt: inject only the relevant property/policy section, not the whole rulebook; cache the static system prefix; watch reasoning tokens, they are billed as output. (Week 1 Day 4)
- Hard caps: max tokens per call, max calls per report, per-landlord monthly call budget in code with a spend log line. (Week 1 Day 5 / Week 2 Day 4)

### 7. Fallbacks, retries, never-dispatch-twice
- Exponential backoff on 429/timeout; a clean gateway wrapper around the model client with a configured fallback model chain; after 2 failed attempts route to a human-escalation state IN THE APP: the landlord still gets the raw report + photos with "AI triage unavailable, use your judgment" in their language. Never fail silently. (Week 1 Day 5, Capstone Playbook)
- Idempotency on the only side effect (vendor dispatch): a triage_id key checked before send; a crash or retry can never dispatch twice. (Week 2 Day 3)

### 8. Feedback loop (this is what makes v1->v2->v3 compound)
- Log every triage locally: input digest, prompt version, model, latency, cost, verdict, confidence, and the landlord's action taken. 
- In-app "flag bad triage" (thumbs down + one-line why) on every triage card, and record every landlord override of the verdict. Attach both to the triage log.
- Weekly (manual, not scheduled): failed traces and flags become new eval rows; run the eval; if the held-out kappa improves past the noise floor, promote the new prompt version. The improvement loop starts with a trace. (Week 2 Day 1, LangChain ADLC)

### 9. Business value and customer value, made visible
- Cost-of-mistakes matrix, agreed with yourself and written down: missing an EMERGENCY (water pouring at 2am) costs property damage + tenant trust (price it high); over-escalating a DEFERRABLE costs one unnecessary vendor call (~$50-100); missing an URGENT costs a day of delay. Optimize the triage rubric for total business cost, not raw accuracy: the rubric should lean toward over-escalating when uncertain about EMERGENCY vs URGENT, and never sit on a possible EMERGENCY. (Week 2 Day 1, UnderCover method)
- Deterministic success criteria, code-computed and displayed: triage accuracy vs landlord verdict, straight-through rate (report -> note without landlord edit), median seconds from report to verdict, monthly AI cost per property. 
- Trust in the UI (customer value): every triage card already shows the reasoning line; v2 adds "why" traceability: which policy/rule fired (quiet hours, repeated report, water+electrical proximity) and the confidence. The landlord sees the system's judgment, not a black box. (Week 2 Day 1, Capstone Playbook)
- The customer-value story for the $19 pitch: tenant gets an instant acknowledgment + expected response time in their language (pt-PT/en) the moment they report; the landlord wakes up to a verdict + ready-to-send note instead of a 2am call. Say it in the app's own onboarding copy.

### Acceptance criteria (v2 done when)
1. Triage call runs on the pinned provider with strict zod schema, rationale before verdict, and a fixture-based test proving the parse.
2. Prompt/rubric/model IDs live in versioned config files with changelog; a one-line rollback path documented in the README.
3. Eval harness runs the 3-way split with >=3 repeats and prints accuracy, precision, recall, kappa and the noise floor; a run report is committed.
4. Injection-suspect input either gets flagged or is logged as log-only; quiet-hours/cost/routing rules are code, provably not prompt text.
5. Autonomy matrix enforced: triage automatic, dispatch approval-first with pre-filled note, no charging path.
6. Failure path: 2 failed model attempts -> app shows the localized fallback state with raw report + photos; dispatch is idempotent by triage_id.
7. Every triage card has flag-bad-triage; overrides and flags persist to the local log; the log schema is documented.
8. Success-criteria panel shows accuracy, straight-through rate, median latency, monthly cost; numbers update from the local log.
9. The rubric encodes the cost-of-mistakes lean (uncertain EMERGENCY/URGENT -> escalate; never defer a possible emergency), justified in a comment citing the matrix.
10. No PII beyond the minimum leaves the device; the README states what is sent to the provider.

*Course grounding for this prompt: Ed Donner "AI FDE & Agentic AI Architect" (weeks 1-3 + capstone), Anthropic "Building effective AI agents", LangChain "The Agent Development Lifecycle", Simon Willison's lethal trifecta, Harness engineering (OpenAI) — as compiled in the NotebookLM notebook "AI FDE & Agentic AI Architect — Ed Donner Course & Capstone".*
