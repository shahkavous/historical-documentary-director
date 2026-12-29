# Changelog

<!-- Downstream review additions 2026-11-29; previous historical entries retained. -->

All notable changes to this skill are documented here.

## [Unreleased]

### Hardening review — 2026-11-29

- Added schema-first finite/typed timeline validation, strict bounded JSON reads, duplicate-ID/geography checks and complete camera/focus/text-hold intervals; reject malformed CLI inputs without dumping their contents.
- Added offline regression tests and `projectcheck.py`: private/media/credential/SVG checks, selected live relative links, pinned-CI rules and frozen v18 integrity verification.
- Hardened CI with full action SHAs, read-only permissions, no persisted checkout credentials, timeout, concurrency and a configured Python 3.11–3.13 matrix. Local verification does not substitute for a remote Actions run.
- Consolidated both upstream-derived renderer entry points into a validated local implementation: no execution on import, explicit licensed fonts, source metadata preflight, controlled temporary filenames, no clobber, silent output and disabled caption expansion. Real FFmpeg/media rendering remains unverified in this environment.
- Added NOTICE, rights-scope/release gates, truthful security/privacy limits and maintenance/review guides; strengthened public contribution templates and private-upload ignore rules. No legal-clearance or zero-security-issues guarantee is asserted.
- Clarified skill-reference paths without changing source narration, authoritative SYSTEM_PROMPT, example edit plans or the 132 manifest-covered v18 archive files.

### Prior entries — recorded date 2026-12-29

The following entries and the original 1.0.0 date below are inherited chronology, not reverified release dates. Their future-dated labels are retained as historical records rather than silently corrected by this review.

- Reviewed and verified the Google Drive v18 snapshot (351 source files, 95 images; three complementary ZIPs with matching hashes).
- Updated the active historical specification with the user-authorized Persian brevity rule and conditional Sasanian soldier/flag reference slots; preserved the pre-brevity snapshot.
- Added section-aware navigation, late Sasanian and Tahirid/Saffarid decision registers, and updated segmentation/audit workflows.
- Added `docs/historical-iran-v18/`: professional Persian overview, section register, 12 section folders with documented research/decision gaps, reference metadata, media policy and sanitized verification manifest.
- Preserved `docs/narration-full.txt` byte-for-byte against the v18 export. No image binaries, private uploads, backup ZIPs, remote story edits or new AI media were published/generated.
- README v3: new front page with SVG banner and pipeline diagram (`assets/readme/`), "What's new" summary, at-a-glance figures, full 16-section v18 coverage table, reading order, all 26 principles, validation results, media/rights table, known gaps and an expanded Persian guide.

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
