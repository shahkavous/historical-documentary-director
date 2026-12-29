# Historical workspace guide — preserved before context optimization
Snapshot:2026-11-29,after completedv15. HISTORICAL, NOT the active entry point. Read CURRENT_BRIEF.md and the relevant section07 for current overrides. Status statements below may describe earlier stages.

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

- Latest Shapur/363 and Kavad–Mazdak–Khosrow revisions: `prompts/historical-documentary/LATE_SASANIAN_SECTION_NOTES.md`. Scene 10 approved OTS composition with relaxed royal sitting; avoid reverting to exaggerated pose.
- Mandatory reference slots at end of Scene when visible: `Sasanian Soldier Style:` (including background Sasanian guards), `Sasanian Flag Style:` (flags/standards). Leave empty, soldier first if both; do not add absent subjects. See SYSTEM_PROMPT.md.

## Backup storage discipline
- Keep working rules, approved lessons and functional skill locally (small). Drive is backup/archive, not mandatory re-download every turn. Read only relevant local modules.
- Never retain large ZIP backups locally after successful upload and remote size/checksum verification; keep a small receipt in backups/latest-backup.json. Exclude backups from new archives. Target workspace well below 128 MiB; check budget before and after packaging.
- Both v1/v2 ZIPs verified remotely then removed locally after an over-budget warning. All original project files/media retained. Latest Drive backup link is in backups/latest-backup.json. A prior warning reported one unsaved file; its identity is not established, do not claim recovered without verification.

## Current Khosrow II sequence overrides
Read LATE_SASANIAN_SECTION_NOTES.md latest local revisions before continuing: 3 close exterior portrait; 5 mass military camp; 7 Jerusalem tower flag at sunset; 13 wagon repair proposal; 16 approved advance/local refinement; 18 nobles + commanders debating; 19 overhead body on floor; 24 close group with every foreground man very long chest-reaching beard, requested varied dark/olive skin and visibly dirty worn clothing (local production choice, no modern extremist symbols or generalization). Do not archive all full scene prompts: user declined. Keep decisions and lessons.


## Latest Qadisiyyah overrides
See LATE_SASANIAN_SECTION_NOTES.md: 12-scene Yazdegerd/Rostam section. Scene 6 approved core framing: SASANIAN ONLY, now elephants + visible referenced FLAGS, both empty slots. Scene 7 crowded two-army combat + elephants with explicit safe readable geometry. Scene 10 overhead dead wounded Rostam, CLOSED eyes. Scene 12 Sasanian dead/wounded foreground, retreat behind. Khosrow II scene 26 latest is distant Arab force from near Sasanian post (not OTS Arab close foreground). Preserve previous sections and user choice not to archive full prompts.

## Latest Nahavand section (8 scenes; numbering resets)
See LATE_SASANIAN_SECTION_NOTES.md: latest 3/4 written revisions approved—vast cavalry-dominant army with standards, and extensive bloody Sasanian casualties in dark cold readable aftermath. 6 close dead Yazdegerd/fire-temple-like SYMBOLIC memorial only, not verified death site/ritual. Closing 8 adult scribe/cultural continuity. Do not conflate with Qadisiyyah scenes; do not archive full prompts.


## Post-conquest bridge / next Tahirid section
Latest bridge 4 split 4.1/4.2: 4.1 outdoor irrigation administration, 4.2 new governor authority; 6 metalworking skill exchange, 7 guarded exterior gateway (no repeat councils). Independence clause belongs only in 8. New research pack: prompts/historical-documentary/tahirids/README.md. User has character refs, asks BOTH historical notes and production styles/environments. Main Docs story relevant passages refreshed/read, no remote edits. Critical: Tahir 821–822/Merv != Abdallah 828–845/Shadyakh; no exact Tahirid palace/uniform claim; later Shadyakh/Seljuk finds must not be backdated. No full scene-prompt archival.

## Latest Tahirid/Saffarid revision register
Read prompts/historical-documentary/TAHIRID_SAFFARID_SECTION_NOTES.md before continuing. Saffarid 3/4 split 3.1/3.2 and 4.1/4.2; user rejected repetition and requested replacement, not just angle changes. Latest 4.2 OPEN BOOK WITH PERSIAN WRITING; latest 12 dead Yaqub, low diagonal close view, plain WHITE cloth below chin, NOTHING under head/neck (no pillow/folded cloth/headrest). Latest 11 embedded crowded battle, not distant/isolated duel. Do not reset these to older drafts. Keep user reference identity, avoid unsupported historical claims, preserve no-full-prompt-archival choice.

