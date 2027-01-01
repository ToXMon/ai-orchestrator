# Tirage hero commercial: "Dream it. Design it. Shop it." (Jan 1, 2027)

**Ask:** 30-second hero commercial built on the ai-avatar-reel-system + Google Flow, two cast versions (Version A: Tolu's avatar as the homeowner; Version B: a separate user-generated character, "Maya"), aspirational luxury feel, TikTok + IG best practices applied.
**Status: BRIEF ONLY — no Flow credits spent. Approval gate applies.**

## 1. What good looks like (TT/IG, applied)

- **Hook wins the swipe, not the brand.** First 1.5s = the before-room + a human face + a question. "Ever wish you could see your dream home..." is rewritten to land in under 2 seconds (see VO punch-up).
- **30s is a paid-placement format, not an organic format.** We ship three cuts from one shoot: **30s hero (VO)** for paid/boost + landing page, **15s organic** (captions-only, no VO, instrumental beat only per the standing reel rule) for IG/TikTok feed, **6-9s bumper** (before/after + logo) for Stories/Reels ads and Pinterest Idea pins.
- **Captions always on, product copy only,** 2-6 word chips timed to the beat grid (existing rule), hook as large headline for the first 3s, clear of bottom UI.
- **One human, one room, many styles.** The same-room set (tirage-sameroom/) carries the transformation. A real before/after split screen at the reveal outsells any single styled frame.
- **Show the shop moment literally.** Scene 4 gets mock product hotspots with prices and a "Add to cart" chip tap — retention spikes when the payoff is visible, and it previews the affiliate funnel.
- **Aspirational not techy:** warm golden-hour grade, slow push-ins, real-estate-style verticals, no UI screenshots longer than 1.5s.
- **Loop design:** final frame matches the opening frame (before-room) so the ad loops cleanly on watch.

## 2. VO punch-up (from Tolu's script, own words)

| t | original | tightened VO (≤6s/beat) |
|---|---|---|
| 0-3 | Ever wish you could see your dream home before spending a single dollar? | **"What if you could see your dream home before you spend a dollar?"** |
| 4-8 | Simply snap a picture... | "Snap one photo of your space." |
| 9-16 | From modern luxury to cozy farmhouse... | "Then watch it become modern luxury... timeless classic." |
| 17-24 | Love what you see? Shop the products directly... | "Tap the sofa. Tap the lamp. Shop the look straight from your room." |
| 25-30 | Your space. Your style. Endless possibilities. It's free. | "Your room. Your style. Zero dollars. Download Tirage free." |

Slogans carried: "Dream it. Design it. Shop it." (end card, 3-word beat), tagline chip "your room, printed true."

## 3. Three cuts

**30s hero (VO, paid):** full script above, VO recorded via text_to_speech then mixed over the instrumental bed (music at -18dB under VO).
**15s organic (no VO):** beat-only audio per standing rule. Beats: before-room (3s) → snap (2s) → three style morphs (6s) → shop tap (2s) → split reveal + logo (2s). Captions do all the talking.
**6-9s bumper:** 0.5s before-room flash → 4s triple-morph rapid cut → 2s split + "Dream it. Design it. Shop it." + logo + "free" chip.

## 4. Cast versions

- **Version A — Tolu's avatar:** the homeowner doing the scroll/snap/tap (Me avatar chip every chunk, standing rule).
- **Version B — UGC character "Maya":** a second user-generated character (mid-30s woman, warm styling, distinct wardrobe from Tolu's avatar so the two cuts read as different people). Same room, same script, different hands/face — doubles ad variation for A/B testing on paid.

## 5. Chunk plan (Flow + Gemini, credits math)

Shared assets (both versions): 2 new same-room restyles (Modern Luxury, Timeless Classic) via Gemini image (no Flow credits) + the 3 named styles get morphs.

| # | chunk | dur | method | credits |
|---|---|---|---|---|
| C1 | before room, person scrolling phone (avatar live) | 5s | I2V Flow | 24 |
| C2 | phone POV snap mock (UI via Gemini still + push-in) | 3s | ffmpeg from Gemini still | 0 |
| C3 | morph 1: before → organic modern | 4s | I2V Flow (image pair) | 24 |
| C4 | morph 2: → modern luxury | 4s | I2V Flow | 24 |
| C5 | morph 3: → timeless classic | 4s | I2V Flow | 24 |
| C6 | shop-the-look tap + hotspot overlays | 5s | ffmpeg overlays on push-in | 0 |
| C7 | before/after split reveal + logo end card | 4s | ffmpeg composite | 0 |

- Version A: 5 Flow chunks = **120 credits**; Version B: same = **120 credits**.
- **Total ≈ 240 Flow credits + 2 Gemini restyle stills.** All downstream cuts (15s, bumper) re-cut from the same renders, zero extra spend.
- Fallback: if any morph fails the first-frame check, one resubmit per chunk is pre-authorized in the math (worst case 288).

## 6. A/B hook matrix (first 3s, from the tested hook list)

1. "What if you could see your dream home before you spend a dollar?" (VO hero)
2. "Before you spend thousands decorating your home, try this." (best TikTok hook: loss aversion + number)
3. "Stop imagining what your home could look like. See it." (command hook, captions-only cut)
4. "Your dream home is just one photo away." (bumper)

## 7. QA gates (standing rules)

- 7/10 score gate per chunk before assembly; first-frame check; never resend a failed prompt unchanged; avatar chip every chunk; captions clear of bottom UI; same-room rule (never six rooms); music instrumental-only with end credit in organic cuts.
- Delivery: raw files attached in chat, not Drive-only.

## 8. Approval ask

Greenlight = run C1-C5 Flow chunks for both versions (240 credits, worst case 288). Cuts assembled after. VO recorded and mixed on the 30s hero. Ship: 30s hero + 15s organic + bumper, raw files in chat, masters to Drive reel-assets folder.
