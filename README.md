# Historical Documentary Director

<p align="center">
  <strong>Persian narration → cinematic shot lists → production-ready AI prompts</strong>
  <br />
  A history-first direction workflow for turning documentary narration into visually coherent, historically grounded scenes.
</p>

<p align="center">
  <a href="https://github.com/shahkavous/historical-documentary-director"><img alt="Repository" src="https://img.shields.io/badge/GitHub-Repository-181717?logo=github" /></a>
  <a href="LICENSE"><img alt="License: Apache 2.0" src="https://img.shields.io/badge/License-Apache--2.0-blue.svg" /></a>
  <img alt="Primary language" src="https://img.shields.io/badge/Language-Persian%20%2B%20English-7c3aed" />
  <img alt="Workflow" src="https://img.shields.io/badge/Workflow-Documentary%20Production-c08a45" />
</p>

<p align="center"><em>Story before spectacle — every frame has a reason.</em></p>

---

## At a glance

| Input | Direction process | Deliverables |
|---|---|---|
| Persian or English historical narration | Historical analysis · scene segmentation · visual direction · cinematography · continuity | Numbered shot list · English scene prompts · production blueprint · `timeline.json` |

**Designed for:** documentary creators, historical storytellers, and AI-assisted production workflows using **Nano Banana, Veo, Runway, Kling, Luma, Blender**, and conventional camera crews.

### Core principles

- **Historical fidelity first.** Preserve names, dates, events, and causal relationships. Never invent story events or introduce anachronisms.
- **Every shot has a purpose.** Camera, lens, lighting, composition, and movement must serve the story.
- **Reference-led consistency.** Character sheets define identity; environment sheets define place; equipment references define objects.
- **Production-aware output.** Prompts and instructions are adapted to the capabilities of the intended tool.
- **Validated timelines.** Structured timelines can be checked with the included Python validator.

---

## How it works

```mermaid
flowchart TD
    A["Historical narration"] --> B["Segment into visual beats"]
    B --> C["Preserve facts, names and chronology"]
    C --> D["Choose visual strategy and references"]
    D --> E["Direct camera, light, composition and action"]
    E --> F["Adapt for the production tool"]
    F --> G["Shot list + AI prompts + timeline.json"]
    G --> H["Validate with cdcheck.py"]
```

Each numbered item follows a compact output contract:

```text
[N] | Sentence: <same language as the narration, 3–15 words>
- Scene: (Camera Angle) [Civilization | Year | Subject | Location] <English scene description>
```

The narration line stays in its original language. The scene description is written in English for production tools.

---

## Quick start

### 1. Install

Clone the repository:

```bash
git clone https://github.com/shahkavous/historical-documentary-director.git
cd historical-documentary-director
```

For Claude Code, install the skill from this repository or copy the folder to:

```text
~/.claude/skills/historical-documentary-director/
```

### 2. Give it a narration

Example:

> این روایت را طبق `SYSTEM_PROMPT.md` به شات‌لیست تبدیل کن:
>
> در سال ۲۲۴ میلادی، اردشیر بابکان در نبرد هرمزدگان، اردوان چهارم را شکست داد.

The skill reads `SKILL.md`, loads the relevant modules, and produces the numbered `Sentence / Scene` output.

### 3. Add visual references (optional)

Place reference sheets in `uploads/` or provide their paths. Declare each reference's role explicitly:

| Reference | Intended role |
|---|---|
| Ardashir character sheet | Identity and pose |
| Palace exterior / royal hall | Environment layout and continuity |
| Sasanian soldier sheet | Equipment and military appearance |
| Flag reference | Fabric and flag design |
| Cinematic style references | Composition and lighting only |

Reference roles must not bleed into one another. A style reference, for example, must not redefine historical costume, symbols, or geography.

---

## Featured production: Sasanian opening

<p align="center"><strong>Flagship example · Ardashir-era scenes · 3rd century CE</strong></p>

The Sasanian opening is the project's main approved production example. It includes scenes **1, 2A/2B, and 3–9**, with real Nano Banana stills and a validated timeline.

It demonstrates:

- Reference continuity between the palace exterior and royal hall.
- A deliberate two-prompt exception for one narration beat: Achaemenid remains and Sasanian grandeur.
- Clear distinction between frontier and commander scenes.
- A roadside composition using lateral foreground movement and a large city in the background.

**Explore the example:**
- [Production brief](examples/sasanian_opening/brief.md)
- [Shot list](examples/sasanian_opening/shot_list.md)
- [Example README](examples/sasanian_opening/README.md)
- [Timeline](examples/sasanian_opening/timeline.json)
- [Nano Banana prompts](examples/sasanian_opening/nano_prompts/)

---

## The direction workflow

The system follows eight stages. It loads only the modules needed for the current task.

| Stage | Purpose | Main output |
|---|---|---|
| 01 · Understand | Identify era, intent, references, format, and target | Brief card |
| 02 · Structure | Break narration into meaningful visual beats | Beat map |
| 03 · Emotion | Identify dominant emotion and intensity | Emotional direction |
| 04 · Visual strategy | Decide what the audience must see, infer, or not see | Visual plan and colour direction |
| 05 · Shot decisions | Select framing, lens, composition, and action | Shot list |
| 06 · Timing | Sequence shots and establish duration | `timeline.json` |
| 07 · Validate | Audit continuity and timeline structure | Validation report |
| 08 · Deliver | Adapt instructions to the target tool | Production-ready prompts |

