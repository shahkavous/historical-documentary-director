![Historical Documentary Director — cinematic repository banner](assets/repository-hero.svg)

<p align="center">
  <strong>Turn historical narration into cinematic, historically grounded productions.</strong><br/>
  Persian storytelling · English visual prompts · AI-assisted production
</p>

<p align="center">
  <a href="https://github.com/shahkavous/historical-documentary-director"><img src="https://img.shields.io/badge/GitHub-Repository-20232a?style=for-the-badge&logo=github" alt="GitHub repository"/></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-Apache--2.0-b68a52?style=for-the-badge" alt="Apache 2.0 license"/></a>
  <img src="https://img.shields.io/badge/Focus-Historical%20Documentary-34495e?style=for-the-badge" alt="Historical documentary"/>
  <img src="https://img.shields.io/badge/Prompts-English-536878?style=for-the-badge" alt="English prompts"/>
</p>

<p align="center"><em>History before spectacle. Every frame has a reason.</em></p>

---

## What this project does

Historical Documentary Director is a modular direction system for transforming Persian or English historical narration into a coherent visual production plan. It combines historical analysis, scene segmentation, cinematography, reference management, and tool-specific prompt adaptation.

<table>
<tr>
<td width="33%" align="center">
<h3>01 · Understand</h3>
Historical context, chronology, source boundaries and narrative intent
</td>
<td width="33%" align="center">
<h3>02 · Direct</h3>
Scene design, camera language, lighting, composition and continuity
</td>
<td width="33%" align="center">
<h3>03 · Produce</h3>
Shot lists, English prompts, production notes and structured timelines
</td>
</tr>
</table>

## Production pipeline

```mermaid
flowchart LR
    A["Narration"] --> B["Historical analysis"]
    B --> C["Scene segmentation"]
    C --> D["Visual direction"]
    D --> E["Cinematography"]
    E --> F["Tool-specific prompts"]
    F --> G["Shot list + timeline"]
```

**Core deliverables**
- Numbered `Sentence / Scene` shot list
- English scene prompts for visual-generation tools
- Character, environment and prop reference guidance
- Camera, lens, lighting, composition and movement direction
- Structured `timeline.json` with a Python validation script

## Featured work · Sasanian opening

The repository includes a production example built around the rise of Ardashir and the early Sasanian period.

| Explore | What you'll find |
|---|---|
| [Production brief](examples/sasanian_opening/brief.md) | Creative intent, scope and constraints |
| [Shot list](examples/sasanian_opening/shot_list.md) | Numbered scenes and visual direction |
| [Nano Banana prompts](examples/sasanian_opening/nano_prompts/) | Scene-by-scene image prompts |
| [Timeline](examples/sasanian_opening/timeline.json) | Structured sequence and timing data |
| [Example guide](examples/sasanian_opening/README.md) | Overview of the production sample |

> The example is intended to demonstrate the workflow and reference continuity. Historical claims should still be checked against the project's research and source notes.

## Quick start

```bash
git clone https://github.com/shahkavous/historical-documentary-director.git
cd historical-documentary-director
```

For Claude Code, install the skill from this repository or copy the project folder to:

```text
~/.claude/skills/historical-documentary-director/
```

Then provide a historical narration and ask the workflow to convert it into the project's `Sentence / Scene` format.

### Example input

> این روایت را طبق دستورالعمل پروژه به شات‌لیست تبدیل کن:
>
> در سال ۲۲۴ میلادی، اردشیر بابکان در نبرد هرمزدگان، اردوان چهارم را شکست داد.

The narration remains in its original language; visual scene descriptions are written in English for production tools.

## Designed for multiple production methods

| Production target | Adapter |
|---|---|
| AI image generation | [AI stills](adapters/ai_stills.md) |
| AI video generation | [AI video](adapters/ai_video.md) |
| Blender scenes and virtual cameras | [Blender](adapters/blender.md) |
| 2D and motion graphics | [2D motion graphics](adapters/motion_graphics_2d.md) |
| Physical camera crews | [Physical camera](adapters/physical_camera.md) |
| Editing and post-production | [DaVinci Resolve](adapters/edit_resolve.md) |

## Direction principles

- **Historical fidelity:** preserve chronology, identity, geography and causal relationships; do not invent events.
- **Motivated cinematography:** every framing choice and camera movement must serve the scene.
- **Reference discipline:** character, environment, equipment and style references have separate roles.
- **Visual continuity:** maintain spatial, costume, prop and character consistency across shots.
- **Production awareness:** adapt instructions to the actual capabilities of the target tool.

## Reference system

| Reference sheet | Controls | Must not override |
|---|---|---|
| Character | Identity, posture and action | Unprovided historical facts |
| Environment | Architecture, layout and spatial continuity | The identity of another location |
| Soldier / equipment | Visible equipment and design | Unverified historical certainty |
| Style | Mood, lighting and composition | Costume, symbols or geography |

<details>
<summary><strong>Open the project direction documents</strong></summary>

- [System prompt](prompts/historical-documentary/SYSTEM_PROMPT.md) — authoritative task specification
- [Visual direction](prompts/historical-documentary/VISUAL_DIRECTION.md)
- [Approved creative lessons](prompts/historical-documentary/APPROVED_CREATIVE_LESSONS.md)
- [Sasanian section notes](prompts/historical-documentary/SASANIAN_SECTION_NOTES.md)
- [Armenia section notes](prompts/historical-documentary/ARMENIA_SECTION_NOTES.md)

</details>

## Validation

Run from the repository root:

```bash
python scripts/cdcheck.py selftest
python scripts/cdcheck.py lint
python scripts/cdcheck.py timeline examples/sasanian_opening/timeline.json
```

## Repository map

<details>
<summary><strong>Show the module structure</strong></summary>

```text
historical-documentary-director/
├── SKILL.md
├── prompts/       # Historical direction and approved production notes
├── core/          # Historical fidelity, analysis and segmentation
├── modes/         # Documentary and format-specific modes
├── workflows/     # Narration-to-shot-list workflows
├── camera/        # Shots, angles, lenses and movement
├── composition/
├── lighting/
├── colour/
├── focus/
├── direction/     # Blocking, continuity and rhythm
├── adapters/      # AI, Blender, camera crew and editing
├── templates/     # Shot blueprint and timeline schema
├── references/    # Research and historical boundaries
├── examples/      # Sasanian opening and Tears of Steel
├── scripts/       # Validation tools
└── assets/        # Repository presentation artwork
```

</details>

## Attribution

The engine structure, adapters and cinematography principles derive from [cinematography-director](https://github.com/jayaprakash-pixel/cinematography-director) by Jayaprakash, under Apache-2.0. The historical direction specification and approved production knowledge are maintained in this repository. The Tears of Steel example is credited to the Blender Foundation under CC BY 3.0.

## License

[Apache License 2.0](LICENSE).

<p align="center">
  <strong>Built for historically grounded stories and cinematic images.</strong><br/>
  <sub>Persian narration · English scene prompts · history before spectacle</sub>
</p>
