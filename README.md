# Historical Documentary Director

**Persian narration → cinematic shot list → AI-ready production prompts**

> A professional Claude Code skill that turns Persian (or English) historical narration into a production-ready English shot list — one self-contained, historically accurate, cinematographically motivated scene per sentence. Built for documentary creators who generate stills in **Nano Banana / VEO / Runway / Kling / Luma** and finish in edit.

<p align="center"><b>Story before spectacle — every frame has a reason.</b></p>

* **Fidelity first:** segmentation preserves every name, date and event; no plot invention, no anachronism.
* **Visual reconstruction:** period-accurate environment, architecture, props, light, texture and camera — inside the established era only.
* **Character-reference workflow:** no costume/face description for named characters (you supply image references); focus on posture, action, micro-expression.
* **Proven in production:** flagship example is the **Sasanian opening** (scenes 1–9, user-approved 2026-11-29) with real Nano Banana stills and a validated `timeline.json`.

---

## What it does — 60 seconds

```
Persian narration (history, battle, court, road, frontier …)
        ↓  segmentation (3–15 words, cause→effect preserved)
one Sentence line in the narration's language
        + one English Scene line with Visual Anchor
        ↓  reference roles (character sheets, palace sheets, soldier/flag)
        + cinematography (shots, lens, light, depth, blocking, continuity)
        + adapter (Nano Banana / VEO / Runway / Kling / Luma / Blender / crew)
AI-ready prompt(s) + blueprint + timeline.json (cdcheck-clean)
```

**Output contract (per numbered item):**

```
[N] | Sentence: <same language as input, 3–15 words>
- Scene: (Camera Angle) [Civilization | Year | Subject | Location] <English scene>
```

* 📷 `SYSTEM_PROMPT.md` is preserved verbatim as the **authoritative task spec** — this README never rewrites it.
* 👨👩 first mention per Scene marks character identity (no repeat in that Scene).
* 🏛️ first mention per Scene marks a reference-backed palace/environment.

---

## Table of contents

