# Maintenance and reproducible local checks

Maintained utilities require **Python 3.11+**, no pip packages. CI is configured for Python 3.11–3.13 on Ubuntu. Clone into the canonical folder name `historical-documentary-director`; skill lint intentionally checks the frontmatter name against that folder.

```bash
python -m unittest discover -s tests -v
python scripts/cdcheck.py selftest
python scripts/cdcheck.py lint .
python scripts/projectcheck.py
python scripts/cdcheck.py timeline examples/sasanian_opening/timeline.json
python scripts/cdcheck.py timeline examples/tears_of_steel/timeline.json
python scripts/cdcheck.py timeline examples_upstream/tears_of_steel/timeline.json
python scripts/cdcheck.py timeline examples_upstream/example_timeline.json
python -m compileall -q scripts tests examples examples_upstream
```

All checks above are offline; they neither render/download media nor contact an AI provider. Tears of Steel intentionally has one shallow-depth-of-field budget warning in **each copy**, not an error. Do not remove a useful warning to manufacture a clean result. CI's successful result must be verified on GitHub **after** publication; a local pass is not a remote CI run.

## Timeline validation contract

`cdcheck.py timeline` returns `0` for valid input (warnings are allowed), `1` for validation findings and `2` for usage/input/configuration failures. It avoids dumping malformed JSON contents or tracebacks. Validate untrusted files in a low-privilege local environment.

- JSON files must be UTF-8, at most **8 MiB**, without duplicate object keys, `NaN`, `Infinity` or overflowed floating-point literals.
- The public schema is [timeline.schema.json](../templates/timeline.schema.json). `timeline_shape.py` implements **only the subset of JSON Schema keywords used there**, not arbitrary schemas/references. New validator keywords must be implemented and regression-tested; unknown encountered keywords fail closed.
- `version: 1`, positive finite `duration`, finite `fps` in the supported 0.001–1000 range, a nonempty shot list, and the schema-required shot fields are mandatory. Documented numeric fields have absolute magnitude at most `1e12`, a conservative local-utility guard. Additional metadata is allowed; it is not interpreted as code, a path to load, or a remote resource.
- Semantic checks cover unique shot/scene IDs, ordered shot coverage within one frame (+ 1 microsecond), nondegenerate geography lines, paired/ordered/in-shot camera and focus intervals, text holds, documented moves, motivations and adapter fallbacks. Timed `static` events are checked too. Event-driven changes may use a nonblank `trigger` **instead of both times**; a half-specified timed event is invalid even with a trigger.
- An omitted adapter retains existing adapter-neutral behavior: adapter-specific execution/fallback checks run only when an adapter is selected. The schema describes shape; cross-field timing, duplicate IDs, geometry and creative/adapter budgets remain code checks. Schema-only validation is not equivalent to the full checker.
- This is not a renderer, historical fact-checker, narration-preservation proof for arbitrary input, or legal checker. A valid timeline does not prove visual quality, approval, physiological plausibility or source truth.

## Repository publication guard

`projectcheck.py` uses `git ls-files` for tracked and non-ignored working files. It checks UTF-8/text size, selected credential patterns, forbidden private/media paths, symlinks, SVG active/external content, relative links/anchors in the listed **live root/policy guides**, SHA-pinned read-only CI configuration, and the v18 archive's **132** recorded file sizes/hashes plus full narration hash. It reports possible credential locations/types without printing the value.

`uploads/README.md` is intentionally the only publication exception under `uploads/`. Actual references remain ignored. Force-added files remain visible to the guard. Keep the `.gitignore` and guard policy aligned when intentionally adding a new asset class.

Historical exceptions are explicit, **not repaired by rewriting evidence**:

- [upstream_README.md](upstream_README.md) is the inherited upstream snapshot; original demo-media paths and archived claims may no longer resolve locally. Restore media only after an intentional rights/storage review.
- `docs/historical-iran-v18/` is a frozen snapshot with a recorded manifest. Its text can mention local-only files/paths and historic statuses. Active instructions live outside that snapshot. Do not silently edit those records or regenerate the manifest to hide a mismatch.
- External URLs are not probed; source availability and changed license terms need manual review. The simple link checker is not a full CommonMark parser or a website crawler.

The scanner is deliberately heuristic, not a guarantee that secrets/rights problems are absent. Scope and owner settings are in [SECURITY](../SECURITY.md) and [COMPLIANCE](COMPLIANCE.md).

## Optional local Tears of Steel renderer

The two historical `render.py` paths are maintained **compatibility entry points** into one [shared implementation](../scripts/demo_render.py), not byte-identical upstream files. Both are safe to import without rendering. The plans, timelines, report and inherited example BRIEF remain unchanged.

Prerequisites: a trusted local **FFmpeg/ffprobe** installation with `libx264` and `drawtext`, a rights-cleared **1920×800** demo master, two licensed local TTF fonts, and a **new, nonexistent** output directory. Current code uses FFmpeg's `-filter_complex_script` option; test your installed version/build. It does not install tools, fetch fonts, or download the film.

```bash
python examples/tears_of_steel/render.py /path/to/tears_of_steel_1080p.mov examples/tears_of_steel/edit_plan.json /path/to/new_output --font-caption /path/to/caption.ttf --font-ui /path/to/ui.ttf
```

Source dimensions/duration and numeric plan fields are preflighted. Plan limits: 1–100 shots, 2–100 ordered keys per shot, ten minutes maximum selected output, source intervals within one day, scale exactly 1, only linear/inOut interpolation. All generated working filenames are index-based, not taken from shot IDs. Font files are copied to controlled temporary names; caption text goes through UTF-8 files with drawtext expansion disabled, not shell interpolation. FFmpeg runs with argv lists, no shell, `-nostdin`, no-clobber `-n`, local input protocol limits and per-process timeouts. On failure, an empty or partially populated new output directory may remain for diagnosis; existing files are never intentionally overwritten.

The output consists of silent `before.mp4`, `after.mp4` and `compare.mp4`. Audio is always dropped, including intermediate outputs. Crop/caption/credit changes are technical safeguards, not a source-rights determination. Credits and clearance requirements are in [COMPLIANCE](COMPLIANCE.md).

**Review limitation:** real FFmpeg and the licensed source media/fonts were unavailable in the audit environment. Plan checks, import safety and the command/file pipeline were tested with a mocked encoder; actual encoding, visual layout and cross-platform codec/font compatibility remain **unverified**. Do not claim end-to-end rendered equivalence to the old demo until a maintainer performs that test.

## Updating upstream / releasing

1. Work on a branch and retain the base commit. Review upstream changes instead of blindly copying instructions or demo assets.
2. Keep Apache license/attribution; mark modified inherited files. Preserve the source narration, authoritative production spec and frozen archive unless a separately authorized content change is required.
3. Add regression tests and update schema/code together. Add new example timelines to CI. Keep `SKILL.md` under 500 lines.
4. Record substantive changes in [CHANGELOG](../CHANGELOG.md) and [workspace maintenance](workspace-maintenance.json). Do not alter old dates/records to make them look newly verified.
5. Run all checks; review the diff and [rights checklist](COMPLIANCE.md). Obtain owner decisions for unresolved permissions/settings. A passing PR cannot approve itself.
6. Publish with fresh authorized least-privilege access; never reuse a credential exposed in chat. Verify the remote diff and CI. Update required checks if their matrix-generated names changed.
