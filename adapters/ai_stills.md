# Adapter — AI stills (Nano Banana)

**Target: Nano Banana (Gemini) — 2.1 and Pro. Default target for the historical workflow (16:9 stills, one per Sentence).**

Checked: 2026-11-29 (Nano Banana 2.1 / Pro prompt surface; re-check the tool before a production run).

---

## What this adapter guarantees

* One **still image** per narration segment — one visible instant, no montage, no temporal move.
* Reference-conditioned generation: character sheets (face/wardrobe) + environment sheets (architecture) are bound as image references and **not re-described**.
* Output is a **single English prompt** plus the Sentence it illustrates; the prompt is copy-pasteable into Nano Banana.

---

## Prompt order (strict)

```
1. Subject + action (posture, gesture, gaze — NO costume/face re-description)
2. Place / setting (period architecture, materials — one coherent frame)
3. Camera (shot size, angle, height, position)
4. Lens / focus (focal feel, depth of field — shallow only when budgeted)
5. Light (source, direction, quality, temperature)
6. Palette / texture (period surfaces, wear, tactility)
7. Negative prompt (nouns only — "text, watermark, collage, white background, …")
8. Continuity line: reference binding (which sheet governs identity / environment)
```

### Template

```
[SUBJECT + ACTION — who, doing what, body language].
[PLACE — civilization/era/setting, one coherent environment].
[CAMERA — shot size, angle, height, position relative to subject].
[LENS/FOCUS — focal feel, DOF].
[LIGHT — key direction/quality, atmosphere].
[STYLE — palette, texture, grain].

Negative prompt: text, watermark, logo, collage, white background, presentation panel, extra limbs, deformed hands

References: character → uploads/اردشیر بابکان.png (identity only)
            environment → uploads/کاخ اردشیر بابکان محل شاه.jpg (🏛️ royal hall layout)
            flag → uploads/ساسانیان.png (translate motif to fabric, not historical proof)
```

### Rules

1. **Reference role isolation** — style refs (`image-1` … `image-11`) affect composition/light/proximity only; soldier sheet affects equipment only; flag affects fabric motif only; no cross-leak.
2. **Markers are text, not graphics** — `👨` / `👩` first mention per character per prompt, `🏛️` first mention per environment per prompt — reset each prompt. Never ask the model to "render emoji/crown/graphics".
3. **One frame, one light, one mood** — describe the moment the viewer freezes on, not the seconds before or after.
4. **Negative phrasing prohibited in the main prompt** — move all `no / don't / without` into the Negative prompt field as nouns.
5. **Character appearance** — do not re-describe clothes/armor/face/hair for named characters. Describe state-of-dress changes only when the story justifies them (mud/blood/dust).

---

## Aspect, resolution & safety

* Default: **16:9** (landscape). User cuts stills into 8+ s video in VEO; protect centre action, leave edit margin at edges when the composition includes a caravan/army continuing beyond frame.
* Sensitive staging (e.g. Surena fallen, blood, dagger): follow `VISUAL_DIRECTION.md` — moderately more blood, **no graphic wound**, no glorification; fallen dagger is interpretive.

---

## Quick checks before you paste

- [ ] Does the prompt contradict the character/environment sheet it references?
- [ ] Is the camera described with numbers/positions, not adjectives like "cinematic"?
- [ ] Is every exclusion in Negative prompt, not in main prose?
- [ ] Is the scene self-contained (names + place readable without previous prompts)?
