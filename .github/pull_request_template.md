<!-- Modified downstream: privacy, rights, preservation and regression-test gates. -->
> This PR is public. Use synthetic examples and redacted logs; do not attach private narration, reference sheets, personal data, credentials or restricted third-party material.

## What changed and why

## How to test

- [ ] `python -m unittest discover -s tests -v`
- [ ] `python scripts/projectcheck.py`
- [ ] `python scripts/cdcheck.py selftest`
- [ ] `python scripts/cdcheck.py lint .`
- [ ] `python scripts/cdcheck.py timeline examples/sasanian_opening/timeline.json`
- [ ] Updated `docs/workspace-maintenance.json` if you touched skill modules

## Screenshots / generated prompts (if visual)

## Rights, safety and preservation

- [ ] I have authority to submit my contribution; third-party sources/licenses/required credits and modifications are identified.
- [ ] No secrets, private reference files, personal data or unlicensed raw media are added.
- [ ] Frozen archive, full narration and authoritative spec remain unchanged, or a separately authorized content/incident change is explicitly documented.
- [ ] Regression tests cover the fix; mocked vs actual rendered verification is clearly distinguished.
- [ ] Inherited-file changes are marked and upstream attribution is preserved.
- [ ] No write token/secrets/elevated PR workflow permissions were introduced.
