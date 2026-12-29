# SNIPT — one-tap PDF copier for a less-tech user (iOS + Android)

**BLD:** personal build (not from the Build inventory)
**Date:** 2026-12-29
**Stack:** React Native + Expo (TypeScript), expo-router
**Backend:** none. Fully on-device. Zero accounts, zero network calls after install.

## Who it is for and the job it does

The user is not technologically savvy. He spends a lot of time copying pieces of PDFs he receives into text messages. His old iPhone made selecting and copying easy; his new iPhone is far more sensitive, and dragging the tiny selection handles across a dense PDF is a nightmare for him. He upgraded phones and the workflow broke.

The job: receive a PDF → find the piece he needs (an address, a pickup time, a truck/equipment ID, a job number, a crew name) → get it into a text message. The app wins when grabbing any piece takes three taps or fewer and no fiddly gesture.

## Canonical test file

The sample schedule is not kept in this repository. Test against a schedule PDF with made-up data: a dense grid exported from a spreadsheet, so the text reading order is jumbled. Copy one address and one pickup time in three taps or fewer each.

## Interaction rules (the whole product)

These override everything else. The user never touches iOS-style text selection, long-press, selection handles, or two-finger gestures.

1. Everything is a tap. Minimum tap target 64pt, minimum body type 17pt, huge high-contrast labels.
2. **BOX SNIP is the hero feature.** One button opens a full-screen overlay over the rendered page; the user drags one finger to draw a rectangle around whatever he wants; on release the region is OCR'd on-device and the text lands in the grab tray. This works on every PDF, including scans and flattened exports, and it never requires precise text selection.
3. **TAP GRAB is the fast path** when the page has a clean text layer: tapping any text grabs its whole line (never just the word under the finger). Tapping the same line again extends to the whole block. Tray arrows (64pt) widen or narrow the grab by one word per tap.
4. The grab tray slides up from the bottom on any grab: the text shown at 28pt minimum, editable with an oversized keyboard caret, and ONE giant COPY button that flashes and haptic-buzzes on success. After a successful copy, offer a single "Open Messages" button (deep link to the Messages app). Nothing else.
5. History: the last 20 grabs persist locally, one tap re-copies any of them. No account, no sync.
6. Getting PDFs in must be effortless: an iOS/Android share-sheet target ("Open in SNIPT") so he can share straight from Mail or WhatsApp, plus a Files/document-picker button. Every opened PDF is remembered in Recents with a thumbnail.

## Screens (4, single stack, portrait only)

1. **Home** — app name, one giant "Add PDF" button, Recents list of previously opened PDFs as large rows with thumbnails. Nothing else on this screen.
2. **Viewer** — the rendered PDF page. Pinch zoom stays (he already knows it from Photos). Bottom bar: TAP | BOX mode toggle plus page arrows, all 64pt.
3. **Grab tray** — slides over the viewer on any grab; see rules above.
4. **History** — the last 20 grabs, largest legible rows, tap to re-copy.

## Tech notes

- Expo SDK 52+, TypeScript, expo-router, expo-document-picker, expo-sharing (share-sheet target), expo-file-system for local persistence.
- PDF rendering: react-native-pdf. For TAP GRAB text geometry prefer the platform's native text extraction (iOS: PDFKit via a thin native module; Android: PdfRenderer + on-device OCR as fallback).
- OCR for BOX SNIP: @react-native-ml-kit/text-recognition (on-device, free, no API key, works offline).
- No analytics, no ads, no backend, no permissions beyond file access. Works with airplane mode on.

## Acceptance criteria

- Home to copied address in three taps or fewer on the sample PDF, cold start, no help.
- BOX SNIP on the sample's crew-list block returns the names correctly.
- Works fully offline; no network permission prompts.
- All tap targets at least 64pt; one primary action per screen; no hidden gestures anywhere.
- One Expo codebase runs on both iOS and Android.

## Out of scope

PDF editing or annotation, cloud sync, accounts, export to anything besides the clipboard and Messages.

## Design taste

No AI slop. Feels like a native utility Apple would ship for a grandparent: plain white/paper background, one accent color, real iOS/Android platform conventions, no gradients, no dashboard chrome. Every screen answers "what do I tap?" in one glance.

## Localization and sharing (added Dec 29, from Tolu)

The user reads European Portuguese. The app ships native in European Portuguese (pt-PT), following the same pattern as the AfterHours build: every string lives in one localization file written natively in pt-PT, never pt-BR vocabulary (use "partilhar", "ecrã", "ecrã inicial"; never "compartilhar", "tela"). First testers read the copy before ship.

Dead-simple controls, hardened: no settings screen, no menus, no hidden gestures. One accent color, one primary action per screen, every button at least 64pt with a label.

Sharing is a first-class path, not an afterthought: next to COPIAR in the grab tray sits an equally large "Partilhar" button that opens the native share sheet (Mensagens, WhatsApp, Mail), so grab-to-sent is two taps total. The share-sheet inbound target ("Abrir no SNIPT") stays.

Core pt-PT strings to seed the localization file: Início, Abrir PDF, Recentes, Visualizador, Toque, Caixa, Copiar, Partilhar, Limpar, Histórico, Mensagens.

## Design reference + mock (added Dec 29, ~12:30pm ET)

Stitch mock (4 screens + design system, all copy already in pt-PT): https://stitch.google.com/projects/13893429219866030475
Project name in Stitch: "SNIPT PDF Utility App". The four screens: Início (giant Abrir PDF + Recentes rows), Visualizador (truck-schedule table with Voltar, Página 1 de 3 arrows, Toque/Caixa toggle), Caixa de captura (dashed blue selection over an address row, "Texto capturado" textarea, giant COPIAR + Partilhar + Limpar), Histórico (snippet rows with Copiar texto buttons, Hoje/Ontem labels).

Design tokens from the Stitch design system:
- Colors: primary #0A4DA2, secondary #3A4B66, surface #FBFBF9, background #FBFBF9, primary-container #E6EFFC, secondary-container #EAEFF7, surface-container #ECEEF2, outline #707785, outline-variant #D0D5DF, success #136F3A, warning #9A5B00, error #B3261E, error-container #FDECEB.
- Type: Poppins 700 (Display 34/42, Headline 24/32), Poppins 600 (Title 21/28), Lato 400 body, Red Hat Mono 500 for tabular numbers (times, truck IDs).
- The mock's Visualizador table is representative, not the real PDF: build must render the real PDF via the PDF renderer, never a rebuilt HTML table.
