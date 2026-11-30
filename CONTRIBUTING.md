# Contributing

This is a production skill — history fidelity matters more than cleverness.

## Quick rules

1. **Do not edit `prompts/historical-documentary/SYSTEM_PROMPT.md`** — it is the authoritative spec, preserved verbatim. Propose changes via an issue instead.
2. One sentence = one scene. Never add plot that the narration did not state.
3. Run the validator before every PR:

```bash
python scripts/cdcheck.py selftest
python scripts/cdcheck.py lint .
python scripts/cdcheck.py timeline examples/sasanian_opening/timeline.json
```

4. Keep `SKILL.md` under 500 lines; frontmatter `name` must equal the folder name.
5. New historical regions go to `references/historical_boundaries.md` first, then to section notes.

## Adding a new adapter or mode

- Copy the nearest existing `adapters/*.md` or `modes/*.md`
- Add its capability matrix / budget to `scripts/cdcheck.py` (`BUDGET`, `MOVES`, `MOTIVATIONS`)
- Extend `templates/timeline.schema.json` enums if you add a new `adapter`/`mode`
- Add an example under `examples/` and wire it in CI (`.github/workflows/ci.yml`)

## Commit style

`feat:`, `fix:`, `docs:`, `chore:` — one topic per commit. Update `CHANGELOG.md` and `docs/workspace-maintenance.json` for skill changes.