### Non-negotiable cinematography rules

1. Every camera movement needs a motivation: reveal, follow, approach, withdraw, relate, orient, subjective perspective, or rhythm.
2. A zoom is a change in looking; a dolly is movement into or through space.
3. Shallow depth of field is a deliberate choice, not a default.
4. Choose camera distance before choosing the lens.
5. Keep physical-camera and virtual-camera instructions distinct.
6. Check the target tool's capabilities instead of assuming it supports every instruction.
7. Avoid repeating the same camera setup in consecutive scenes.
8. If era, location, or identity is uncertain, ask rather than fabricate.

---

## Reference system

| Reference type | Defines | Does not define |
|---|---|---|
| Character sheet | Identity, posture, action | Unprovided historical costume details |
| Environment sheet | Layout, proportions, openings, fixed furnishings | A different location or era |
| Soldier / flag reference | Equipment or fabric design | Unverified historical certainty |
| Style reference | Composition, lighting, proximity | Identity, costume, symbols, geography |

Character and environment markers reset for each scene. They are production anchors, not graphics to render into the image.

<details>
<summary><strong>Reference files and approved production notes</strong></summary>

The following project notes contain the current approved direction and constraints:

- [Authoritative system prompt](prompts/historical-documentary/SYSTEM_PROMPT.md)
- [Visual direction](prompts/historical-documentary/VISUAL_DIRECTION.md)
- [Approved creative lessons](prompts/historical-documentary/APPROVED_CREATIVE_LESSONS.md)
- [Sasanian section notes](prompts/historical-documentary/SASANIAN_SECTION_NOTES.md)
- [Armenia section notes](prompts/historical-documentary/ARMENIA_SECTION_NOTES.md)

**Important:** `SYSTEM_PROMPT.md` is the authoritative task specification and is intentionally preserved verbatim. Its output format takes precedence over optional report formats.

</details>

---

## Production adapters

Choose the adapter for the tool or production method you are using.

| Target | Guide | Use |
|---|---|---|
| **AI still images** | [`ai_stills.md`](adapters/ai_stills.md) | Reference-conditioned still generation |
| **AI video** | [`ai_video.md`](adapters/ai_video.md) | Veo, Runway, Kling, and Luma camera/action prompts |
| **Blender** | [`blender.md`](adapters/blender.md) | Virtual camera, focal length, depth of field, keyframes |
| **2D / motion graphics** | [`motion_graphics_2d.md`](adapters/motion_graphics_2d.md) | 2D camera calls, scales, and easing |
| **Physical camera crew** | [`physical_camera.md`](adapters/physical_camera.md) | Lens, rig, aperture, and lighting setup |
| **DaVinci Resolve** | [`edit_resolve.md`](adapters/edit_resolve.md) | Cut list, J/L cuts, punch-ins, and speed ramps |

---

## Validation

Run the checks from the repository root:

```bash
python scripts/cdcheck.py selftest
python scripts/cdcheck.py lint
python scripts/cdcheck.py timeline examples/sasanian_opening/timeline.json
python scripts/cdcheck.py timeline examples/tears_of_steel/timeline.json
```

The timeline validator uses Python's standard library; no third-party package is required for these checks.

---

## Project map

<details>
<summary><strong>Show repository structure</strong></summary>

```text
historical-documentary-director/
├── SKILL.md
├── README.md
├── LICENSE
├── prompts/historical-documentary/
│   ├── SYSTEM_PROMPT.md
│   ├── VISUAL_DIRECTION.md
│   ├── APPROVED_CREATIVE_LESSONS.md
│   ├── SASANIAN_SECTION_NOTES.md
│   └── ARMENIA_SECTION_NOTES.md
├── core/                 # Historical fidelity, segmentation, visual storytelling
├── modes/                # Historical documentary and format-specific modes
├── workflows/            # Narration-to-shot-list and visual-audit workflows
├── camera/               # Lens language, shots, angles, movement
├── composition/
├── lighting/
├── colour/
├── focus/
├── direction/            # Blocking, continuity, sequencing, rhythm
├── adapters/             # AI stills, AI video, Blender, crew, editing
├── templates/            # Shot blueprint, reports, timeline schema
├── references/           # Historical boundaries and research references
├── examples/
│   ├── sasanian_opening/ # Flagship approved production
│   └── tears_of_steel/   # Upstream Blender demo
├── scripts/
│   └── cdcheck.py        # Timeline and package validator
├── uploads/              # User-provided visual references
└── docs/                 # Provenance and maintenance notes
```

</details>

---

## Attribution & provenance

- The engine structure, adapters, and cinematography principles derive from [cinematography-director](https://github.com/jayaprakash-pixel/cinematography-director) by [Jayaprakash](https://github.com/jayaprakash-pixel), under Apache-2.0. The upstream revision is recorded in `docs/workspace-maintenance.json`.
- The historical task specification, approved creative lessons, reference doctrine, and section notes are the project owner's production knowledge, maintained under `prompts/historical-documentary/`.
- The [Tears of Steel](https://mango.blender.org) example is credited to the Blender Foundation and distributed under CC BY 3.0.

## License

This project is distributed under the [Apache License 2.0](LICENSE). Review the attribution and provenance notes above when reusing or redistributing material.

---

<p align="center">
  <strong>Built for historically grounded stories and cinematic images.</strong>
  <br />
  <sub>Persian narration by default · English scene prompts · history before spectacle</sub>
</p>
