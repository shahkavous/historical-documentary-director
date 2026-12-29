# Rights, provenance and publication checklist

**Review date:** 2026-11-29. **Status:** engineering risk reduction, not legal advice or a legal-clearance certificate. No blanket permission or new license for third-party content is created by this document. The maintainer must resolve the open items below before treating a release as cleared for its intended use.

## License boundary

The root [LICENSE](../LICENSE) remains Apache-2.0. It is the project's stated software/documentation license for contributions that their rightsholders can license on those terms. It does **not** establish authorship of every included text, override third-party terms, or clear portrait, privacy, trademark, archival-access or contractual rights.

| Material | Evidence / current handling | Remaining obligation |
|---|---|---|
| Cinematography engine and inherited documentation | Recorded upstream URL/revision in [NOTICE](../NOTICE) and [workspace-maintenance.json](workspace-maintenance.json); upstream attribution preserved | Keep LICENSE and relevant notices; mark downstream-modified inherited files. Confirm provenance if importing a new upstream version. |
| Original downstream code and guides | Changes listed in [CHANGELOG](../CHANGELOG.md) and [review](QUALITY_REVIEW.md) | Contributors must have authority to submit; do not invent copyright-holder names or retrospectively certify ownership. |
| Historical narration, prompts and production decisions | Existing material preserved, not rewritten or removed during hardening | **Owner confirmation still required:** authorship, permission to publish and intended commercial uses, especially full narration and commissioned/client material. Public presence is not proof. |
| Research quotations and notes | [Research ledger](../references/research_sources.md) and section source registers preserve citations and source-specific labels, including restrictive NC/ND/SA references | A bibliography entry is not a sublicense. Review each quotation and included third-party passage, its amount, purpose, terms and applicable exception. Permission or removal/replacement may be needed. No fair-use/fair-dealing conclusion is asserted. |
| Research images / character sheets | v18 [media policy](historical-iran-v18/MEDIA_POLICY.md): image binaries excluded; metadata remains | Clear the exact asset, creator, source page, credit and modifications before upload to an AI service or publication. A hash, filename or accessible URL is not permission. |
| Tears of Steel demo | Blender Foundation source attribution; plans/captions, not the film, are included | Verify exact downloaded master and any separately marked elements. Credit modifications and retain applicable CC terms; do not assume soundtrack or logos follow the film license. |
| README SVG graphics | Repository-authored SVG, no downloaded fonts or linked imagery; checked for active/external content | Preserve provenance; a static-content check does not establish legal ownership or imply third-party endorsement. |
| Fonts for optional renderer | User supplies local font files; fonts are copied only into a temporary working directory | Use fonts you are licensed to use/embed for the intended output. No font package is shipped or automatically downloaded. |

### Tears of Steel: what was actually checked

The [official sharing page](https://mango.blender.org/sharing/) was read on the review date. It describes Mango project material as **CC BY 3.0 unless separately marked**, specifies attribution `(CC) Blender Foundation | mango.blender.org`, and excludes logos/trademarks and material not resulting from the project. [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/) requires appropriate attribution and change identification; it does not clear all other rights.

The inherited example describes the soundtrack as CC BY-ND. **That asset-specific claim was not independently verified against a soundtrack license file.** The current renderer always drops audio (`-an`), makes no download, and does not use that statement to authorize a soundtrack edit. The preserved upstream README is historical evidence, not current legal advice.

Suggested **film** output credit (verify the actual asset first):

> Tears of Steel — (CC) Blender Foundation | mango.blender.org — CC BY 3.0, https://creativecommons.org/licenses/by/3.0/ — adapted: cropped, cut and captioned; silent. No endorsement implied.

The renderer burns in a concise credit; when distributing its output include the source and license links in the accompanying description/credits as well.

## Release / contribution gates

- [ ] Confirm who owns the full narration and downstream reference sheets and whether public repository distribution was authorized.
- [ ] For every redistributed third-party passage or asset, record **path, title, creator/rightsholder, exact source URL, license/version or written permission, retrieval date, modifications, required credit, intended use and clearance status**.
- [ ] Treat `unknown`, `research only`, NC, ND and SA as review flags, not a universal ban or a universal grant. Check the actual license and intended use; do not move restricted imagery into an Apache-licensed asset pack.
- [ ] Separate a research citation from permission to reproduce the text/image or submit it to a hosted AI model. Review service retention, training and sharing settings before upload.
- [ ] Check privacy/consent, publicity/likeness, trademarks, contractual confidentiality and rules of the release jurisdictions. Historical subject matter does not waive rights in a modern photograph or commissioned narration.
- [ ] Review accuracy, contested interpretations and potentially sensitive depictions; describe staging as reconstruction, not authenticated footage. Never silently rewrite the source narration to make an issue disappear.
- [ ] Run the [offline engineering checks](MAINTENANCE.md). A passing test suite is **not** proof of license compliance, historical truth or absence of secrets.
- [ ] Complete the owner-controlled settings checklist in [SECURITY.md](../SECURITY.md).

### Rights record template

```text
Repository path / output:
Title / creator / rightsholder:
Exact source URL and asset identifier:
Retrieved / reviewed date:
License name, version, URL OR permission reference (keep private correspondence private):
Intended use (research / AI input / repository / commercial film):
Changes (crop / translation / adaptation / none):
Required credit and where it will appear:
Privacy / likeness / trademark / contract checks:
Status (unreviewed / permission pending / cleared for specified use / exclude):
Reviewer and review date:
```

For a rights/privacy concern use the existing maintainer contact in [SECURITY.md](../SECURITY.md); send the smallest non-sensitive description first. Do not publish disputed source material or personal data in an issue. No response-time guarantee or rights-clearance decision is made here.

## Official references

- [Apache License 2.0, especially sections 4–6](https://www.apache.org/licenses/LICENSE-2.0): redistribution, contributions and trademarks. NOTICE is informational, not a replacement license.
- [Blender Foundation / Mango sharing terms](https://mango.blender.org/sharing/).
- [Creative Commons Attribution 3.0 deed and linked legal code](https://creativecommons.org/licenses/by/3.0/).
- [GitHub: removing sensitive data](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository): rotate/revoke exposed credentials first; deleting a current file does not erase forks, caches or history.

These references inform risk controls, not a jurisdiction-specific legal opinion. Local counsel/rightsholders must decide unresolved clearance questions.
