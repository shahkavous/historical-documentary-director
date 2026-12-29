# Technical, security and rights-risk review

**Review date:** 2026-11-29
**Baseline:** `da13f6ac8f8ef17ccc7b69880f9abdf9e47740b7`
**Repository:** https://github.com/shahkavous/historical-documentary-director
**Evidence state:** the checks recorded below were performed locally before publication. Publication and subsequent remote CI status must be verified from the GitHub commit/Actions records; this report is not a live deployment-status page. No Drive document or repository security/account setting was changed during the local review.

This is a bounded engineering review of the checked-out source, not a warranty, exhaustive penetration test, full Git-history audit, historical fact certification or jurisdiction-specific legal opinion. Broad maintenance permission was used to improve tools and guides, **not** to rewrite narration, historical decisions or approvals.

## Findings and disposition

Priorities below are maintenance priorities, not CVSS scores or claims of exploitable vulnerabilities in a deployed service.

| Priority | Observed baseline problem | Change / remaining limit |
|---|---|---|
| High | `cdcheck`: zero FPS caused `ZeroDivisionError`, a missing shot end caused `KeyError`, and NaN duration passed as valid | Schema-first shape/type validation, finite-number guards, explicit input limits and safe CLI errors; new regression tests. |
| High | Invalid focus/event timing, duplicate IDs, reversed/out-of-shot text holds and malformed geography could evade checks or reach unsafe assumptions | Require paired, ordered and bounded intervals; validate static events too; unique IDs and nondegenerate geography. Creative judgment and physical correctness are still manual. |
| High | `.gitignore` promised private uploads but did not actually exclude their content; issue templates requested full narration/reference sheets | Real private/environment/media ignore rules, tracked-file publication guard and synthetic/redacted public reporting guidance. Only `uploads/README.md` remains a tracked guide. Existing history, ignored files and cloud state were not audited. |
| High | Root license scope could be mistaken for permission to reuse all narration, quotes, images or externally hosted assets | Added NOTICE, explicit [rights boundary and release gates](COMPLIANCE.md), source/permission template and owner-confirmation requirements. Existing copyright/third-party rights are not changed; clearance is **open**. |
| Medium | CI used floating action tags, unspecified permissions, persisted checkout credentials by default, one runtime and no regression suite | Full action SHAs, read-only permissions, no persisted credentials, ten-minute timeout, concurrency and Python 3.11–3.13 matrix. GitHub settings/check names and the actual remote run remain owner tasks. |
| Medium | Both demo renderers executed on import, used Windows-only font paths, constructed work paths from plan IDs and used overwrite mode | One maintained shared implementation, safe import, validated numeric plan/source dimensions, supplied licensed fonts copied to controlled names, index-based files, local protocols, argv/no shell, disabled drawtext expansion, no-clobber output and process timeouts. Native parser security and real encoding remain unverified. |
| Medium | Security policy claimed no user data/credentials were handled and promised unverified response times | Honest external-agent/model/privacy/native-tool threat model; no unsupported SLA; private reporting availability and contact ownership are explicitly unverified. |
| Low | Skill reading order used ambiguous short paths; inherited demo documentation implied unchanged renderer / fixed Windows setup | Explicit reference paths and accurate current entry-point instructions. Authoritative creative spec unchanged. |
| Low | Prior changelog/maintenance records include dates later than the review date | Old records preserved and flagged as unverified chronology. No new release date was invented or old production evidence silently corrected. |

## Verification performed

The final local run passed **27 named tests**, the 500 included deterministic mutations, all four shipped timelines (zero errors, two expected warnings across the duplicate Tears of Steel copies), skill lint, repository hygiene and compilation. The accompanying final local check record contains the concrete execution results. The maintained test suite covers:

- malformed roots/field types, missing keys, positive finite durations/FPS, tiny/huge FPS and numerical extremes;
- nonempty shots, duplicates, coverage, camera/focus timing, holds, geography, motivations, adapters and original semantic selftests;
- strict JSON size limits, duplicate keys, NaN/Infinity/overflow and private CLI failure behavior;
- **500 deterministic input mutations** (300 timeline + 200 renderer) in addition to named regression cases;
- all four shipped example timelines, with their original expected warnings preserved;
- selected secret-pattern redaction, SVG active/external content, ignore rules, listed live-document relative links, frozen archive byte/hash checks;
- renderer plan checks, import safety and a **mocked** FFmpeg command/file pipeline (not actual media encoding).

Local runtime: **Python 3.13.18**. CI is configured for 3.11, 3.12 and 3.13; the other runtimes were not executed locally. A syntax parse targeting Python 3.11 plus compilation is useful compatibility evidence, not a substitute for that matrix.

### Preserved evidence

- All **132** text/metadata files listed in `docs/historical-iran-v18/VERIFICATION.json` retain their original byte counts and SHA-256 hashes.
- `docs/narration-full.txt` and `prompts/historical-documentary/SYSTEM_PROMPT.md` are unchanged from the checked-out baseline.
- Example edit plans, timelines, prompt content and the historical upstream README snapshot remain unchanged.
- No historical image, reference sheet, backup archive, AI-generated media or remote story document was added, modified, deleted or uploaded as part of this review.
- Integrity checks detect mismatches against the supplied manifest; they are not a signed independent attestation or proof of ownership.

The final baseline diff report records exactly which repository paths changed. The new tool does not regenerate historical manifests to make a failure disappear.

## Scope exclusions and open decisions

1. **Credential incident:** revocation of the previously exposed token cannot be established from this local review. Owner must revoke/rotate it; do not reuse it for publication.
2. **Legal clearance:** full narration ownership, quoted passages, reference-image rights, model submission permissions, commercial-use terms, likeness/privacy/trademark/contract issues and release jurisdictions require owner/rightsholder or qualified counsel review. Nothing here certifies them.
3. **Repository settings:** private reporting, branch protection, required matrix checks, secret/push scanning and Actions approvals were not inspected or changed through authenticated access.
4. **Security coverage:** shallow checkout only; not all history/forks/caches, cloud records, ignored files, all secret formats, external model behavior or FFmpeg/native-library vulnerabilities. The scanner is heuristic and editable by PRs; it is not an enforcement boundary without review/protection.
5. **External source status:** selected official Apache/GitHub/Blender/CC pages were read to inform controls. Not every research source, URL, image, quotation or license was revalidated. The old soundtrack license claim is not independently confirmed; the renderer remains silent.
6. **Links:** active README/skill/contributor/security/policy relative links are checked. The frozen upstream README and v18 historical paths are deliberately not rewritten to repair absent private/demo assets. External links are not automatically probed.
7. **Rendering/visual testing:** FFmpeg/ffprobe and licensed source media/fonts were absent. No real output, visual comparison, OS portability test, AI-provider run or generated-image approval is claimed.
8. **Publication:** the change set was prepared and tested locally. Any subsequent branch update or release must use explicitly authorized access and be verified against the remote commit and Actions records.

## Before publication

Run the commands in [MAINTENANCE](MAINTENANCE.md), review the diff and [COMPLIANCE](COMPLIANCE.md) gates, and complete owner-controlled items in [SECURITY](../SECURITY.md). Use a normal reviewed branch/PR rather than a force push. Preserve LICENSE/NOTICE and existing source history. Verify GitHub's actual remote CI after applying this change set; do not carry forward a successful check from the earlier README-only commit as evidence for these changes.
