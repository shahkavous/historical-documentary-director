<div align="center">

# 🎬 Historical Documentary Director

### روایت تاریخی ← شات‌لیست سینمایی ← پرامپت آماده‌ی تولید
**Persian narration → cinematic shot list → AI‑ready production prompts**

*Story before spectacle — every frame has a reason.*

![Claude Code Skill](https://img.shields.io/badge/Claude_Code-Skill-D97757?style=for-the-badge)
![License](https://img.shields.io/badge/License-Apache_2.0-blue?style=for-the-badge)
![Input](https://img.shields.io/badge/Input-Persian_%7C_English-2ea44f?style=for-the-badge)
![Output](https://img.shields.io/badge/Scenes-English-8957e5?style=for-the-badge)

**Nano Banana · VEO · Runway · Kling · Luma · Blender · Physical crew**

[Quick start](#-quick-start) · [Output format](#-output-format) · [How it thinks](#-how-it-thinks) · [Adapters](#-adapters) · [Examples](#-examples) · [Validation](#-validation)

</div>

---

## ✨ What is this?

A professional **Claude Code skill** that turns Persian (or English) historical narration into a production‑ready English shot list — **one self‑contained, historically accurate, cinematographically motivated scene per sentence**. Built for documentary creators who generate stills in Nano Banana / VEO / Runway / Kling / Luma and finish in edit.

| | Principle | Meaning |
|---|---|---|
| 📜 | **Fidelity first** | Segmentation preserves every name, date and event. No plot invention, no anachronism. |
| 🏛️ | **Visual reconstruction** | Period‑accurate environment, architecture, props, light, texture and camera — inside the established era only. |
| 👤 | **Character‑reference workflow** | No costume or face description for named characters (you supply image references); focus on posture, action, micro‑expression. |
| ✅ | **Proven in production** | Flagship example: the **Sasanian opening** (scenes 1–9, user‑approved 2026‑11‑29) with per‑scene Nano Banana prompts, a shot list and a validated `timeline.json`. *(Generated stills are not included in this repo.)* |

---

## 🧭 The pipeline in 60 seconds

```mermaid
flowchart LR
    A["📖 Persian narration<br/>history · battle · court · road"] --> B["✂️ Segmentation<br/>5–12 target · max 15 · cause→effect kept"]
    B --> C["📝 Sentence line<br/>+ English Scene with Visual Anchor"]
    C --> D["🖼️ Reference roles<br/>character · palace · soldier/flag"]
    D --> E["🎥 Cinematography<br/>shot · lens · light · blocking"]
    E --> F["🔌 Adapter<br/>Nano Banana / VEO / Runway / …"]
    F --> G["✅ Prompts + blueprint<br/>+ timeline.json (cdcheck-clean)"]
```

> 📌 `SYSTEM_PROMPT.md` is the **active v18 authoritative task spec** — user additions are preserved; this README never rewrites it.

---

## 📐 Output format

Every numbered item is exactly **two lines**:

```text
[N] | Sentence: <same language as input; Persian target: 5–12, max 15>
- Scene: (Camera Angle) [Civilization | Year | Subject | Location] <English scene>
```

| Marker | Rule |
|---|---|
| 👨 / 👩 | First mention of a character per Scene marks identity (once per name per Scene; anchor + body = one count). |
| 🏛️ | First mention per Scene marks a reference‑backed palace / environment (once per setting per Scene). |
| ⚠️ | Markers never appear in `Sentence` lines and are never rendered as graphics. |

---

## 🚀 Quick start

### 1 · Install (Claude Code)

Claude Code loads a skill from any folder that contains a `SKILL.md`. Clone this repo into your skills directory:

```bash
# personal skill — available in every project
git clone https://github.com/shahkavous/historical-documentary-director.git \
  ~/.claude/skills/historical-documentary-director

# or project-only skill — run inside your project folder
git clone https://github.com/shahkavous/historical-documentary-director.git \
  .claude/skills/historical-documentary-director
```

Restart Claude Code (or open a new session) and the skill is picked up automatically from its `SKILL.md` triggers.
To update later: `git -C ~/.claude/skills/historical-documentary-director pull`.

### 2 · Minimal call

> «این روایت را به شات‌لیست تبدیل کن — خروجی طبق SYSTEM_PROMPT.md:»
>
> `در سال ۲۲۴ میلادی، اردشیر بابکان در نبرد هرمزدگان، اردوان چهارم را شکست داد.`

Muse reads `SKILL.md` → loads only the referenced modules → returns the numbered `Sentence / Scene` list (narration language + English scenes).

### 3 · Add references

The `uploads/` folder ships empty (only a README) — drop your own sheets into it, or tell Muse their paths, and declare them once:

| File | Role in prompts |
|---|---|
| `uploads/اردشیر بابکان.png` | 👨 Ardashir — identity |
| `uploads/کاخ اردشیر باباکان.jpg` | 🏛️ Palace of Ardashir — exterior |
| `uploads/کاخ اردشیر بابکان محل شاه.jpg` | 🏛️ Palace of Ardashir — royal hall |
| `uploads/سرباز ساسانی.jpg` | Sasanian equipment |
| `uploads/ساسانیان.png` | Sasanian flag (as physical fabric) |
| `uploads/image-1.png` … `image-11.png` | Cinematic style — composition only |
| `uploads/image-12.png` | Surena death‑scene base (separate from the style refs) |

> The skill enforces **reference roles**: composition / light / proximity references never leak into costume, symbols or geography of another era.
> Surena / Orodes / Artabanus sheets exist separately — do not substitute style‑reference faces.

---

## 🗣️ When to use

Ask Muse to use this skill for:

- `historical narration to shot list` · `turn my Persian history text into scenes`
- `prompt for Nano Banana / VEO / Runway / Kling / Luma` for a historical shot
- `shot list for Sasanian / Achaemenid / Parthian / Armenian` history
- `review these historical stills — what to fix`
- `make a historical documentary timeline`
- or simply: **"DoP this history narration"**

*Triggers in `SKILL.md` are intentionally English + Persian.*

---

## 📚 The authoritative prompt

| File | Role |
|---|---|
| [`SYSTEM_PROMPT.md`](prompts/historical-documentary/SYSTEM_PROMPT.md) | **Active v18 authoritative** task spec: segmentation, language protocol, hallucination boundary, Visual Anchor, diversity rules, abstract‑visualization routes, output format, emoji rules and user additions. |
| [`VISUAL_DIRECTION.md`](prompts/historical-documentary/VISUAL_DIRECTION.md) | Workflow + reference map + historical boundaries: which sheet does what, what not to invent. |
| [`APPROVED_CREATIVE_LESSONS.md`](prompts/historical-documentary/APPROVED_CREATIVE_LESSONS.md) | What was actually approved, reusable camera/blocking principles, the 8‑point pre‑generation checklist. Read before new scenes. |
| [`SASANIAN_SECTION_NOTES.md`](prompts/historical-documentary/SASANIAN_SECTION_NOTES.md) | Latest approved opening (scenes 1, 2A/2B, 3–9) and why. |
| [`ARMENIA_SECTION_NOTES.md`](prompts/historical-documentary/ARMENIA_SECTION_NOTES.md) | Latest requested Armenia states (298 CE treaty ≠ 363, Tiridates seating, church vs court, …). |
| [`CURRENT_BRIEF.md`](prompts/historical-documentary/CURRENT_BRIEF.md) / [`PROJECT_INDEX.md`](prompts/historical-documentary/PROJECT_INDEX.md) | Active quick brief and section-aware navigation for the v18 production workspace. |
| [`LATE_SASANIAN_SECTION_NOTES.md`](prompts/historical-documentary/LATE_SASANIAN_SECTION_NOTES.md) / [`TAHIRID_SAFFARID_SECTION_NOTES.md`](prompts/historical-documentary/TAHIRID_SAFFARID_SECTION_NOTES.md) | Later Sasanian and Tahirid/Saffarid revision registers. |
| [`Historical Iran v18 archive`](docs/historical-iran-v18/README.md) | Professional, sectioned research, decision and source-metadata archive. |

> **Rule:** when generating a historical shot list, the **SYSTEM_PROMPT output format beats the skill's default report.** Extra formats are opt‑in only.

---

## 🧠 How it thinks

Eight steps — the cinematography‑director engine, specialized for history:

| # | Step | Reads | Writes |
|:-:|---|---|---|
| 1 | **Understand** | `core/decision_engine.md` · `modes/historical_documentary.md` · adapter | Brief card (era, intent, refs, ratio 16:9) |
| 2 | **Structure** | — | Beat map with word/meaning anchors |
| 3 | **Emotion** | — | Dominant + secondary + intensity 0–5 |
| 4 | **Visual strategy** | `core/visual_storytelling.md` · `colour/colour_direction.md` · `references/historical_boundaries.md` | Information ledger, see/hide, motifs, colour script, lens identity |
| 5 | **Shot decisions** | Only the domain files each shot needs | Shot list (`templates/shot_blueprint.md`), one rejected alternative per key beat |
| 6 | **Timing** | `direction/sequencing_and_rhythm.md` | `timeline.json` (`templates/timeline.schema.json`) |
| 7 | **Validate** | `workflows/final_visual_audit.md` | `python scripts/cdcheck.py timeline timeline.json` → 0 errors |
| 8 | **Deliver** | adapter | Per‑target prompts + Director's summary |

**Short paths:** one scene → `workflows/scene_to_shotlist.md` · critique frames → `core/visual_analysis.md`

### Non‑negotiable principles

1. No camera move without a motivation (FOLLOW / REVEAL / APPROACH / WITHDRAW / RELATE / ORIENT / SUBJECTIVE / RHYTHM).
2. No zoom "for energy" — zoom is looking, dolly is entering space.
3. Shallow DOF is budgeted, never default.
4. Distance first, then lens — say why.
5. Never mix physical/virtual instructions; name the target.
6. Never assume an AI tool supports an instruction — check the adapter matrix.
7. Never repeat the same camera in consecutive scenes; no 2–3‑shot loops.
8. If era / location / identity is unknown — **ask**, don't fabricate.

<details>
<summary><b>✔️ Pre‑generation checklist (from APPROVED_CREATIVE_LESSONS)</b></summary>

1. One beat, one visible instant?
2. Dominant subject clear and unobstructed?
3. Camera / orientation consistent?
4. Distinct FG / MG / BG jobs?
5. Scale readable?
6. Anatomy and action plausible for animation?
7. Reference roles explicit, no invented certainty?
8. Approved parts preserved?

</details>

---

## 🖼️ Reference workflow

| Reference type | Used for | Never used for |
|---|---|---|
| **Character sheet** | Identity only (posture / action) | Costume description |
| **Environment sheet** | Layout, proportions, openings, fixed furnishings — one coherent frame | Collage |
| **Soldier / flag** | Equipment and fabric | A face to clone, or a proven 224 CE design |
| **Style refs** | Composition, light, proximity | Costume, symbols, geography |

---

## 🔌 Adapters

Read **only** the one adapter you need.

| Target | File | Primary use |
|---|---|---|
| 🍌 **Nano Banana / AI stills** | [`adapters/ai_stills.md`](adapters/ai_stills.md) | One still per narration segment, 16:9, reference‑conditioned |
| 🎞️ **AI video** (Veo / Runway / Kling / Luma) | [`adapters/ai_video.md`](adapters/ai_video.md) | One continuous camera + action per generation; Veo/Runway/Kling matrices included |
| 🧊 **Blender virtual camera** | [`adapters/blender.md`](adapters/blender.md) | Focal length, sensor, DOF, keyframes |
| 🎨 **2D / motion graphics** | [`adapters/motion_graphics_2d.md`](adapters/motion_graphics_2d.md) | `cam()` calls, scales, eases |
| 🎥 **Physical crew** | [`adapters/physical_camera.md`](adapters/physical_camera.md) | Lens, rig, stop, lighting setup |
| ✂️ **Edit (Resolve)** | [`adapters/edit_resolve.md`](adapters/edit_resolve.md) | Cut list, punch‑ins, J/L, speed ramps |

**Common rules:** positive phrasing only · one shot = one generation · strict negative‑prompt field · continuity sheet pasted into every prompt.

---

## 🗂️ Project structure

```text
historical-documentary-director/
├── SKILL.md                        # entry point — cites every module
├── README.md                       # this file
├── LICENSE                         # Apache-2.0 (upstream)
├── prompts/historical-documentary/ # authoritative prompt + approved knowledge
│   ├── SYSTEM_PROMPT.md            #   active v18 specification
│   ├── VISUAL_DIRECTION.md
│   ├── APPROVED_CREATIVE_LESSONS.md
│   ├── SASANIAN_SECTION_NOTES.md
│   ├── ARMENIA_SECTION_NOTES.md
│   ├── CURRENT_BRIEF.md / PROJECT_INDEX.md
│   ├── LATE_SASANIAN_SECTION_NOTES.md
│   ├── TAHIRID_SAFFARID_SECTION_NOTES.md
│   └── SYSTEM_PROMPT_BEFORE_BREVITY_RULE.md
├── core/                           # fidelity, segmentation, decision, storytelling, analysis
├── modes/                          # historical_documentary (+ shorts / long_form)
├── workflows/                      # narration_to_shotlist, scene_to_shotlist, final_visual_audit …
├── camera/ lighting/ colour/ focus/ composition/ direction/
├── adapters/                       # ai_stills, ai_video, blender, …
├── templates/                      # shot_blueprint, cinematography_report, timeline.schema.json
├── references/                     # historical_boundaries, cinematographers, film_analysis, research_sources
├── examples/
│   ├── sasanian_opening/           # approved scenes 1–9 + timeline.json (flagship)
│   └── tears_of_steel/             # upstream demo (Blender Foundation, CC BY 3.0)
├── scripts/cdcheck.py              # timeline validator (stdlib Python)
├── uploads/                        # drop your reference sheets here
└── docs/                           # provenance + narration-full.txt (full story, 67KB)
    └── historical-iran-v18/         # sectioned v18 research, decisions + verification
```

---

## 🗂️ Historical Iran v18 — sectioned project archive

The verified v18 Drive snapshot has been consolidated into a professional, sectioned text/metadata archive: [start here](docs/historical-iran-v18/README.md) · [section register](docs/historical-iran-v18/SECTION_REGISTER.md) · [verification](docs/historical-iran-v18/VERIFICATION.json).

It includes the dynasty research packs and compact production decisions, while preserving the original narration in `docs/narration-full.txt`. Image binaries, private uploads, backup ZIPs and full chat history are **not** published; see [media policy](docs/historical-iran-v18/MEDIA_POLICY.md).

---

## 🎞️ Examples

### ⭐ Sasanian opening (flagship) — [`examples/sasanian_opening/`](examples/sasanian_opening/)

Approved written scenes **1, 2A/2B, 3–9** from the founding sequence (third‑century frontier, Ardashir‑era governance, frontier‑to‑Armenia transition). Demonstrates:

- **Two prompts for one sentence** (Achaemenid remains *and* Sasanian grandeur) — an explicit approved exception to 1:1.
- 🏛️ **Environment‑sheet continuity** — palace exterior vs. royal hall.
- **Frontier vs. commander** scene‑number disambiguation.
- **Roadside Scene 9** — lateral foreground / large‑city background composition.

### Tears of Steel (upstream demo) — [`examples/tears_of_steel/`](examples/tears_of_steel/)

Before/after vertical reframe of a 2.39:1 open‑movie scene: captions hold, OTS→single conversion, robot hidden until the cut, zero punch‑in on an 800 px source. Proves the engine on real footage.

---

## 🧪 Validation

```bash
python scripts/cdcheck.py selftest      # package integrity
python scripts/cdcheck.py lint          # style lint
python scripts/cdcheck.py timeline examples/sasanian_opening/timeline.json
python scripts/cdcheck.py timeline examples/tears_of_steel/timeline.json   # 0 errors, 1 DOF-budget warning
```

---

## 🇮🇷 خلاصه به فارسی

این پروژه یک **Skill برای Claude Code** است که روایت تاریخی فارسی را به شات‌لیست سینمایی تبدیل می‌کند: برای هر جمله یک صحنه‌ی انگلیسی مستقل، با دقت تاریخی و تصمیم‌های دوربین/نور/ترکیب‌بندی. خروجی برای Nano Banana، VEO، Runway، Kling، Luma، Blender و گروه فیلمبرداری آماده است.

- **وفاداری تاریخی:** هیچ نام، تاریخ یا رویدادی حذف یا اختراع نمی‌شود.
- **مرجع تصویری:** برای شخصیت‌های نام‌دار لباس و چهره توصیف نمی‌شود؛ تصویر مرجع را شما می‌دهید.
- **هر حرکت دوربین دلیل دارد:** زوم «برای انرژی» ممنوع است.
- **قالب خروجی:** `N | Sentence` به‌علاوه‌ی `- Scene` با Visual Anchor.

---

## 🙏 Attribution & history

- Engine, structure, adapters and 18 principles derive from **[cinematography-director](https://github.com/jayaprakash-pixel/cinematography-director)** by [Jayaprakash](https://github.com/jayaprakash-pixel) — Apache‑2.0. Upstream revision pinned in `docs/workspace-maintenance.json` (`0005e0ad8`). Upstream `.git`/`docs` demo media were replaced by provenance notes; scripts, templates, examples and the [Tears of Steel](https://mango.blender.org) demo remain with credit (Blender Foundation, CC BY 3.0).
- **Historical task spec, approved lessons, reference doctrine and section notes** are the user's production knowledge (`prompts/historical-documentary/`). The active v18 additions are preserved; frozen source snapshots and the sectioned v18 archive are listed as provenance.
- The approved scene‑08 still (Ardashir with his own cavalry) was the user's strongest commander/cavalry anchor; the image file itself is **not** included in this repo — only its prompt (`examples/sasanian_opening/nano_prompts/scene_08.txt`).
- **No chat history, credentials or running environment** are included.

## 📄 License

Apache License 2.0 — see [LICENSE](LICENSE). This skill is the user's own production workspace unified into a reusable project — **not** an installation on your machine or a platform‑registered Arena skill until you install it. You can copy, modify and share it; keep the attribution above.

<div align="center">

*Communicates in Persian by default; English inside every `Scene` line.*
*Ask about model / duration / aspect ratio only when it materially changes the prompt.*

</div>
