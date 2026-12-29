# Example: 2.39:1 film scene to a 9:16 Short

<!-- Modified downstream 2026-11-29: safe renderer invocation and precise license uncertainty. -->

- `BRIEF.md`: the task given to a fresh Claude session with only this skill installed. It came with frame strips (with a pixel ruler) of each shot.
- `edit_plan.json`, `timeline.json`, `report.md`: what the skill decided (crop keyframes, trims, captions, reasons). `cdcheck.py timeline timeline.json` returns 0 errors and 1 expected warning: the shallow focus is baked into the source.
- `render.py`: maintained compatibility entry into the shared local FFmpeg renderer. Supply `--font-caption /path/to/font.ttf --font-ui /path/to/font.ttf` after the source, plan and **new** output directory. It validates plans, does not download media, drops audio and refuses existing output directories. See [maintenance instructions](../../docs/MAINTENANCE.md) for requirements, limits and test scope.

Source: *Tears of Steel* (CC) Blender Foundation | mango.blender.org, CC BY 3.0 (`tears_of_steel_1080p.mov` from download.blender.org). The demo stays silent. The inherited soundtrack CC BY-ND claim was not independently verified against its asset license; no soundtrack-use permission is inferred. Verify the exact source and separately marked exceptions; see [rights notes](../../docs/COMPLIANCE.md).
