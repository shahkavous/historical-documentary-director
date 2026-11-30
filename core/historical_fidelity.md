# Historical fidelity — the source-fidelity boundary

**Read this module before any historical staging decision. It defines what you may invent and what you must not.**

---

## Two layers, never confused

| Layer | You MAY invent | You MUST NOT invent | Source of truth |
|---|---|---|---|
| **NARRATIVE FACTS** | nothing | plot events, names, dates, outcomes, causality, who killed whom, who signed what, whether a meeting happened | the user's narration text + `VISUAL_DIRECTION.md` "Historical boundaries" |
| **VISUAL STAGING** | period-authentic drape: light, atmosphere, texture, architecture, props, environmental activity, hands, posture, micro-expression, blocking, depth, crop | any new historical event used to explain an abstract sentence | era + region + research; nearest defensible visual |

Violation test: *would a historian watching the image think a new historical claim was being made?* If yes → remove it.

---

## Character rule (reference-conditioned generation)

The user supplies **character reference sheets** (e.g. `uploads/اردشیر بابکان.png`). Therefore:

* **Never** describe costume, armor, headdress, jewelry, facial geometry, hair or physical appearance for any named character. Refer to them by role/name and describe only:
  * posture, weight distribution, gait, gesture, hand action
  * breathing, gaze direction, interpersonal distance, who faces whom
  * emotional state *as readable body language*, not as costumed assertion
* One exception: when a story beat *is* about a tangible change in condition (mud/blood/dust on garments, exhaustion, wound **requested by the user**), describe it as **state of dress**, not as a new costume. Keep it restrained and attach a provenance note.
* Gender marker `👨`/`👩` on first mention per Scene is a textual anchor, not a visual description.

> Why: the image model already sees the reference face/clothes. Re-describing them causes drift and contradicts the sheet.

---

## Environment rule (reference-conditioned generation)

* `🏛️` marks the **first** explicit name of a reference-backed palace/environment per Scene (anchor + body = one count). Never in `Sentence`.

| Sheet | Visual duty |
|---|---|
| `کاخ اردشیر باباکان.jpg` | exterior massing, gate, domes, approach, pool |
| `کاخ اردشیر بابکان محل شاه.jpg` | hall layout, dais/throne, openings, materials |

* Treat each sheet as **spatial continuity** — preserve proportions, openings and fixed furnishings. Produce **one coherent full-frame still**, never the sheet's collage, white background or annotation panels.
* Exterior vs interior are distinct — do not blend them.

---

## What counts as an anachronism

Before you write a Scene, scan for:

* architecture / materials / construction that post-dates the Visual Anchor's year
* weapons / armor / equipment from the wrong century
* symbols, banners, scripts, insignia leapt from another civilization or period
* medieval, WWII, or modern geography/costume leaked from style references (`image-1` … `image-11` are **composition only**)

When uncertain: choose the **broadest defensible** background (plain period stone, timber, earth, textile) over a specific named monument you cannot source.

---

## Abstract-then-concrete routing

When the `Sentence` states an abstract idea (consequence, cause, importance, passage of time, attitude) rather than a physical action, **do not invent a new event**. Pick one of the three documentary-safe routes and stage it in the already-established setting:

| Route | How it looks | When to use |
|---|---|---|
| **Symbolic B-roll** | an authentic object/place carrying the idea (e.g. shadows moving across a carved relief → passing time) | time, legacy, institution |
| **Environmental metaphor** | atmosphere acting on the place (wind carrying dust over quiet stone → decline) | loss, scale, aftermath |
| **Character micro-study** | small human action under the idea (hands tightening on a scroll edge → tension) | decision, pressure, allegiance |

Every abstract Scene must still be **self-contained**: name the era, place and who/what is in frame.

---

## Period anchoring

Required: choose the **most accurate defensible era** the evidence supports — never an arbitrary pretty year. If the narration does not give an exact year, state the broadest honest band:

* Good: `[Sasanian Empire | 224 CE | …]`, `[Parthian Empire | 53 BCE | …]`
* Fallback when unsourced: `[Ancient Near East | Iron Age | …]`, `[Medieval Europe | High Middle Ages | …]`
* Bad: inventing `| 1187 CE |` for a Sasanian scene because it "sounds epic"

If a location is unnamed, use the honest geographic/architectural setting (`Royal War Tent`, `Mesopotamian River Plain`, `Western Armenian Frontier`) — never a modern border or an unevidenced toponym.

---

## Boundary register (project-evidenced)

From `VISUAL_DIRECTION.md` and `APPROVED_CREATIVE_LESSONS.md`:

* Orodes II / Surena (1st c. BCE) and Ardashir / Artabanus at Hormozdgan (224 CE) are ~300 years apart — mark the transition, do not flow as one episode.
* Surena is dead in frame; do not assert a specific execution method. A fallen dagger is interpretive staging by user request.
* Hormozdgan site/terrain is uncertain — no named exact location or personal duel.
* Scene 5's empty throne/crown is **Achaemenid-inspired symbolic staging in Pars**, not Median, not a documented court display.
* Scene 6 fortress is an unspecified reconstruction until sourced.
* Research flag `ساسانیان.png` = translate artwork into **physical fabric**; do not claim a verified 224 CE design and do not invent symbols.
* Natural atmosphere follows setting and action — never auto-add fog/swamp/mud/dust/ruins.

### Sasanian opening specifics

* Scene numbers reset per section — frontier deployment Scene 8 ≠ earlier commander Scene 8.
* Scene 1: camera near dais, king knees-up (subject hierarchy > architecture).
* Scenes 2A/2B: approved two-prompt exception for one revival sentence.
* Scene 7: governance = king + official + document + clerk (not generic city traffic).
* Scene 9 final (approved): roadside, human height, caravan **across** lower frame cropped at sides, large inhabited city across valley (upper/middle frame), valley gap — not aerial, not receding-vanish-point.

### Armenia specifics (298 CE treaty — not 363)

* Tiridates seated on throne: throne readable, knees-up, near-frontal slightly low.
* Official Christianity: early 4th c., debated date — no forced 301 CE; Rome not yet officially Christian; no later cathedral/mitre/papal staging.
* No modern borders; Armenia is a substantial kingdom in the map.

---

## Checklist before writing each Scene

- [ ] No new historical plot, meeting, duel, letter, riot or conversion invented?
- [ ] Costume/face not re-described for any named character?
- [ ] Anachronism scan passed?
- [ ] 🏛️ / 👨👩 placement follows per-Scene first-mention rule?
- [ ] Abstract sentences use one of the three safe routes inside the established world?
- [ ] Visual Anchor era is the tightest **defensible** year/band?