1. [When to use](#when-to-use)
2. [Quick start](#quick-start)
3. [The authoritative prompt](#the-authoritative-prompt)
4. [How it thinks (8 steps)](#how-it-thinks)
5. [Reference workflow](#reference-workflow)
6. [Adapters — from stills to video to edit](#adapters)
7. [Project structure](#project-structure)
8. [Examples](#examples)
9. [Validation](#validation)
10. [Attribution & history](#attribution--history)

---

## When to use

Ask Muse to use this skill for:

* `historical narration to shot list` / `turn my Persian history text into scenes`
* `prompt for Nano Banana / VEO / Runway / Kling / Luma` for a historical shot
* `shot list for Sasanian / Achaemenid / Parthian / Armenian` history
* `review these historical stills — what to fix`
* `make a historical documentary timeline`
* or simply: **"DoP this history narration"**

Triggers in `SKILL.md` are intentionally English + Persian.

---

## Quick start

### Install (Claude Code)

```bash
# from a Claude Code session
/install https://github.com/<you>/historical-documentary-director
# or copy this folder to ~/.claude/skills/historical-documentary-director/
```

### Minimal call

> "این روایت را به شات‌لیست تبدیل کن — خروجی طبق SYSTEM_PROMPT.md:"
>
> `در سال ۲۲۴ میلادی، اردشیر بابکان در نبرد هرمزدگان، اردوان چهارم را شکست داد.`

Muse reads `SKILL.md` → loads only the referenced modules → returns the numbered `Sentence / Scene` list in your narration's language + English scenes.

### With references

Drop sheets into `uploads/` or tell Muse their paths. Declare once:

* `uploads/اردشیر بابکان.png` — Ardashir identity
* `uploads/کاخ اردشیر باباکان.jpg` — palace exterior
* `uploads/کاخ اردشیر بابکان محل شاه.jpg` — royal hall
* `uploads/سرباز ساسانی.jpg` — soldier equipment
* `uploads/ساسانیان.png` — flag as physical fabric

The skill enforces **reference roles** — composition/light/proximity references never leak into costume, symbols or geography of another era.

---

## The authoritative prompt

| File | Role |
|---|---|
| [`prompts/historical-documentary/SYSTEM_PROMPT.md`](prompts/historical-documentary/SYSTEM_PROMPT.md) | **Authoritative** task spec. Segmentation, language protocol, hallucination boundary, Visual Anchor, diversity rules, abstract-visualization routes, output format, emoji rules. Preserved verbatim. |
| [`prompts/historical-documentary/VISUAL_DIRECTION.md`](prompts/historical-documentary/VISUAL_DIRECTION.md) | Workflow + reference map + historical boundaries. Which sheet does what, what not to invent. |
| [`prompts/historical-documentary/APPROVED_CREATIVE_LESSONS.md`](prompts/historical-documentary/APPROVED_CREATIVE_LESSONS.md) | What was actually approved, reusable camera/blocking principles, the 8-point pre-generation checklist. Read before new scenes. |
| [`prompts/historical-documentary/SASANIAN_SECTION_NOTES.md`](prompts/historical-documentary/SASANIAN_SECTION_NOTES.md) | Latest approved opening (scenes 1, 2A/2B, 3–9) and why. |
| [`prompts/historical-documentary/ARMENIA_SECTION_NOTES.md`](prompts/historical-documentary/ARMENIA_SECTION_NOTES.md) | Latest requested Armenia states (298 CE treaty ≠ 363, Tiridates seating, church vs court, etc.). |

> **Rule:** when generating a historical shot list, the **SYSTEM_PROMPT output format beats the skill's default report.** Additional format is opt-in only when the user asks.

---

## How it thinks

Eight steps — identical to the cinematography-director engine, specialized for history:

| # | Step | Reads | Writes |
|---|---|---|---|
| 1 | **Understand** | `core/decision_engine.md` + `modes/historical_documentary.md` + adapter | Brief card (era, intent, refs, ratio 16:9) |
| 2 | **Structure** | — | Beat map with word/meaning anchors |
| 3 | **Emotion** | — | Dominant + secondary + intensity 0–5 |
| 4 | **Visual strategy** | `core/visual_storytelling.md`, `colour/colour_direction.md`, `references/historical_boundaries.md` | Information ledger, see/hide, motifs, colour script, lens identity |
| 5 | **Shot decisions** | Only the domain files each shot needs | Shot list (`templates/shot_blueprint.md`), one rejected alternative per key beat |
| 6 | **Timing** | `direction/sequencing_and_rhythm.md` | `timeline.json` (`templates/timeline.schema.json`) |
| 7 | **Validate** | `workflows/final_visual_audit.md` | `python scripts/cdcheck.py timeline timeline.json` = 0 errors |
| 8 | **Deliver** | adapter | Per-target prompts + Director's summary |

Short paths: one scene → `workflows/scene_to_shotlist.md`; critique frames → `core/visual_analysis.md`.

### Principles (non-negotiable)

1. No camera move without a motivation (FOLLOW / REVEAL / APPROACH / WITHDRAW / RELATE / ORIENT / SUBJECTIVE / RHYTHM).
2. No zoom "for energy" — zoom is looking, dolly is entering space.
3. Shallow DOF is budgeted, never default.
4. Distance first, then lens — say why.
5. Never mix physical/virtual instructions; name the target.
6. Never assume an AI tool supports an instruction — check the adapter matrix.
7. Never repeat the same camera in consecutive scenes; no 2–3-shot loops.
8. If era/location/identity is unknown — **ask**, don't fabricate.

### Pre-generation checklist (from APPROVED_CREATIVE_LESSONS)

1. One beat, one visible instant? 2. Dominant subject clear & unobstructed? 3. Camera/orientation consistent? 4. Distinct FG/MG/BG jobs? 5. Scale readable? 6. Anatomy & action plausible for animation? 7. Reference roles explicit, no invented certainty? 8. Approved parts preserved?

---

## Reference workflow

```
Character sheet   → identity only (posture/action, NOT costume description)
Environment sheet → layout, proportions, openings, fixed furnishings (one coherent frame, never collage)
Soldier/flag      → equipment & fabric (not a face to clone, not a proven 224 CE design)
Style refs        → composition/light/proximity ONLY
```

*Markers (reset each Scene):* `👨 Ardashir` / `👩 <female>` once per name per Scene (anchor + body = one count); `🏛️ Palace of Ardashir` once per setting per Scene. Never in `Sentence` lines. Never render as graphics.

### Included reference placeholders

Drop your sheets into `uploads/` with these canonical names (or point Muse to yours):

| File | Display in prompts |
|---|---|
| `uploads/اردشیر بابکان.png` | Ardashir identity |
| `uploads/کاخ اردشیر باباکان.jpg` | 🏛️ Palace of Ardashir exterior |
| `uploads/کاخ اردشیر بابکان محل شاه.jpg` | 🏛️ Palace of Ardashir royal hall |
| `uploads/سرباز ساسانی.jpg` | Sasanian equipment |
| `uploads/ساسانیان.png` | Sasanian flag (fabric) |
| `uploads/image-1.png` … `image-12.png` | Cinematic style — composition only |

User note: Surena / Orodes / Artabanus sheets exist separately; do not substitute style-reference faces.

---

## Adapters — from stills to video to edit

Read **only** the one adapter you need.

| Target | File | Primary use |
|---|---|---|
| **Nano Banana / AI stills** | `adapters/ai_stills.md` | One still per narration segment, 16:9, reference-conditioned |
| **AI video (Veo / Runway / Kling / Luma)** | `adapters/ai_video.md` | One continuous camera + action per generation; Veo/Runway/Kling matrices included |
| **Blender virtual camera** | `adapters/blender.md` | Focal length, sensor, DOF, keyframes |
| **2D / motion graphics** | `adapters/motion_graphics_2d.md` | `cam()` calls, scales, eases |
| **Physical crew** | `adapters/physical_camera.md` | Lens, rig, stop, lighting setup |
| **Edit (Resolve)** | `adapters/edit_resolve.md` | Cut list, punch-ins, J/L, speed ramps |

Common rules: **positive phrasing only**, one shot = one generation, strict negative-prompt field, continuity sheet pasted into every prompt.

---

## Project structure

```
historical-documentary-director/
├── SKILL.md                        # entry — FEEL FIRST, show second; cites every module
├── README.md                       # this file
├── LICENSE                         # Apache-2.0 (upstream)
├── prompts/historical-documentary/ # the user's authoritative prompt + approved knowledge
│   ├── SYSTEM_PROMPT.md            # preserved verbatim
│   ├── VISUAL_DIRECTION.md
│   ├── APPROVED_CREATIVE_LESSONS.md
│   ├── SASANIAN_SECTION_NOTES.md
│   └── ARMENIA_SECTION_NOTES.md
├── core/                           # historical_fidelity, segmentation, decision, storytelling, analysis
├── modes/                          # historical_documentary (+ shorts/long_form when needed)
├── workflows/                      # narration_to_shotlist, scene_to_shotlist, final_visual_audit …
├── camera/ | composition/ | lighting/ | colour/ | focus/ | direction/
├── adapters/                       # ai_stills, ai_video, blender, …
├── templates/                      # shot_blueprint, cinematography_report, timeline.schema.json
├── references/                     # historical_boundaries, cinematographers, film_analysis, research_sources
├── examples/
│   ├── sasanian_opening/           # approved scenes 1–9 + timeline.json (flagship)
│   └── tears_of_steel/             # upstream demo (credit: Blender Foundation, CC BY 3.0)
├── scripts/cdcheck.py              # timeline validator (stdlib Python)
├── uploads/                        # drop your reference sheets here
└── docs/                           # provenance notes
```

---

## Examples

### Sasanian opening (flagship) — `examples/sasanian_opening/`

Approved written scenes **1, 2A/2B, 3–9** from the opening founding sequence (third-century frontier, Ardashir-era governance & frontier-to-Armenia transition). Demonstrates:

* Two prompts for one sentence (revival: Achaemenid remains **and** Sasanian grandeur) — an explicit approved exception to 1:1.
* 🏛️ environment-sheet continuity (palace exterior vs royal hall).
* Frontier vs commander scene-number disambiguation.
* Roadside Scene 9's lateral-foreground / large-city-background composition.

Run `python scripts/cdcheck.py timeline examples/sasanian_opening/timeline.json`.

### Tears of Steel (upstream demo) — `examples/tears_of_steel/`

*Before/after* vertical reframe of a 2.39:1 open-movie scene. Captions hold, OTS→single conversion, robot hidden until the cut, zero punch-in on a 800 px source. Proves the engine on real footage.

---

## Validation

```bash
python scripts/cdcheck.py selftest      # package integrity
python scripts/cdcheck.py lint          # style lint
python scripts/cdcheck.py timeline examples/sasanian_opening/timeline.json
python scripts/cdcheck.py timeline examples/tears_of_steel/timeline.json
```

---

## Attribution & history

* Engine, structure, adapters and 18 principles derive from **[cinematography-director](https://github.com/jayaprakash-pixel/cinematography-director)** by [Jayaprakash](https://github.com/jayaprakash-pixel) — Apache-2.0. Upstream revision pinned in `docs/workspace-maintenance.json` (`0005e0ad8`). Upstream `.git`/`docs` demo media were replaced by provenance notes; scripts, templates, examples and [Tears of Steel](https://mango.blender.org) demo remain with credit (Blender Foundation, CC BY 3.0).
* **Historical task spec, approved lessons, reference doctrine and section notes** are the user's production knowledge (`prompts/historical-documentary/`), preserved verbatim and listed as provenance.
* Flagship still `visual-tests/scene-08-ardashir-own-cavalry.png` is the user's strongest approved commander/cavalry anchor — retained as example reference, not a historical claim.
* **No chat history, credentials or running environment** are included.

---

## License

Apache License 2.0 — see [LICENSE](LICENSE). This skill is the user's own production workspace unified into a reusable project — **not** an installation on your machine or a platform-registered Arena skill until you install it. You can copy, modify and share it; keep the attribution above.

---

*Communicates in Persian by default; English inside every `Scene` line. Ask about model / duration / aspect ratio only when it materially changes the prompt.*
