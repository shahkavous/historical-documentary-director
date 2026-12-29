# Contributing

Modified from the upstream-derived starter on 2026-11-29: expanded tests, privacy/rights gates and preservation rules.

This is a production skill — history fidelity matters more than cleverness. Read [SECURITY](SECURITY.md), [COMPLIANCE](docs/COMPLIANCE.md) and the [maintenance guide](docs/MAINTENANCE.md) before submitting.

## Content, rights and privacy rules

1. **Do not edit `prompts/historical-documentary/SYSTEM_PROMPT.md`** during routine maintenance. It is the authoritative spec, preserved verbatim. Propose a separately reviewed change instead.
2. Do not rewrite source narration, silently correct historical assertions, renumber approved exceptions or infer approval from a file's presence. One sentence = one scene, except explicitly documented approved exceptions.
3. Preserve the frozen v18 archive, its verification manifest, full narration and provenance records. Add a new erratum outside the archive instead of silently replacing history. A real privacy/rights incident requires a separately authorized removal/history process, not a cosmetic checksum refresh.
4. Use **synthetic, minimal reproductions** in public issues/PRs. Do not paste client narration, faces/reference sheets, personal data, private source URLs, access tokens or raw logs. Redact without changing the relevant technical symptom. Ask for a private channel before sending sensitive details.
5. Submit only material you are authorized to contribute under the applicable project license. Identify third-party content, source, exact license/permission and modifications. Existing third-party notices stay intact; don't assert that Apache-2.0 clears someone else's rights. No new CLA or ownership guarantee is implied.
6. New historical regions go to `references/historical_boundaries.md` first, then section notes. Research images are not approved character/environment sheets. Keep actual uploads and raw media out of Git; follow `.gitignore` and `projectcheck.py`.

## Required local checks

Clone into `historical-documentary-director` so skill-name lint matches the folder. Use Python 3.11+:

```bash
python -m unittest discover -s tests -v
python scripts/cdcheck.py selftest
python scripts/cdcheck.py lint .
python scripts/projectcheck.py
python scripts/cdcheck.py timeline examples/sasanian_opening/timeline.json
python scripts/cdcheck.py timeline examples/tears_of_steel/timeline.json
python scripts/cdcheck.py timeline examples_upstream/tears_of_steel/timeline.json
python scripts/cdcheck.py timeline examples_upstream/example_timeline.json
```

These checks use no network or media downloads. Explain expected warnings; do not suppress checks to obtain a green build. CI's configured Python matrix is 3.11–3.13, with read-only permissions and SHA-pinned actions. Owner-required branch checks may need to be updated if job names change.

## Adding a new adapter, mode or validation rule

- Copy the nearest existing `adapters/*.md` or `modes/*.md`; state executable capabilities, limits and fallbacks.
- Update `scripts/cdcheck.py` capability/budget tables and `templates/timeline.schema.json` together. The schema-subset interpreter is deliberately not a general JSON Schema engine; implement/test new keywords before using them.
- Add positive, malformed-input and semantic regression tests; add a small synthetic example and wire its timeline into CI.
- Keep `SKILL.md` under 500 lines; its frontmatter `name` must equal the canonical checkout folder name.
- Optional renderer changes require plan/import/command safety tests. Distinguish mocked tests from a real licensed-media render; don't claim visual approval from a unit test.

## Review and commits

Use `feat:`, `fix:`, `docs:` or `chore:` with one clear topic. Update `CHANGELOG.md` and `docs/workspace-maintenance.json` for substantive skill/tool changes. Mark inherited files that were modified and preserve Apache/upstream attribution in [NOTICE](NOTICE).

Review the diff for scope, rights, reference privacy and unintended archive edits. Passing CI is not approval, a complete secret/history audit or legal clearance. Maintainers must review untrusted changes before merging; do not add secrets or elevated workflow permissions to test a PR.
