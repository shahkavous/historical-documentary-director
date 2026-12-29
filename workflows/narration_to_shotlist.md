# Workflow — Persian narration → cinematic shot list (historical default)

**Input:** Persian (or English) historical narration + optional reference-sheet paths.
**Output:** numbered `Sentence / Scene` shot list (SYSTEM_PROMPT format) + `timeline.json` + adapter prompts.

**Authority:** `prompts/historical-documentary/SYSTEM_PROMPT.md` defines format and fidelity. This file defines execution.

---

## 0) Pre-flight (60 seconds)

Read in order:

1. `SKILL.md` (this skill's routing)
2. `prompts/historical-documentary/SYSTEM_PROMPT.md` — active v18 spec; never paraphrase as spec
3. `prompts/historical-documentary/VISUAL_DIRECTION.md` — reference map + what not to invent
4. `prompts/historical-documentary/APPROVED_CREATIVE_LESSONS.md` — approvals, reusable principles, 8-point checklist
5. `prompts/historical-documentary/PROJECT_INDEX.md` — locate the active dynasty/region, then read only its `07_SECTION_DECISIONS.md` and relevant section notes (including late Sasanian/Tahirid-Saffarid registers).

Confirm:

* narration language, era bounds, any explicit years
* which character/environment sheets exist locally
* target adapter (default: `adapters/ai_stills.md` — Nano Banana 16:9)
* whether the user wants the historical Sentence/Scene list, a report, or both

---

## 1) Understand → Brief card

Open `core/decision_engine.md` + `core/historical_fidelity.md` + `core/segmentation.md` + correct `modes/*.md` + chosen adapter.

Write:

```
BRIEF CARD
Intent (user's words): "<narration quoted or summarized>"
Language: fa / en
Era + region: "Sasanian Empire | 224 CE | …" (broadest defensible if unsourced)
Target: ai_stills (Nano Banana 16:9) | ai_video | blender | …
Ratio / timing: 16:9, one instant per Scene, video animates later if requested
References: character X → path | environment Y → path (🏛️)
Historical check: unknowns flagged (ask, don't invent)
Timing source: estimated @ ~150 wpm | measured words.json
```

---

## 2) Structure → Beat map

* Read `core/segmentation.md`.
* Split the **entire** narration chronologically with zero omission and cause→effect preserved. For Persian, use the v18 practical target of normally 5–12 words and a hard maximum of 15 (otherwise 3–15).
* Each Sentence is one visual idea. Number sequentially.
* Rare exception: Sasanian revival sentence is approved for **two** Scenes (2A / 2B) — label explicitly and note the exception.

```
| # | Sentence (input language) | Words | Core action/subject |
|---|---|---|---|
| 1 | ... | 9 | Ardashir studies the palace hall |
| 2A| ... | — | (same narration) — Achaemenid remains |
| 2B| ... | — | (same narration) — Sasanian grandeur |
```

---

## 3) Emotion → timeline

For each numbered Sentence/Scene, assign:

`| # | Dominant | Secondary | Intensity 0–5 | Visual lever (from decision_engine) |`

Intensity drives: distance (closer as it rises), lens, contrast, move tightness, shot duration.

---

## 4) Visual strategy

Open `core/visual_storytelling.md`, `colour/colour_direction.md`, `references/historical_boundaries.md`.

Produce:

1. **Information ledger:** per beat, KNOWS vs MUST NOT KNOW YET (hide before reveal).
2. **See / hide list:** hidden thing — hide method (frame edge / foreground block / focus / darkness / distance / time) — reveal at # — reveal method.
3. **Subject map:** primary + secondary per beat; focal-sync target = grammatical core.
4. **Motif register:** motif, first #, returns, how it changes.
5. **Colour script:** base, accent, motif colour, progression.
6. **Lens & light identity:** "35 mm-equiv., eye-level, one push-in per section, natural late-afternoon key" etc.
7. **Intended response:** one sentence per act.

For abstract/anaytic Sentences, route via `historical_fidelity.md` → symbolic B-roll / environmental metaphor / micro-study.

---

## 5) Shot decisions

For each Sentence → one Scene, read **only** the domain files that that Scene needs:

* `camera/shots_and_angles.md` (size, angle, height, position/distance)
* `camera/movement_and_zoom.md` (motivation gate — static is valid)
* `camera/lens_language.md` (distance first, then mm)
* `focus/focus_and_dof.md`
* `composition/frame_design.md` (FG/MG/BG, thirds as a choice, depth)
* `lighting/lighting_and_atmosphere.md`
* `colour/colour_direction.md`
* `direction/blocking_and_continuity.md` (180°/30°, eyelines, who stands where)
* `references/historical_boundaries.md` (era scan)

Per Scene enforce:

* Visual Anchor: `(Camera) [Civilization | Year | Subject | Location]` — era = tightest defensible.
* 👨/👩 first mention per character per Scene; 🏛️ first mention per environment per Scene.
* No costume/face re-description; no invented plot; no anachronism; one clear still moment.
* Camera diversity: never repeat the same angle back-to-back; no 2–3-angle loop; motivate every move.
* For each key beat (3 most important), note **one rejected alternative** and why.

Write as the compressed **Sentence/Scene** pair (the canonical format). Keep the full `templates/shot_blueprint.md` fields alongside internally or in `timeline.json` — do not emit extra report sections unless the user opts in.

End of step 5: count budgets (`historical_documentary.md` → moving ≤35%, shallow ≤40%).

---

## 6) Timing → timeline.json

Follow `direction/sequencing_and_rhythm.md` + `templates/timeline.schema.json`.

* Shots edge-to-edge, sum = duration.
* Every camera/focus/subject event has `t0`, `t1` (or `trigger`), `ease`, `motivation` + `reason`.
* `hold_for_text` windows where captions/graphics must hold.
* Forbidden in `instructions`: "cinematic", "epic", "dramatic" without numbers — use measurable values.
* Keep exact prompt numbers in the blueprints; NBP/video prompts use phrasing the tool knows ("slow push-in").

---

## 7) Validate

```
python scripts/cdcheck.py timeline timeline.json
```

* 0 errors required. Warnings → fix or explain.
* Walk `workflows/final_visual_audit.md` checklist (subject, space, 180°/30°, move motivation, focus, light, colour, props, transitions, relevance, restraint, adapter legality, intent unchanged).
* Walk `APPROVED_CREATIVE_LESSONS.md` pre-generation check (8 points).

---

## 8) Deliver

* **Always:** the numbered `Sentence / Scene` shot list (Persian + English Visual Anchor) — copy-paste ready, no meta-commentary when the user asked for a shot list.
* **Adapter prompts** (one per Scene, adapter-legal, positive phrasing, Negative-prompt field, continuity sheet).
* **Director's summary** (one screen): visual identity, 3–5 key decisions with reasons, budgets, cdcheck result, open historical questions for the user.
* When requested: `templates/cinematography_report.md` + `timeline.json` file attached.

**Handover line:** ask the user to approve the 3 key Scenes' staging before batch-generating; stills validate composition, video validates motion.