## Samanid research preparation
Research and six downloaded institutional images: prompts/historical-documentary/samanids/README.md. Read research and 07_SECTION_DECISIONS before scene work. Ismail/Balkh900, Rudaki/NasrII914–943 (poet died941), Avicenna/NuhII late tenth century are distinct contexts. Mausoleum is not palace/library; Bukhara is multi-period. Persian905 notes not Rudaki autograph; bowls have Arabic. No authenticated uniform/flag. All FOUR character refs confirmed user-held; latest overrides below are authoritative.

## Samanid section — latest delivered state
Read samanids/07_SECTION_DECISIONS.md in the historical-documentary project. User confirms refs for ALL FOUR: Ismail, Amr, Rudaki, Avicenna (user-held, not local uploads). Eleven scenes cover the supplied narration. Latest 2 = dynastic family group around Ismail, replacing solitary portrait. Latest 3 = Ismail beside four Zoroastrian elders, populated courtyard (~12 adults behind), visible modest side devotional space, NOT Ismail worshipping; symbolic ancestral heritage, NOT a documented meeting or eighth-century ancestors alive with Ismail. Latest 5 = Amr BOUND IN FRONT, KNEELING ON BOTH KNEES before STANDING Ismail, visible bindings/knees/faces; replaces active battle AND bound-standing draft. No new generated/approved images. Preserve research, six refs/rights and no-full-prompt-archive preference. v8 adds these since v7.

## Buyids — research and latest scene decisions
Read prompts/historical-documentary/buyids/README.md and 07_SECTION_DECISIONS.md. Nine notes, eight source images. User rejected initial scenes1/2; latest replacements = booksellers lane seen from inside shop / inhabited Daylamite fortified gateway with near infantry. Replacements delivered, NOT explicitly approved.16scene compact map and caveats saved; no full-prompt archive. Ali/Imad senior founder; Ahmad/Muizz led unopposed Baghdad entry945. Caliph not purely ceremonial; religion/tolerance qualified.1055 ends Iraq only, Fars1062. Character/environment refs unconfirmed. Jurjir = DETAILS; Nain photos = present-day EXTERIORS, not Baghdad interiors. Metcoin record373AH vs essay376AH discrepancy retained. No generated imagery or remote story edits. v8 predates this pack.

## Ghaznavids — latest post-research revisions
Read ghaznavids/07_SECTION_DECISIONS.md before any revision. Initial14 pre-research scenes superseded by post-research13scene sequence; user split5 into5.1/5.2, yielding14frames WITHOUT renumbering6–13. Latest5.1=symbolic Ghazni low marble tombs,5.2=powerful populated Ghazna city panorama (army versions rejected);9=EXPLICIT USER REQUEST FOR TRADE: caravanserai market, foreground coin-balance/cloth negotiation, unloading/other transactions behind (replaces all earlier geography/supply/Lahore-court versions);10=close knees-up seated MasudI, mild low3/4, camera~30degrees off axis;13=town gateway from inside, half-closing door/civilians+merchant with pack animal/riders outside (field-trampling and caravan-standoff rejected). Latest alternatives are NOT explicitly approved. No new AI images. Research9notes/6images+1link-only mural(403); refs unconfirmed. Sebuktegin nominalSamanid, dynasty977–1186 not simply short; MasudI!=MasudIII, LashkariBazar!=Ghazna. Original narration unchanged.

## New user rule — short Sentence lines
User explicitly requested each scene's sentence not be too long. Active SYSTEM_PROMPT section3 now reinforces one complete idea, normally5–12Persian words, maximum15, minimal grammatical splitting preserving all details/order; no filler/fragments. This is a practical drafting target, not permission to omit details or over-split. Pre-addition prompt preserved byte-for-byte at SYSTEM_PROMPT_BEFORE_BREVITY_RULE.md. Do not claim active prompt unchanged after this authorized addition.

## Current navigation and backup
Read prompts/historical-documentary/PROJECT_INDEX.md for section paths and status. Backups/latest-backup.json is authoritative for completed remote backup, not historical version mentions above. Backups include workspace files/media/functional skill and compact decisions, NOT full conversation. Keep previous remote backups and all original/selected/unselected media.

