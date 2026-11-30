# Workflow — final visual audit (step 7)

Validate before delivery. This checklist extends the upstream audit with historical constraints.

## A. Machine validation

```
python scripts/cdcheck.py timeline timeline.json
```

* 0 errors required. Every warning is either fixed or explained in writing in section 7 of the report.

## B. Visual checklist (tick each; note failing shot ids)

- [ ] **Historical fidelity** — no invented plot, no anachronism, Visual Anchor era is tightest defensible (`core/historical_fidelity.md` + `references/historical_boundaries.md`)
- [ ] **Character / environment sheets** — no costume/face re-description; 🏛️/👨👩 first-mention per Scene only; reference roles not cross-leaked; one coherent frame (no collage)
- [ ] **Segmentation** — every Sentence 3–15 words, grammatically complete, zero omission, focal sync with its Scene
- [ ] **Camera motivation** — every move has a gate reason; no move during `hold_for_text`; no "energy zoom"
- [ ] **Camera diversity** — no identical consecutive cameras; no 2–3-angle loop across the sequence
- [ ] **Subject consistency** — same entity reads the same (AI: continuity sheet re-pasted)
- [ ] **Spatial continuity** — geography block respected; re-establish after big jumps; 180°/30°/eyeline/size step honored
- [ ] **Focus, light, colour** — DOF budget (`historical_documentary` ≤40% shallow), light direction/quality/temperature continuous per location, palette follows colour script
- [ ] **Objects/props** — in place, period-correct
- [ ] **Transitions** — each has a meaning; no decorative effects
- [ ] **Relevance** — every shot serves its beat's job; reveals have hides
- [ ] **Restraint** — budgets held; spectacle never outranks information (see `APPROVED_CREATIVE_LESSONS.md` → "grandeur is staged")
- [ ] **Adapter** — every emitted prompt/instruction is adapter-legal (check matrix) or has a named fallback
- [ ] **Intent** — the user's narrative meaning is unchanged

## C. Historical-documentary sign-off

- [ ] `APPROVED_CREATIVE_LESSONS.md` pre-generation 8-point check walked
- [ ] Active section notes (`SASANIAN_SECTION_NOTES.md` / `ARMENIA_SECTION_NOTES.md`) re-checked for superseded staging

Write the outcome in report section 7. A reader who stops after section 0 ("Director's summary") must still know cdcheck result and open historical questions.
