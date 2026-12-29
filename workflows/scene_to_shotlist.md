# Workflow — one historical sentence → polished Scene

Use for a single narration sentence or "how do I shoot this one beat?".

1. One-line brief: intent (user's words), era (tightest defensible), mode, adapter (default `ai_stills.md`).
2. Geography block (`direction/blocking_and_continuity.md`) — line of action, where the subject stands, who faces whom — and the sentence's one emotional change.
3. If the beat has a reveal, write its see/hide pair (`core/visual_storytelling.md`).
4. Lock the Visual Anchor: `(Camera) [Civilization | Year | Subject | Location]`.
5. Draft the Scene: one visible instant, self-contained (names + place without prior context), no costume/face re-description, 👨👩/🏛️ per-Scene first-mention only.
6. Choose lens/distance → composition (FG/MG/BG, thirds as a choice) → depth/DOF budget → light → palette; run the motivation gate on any move (static is often the right answer for history). Vary the camera from the previous Scene.
7. Adapter prompt: translate the same decisions into the target adapter's prompt template (positive phrasing, Negative field, continuity line, reference binding).
8. One rejected alternative for this beat + reason, and a coverage note for edit (what extra frame to grab if batch-generating).

No `timeline.json` required for a single still; add one only when timing matters. Keep the Sentence within the active `SYSTEM_PROMPT.md` limit: Persian normally 5–12 words, maximum 15; otherwise 3–15 words in the input language.
