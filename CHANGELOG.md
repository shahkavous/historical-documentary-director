# Changelog

All notable changes to this skill are documented here.

## [1.0.0] — 2026-11-30

- Initial public release as `historical-documentary-director`
- Engine: `cinematography-director` rev `0005e0ad` (Apache-2.0) + historical specialization
- New core: `core/historical_fidelity.md` (source-fidelity boundary), `core/segmentation.md` (3–15 words, focal sync), `references/historical_boundaries.md` (era map, Sasanian/Armenia)
- New mode: `modes/historical_documentary.md` (M-doc, 16:9 still default, budget 35% moving / 40% shallow)
- New adapter: `adapters/ai_stills.md` (Nano Banana 16:9, reference-conditioned, positive phrasing)
- Workflows: `workflows/narration_to_shotlist.md` (8-step), `workflows/scene_to_shotlist.md`, `workflows/final_visual_audit.md`
- Flagship example: `examples/sasanian_opening/` — approved written scenes 1, 2A/2B, 3–9 (2026-11-29) + per-scene Nano prompts + `timeline.json` (`cdcheck 0 errors`)
- Provenance: `prompts/historical-documentary/` preserved verbatim, `docs/narration-full.txt` (67,508 bytes), `docs/workspace-maintenance.json`
- CI: `.github/workflows/ci.yml` (selftest + lint + timelines)
- README v2: centered header, mermaid pipeline, adapter table, Persian summary, install as `~/.claude/skills/…`
