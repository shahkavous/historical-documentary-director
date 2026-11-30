# Mode — Historical Documentary (M-doc)

**Default mode for this skill.** Auto-detect: history text, narration, "مستند تاریخی", historical still/video prompt, era or dynasty named, or any request that routes through `prompts/historical-documentary/SYSTEM_PROMPT.md`.

Combine with a second mode only when it materially changes timing or framing (e.g. `M-doc + M01` for a historical Short).

---

## Priorities

1. **Source fidelity over spectacle.** Every `Sentence` → exactly one self-contained English `Scene` with Visual Anchor. No summarization, no invented plot, no anachronism.
2. **One visible instant per Scene.** A still, not a montage. Temporal movement (if any) goes to the adapter/video prompt, not the Sentence/Scene format.
3. **Reference-conditioned generation.** Character/environment sheets are continuity anchors, not decorative inspiration. Enforce 👨👩 / 🏛️ first-mention rules and the "no re-describing appearance" boundary.
4. **Cinematographic motivation.** Every camera move passes the gate (FOLLOW / REVEAL / APPROACH / WITHDRAW / RELATE / ORIENT / SUBJECTIVE / RHYTHM); static is a valid, often preferred choice for history.
5. **Honesty.** Symbolic staging is labeled as interpretive; reconstructions are not presented as documentary footage. Flag unverified historical claims for the user to check.

## Frame & timing defaults (override only with reason)

* **Still workflow (Nano Banana):** `16:9`, one instant per segment, prompt order = subject+action → place → camera → lens/focus → light → palette/texture → negative-prompt nouns → continuity sheet.
* **Video workflow (VEO / Runway / Kling / Luma):** 5–10 s per generation, one camera move + one subject action + one focus behaviour. See `adapters/ai_video.md`.
* **Audio:** out of scope — write `music_hints` in `timeline.json`, never decide music.
* **Timing estimate** when no `words.json`/`facts.json`: ~150 wpm, labeled `estimated`.

## Budgets (cap spectacle, keep the history readable)

* Moving shots ≤ **35 %** — history reads best when the camera waits.
* Shallow DOF ≤ **40 %** — keep architecture, ranks and geography legible.
* Effect transitions (dolly-zoom / whip) — **0** unless the adapter explicitly lists them for the chosen tool.

Count budgets at the end of step 5; cut the least-motivated moves first.

## What to avoid

* Re-describing a character's clothes/face the sheet already supplies.
* Re-using a style sheet's geography or symbols as historical evidence.
* Automatic fog / mud / dust / ruins on every exterior.
* Looping 2–3 "safe" angles — force variety across the full sequence (EWS → WS → MS → CU → ECU, mixed heights and moves).

## Deliverable (default)

Numbered `Sentence` (input language) / `Scene` (English, Visual Anchor first) pairs. `timeline.json` and per-adapter prompts are produced alongside but do not replace the historical format unless the user opts in.

## See also

* `prompts/historical-documentary/SYSTEM_PROMPT.md` — format law
* `core/historical_fidelity.md` / `core/segmentation.md` — boundaries + atomization
* `workflows/narration_to_shotlist.md` — 8-step execution