## Seljuqs — research-first stage
Read prompts/historical-documentary/seljuqs/README.md and 07_SECTION_DECISIONS.md. Nine notes, seven downloaded/decoded/hash-verified/directly-viewed images, including negative later-phase examples. Character refs user-held, not inspected here; do not redesign. Source narration extracted unchanged from local story export; proposals separate. Distinguish1025/1035, Dandanqan1040 loss of Khorasan NOT dynasty extinction, later Nizam ministry and madrasas NOT bureaucracy-origin. Military/nomadic visual refs remain incomplete; no authenticated flag/uniform. A22-scene list and multiple targeted revisions delivered; read latest table in07 before continuing. Latest11=ONLY Seljuq army CLOSE/low;15=bloodied sword+period rag-paper letters symbolic still life;16=inside Ghaznavid court;21=bright coherent madrasa;22=TRUE OVERHEAD square chamber after desk/courtyard superseded. User once praised22 core, NOT final approval; other latest alternatives unapproved. No generated media/remote edits. v11 backs up these changes; latest-backup.json is authoritative.

## Khwarazmshahs / Mongol invasion — revisions and feedback
Read prompts/historical-documentary/khwarazm-mongols/README.md and07_SECTION_DECISIONS.md. User confirms BOTH Muhammad and Temujin/Chinggis refs, user-held not local. Nine notes/six decoded+SHA-verified+directly-viewed images. Shot list and targeted revisions delivered; latest table in07 is authoritative. Source narration locked unchanged; single consistent English character name. Critical:dynasty predates7thAH;territory-to-India not Delhi conquest;caravan from Mongol domains includes Muslim merchants not ethnically uniform;envoy accounts conflict;autumn1219SyrDarya operations multi-pronged not proven single full-army crossing;city sieges overlap;1221Khorasan;millions quoted not census. Iranica full fetch inaccessible403botcheck:only detailed search excerpts, no bypass. Kalan minaret1127–29 != later mosque/madrasa;Sanjar ruin not immediate1221;helmet1999.158later1271–1431lacing;stirrups exceptional luxury. Pack postdatesv11;v12 requested,completion only per backups/latest-backup.json. No generated media/remote edits.

Latest Khwarazm feedback:9→10.1/10.2same pack camels/horses/cargo;14handsBEHIND;14-1/27-1rejected;20latestoccupiedsquare stillunapproved. Read07 before drafting.

## Ilkhanids — active revisions
Read prompts/historical-documentary/ilkhanids/README.md and07_SECTION_DECISIONS.md. AllTHREE refs user-held: Hulagu,Tusi,Abu Said;not locally inspected. Nine notes/three directly-viewed verified comparative images. 14scenes and revisions delivered;read07 latest table.8Hulagu seated/Tusi standing court;12commander mounted centrally AMONG many riders,one army;14crowded elite council hall. Rejected book/shadow8,mint/gateway12,bridge/petitioners14. Latest12revised again,not approved. Source unchanged;1335not all-Mongol-empire end;1256not1258Baghdad;1259Maragha;laterSoltaniyya. Iranica indexed excerpts only;Archnet overview contains errors. Postv12;v13requested,completion only per backups/latest-backup.json.

## Safavids — research prepared, awaiting excerpts
Read prompts/historical-documentary/safavids/README.md and07_SECTION_DECISIONS.md. Current Doc freshly exported;Safavid source preserved unchanged. Research/requirements ONLY,no scenes/images or remote edits. Five directly-viewed/hash-verified comparative refs;05is only horse shaffron despite catalogue assembly title. Character refs unconfirmed. Separate early dynasty/Abbas/1722;no completed AliQapu talar or ShahMosque in1598;Nader birth is flashback notpost1722;1722effective collapsevs1736formalend. Pack postdatesv13,not backed up.

## Safavids — latest scene/revision state
Six sequences9/9/13/20/9/19;read consolidated safavids/07_SECTION_DECISIONS.md. ExactthreeletterstableF18praised;no blanketapproval/newimages. Conditional Safavid soldier/flag slots,referenceclothingdeadAbbas/noheadsupport,princes17–18harem,privatecourtiers,fallstreetrebellionandarmy-notbattle. v14requested;completion onlylatest-backup.json.

## Afsharids — latest state
Read `prompts/historical-documentary/afsharids/README.md` and `07_SECTION_DECISIONS.md`. Research9notes/6reviewed comparative images/14sources plus5original Nader sheets. A9/B12/C9delivered with revisions; no general approval/new AI images/remote edits. Nader markers ONLY20/30/45/50 select available age reference, not exact age. Soldiers NONRED; B6latest close roadside facing army with foreground infantry/cavalry/several cannons; B7ONLYshooting; B12huge detailed orderly musketeers; C5both eyes covered by head-wrapped cloth; C8ONLYdead Nader SAME costume bloodstained+bloody dagger. User chose preserve malformed original narration. Five sheet filenames not definitively mapped to four ages. Preserve research cautions and no-full-prompt-archive preference. v15requested;only backups/latest-backup.json confirms completion.
