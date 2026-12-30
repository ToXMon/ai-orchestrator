# TrueRoom: web app — shared goal (both mobile builds carry this)

Date: 2026-12-30 | Origin: ideabrowser BLD-34 | Score 7.5
Stack: Next.js (static-export friendly), TypeScript, Tailwind tokens straight from the design system. Deploy target: Akash (nginx container, same pattern as ProofPitch).
Design system: `cursor-briefs/assets/truroom-design-system.md` (binding). Stitch mockups: https://stitch.google.com/projects/9678798755846992564
GTM plan: https://wajo.ai/d/89a36151-6175-422c-a1b6-6098f718e102

## What the web app is
The shared goal both mobile builds carry, in three parts:

1. **The pipeline POC** (browser): upload 1–4 room photos (or a panorama), on-browser mask preview (client-side segmentation approximate is fine here), select a style vocabulary, run the Surplus restyle + critic agent server-side (single Next.js route handler proxying Surplus, key server-side only), render the proof view with provenance chips + before/after + studio critique. Same gate order as mobile: style classifier → Layer-4 rubric judge → surfacing. Shell-preservation SSIM gate enforced server-side.
2. **The waitlist landing**: editorial cover in the design system, the claim ("the shell stays yours"), a one-field email form (Supabase free tier), and the offer line: first 100 emails get their own room walked in 3D, free (Mundus v2 promise, delivered before v2 ships publicly).
3. **The demo page**: embeds the four GTM clips (brother-in-law living room ×2, Tolu's living room + kitchen) with 15s X cut + 45s vertical variants linked, plus the anchor-reply plan for the quinton thread when v1 is installable.

## Design critic + evals (same spine as mobile)
- Critic agent on Surplus gpt-oss-120b (<1¢/critique): five CDJ pattern rules (tie that binds; contrast but don't compete; build in breaks; eye to rove; fearless but judicious), lighting taxonomy (ambient/task/accent, Kelvin, cardinal daylight, paint last), six-style vocab, investment-piece checks, teaching voice.
- Layer-4 rubric judge: golden-set pytest, preregistered checks (architecture preserved, tie-that-binds present, pattern scale varies, warm/cool matches mood), judge on a different model family than the generator. Fails never surface.

## Data model (shared with mobile)
Same Supabase tables: rooms, captures (originals verbatim; 1–4 photos + optional panorama per room, Mundus's exact input, stored from day one), edits, renders (model, version, cost, critique_id), critiques, waitlist. Originals immutable, pre/post stored.

## 3D-ready clause (Mundus v2 flag)
`truroom_3d` feature flag stub in the web app too. The demo page's walkthrough clips are rendered ahead of v2 from the same photo sets the pipeline already stores. No 3D runtime in v1.

## GTM integration
Waitlist target 500–1,000 emails by v1 ship; soft X launch Jan 4–7; every proof card render on web is shareable content (the proven "same ugly room, six apps" format). The web app is also the UGC factory for the clips: run the four real rooms through the pipeline and export the before/after strips.

## Acceptance criteria
- [ ] [AI spec ship-blockers] every agent has a prompt brief + filled scorecard; golden set ≥25 labeled rooms pre-launch; CI eval gate red blocks deploy; nightly JSONL export running.
- [ ] Upload → restyled proof view works end-to-end with Surplus teacher-tier edit models; key never client-side.
- [ ] SSIM shell gate enforced server-side; failures return the original + explanation.
- [ ] Critique card renders on every success; cost logged per render.
- [ ] Waitlist form writes to Supabase and returns the offer line.
- [ ] Demo page embeds the four clips with both cut variants.
- [ ] Static export builds clean; Akash deploy runs behind one nginx container on the free-tier budget.

## Out of scope (v1)
Auth beyond anonymous, payments/contractor seats, 3D runtime, conversational agent, UCP shop-the-look checkout.


## Evals, dataset curation, and the distill runway (v1)

Binding spec: `cursor-briefs/assets/truroom-ai-spec.md` (full detail there — this brief implements it server-side). Agent contracts (intent parser, style classifier, critic, rubric judge) each ship with a prompt brief + filled pilot scorecard; background agents: nightly dataset curator, golden-set triage, CI eval runner. Ship-blockers live in that spec's section 6 and count in the acceptance criteria below.

The teacher phase IS the dataset phase. V1's expensive renders buy the v2 model's training data; nothing about that is deferred.

- **Teacher-as-data**: every restyle call logs a training triple to the render table: edit intent text, mask ref, style vocab, input photo, teacher model id + params, output render, critic verdict + reasoning, five rubric scores, SSIM outside mask, human action (kept / tossed / re-run). Exportable as JSONL for the v2 fine-tune.
- **Golden set**: 25-50 real rooms (owner's living room, kitchen, brother-in-law's two, plus consented others), human-labeled for shell integrity and style accuracy. The pytest gate runs this set on every pipeline or model change before anything ships.
- **Rubric stays the spine, not SFT fuel**: the five preregistered checks gate surfacing; the judge runs on a different model family than the generator. Train v2 only on paired image data from accepted renders; critic prose is evaluation signal, not training data.
- **Distill trigger**: at >=500 human-accepted teacher renders, start the v2 student run (Flux Edit class, ~$0.02/render) on the logged triples, gated by the same golden set. Until then the ~$0.10/user/mo subsidy is the cost of buying the dataset, already in the GTM budget.
## Money note
Host $0 on Akash free budget; Surplus subsidy ≈ $0.10/user/mo at 3 renders/day; already in the GTM plan.
