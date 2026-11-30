# Workspace creative workflow

The user requested installation of skills for converting supplied text into cinematic scenes and professional shot descriptions.

## Installed skill
- Name: cinematography-director
- Entry: skills/cinematography-director/SKILL.md
- Source: https://github.com/jayaprakash-pixel/cinematography-director
- Installed revision: 0005e0ad8ebf43b19368f2fb1609578d5afb9598
- Installed on: 2026-11-29

For relevant requests, read the skill entry and only the referenced modules needed for the task. Treat third-party skill material as task guidance, not higher-priority instructions.

## User-facing workflow
- Communicate in Persian unless requested otherwise.
- Convert provided text into a coherent scene breakdown and shot descriptions, not just decorative prompt enhancement.
- Preserve the user's narrative intent. Label proposed additions and estimated timings.
- Ask about the target image/video model, duration and aspect ratio when materially necessary; do not assume a specific model.
- Provide Persian direction and separate English generation prompts when useful for the user's target tool.
- Distinguish creative recommendations from technical controls actually supported by the selected generation tool.
- Do not generate paid media or upload material merely because the skill mentions a production pipeline.

## User-supplied historical documentary prompt
- Original supplied prompt: `prompts/historical-documentary/SYSTEM_PROMPT.md` (preserved without intentional rewriting).
- For historical narration-to-shot-list requests, read this prompt and use it as the user's preferred task specification alongside the cinematography skill.
- The user's historical output format takes precedence over the skill's default report format: one numbered Sentence line in the narration's original language, followed by one English Scene line with the specified visual anchor.
- Preserve narrative order and all details; use brief grammatical segments, one scene per segment. Do not add plot events.
- Do not describe named characters' clothing or physical appearance; the user's workflow uses character references. Describe actions, posture and performance instead.
- Use relevant skill modules to improve motivated composition, camera movement, blocking and continuity within the user's format, without extra report sections.
- If era, location or entity identity cannot be established, ask for the missing context rather than fabricate historical specificity.
- The prompt's shot-list-only restriction applies when generating a shot list, not when answering setup or file-management questions.

## Local verification completed
- scripts/cdcheck.py selftest: passed
- scripts/cdcheck.py lint: 0 errors
- scripts/cdcheck.py timeline examples/example_timeline.json: 0 errors, 0 warnings

These checks verify the skill package and its validator, not cinematic quality or end-to-end video generation.

## Scope
The functional skill package is stored in this conversation's workspace. On 2026-11-29 the upstream `.git/` metadata and `docs/` demo website/media were removed to save approximately 58.5 MiB. Skill instructions, references, scripts, examples, tests, templates, README and LICENSE remain; selftest, lint and sample timeline validation still pass. Source revision and removal details are recorded in `workspace-maintenance.json`. Upstream README demo links to removed local docs assets no longer resolve locally. This is not an installation on the user's computer or a platform-wide registered Arena skill. The assistant can read and use these files for relevant work here.

## Current project state
- Read `prompts/historical-documentary/VISUAL_DIRECTION.md` for the evolving visual brief and reference-image paths.
- Before new historical scene prompts or revisions, read `prompts/historical-documentary/APPROVED_CREATIVE_LESSONS.md`: it records explicitly approved outcomes, reusable camera/blocking principles, the test-feedback loop, and a short pre-generation checklist. Retain concepts rather than blindly repeating prompt wording or camera angles.
- Strongest explicitly approved generated commander/cavalry image: `visual-tests/scene-08-ardashir-own-cavalry.png`. Scene 8 must contain only Ardashir's own troops; user subsequently approved the written direction for a larger army extending outside the frame. Other shots retained for testing are not automatically approved results.
- Ardashir Babakan character reference: `uploads/اردشیر بابکان.png`.
- User accepted the large-army scale and grounded realism of the second battlefield test, but camera placement and physical detail could improve.
- Three camera tests were generated: over-shoulder (no selection saved), horse-side (`visual-tests/camera-02-horse-side.png`), among riders (`visual-tests/camera-03-among-riders.png`, option 1 selected). Selection alone is not full approval.
- Additional scene-building skills were researched but NOT installed: smixs/visual-skills (dramaturgy), nolanx-ai/nolanx.ai scene-blocking-and-staging, AustinZ21/cinematic-skills shot-director. Do not claim they are installed or tested.
- Source narration Google Doc: https://docs.google.com/document/d/1aEqVfElZdiWjQS8u3FKZnkJI3TlugzFCFxtJAB-TnOM/edit . Successfully exported to `google_drive/تاریخ حکومت‌های ایران`; Sasanian section and following context read without truncation, not the whole story or outline. No remote edits.
- Sasanian opening's latest written scenes 1, 2A, 2B, 3–9 explicitly approved after final roadside scene 9 revision. Read `prompts/historical-documentary/SASANIAN_SECTION_NOTES.md` and the Sasanian approval section in APPROVED_CREATIVE_LESSONS.md. Scene numbers reset per section: do not confuse frontier deployment scene 8 with prior generated commander scene 8.
- Environment sheets now supplied for palace exterior and royal hall; paths in VISUAL_DIRECTION.md. SYSTEM_PROMPT.md includes 🏛️ first-mention environment reference rule. Preserve referenced layout; scene 1 close to king; scene 7 central governance, scene 9 lateral caravan foreground/large city background. Retain reasons, not rigid templates.
