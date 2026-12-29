<!-- Downstream maintenance 2026-11-29: tested validator hardening, rights boundary and current CI/renderer documentation. -->
<div align="center">

<img src="assets/readme/banner.svg" width="100%" alt="Historical Documentary Director — Persian narration → cinematic shot list → AI-ready prompts">

### روایت تاریخی ← شات‌لیست سینمایی ← پرامپت آماده‌ی تولید

**A Claude Code skill that turns historical narration into a production-ready shot list —<br>one self-contained, period-accurate, cinematographically motivated scene per sentence.**

[![Claude Code Skill](https://img.shields.io/badge/Claude_Code-Skill-D97757?style=for-the-badge)](SKILL.md)
[![CI](https://img.shields.io/github/actions/workflow/status/shahkavous/historical-documentary-director/ci.yml?branch=main&style=for-the-badge&label=CI)](https://github.com/shahkavous/historical-documentary-director/actions/workflows/ci.yml)
[![Archive](https://img.shields.io/badge/Archive-v18_verified-17665E?style=for-the-badge)](docs/historical-iran-v18/README.md)
[![Sections](https://img.shields.io/badge/Sections-16-AD8550?style=for-the-badge)](docs/historical-iran-v18/SECTION_REGISTER.md)
[![License](https://img.shields.io/badge/License-Apache_2.0-0969DA?style=for-the-badge)](LICENSE)

**Nano Banana · Veo · Runway · Kling · Luma · Blender · Physical crew**

[Quick start](#-quick-start) ·
[Output contract](#-output-contract) ·
[v18 coverage](#-historical-iran-v18-coverage) ·
[How it thinks](#-how-it-thinks) ·
[Adapters](#-adapters-and-modes) ·
[Validation](#-validation-and-ci) ·
[راهنمای فارسی](#fa)

</div>

---

## 🆕 What's new

> [!NOTE]
> **2026-12-29 — the verified v18 project archive is now part of this repository.**
> The skill at the repository root is unchanged in purpose; what grew is the documented production knowledge around it.

| Area | What changed | Where |
|---|---|---|
| **Sectioned archive** | 16 documented sections from the Sasanian opening to the Pahlavis, with 12 dynasty dossiers: source narration, claim checks, places, architecture, material culture, sources and compact production decisions. | [Archive guide](docs/historical-iran-v18/README.md) |
| **Active specification** | `SYSTEM_PROMPT.md` is the active v18 spec: Persian brevity rule (normally 5–12 words, maximum 15) and conditional, intentionally empty soldier / flag reference slots. The earlier text is kept as a snapshot. | [Specification](prompts/historical-documentary/SYSTEM_PROMPT.md) · [earlier snapshot](prompts/historical-documentary/SYSTEM_PROMPT_BEFORE_BREVITY_RULE.md) |
| **Navigation** | Section-aware brief and index; scene numbering resets per section. | [Brief](prompts/historical-documentary/CURRENT_BRIEF.md) · [Index](prompts/historical-documentary/PROJECT_INDEX.md) |
| **Decision registers** | New late Sasanian and Tahirid / Saffarid registers, next to the Sasanian opening and Armenia notes. | [Section notes](prompts/historical-documentary/) |
| **Verification** | Sanitised manifest of the v18 snapshot: 351 source files, 95 verified images, three complementary archives with matching hashes. | [Verification](docs/historical-iran-v18/VERIFICATION.json) |
| **Media policy** | Text, research, decisions, metadata and hashes are published. Image binaries, private uploads and backup archives are not. | [Media policy](docs/historical-iran-v18/MEDIA_POLICY.md) |

Full history: [`CHANGELOG.md`](CHANGELOG.md).

---

## ✨ Overview

**Historical Documentary Director** is built for documentary creators who generate stills or clips with AI tools and finish in the edit. You give it narration; it returns a numbered `Sentence / Scene` list in which every scene can be generated on its own, belongs to a defensible era, and has a stated reason for its camera.

| | Principle | What it means in practice |
|:-:|---|---|
| 📜 | **Fidelity first** | Segmentation preserves every name, date and event. No invented plot, no silent historical correction, no anachronism. |
| 🏛️ | **Visual reconstruction** | Environment, architecture, props, light and texture stay inside the established era. Symbolic reconstructions are labelled as such. |
| 👤 | **Character-reference workflow** | Named characters are never re-described — you supply the reference sheet; the scene describes posture, action, eyeline and micro-expression. |
| 🎥 | **Motivated camera** | No move, lens or zoom "because it looks cinematic". Every choice has a reason and consecutive scenes never repeat the same camera. |
| ✅ | **Honest status** | Requested, delivered, approved-in-writing and approved-as-image are recorded separately. A frame count is never an approval. |

### At a glance

| Area | Figures |
|---|---|
| **Skill engine** | 26 non-negotiable principles · 6 workflows · 9 modes · 6 target adapters |
| **Historical coverage** | 16 documented sections · 12 dynasty dossiers · 132 archive text and metadata files |
| **Research trail** | 59 research-image records across 10 dossiers (metadata only) · per-section source registers |
| **Source narration** | [`docs/narration-full.txt`](docs/narration-full.txt) — 67,508 bytes, byte-identical to the v18 export |
| **Validator** | [`scripts/cdcheck.py`](scripts/cdcheck.py) — Python standard library only, no network access |
| **Languages** | Persian or English narration in · English scenes out · Persian-first documentation for the archive |

---

## 🧭 Pipeline

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/pipeline-dark.svg">
  <img src="assets/readme/pipeline-light.svg" width="100%" alt="Pipeline: narration → segmentation → Sentence + Scene → reference roles → cinematography → adapter → deliver and validate">
</picture>

> [!IMPORTANT]
> [`SYSTEM_PROMPT.md`](prompts/historical-documentary/SYSTEM_PROMPT.md) is the **authoritative task specification**. This README summarises it and never replaces it — when the two differ, the specification wins.

---

## 📐 Output contract

Every numbered item is exactly **two lines**, with one blank line between items and no intro or outro text:

```text
N | Sentence: <the segment as authored, in the input language>
- Scene: (Camera Angle) [Civilization | Period | Subject Context | Location] <English scene>
```

A real item from the approved [Sasanian opening](examples/sasanian_opening/shot_list.md):

```text
1 | Sentence: اردشیر بنیان حکومتی نو را آغاز کرد.
- Scene: (Medium shot, eye level) [Sasanian Empire | 224 CE | 👨 Ardashir on the royal dais | 🏛️ Palace of Ardashir royal hall] 👨 Ardashir stands near the dais inside 🏛️ Palace of Ardashir royal hall, framed knees-up at eye level, weight settled with hands lightly resting at his sides as he looks slightly past camera; the hall's vaulted stone, carved openings and dais steps recede behind him but do not dwarf the figure; warm late-afternoon light through high openings rakes the stone texture, cool shadow fills the opposite wall; deep focus keeps both figure and hall legible.
```

| Element | Rule |
|---|---|
| **Sentence** | Input language, original wording and order. Persian segments are normally **5–12 words, never more than 15**; split at a meaningful grammatical boundary without dropping a name, date or detail. |
| **Visual Anchor** | Opens every Scene, in English: `(Camera) [Civilization \| Period \| Subject Context \| Location]`. Prefer the broadest defensible era over a false exact year. |
| 👨 / 👩 | Marks a reference-backed named character — once per name per Scene (anchor and body count as one). |
| 🏛️ | Marks a reference-backed palace or environment — once per setting per Scene, one coherent frame, never a collage. |
| **Reference slots** | When Sasanian soldiers or flags are *visible*, the Scene ends with the exact empty slots `Sasanian Soldier Style:` and / or `Sasanian Flag Style:` (soldier first). They are left empty on purpose — you attach the reference. Never add soldiers or flags just to use a slot. The Safavid section applies the same pattern to Safavid / Qizilbash troops only. |
| **Never** | Markers in `Sentence` lines, markers rendered as graphics, costume or face descriptions for named characters, plot the narration did not state. |

Reports, blueprints and `timeline.json` are **opt-in** extras — see [`templates/`](templates/).

---

## 🚀 Quick start

### 1 · Install

Claude Code loads a skill from any folder that contains a `SKILL.md`. Clone the repository into your skills directory:

```bash
# personal skill — available in every project
git clone https://github.com/shahkavous/historical-documentary-director.git \
  ~/.claude/skills/historical-documentary-director

# or project-only skill — run inside your project folder
git clone https://github.com/shahkavous/historical-documentary-director.git \
  .claude/skills/historical-documentary-director
```

Open a new Claude Code session and the skill is picked up from its `SKILL.md` triggers.

```bash
# verify the installation (optional)
cd ~/.claude/skills/historical-documentary-director && python scripts/cdcheck.py selftest

# update later
git -C ~/.claude/skills/historical-documentary-director pull
```

> [!TIP]
> Keep the folder name `historical-documentary-director`. The linter checks that the `name` in `SKILL.md` equals the folder name.

### 2 · Ask for a shot list

> «این روایت را به شات‌لیست تبدیل کن — خروجی طبق SYSTEM_PROMPT.md:»
>
> `در سال ۲۲۴ میلادی، اردشیر بابکان در نبرد هرمزدگان، اردوان چهارم را شکست داد.`

Claude reads `SKILL.md`, loads only the modules the request needs, and returns the numbered `Sentence / Scene` list — narration language for the sentence, English for the scene.

Other ways to trigger it:

- `historical narration to shot list` · `turn my Persian history text into scenes`
- `prompt for Nano Banana / Veo / Runway / Kling / Luma` for a historical shot
- `review these historical stills — what to fix`
- `make a historical documentary timeline`
- or simply **"DoP this history narration"**

### 3 · Bind your references

[`uploads/`](uploads/README.md) ships empty on purpose. Drop your own sheets into it (or give their paths) and declare each one once:

| File | Role in prompts |
|---|---|
| `uploads/اردشیر بابکان.png` | 👨 Ardashir — identity |
| `uploads/کاخ اردشیر باباکان.jpg` | 🏛️ Palace of Ardashir — exterior |
| `uploads/کاخ اردشیر بابکان محل شاه.jpg` | 🏛️ Palace of Ardashir — royal hall |
| `uploads/سرباز ساسانی.jpg` | Sasanian equipment — not a face to clone |
| `uploads/ساسانیان.png` | Sasanian flag — translated to physical fabric |
| `uploads/image-1.png` … `image-11.png` | Cinematic style — composition, light and proximity only |

Sheets you do not provide fall back to generic but defensible period staging. See [Reference workflow](#-reference-workflow).

### 4 · Continue the Iran project

Working on the documented production rather than a new text? Follow the [reading order](#-reading-order) and open the section's `07_SECTION_DECISIONS.md` before writing a single scene.

---

## 📚 Reading order

The order the skill itself follows for historical work:

| # | File | Why it is read |
|:-:|---|---|
| 1 | [`SKILL.md`](SKILL.md) | Routing, modes, targets and invocation rules. |
| 2 | [`SYSTEM_PROMPT.md`](prompts/historical-documentary/SYSTEM_PROMPT.md) | **Authoritative v18 spec** — segmentation, language protocol, Visual Anchor, 1:1 mapping, hallucination boundary, camera diversity, abstract-visualisation routes, marker rules and user additions. |
| 3 | [`VISUAL_DIRECTION.md`](prompts/historical-documentary/VISUAL_DIRECTION.md) | Workflow, reference map, historical boundaries, what not to invent. |
| 4 | [`APPROVED_CREATIVE_LESSONS.md`](prompts/historical-documentary/APPROVED_CREATIVE_LESSONS.md) | What was actually approved, reusable camera and blocking principles, the pre-generation checklist. |
| 5 | Section notes — [Sasanian opening](prompts/historical-documentary/SASANIAN_SECTION_NOTES.md) · [Armenia](prompts/historical-documentary/ARMENIA_SECTION_NOTES.md) · [late Sasanian](prompts/historical-documentary/LATE_SASANIAN_SECTION_NOTES.md) · [Tahirid / Saffarid](prompts/historical-documentary/TAHIRID_SAFFARID_SECTION_NOTES.md) | Latest staging and exclusions for those sections. |
| 6 | [`PROJECT_INDEX.md`](prompts/historical-documentary/PROJECT_INDEX.md) + the section's `07_SECTION_DECISIONS.md` | Section-specific production state. Superseded versions must not be brought back. |

For a fast re-entry, start with [`CURRENT_BRIEF.md`](prompts/historical-documentary/CURRENT_BRIEF.md).

---

## 🌍 Historical Iran v18 coverage

The verified v18 snapshot is consolidated into a sectioned text and metadata archive:
**[start here](docs/historical-iran-v18/README.md)** · [section register](docs/historical-iran-v18/SECTION_REGISTER.md) · [section folders](docs/historical-iran-v18/sections/README.md) · [verification](docs/historical-iran-v18/VERIFICATION.json)

| # | Section | Period | Recorded structure | Research records | Start here |
|:-:|---|---|---|---|---|
| 1 | **Sasanians — opening** | 3rd c. | Scenes 1, 2A/2B, 3–9 · written versions approved | — | [notes](prompts/historical-documentary/SASANIAN_SECTION_NOTES.md) · [example](examples/sasanian_opening/) |
| 2 | **Armenia** | 3rd–4th c. | 10 written scenes | — | [notes](prompts/historical-documentary/ARMENIA_SECTION_NOTES.md) |
| 3 | **Late Sasanians** | 4th–7th c. | Independent sequences: Shapur II, Kavad / Mazdak / Khosrow I, Khosrow II, Qadisiyyah, Nahavand, post-conquest bridge | — | [register](prompts/historical-documentary/LATE_SASANIAN_SECTION_NOTES.md) |
| 4 | **Tahirids** | 9th c. | 7 delivered scenes | 5 research files | [dossier](docs/historical-iran-v18/sections/tahirids/README.md) |
| 5 | **Saffarids** | 9th c. | 13 main beats · 3 and 4 split | — | [register](prompts/historical-documentary/TAHIRID_SAFFARID_SECTION_NOTES.md) |
| 6 | **Samanids** | 9th–10th c. | 11 scenes | 6 images | [dossier](docs/historical-iran-v18/sections/samanids/README.md) |
| 7 | **Buyids** | 10th–11th c. | 16 scenes | 8 images | [dossier](docs/historical-iran-v18/sections/buyids/README.md) |
| 8 | **Ghaznavids** | 10th–12th c. | 14 frames · 5.1 / 5.2 | 6 images · 1 link-only | [dossier](docs/historical-iran-v18/sections/ghaznavids/README.md) |
| 9 | **Seljuqs** | 11th–12th c. | 22 frames | 7 images | [dossier](docs/historical-iran-v18/sections/seljuqs/README.md) |
| 10 | **Khwarazmshahs and the rise of the Mongols** | 13th c. | 27 initial frames with requested splits | 6 images | [dossier](docs/historical-iran-v18/sections/khwarazm-mongols/README.md) |
| 11 | **Ilkhanids** | 13th–14th c. | 14 frames | 3 images | [dossier](docs/historical-iran-v18/sections/ilkhanids/README.md) |
| 12 | **Safavids** | 16th–18th c. | Six sequences 9 / 9 / 13 / 20 / 9 / 19 = 79 frames | 5 images | [dossier](docs/historical-iran-v18/sections/safavids/README.md) |
| 13 | **Afsharids** | 18th c. | A9 / B12 / C9 = 30 frames | 6 images · 5 user-sheet records | [dossier](docs/historical-iran-v18/sections/afsharids/README.md) |
| 14 | **Zands** | 18th c. | 15 scenes | — | [dossier](docs/historical-iran-v18/sections/zands/README.md) |
| 15 | **Qajars** | 18th–20th c. | A9 / B8 / C11 / D6 / E8 / F13 = 55 frames | 6 images · source register | [dossier](docs/historical-iran-v18/sections/qajars/README.md) |
| 16 | **Pahlavis** | 20th c. | A6 / B10 / C8 / D8 / E5 / F6 / G8 / H7 / I5 = 63 frames | 6 images · 21 sources | [dossier](docs/historical-iran-v18/sections/pahlavis/README.md) |

> [!WARNING]
> **Read the numbers correctly.** Counts belong to their own section or sequence and are not meant to be added together. Splits such as 3.1 / 3.2 never renumber the scenes after them. A recorded frame is **not** an approved image, and "research records" are metadata — the image files themselves are not in this repository.

<details>
<summary><b>What a dynasty dossier contains</b></summary>

<br>

| File | Content |
|---|---|
| `00_SOURCE_NARRATION.md` | The source text for the section, without silent historical correction. |
| `01` … `06` | Claim check or historical review, timeline and places, architecture and environments, people and material culture, reference catalogue, sources and checklist. |
| `07_SECTION_DECISIONS.md` | Latest compact production decisions and the versions they supersede. |
| `manifest.json` in the section's `references/` folder | Image metadata: source URL, dimensions, SHA-256, usage limits and probable rights. |
| `verification.json` | Integrity of the source file and status of the research / production stage. |

The structure is not identical everywhere — the exceptions are listed under [Status and known gaps](#-status-and-known-gaps).

</details>

---

## 🧠 How it thinks

Eight steps — a cinematography-director engine specialised for history ([`workflows/narration_to_shotlist.md`](workflows/narration_to_shotlist.md)):

| # | Step | Reads | Produces |
|:-:|---|---|---|
| 1 | **Understand** | `core/decision_engine.md` · `core/historical_fidelity.md` · `core/segmentation.md` · mode · adapter | Brief card: intent, era bounds, reference inventory, ratio, target |
| 2 | **Structure** | — | Beat map with a word / meaning anchor per segment |
| 3 | **Emotion** | — | Dominant + secondary emotion, intensity 0–5 per beat |
| 4 | **Visual strategy** | `core/visual_storytelling.md` · `colour/colour_direction.md` · `references/historical_boundaries.md` | Information ledger, see / hide, motifs, colour script, lens identity |
| 5 | **Shot decisions** | Only the domain files each shot needs | Shot list, one rejected alternative on key beats |
| 6 | **Timing** | `direction/sequencing_and_rhythm.md` | `timeline.json` against `templates/timeline.schema.json` |
| 7 | **Validate** | `workflows/final_visual_audit.md` | `python scripts/cdcheck.py timeline timeline.json` → 0 errors |
| 8 | **Deliver** | adapter | Per-target prompts + director's summary |

**Short paths:** one sentence → [`workflows/scene_to_shotlist.md`](workflows/scene_to_shotlist.md) · critique frames → [`core/visual_analysis.md`](core/visual_analysis.md)

<details>
<summary><b>The 26 principles that never bend</b></summary>

<br>

**From the cinematography engine**

1. No camera movement without a listed motivation — FOLLOW / REVEAL / APPROACH / WITHDRAW / RELATE / ORIENT / SUBJECTIVE / RHYTHM.
2. No zoom "for energy" — zoom is looking, dolly is entering space.
3. Shallow depth of field is budgeted, never default.
4. Thirds is one option, chosen for a meaning.
5. Distance first, then lens — say why.
6. Narrative clarity over visual complexity.
7. No cut without a reason: new information, emotion, time or rhythm.
8. Check spatial and visual continuity on every consecutive pair.
9. Never mix physical and virtual instructions; name the target.
10. Never assume an AI tool supports an instruction — check the adapter matrix.
11. Never invent facts, films, scenes or sources. Unknown means saying so.
12. No single house look across genres.
13. Avoid pattern loops; log alternatives on key beats.
14. Decide what is seen, and when.
15. Decide what stays hidden, and until when.
16. Explain the important choices.
17. Label TECHNICAL versus CREATIVE.
18. Keep the user's narrative intent.

**Historical additions**

19. Segment by meaning, not by time — cause → effect preserved, zero omission.
20. The Visual Anchor is mandatory and uses the most accurate defensible era.
21. Never describe costume, face or hair for named characters.
22. Reference-backed environments appear as one coherent frame; preserve the sheet's layout.
23. Reference hygiene — each sheet has one role; style references never overwrite period costume, symbols or geography.
24. No consecutive camera repeat and no 2–3-shot loop; vary scale, height and movement like an editor.
25. Focal sync — the dominant subject of the camera is the grammatical subject or core action of the sentence.
26. Ask before fabricating. If era, location or identity cannot be grounded, ask.

Source: [`SKILL.md`](SKILL.md).

</details>

<details>
<summary><b>Pre-generation checklist</b></summary>

<br>

1. One beat, one visible instant?
2. Dominant subject clear and unobstructed?
3. Camera and orientation consistent?
4. Distinct foreground / midground / background jobs?
5. Scale readable?
6. Anatomy and action plausible for animation?
7. Reference roles explicit, no invented certainty?
8. Approved parts preserved?

Source: [`APPROVED_CREATIVE_LESSONS.md`](prompts/historical-documentary/APPROVED_CREATIVE_LESSONS.md).

</details>

---

## 🎯 Reference workflow

| Reference type | Used for | Never used for |
|---|---|---|
| **Character sheet** | Identity. The scene adds posture, action and eyeline. | A written costume, face or hair description |
| **Environment sheet** | Layout, proportions, openings, fixed furnishings — one coherent frame | A collage, or a mix of periods |
| **Soldier / flag sheet** | Equipment and fabric, attached to the empty reference slot | A face to clone, or proof of an exact dated design |
| **Style references** | Composition, light, proximity | Costume, symbols or geography of another era |
| **Research image** | Period comparison and negative examples of what came later | An approved production sheet, or a licence to republish |

---

## 🔌 Adapters and modes

Read **only** the adapter for your target. The skill never emits an instruction the target cannot execute, and names the fallback.

| Target | File | Primary use |
|---|---|---|
| 🍌 **AI stills** — Nano Banana | [`adapters/ai_stills.md`](adapters/ai_stills.md) | One still per narration segment, 16:9, reference-conditioned · **default for historical work** |
| 🎞️ **AI video** — Veo / Runway / Kling / Luma | [`adapters/ai_video.md`](adapters/ai_video.md) | One continuous camera + action per generation |
| 🧊 **Blender / 3D** | [`adapters/blender.md`](adapters/blender.md) | Focal length, sensor, depth of field, keyframes |
| 🎨 **2D motion graphics** | [`adapters/motion_graphics_2d.md`](adapters/motion_graphics_2d.md) | `cam()` calls, scales, eases |
| 🎥 **Physical crew** | [`adapters/physical_camera.md`](adapters/physical_camera.md) | Lens, rig, stop, lighting setup |
| ✂️ **Edit only** — Resolve | [`adapters/edit_resolve.md`](adapters/edit_resolve.md) | Cut list, punch-ins, J / L cuts, speed ramps |

**Modes** — [`historical_documentary`](modes/historical_documentary.md) is the default. Add a second mode only when it changes timing or framing: [shorts](modes/m01_shorts.md) · [long form](modes/m02_long_form.md) · [animation](modes/m03_animation.md) · [personal](modes/m04_personal.md) · [cinematic](modes/m05_cinematic.md) · [educational](modes/m06_educational.md) · [commercial](modes/m07_commercial.md) · [documentary / music](modes/m08_documentary_music.md).

---

## 📁 Repository structure

```text
historical-documentary-director/
├── SKILL.md                          entry point — routing, runbook, principles
├── README.md · CHANGELOG.md          front page and release history
├── CONTRIBUTING.md · SECURITY.md     contribution rules and reporting
├── LICENSE                           Apache-2.0
│
├── prompts/historical-documentary/   AUTHORITATIVE production knowledge
│   ├── SYSTEM_PROMPT.md                active v18 task specification
│   ├── SYSTEM_PROMPT_BEFORE_BREVITY_RULE.md   preserved earlier snapshot
│   ├── VISUAL_DIRECTION.md             workflow, reference map, boundaries
│   ├── APPROVED_CREATIVE_LESSONS.md    what was approved + reusable principles
│   ├── CURRENT_BRIEF.md · PROJECT_INDEX.md    re-entry brief and navigation
│   └── *_SECTION_NOTES.md              Sasanian · Armenia · late Sasanian · Tahirid/Saffarid
│
├── core/                             fidelity, segmentation, decision engine, storytelling, analysis
├── workflows/                        narration → shot list, scene → shot list, final audit …
├── modes/                            historical documentary + eight general modes
├── adapters/                         AI stills, AI video, Blender, 2D, physical, edit
├── camera/ lighting/ colour/ focus/ composition/ direction/      craft modules
├── references/                       historical boundaries, research sources, cinematographers
├── templates/                        shot blueprint, report, storyboard, timeline schema
├── scripts/cdcheck.py                validator — selftest · lint · timeline
│
├── examples/
│   ├── sasanian_opening/               flagship: approved written scenes + prompts + timeline
│   └── tears_of_steel/                 upstream demo (Blender Foundation, CC BY 3.0)
├── examples_upstream/                upstream-derived examples; maintained renderer, validated in CI
│
├── docs/
│   ├── historical-iran-v18/            sectioned v18 archive
│   │   ├── README.md · SECTION_REGISTER.md · MEDIA_POLICY.md · VERIFICATION.json
│   │   ├── sections/                   12 dynasty dossiers
│   │   └── source/                     frozen v18 originals — provenance, not instructions
│   ├── narration-full.txt              complete narration
│   └── workspace-maintenance.json      provenance and upstream revision
│
├── uploads/                          local-only reference sheets; only README is tracked
├── assets/readme/                    banner and diagram used by this page
└── .github/                          CI workflow, issue and pull-request templates
```

---

## 🎬 Examples

### Sasanian opening — flagship · [`examples/sasanian_opening/`](examples/sasanian_opening/)

Written scenes **1, 2A / 2B, 3–9** of the founding sequence, explicitly approved in writing on 2026-11-29. The folder holds the canonical [`shot_list.md`](examples/sasanian_opening/shot_list.md), the [brief](examples/sasanian_opening/brief.md) behind it, one copy-paste prompt per scene in [`nano_prompts/`](examples/sasanian_opening/nano_prompts/) and a validator-clean [`timeline.json`](examples/sasanian_opening/timeline.json). It demonstrates:

- **Two prompts for one sentence** (Achaemenid remains *and* Sasanian order) — an explicit, approved exception to 1:1.
- **Environment-sheet continuity** — palace exterior versus royal hall.
- **Scale by staging** — formation, spacing and crop carry size; adjectives do not.
- **Roadside Scene 9** — lateral foreground against a large inhabited background.

Generated stills are **not** part of this repository; the approval covers the written staging.

### Tears of Steel — upstream demo · [`examples/tears_of_steel/`](examples/tears_of_steel/)

A before / after vertical reframe of a 2.39:1 open-movie scene: captions hold, over-the-shoulder becomes single, the reveal is kept for the cut, and there is no punch-in on an 800 px source. It proves the engine on real footage.

---

## 🧪 Validation and CI

```bash
python scripts/cdcheck.py selftest
python scripts/cdcheck.py lint .
python scripts/cdcheck.py timeline examples/sasanian_opening/timeline.json
python scripts/cdcheck.py timeline examples/tears_of_steel/timeline.json
```

| Check | Expected result |
|---|---|
| `selftest` | `selftest ok` |
| `lint .` | `lint: 0 errors` |
| Sasanian opening timeline | `timeline: 0 errors, 0 warnings` |
| Tears of Steel timeline | `timeline: 0 errors, 1 warnings` — a deliberate depth-of-field budget warning |

Every push and pull request to `main` runs regression/hygiene checks on Python 3.11–3.13 through [`ci.yml`](.github/workflows/ci.yml), together with the upstream timelines and a size guard that keeps `SKILL.md` under 500 lines.

---

## 🔒 Media, rights and privacy

| Published here | Not published here |
|---|---|
| Narration, research, compact production decisions | The 95 images verified in the v18 snapshot — research images, uploads, visual tests |
| Reference metadata: file name, source URL, dimensions, SHA-256, limits | Character sheets and reference environments |
| Hashes and counts of the v18 snapshot | Backup archives, caches, credentials, temporary files |
| The skill, its validator and examples | The chat history and the complete archive of every scene prompt |

A file name or hash in a manifest does **not** mean the binary is on GitHub, and access to an image is not a licence to republish it. The v18 update produced no AI-generated historical imagery and edited no remote document; the banner and diagram on this page are hand-written SVG. Details: [`MEDIA_POLICY.md`](docs/historical-iran-v18/MEDIA_POLICY.md).

**License scope:** [Apache-2.0](LICENSE) does not clear third-party quotations, images, full-narration ownership or model-upload permissions. Keep [NOTICE](NOTICE); review [rights and release gates](docs/COMPLIANCE.md) and [security/privacy limits](SECURITY.md). NC/ND/SA sources are research flags, not an Apache sublicense. Owner/rightsholder clearance remains open.

**Engineering hardening:** schema-first finite-input validation, regression tests, private-file/credential/SVG guards, frozen-archive integrity checks, SHA-pinned read-only CI and a shared no-clobber renderer. Run the [maintenance checklist](docs/MAINTENANCE.md); see the [review report](docs/QUALITY_REVIEW.md) for evidence, scope and unverified items. These changes are not legal or security certification.

---

## 🚧 Status and known gaps

The archive records five separate states: **requested → selected → delivered in writing → approved in writing → approved as a generated image**. Only explicit statements are recorded; there is no blanket approval of any section.

- **Tahirids** — five research files, but no separate source-narration file, decision file or image pack; shared decisions live in the Tahirid / Saffarid register.
- **Zands** — source narration, decisions and verification only; no independent research pack.
- **Samanids** — the source narration is kept inside `01_SCRIPT_CONTEXT_AND_CAUTIONS.md`.
- **Qajars and Pahlavis** — no approved character sheets yet; Pahlavi army colours and insignia remain open research questions.
- **Symbolic reconstructions** are staging choices, not proof that an event or ceremony took place.
- **Source verification** — the archive documents state and structure. Before final production, re-check each section's sources and reference gaps; it does not replace archival work.

---

<a name="fa"></a>

## راهنمای فارسی 🇮🇷

<div dir="rtl">

**«کارگردان مستند تاریخی»** یک Skill برای Claude Code است که روایت تاریخی فارسی یا انگلیسی را به شات‌لیست آمادهٔ تولید تبدیل می‌کند: برای هر جمله، یک صحنهٔ انگلیسی مستقل با دقت تاریخی و تصمیم‌های مستدل دوربین، نور و ترکیب‌بندی. خروجی برای ابزارهای Nano Banana, Veo, Runway, Kling, Luma, Blender و همچنین گروه فیلم‌برداری قابل استفاده است.

### چه چیزی تازه است؟

- **سخت‌سازی فنی و حقوقی:** اعتبارسنج مقاوم‌تر، تست‌های رگرسیون، کنترل فایل خصوصی و CI محدودشده؛ [گزارش بررسی](docs/QUALITY_REVIEW.md) و [مرز مجوزها و موارد نیازمند تأیید مالک](docs/COMPLIANCE.md). قبولی تست به‌معنای تضمین حقوقی یا تأیید تصاویر نیست.

- **آرشیو بخش‌بندی‌شدهٔ v18** با ۱۶ بخش مستند از آغاز ساسانیان تا پهلوی و ۱۲ پروندهٔ پژوهشی: [شروع از اینجا](docs/historical-iran-v18/README.md)
- **دستور فعال v18** با قاعدهٔ کوتاه‌نویسی فارسی (معمولاً ۵ تا ۱۲ واژه، حداکثر ۱۵) و اسلات‌های خالی و شرطی سرباز و پرچم: [`SYSTEM_PROMPT.md`](prompts/historical-documentary/SYSTEM_PROMPT.md)
- **فهرست راهنمای بخش‌محور** و ثبت تصمیم‌های ساسانیان متأخر و طاهریان/صفاریان: [`PROJECT_INDEX.md`](prompts/historical-documentary/PROJECT_INDEX.md)
- **سند اصالت و سیاست رسانه**: [`VERIFICATION.json`](docs/historical-iran-v18/VERIFICATION.json) · [`MEDIA_POLICY.md`](docs/historical-iran-v18/MEDIA_POLICY.md)

### قواعد اصلی

| قاعده | توضیح |
|---|---|
| **وفاداری به روایت** | هیچ نام، تاریخ یا رویدادی حذف، اضافه یا بی‌صدا اصلاح نمی‌شود. |
| **قالب خروجی** | یک خط `N \| Sentence:` به زبان روایت و یک خط `- Scene:` به انگلیسی که با Visual Anchor آغاز می‌شود. |
| **رفرنس شخصیت** | چهره، مو، لباس و زره شخصیت نام‌دار توصیف نمی‌شود؛ تصویر مرجع را شما می‌دهید. |
| **دوربین مستدل** | هر حرکت دوربین دلیل دارد؛ زوم «برای انرژی» و تکرار دوربین در صحنه‌های پیاپی ممنوع است. |
| **وضعیت تأیید** | درخواست، تحویل نوشتاری، تأیید نوشتاری و تأیید تصویر جدا ثبت می‌شوند. تعداد قاب، تأیید نیست. |

### شروع سریع

۱. مخزن را در پوشهٔ skillهای Claude Code کلون کنید (دستورها در [Quick start](#-quick-start)).<br>
۲. روایت را بدهید و بنویسید: «این روایت را به شات‌لیست تبدیل کن — خروجی طبق SYSTEM_PROMPT.md».<br>
۳. شیت‌های شخصیت و محیط را در `uploads/` بگذارید و نقش هر کدام را یک بار اعلام کنید.<br>
۴. برای ادامهٔ پروژهٔ ایران، از [`CURRENT_BRIEF.md`](prompts/historical-documentary/CURRENT_BRIEF.md) شروع کنید و `07_SECTION_DECISIONS.md` همان بخش را بخوانید.

### چه چیزی در مخزن نیست؟

تصاویر باینری، شیت‌های شخصیت، فایل‌های بکاپ و تاریخچهٔ گفت‌وگو منتشر نشده‌اند؛ فقط متن، پژوهش، تصمیم‌های تولید، metadata و hash آمده است. جدول کامل بخش‌ها در [v18 coverage](#-historical-iran-v18-coverage) و در [ثبت بخش‌ها](docs/historical-iran-v18/SECTION_REGISTER.md) است.

</div>

---

## 🤝 Contributing

History fidelity matters more than cleverness. In short:

- **Do not edit `SYSTEM_PROMPT.md`** in a pull request — propose changes through an issue.
- One sentence, one scene. Never add plot the narration did not state.
- Run the full offline regression, validator and repository-hygiene checks in the maintenance guide before every pull request.
- New historical regions go into `references/historical_boundaries.md` first, then into section notes.

Full rules: [`CONTRIBUTING.md`](CONTRIBUTING.md) · Sensitive reports: [`SECURITY.md`](SECURITY.md) · Releases: [`CHANGELOG.md`](CHANGELOG.md)

---

## 🙏 Attribution

- The engine, structure, adapters and the first 18 principles derive from **[cinematography-director](https://github.com/jayaprakash-pixel/cinematography-director)** by [Jayaprakash](https://github.com/jayaprakash-pixel), Apache-2.0. The pinned upstream revision is recorded in [`docs/workspace-maintenance.json`](docs/workspace-maintenance.json).
- The [Tears of Steel](https://mango.blender.org) demo remains with credit to the Blender Foundation, CC BY 3.0.
- The historical specification, approved lessons, reference doctrine, section notes and v18 archive record the downstream production workflow. This review does not certify authorship or third-party clearance of every included passage.
- No chat history, credentials or running environment are included.

## 📄 License

[Apache License 2.0](LICENSE) is the stated project license for contributions their rightsholders can license on those terms. Keep applicable notices, including [NOTICE](NOTICE). Third-party quotations, research/reference material and external media retain their own rights; public narration ownership and intended reuse still need owner confirmation. Read [COMPLIANCE](docs/COMPLIANCE.md); repository publication is not blanket legal clearance.

<div align="center">
<br>

*Communicates in Persian by default · English inside every `Scene` line*<br>
*Story before spectacle — every frame has a reason.*

</div>
