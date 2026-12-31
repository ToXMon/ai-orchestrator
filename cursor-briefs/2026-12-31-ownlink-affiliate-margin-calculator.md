# BLD 36 - OwnLink: affiliate-to-own-product margin calculator for creators
**Date:** 2026-12-31 | **Origin:** ideabrowser (idea 8515, saved) | **Score:** 7.0
**Type:** mobile-first web (PWA) + later native | **Status:** Idea
**Ideabrowser project:** ownlink-affiliate-to-own-product-margin-calculator-for-creat-qsggfy

## Problem
Idea 8515 (Supplant): affiliate creators don't know when they've outgrown a link. They promote someone else's product for a $8-30 commission per sale while a same-audience own product could earn 10-50x per sale, but they can't see the crossover point because the data lives in three dashboards (Amazon Associates, ShareASale/Impact, their content analytics).

## Wedge
Connect affiliate networks, rank every promoted product by estimated monthly sales x commission, then compute the OWN-PRODUCT upside: for the top 3 products, what a $29-49 own digital product in the same niche would earn at their click volume, with the break-even timeline. The answer to "should I launch something" becomes a number with a date.

## Build shape
- OAuth to Amazon Associates reports (CSV upload fallback for networks without APIs), normalize clicks/earnings per product.
- Estimator: click-through volume x niche conversion bands (editable) x price point -> monthly revenue scenarios for own product vs affiliate commission.
- Launch-planning tab ($100/mo tier): margin analysis incl. ad spend and creator's own CPM.
- Ship mobile-first PWA first (matches the firtman/agentic-mobile lessons: no App Store gate before traction), native later only if social analytics justify store accounts.

## AI/FDE layer (CORE)
- LLM writes only the narrative readout ("your top earner is X at $212/mo; an own product at your click volume pencils to ~$1,900/mo by month 4"); every number comes from the SQL model, never the model.
- Evals: fixture dashboards with known answers; estimator accuracy gate = within 15% of hand-computed scenarios on the golden fixtures; CSV parser golden set incl. ugly exports.
- Abstain rule: networks that don't expose per-product earnings show "upload your CSV", never an invented estimate.

## Money
$30/mo (rankings) / $100/mo (full margin + launch plan). Solo distribution: Tolu IS the first user - the daily content engine (section 09 of the brief doc) makes affiliate offers the target monetization, so OwnLink doubles as dogfood and proof-of-work content for his channels.

## Risks
- Amazon Associates API access is gated; CSV-upload path must be the default, not a fallback afterthought.
- Consumer willingness-to-pay is the weak leg (score 7 not 8): creators pay for tools that MAKE money visible; gate the build on a 200-creator waitlist like Hauskeep's gate.
