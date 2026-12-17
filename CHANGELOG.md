# CHANGELOG — FT Motif Search (AISKILL_Ft_motif_search)

Tracks what changed in the SOP, the two skills, the scripts and the README, and
**who asked for it**. Reconstructed from the working conversation up to
6 November 2026; correct any entry that is wrong.

## How to read this file

Every change carries one of these tags:

| Tag                       | Meaning                                                                                         |
| ------------------------- | ----------------------------------------------------------------------------------------------- |
| **USER**            | You asked for it, decided it, or made it yourself                                               |
| **USER (accepted)** | The assistant suggested it and you said yes                                                     |
| **ASSISTANT**       | Done on the assistant's own initiative, not asked for. Listed so it can be reviewed or reverted |

Within each date, **USER** entries come first and **ASSISTANT** entries are
grouped under their own heading, so the two never mix.

## Rules for adding entries

1. Add an entry **before** a change is delivered, not afterwards.
2. If a change was not asked for, tag it **ASSISTANT** and say why it was made.
3. The assistant proposes extras in words first and applies them only after you
   approve; an approved extra is re-tagged **USER (accepted)**.
4. The agent keeps this file and `SOP.md` in sync with every other change it
   makes in the repository, adding the changelog entry and updating the SOP's
   wording in the same pass, without being asked separately each time. This
   does not extend to the analysis notebook or scripts: those stay off-limits
   to an unasked edit, per each skill's own `SKILL.md`, regardless of this rule.

Entry format: `- **TAG** — what changed. *Files:* …`

---



## 2026-12-17

### Requested by the user
- **USER** — Matrix sources linked: `check_motifs.py` adds `source_year` and `source_url` (`https://pubmed.ncbi.nlm.nih.gov/<PMID>/`, from CIS-BP's `PMID` column, present for all 1,641 mouse matrices) to each matrix and prints them; the matrix table links each source to its study. CIS-BP itself cannot be linked per factor or matrix (its `TFreport.php` page returns 404 and its search is a POST form). The chat gene box is now spelled out to be built exactly like the factor box (question text with format and examples, the same two help options). *Files:* `scripts/check_motifs.py`, `references/motif-choice.md`, chat `SKILL.md`, `docs/SOP.md` and its Word copy, `docs/FT_Motif_Search_development_record.docx` (revision 28).
- **USER** — Matrix logos did not show in a chat run ("their logos follow", then nothing). The chat skill now says how to show them: draw them with `check_motifs.py --logos /home/claude/runs/<timestamp>/motif_logos` and put each one on screen with the client's file-presenting tool, like the site map, with the factor's table and before the question box. The RSAT setup job installs `logomaker` and `matplotlib` first (seconds, non-fatal, `STAGE logos ready`), because the factor question usually comes before the long install finishes. *Files:* chat `SKILL.md`, `docs/FT_Motif_Search_development_record.docx` (revision 27).
- **USER** — Example names back in the question wording, to show the format: the factor question (`references/motif-choice.md`, e.g. Spic, Nfe2l2, Bach1) and the gene question (repository `SKILL.md` step 4, e.g. Hmox1, Gclm, Nqo1); the chat skill's "How should I write them?" answer uses the same examples. Names are still never offered as answer options in the boxes (a clicked option would be scanned). Reverses the first part of the earlier "No example names in question wording" entry. The chat boxes' two answer options are now both help options, `How should I write them?` and `Where do I find the names?` (CIS-BP / MGI), replacing `I'll type them in Other`, which did nothing (names are typed in Other anyway). *Files:* `SKILL.md`, chat `SKILL.md`, `references/motif-choice.md`, `docs/FT_Motif_Search_development_record.docx` (revision 26), `CLAUDE.md`.
- **USER** — Both skills trimmed, no rule removed. Chat `SKILL.md` 507 → 410 lines (5,100 → 3,700 words): the four questions, the network note, the install and genome notes and the promoter rule now point to the repository skill, which the chat run reads in full, keeping only the chat-specific rules (question boxes with no names, `/home/claude` paths, background jobs, report not previewed, scope); six checklist items that the repository checklist already covers were removed. Repository `SKILL.md` 586 → 545 lines: the notebook-copy setup of step 7 (copy command, variable table and notes) moved unchanged to the new `references/notebook-copy.md`, with the five-variable rule kept in step 7; the GFF prefilter rationale shortened. *Files:* both `SKILL.md`, `references/notebook-copy.md` (new), `docs/FT_Motif_Search_development_record.docx` (revision 25), `CLAUDE.md`.
- **USER** — No example names in question wording: the gene question (repository `SKILL.md` step 4) and the factor question (`references/motif-choice.md`) give the format only and no example symbols; the chat skill's format line drops its examples. After a figure change, step 8 of both skills shows only the new PNG, SVG and PDF with one line on what changed; the summary and the outputs note are not repeated. Revision 21 of the development record, committed empty, was filled in from its changelog entry. Wording only. *Files:* `SKILL.md`, chat `SKILL.md`, `references/motif-choice.md`, `docs/FT_Motif_Search_development_record.docx` (revisions 21 and 24), `CLAUDE.md`.
- **USER** — Fixes from a code review of the four previous commits; no method change. (a) `restyle_sitemap.py` swaps the figure in the report the skill actually renders (`runs/<ts>/notebook_report.html`, plus any `*_report.html` in `results_report/`); it used to look only in `results_report/`, which holds no report, so the report kept the old figure without a warning. No report found is now a `WARN`. (b) The CDN grep in both skills reads `notebook_report.html` (it looked in `results_report/` and never found anything). (c) The script refuses an SVG in `results_report/` before writing anything (it used to crash after rewriting the figure files). (d) A long title shrinks to 9px and then wraps onto several lines, so any title fits; the `WARN` that blocked the zip is gone. (e) After a figure change, the first step 8 option becomes `Update the report and build the zip`, which confirms the report swap and then builds the final zip. (f) The chat skill's name boxes offer no factor or gene names, only `I'll type them in Other` / `How should I write them?`. (g) Factors with a single matrix are asked together in one multi-select (ticked = scanned, no logo unless asked), replacing the separate “scan or leave out” questions; step 3b, `motif-choice.md` and both checklists follow. *Files:* `scripts/restyle_sitemap.py`, `SKILL.md`, chat `SKILL.md`, `references/motif-choice.md`, `references/presentation-changes.md`, `docs/SOP.md` and its Word copy, development record (revision 23), `CLAUDE.md`.
- **USER** — Feedback wording: both skills end every chat (after `Build the zip`, after `No, the image is enough`, and at the very end) with one fixed line, “Any suggestions or problems? Send them to ada@gimm.pt with the subject '<skill name>'.” (`FT_motif_search_Mmusculus` in the chat skill, `ft-motif-search-skill` in the local skill). The old fixed subject `[FT-MOTIF-FEEDBACK] v<version> <date> <chat|local>` is replaced by the skill name in the feedback plan (`PROMPT_usage_tracking_and_feedback.md`); version, date and route go in the body. SOP (md and Word) gets the line. Wording only. *Files:* both `SKILL.md`, `docs/SOP.md`, `docs/SOP_FT_Motif_Search.docx`, `PROMPT_usage_tracking_and_feedback.md`, `CLAUDE.md`.
- **USER** — Two chat-skill rules written down from a test run, wording only, no method change. (a) Every question, including the transcription-factor and gene names, is asked in a question box (`AskUserQuestion` or equivalent) so the background RSAT install and genome fetch keep running while the user answers; plain message or numbered list only if no question tool exists. (b) A factor with a single matrix gets one short “scan or leave out” question, not a toggle list (logo shown only if asked); toggle lists stay for factors with several matrices. *Files:* `docs/chat-skill/FT_motif_search_Mmusculus/SKILL.md`, `references/motif-choice.md`, `docs/SOP.md`, `docs/SOP_FT_Motif_Search.docx`, `docs/FT_Motif_Search_development_record.docx` (revision 21).
- **USER** — Four reporting fixes in the chat skill, from a test run; wording only, no method or script change. (a) The genome step is announced as “about ten minutes the first time; much faster if the genome is already cached or the download is quick”, with the reason read from `fetch_genome.sh` (it exits early when the genome is already present or verified; otherwise it only downloads) and from `genome_fetch.log`, and the checks that passed reported in one line. (b) Before any foreground render or long step the agent says in one line what runs and how long; the render now runs detached and is polled. (c) `run_log.md` lists every checklist item as done / not done / done with a caveat in words; “none unticked” only if checked item by item. (d) `requested_changes.md` records who proposed each change and quotes the user's wording. Same pass, script (Sara said yes): `runconfig.py --log` takes `--checklist <file>` and writes the item-by-item table; “None.” is no longer printed without one (“Not checked item by item”). *Files:* `scripts/runconfig.py`, `docs/chat-skill/FT_motif_search_Mmusculus/SKILL.md`, `SKILL.md` (checklist item), `references/run-records.md`, `docs/SOP.md`, `docs/SOP_FT_Motif_Search.docx`, `docs/FT_Motif_Search_development_record.docx` (revision 19).
- **USER** — The chat skill no longer hands back the HTML report as its own file: it says the report is in the zip and warns once that the interactive tables show only after the zip is downloaded and the HTML opened in a browser; a preview inside Claude fails with “Failed to fetch dynamically imported module” (itables 2.x loads its inlined JS by `import()` of a blob URL, which the chat viewer blocks). Triggered by a chat preview of the run notebook. Wording only; the notebook is unchanged. *Files:* `docs/chat-skill/FT_motif_search_Mmusculus/SKILL.md`, `docs/SOP.md`, `docs/SOP_FT_Motif_Search.docx`, `docs/FT_Motif_Search_development_record.docx` (revision 18). Same pass: the chat skill's `pip install` pins `itables==2.6.1` (the version the report was tested with; chat had installed the latest), and the closing checklist gets an item for the report warning.
- **USER (accepted)** — Hits table gets a `Motif_Name` column (notebook cell 13, `process_motif_hits`: `ft_name` kept and renamed, after `TranscriptID`); the committed `Results/` were not regenerated. The closing “Things to know about the outputs” note is now scripted in repository `SKILL.md` step 8 (hits table columns; every file has one fixed label, not named); the file label itself is unchanged. *Files:* `Notebooks/PromoterExtraction_motiffinding_rsatconda.ipynb`, repository `SKILL.md`, `SOP.md` and its `.docx`, development record (revision 17).
- **USER** — The check of the transcription-factor names is reported first, before the matrix list, as its own block: one line per problem starting with ⚠️ (also for a single problem), or “No problems found with the names you gave.” when there is none; shown again after each re-check. Wording only. *Files:* chat `SKILL.md`, repository `SKILL.md` (step 3a), `references/motif-choice.md`, `SOP.md` and its `.docx`, development record (revision 17).
- **USER** — `CLAUDE.md` and `CHANGELOG.md` are tracked again (removed from `.gitignore`) and the regenerated example `Results/` is committed, in the public repository, until the release to the official repo, when Sara will untrack them. *Files:* `.gitignore`, `CLAUDE.md`, `CHANGELOG.md`, `Results/`.
- **USER** — Scope and refusals: the chat skill refuses, with a fixed warning line and the contact ada@gimm.pt, anything outside the validated mouse workflow (other species or orthologue scans, other matrix sources, other genomes, other scanners, any “exploratory” or “separate” run), runs no part of it and names no workaround; biology questions get a short answer ending with the same warning. Triggered by a chat run that offered and ran an exploratory yeast (LOT6, JASPAR) scan. Refusals are logged in `requested_changes.md` and count as a feedback trigger. Wording only, no method change; SOP section 2 gets the refusal bullet and the scope-change contact ada@gimm.pt (md and Word copy). *Files:* `docs/chat-skill/FT_motif_search_Mmusculus/SKILL.md`, `SKILL.md` (same section and checklist item), `docs/SOP.md`, `docs/SOP_FT_Motif_Search.docx` (contacts: Sara and ada@gimm.pt), `docs/FT_Motif_Search_development_record.docx` (revision 16), `CLAUDE.md`.
- **USER** — Site-map legend fixed: the notebook (`sitemap()`, cell 12) labelled a motif for the legend only on its direct-strand hits, so a motif with reverse-strand hits only had no legend entry (and the legend was empty if no motif had a direct hit). Each motif is now labelled once, on the first strand drawn. Legend entries use the figure labels (`<TF>`, `<TF>_1`, `<TF>_2`) and the map colours. Wording added to the SOP. Results/ not regenerated. *Files:* `Notebooks/PromoterExtraction_motiffinding_rsatconda.ipynb`, `SOP.md`, `SOP_FT_Motif_Search.docx`, `FT_Motif_Search_development_record.docx` (revision 15).
- **USER** — Motif logos are shown once, for the choice in step 3b, and not again: after the choice only a "Running now: ..." line naming the ticked matrices (no logo of an unticked matrix), and the final message shows only the site map and its summary. Wording only, no method change; the notebook is unchanged (its cell 5 still draws a logo for every candidate matrix, as `matrices_to_remove` is applied later in cell 7; noted in the development record as a possible maintainer change). SOP wording unchanged, so `SOP.md` and its Word copy were not touched. *Files:* `references/motif-choice.md`, `SKILL.md` (step 8), `docs/chat-skill/FT_motif_search_Mmusculus/SKILL.md`, `docs/FT_Motif_Search_development_record.docx` (revision 14).
- **USER** — The chat skill announces its questions with a fixed sentence (“While those run, I'll ask you four questions: transcription factors (any CIS-BP mouse TF), genes, promoter window and p-value.”) and the first question is called “transcription factors”, not “motifs”: the user names any TF and picks the motifs afterwards from the toggled list. Same wording fixed in the repository `SKILL.md` (question order), the SOP (question 1 heading, md and Word copy) and the README (two lines). Wording only; “four” unchanged. *Files:* `docs/chat-skill/FT_motif_search_Mmusculus/SKILL.md`, `SKILL.md`, `docs/SOP.md`, `docs/SOP_FT_Motif_Search.docx`, `README.md`, `docs/FT_Motif_Search_development_record.docx` (revision 13).
- **USER** — The genome release `genome-GRCm39-GCF_000001635.27` created on `ADAorg/AISKILL_Ft_motif_search` (same five assets as the DNA_032 release, checksums verified), fixing the HTTP 404 in `fetch_genome.sh` in the chat skill. The DNA_032 release is left as it is; `fetch_genome.sh` was already correct and is unchanged. *Files:* none in the repository (GitHub release only).
- **USER** — Only what is needed to run the skill, the SOP and the example data stays public: `CLAUDE.md`, `CHANGELOG.md`, `PROMPT_usage_tracking_and_feedback.md` and `FT_Motif_Search_development_record.docx` are no longer tracked by git (kept locally, listed in `.gitignore`). *Files:* `.gitignore`.
- **USER** — Report and figure steps, three fixes. (a) Rendering in the chat sandbox leaves `requirejs` and `jquery` as links to `cdn.jsdelivr.net` (Quarto's own fetch, blocked with HTTP 403; unrelated to the in-Claude viewer error). The skill now greps the report after the render and says once that two helper scripts were not embedded, that the tables should still work, and to open the report with internet if one shows empty; the report is not edited. (b) `restyle_sitemap.py` now also copies the restyled SVG/PNG/PDF into `results_report/` and swaps the site map image embedded in the HTML report for the new PNG, so report, figure files and zip agree; on a `WARN` the skill tells the user and builds no zip until they decide; `--no-sync-report` turns it off. (c) A new title gets its own strip above the plot (the `viewBox` grows upward, no coordinate changes) and is shrunk if wider than the canvas, so it no longer clips or overlaps the TSS label. The notebook and `Results/` are untouched. *Files:* `scripts/restyle_sitemap.py`, `SKILL.md`, chat `SKILL.md`, `references/presentation-changes.md`, `references/things-that-bite.md`, `docs/SOP.md` and its Word copy, development record (revision 20).

## 2026-12-14

### Requested by the user
- **USER** — Chat skill renamed from `motif-scan-from-github` to `FT_motif_search_Mmusculus` (folder, `name`, display name, heading; references in `SOP.md`, the skill `SKILL.md` and the feedback plan updated). Re-uploading under the new name installs it as a separate skill; the old one must be removed by hand. *Files:* `docs/chat-skill/FT_motif_search_Mmusculus/SKILL.md`, `docs/SOP.md`, `SKILL.md`, `PROMPT_usage_tracking_and_feedback.md`.

- **USER** — Step 3b is a toggled list (multi-select) of the matrices to scan, not a one-per-factor choice; more than one matrix per factor is allowed (labels `<factor>_1`, `<factor>_2`); more than ten motifs are allowed (extra colours added), asked once; a factor that is missing or has no matrix can be replaced or left out. Skill version unchanged (1.0.0): this is the release of the any-TF search. *Files:* `SKILL.md`, new `references/motif-choice.md`, `things-that-bite.md`, `runconfig.py` (comments), chat skill, SOP and its `.docx`, README, development record.
- **USER** — Motifs are no longer a curated list of four. The user names any transcription factor (CIS-BP *Mus musculus* `TF_Name`), the skill checks the names, shows each factor's matrices with logos and asks which to scan (revised below); a name not found (or listed without a matrix) is reported with a UniProt link, as for genes. This follows the notebook change in commit 56a1209 (`FT_to_check`, `matrices_to_remove`). *Files:* local `SKILL.md` (step 3, step 7 table, checklist), new `scripts/check_motifs.py`, `scripts/runconfig.py` (`analysis.motifs` and `figure.colors` defaults emptied, new `analysis.matrices`, free keys for empty default dicts), `references/things-that-bite.md`, `genome-setup.md`, `settings-and-locks.md`, chat skill, `SOP.md`, SOP `.docx`, README (logomaker added to the dependencies).
- **USER** — Version reset to **1.0.0**: version 0.x was the DNA_032 project for a specific group; this repository is the general release, open to everyone. Both skills at 1.0.0 (2026-12-14), SOP at 1.0. *Files:* both `SKILL.md`, `SOP.md`, SOP `.docx`.
- **USER** — Project fully disconnected from the earlier DNA_032 repository. Environment variables renamed `DNA032_PROJECT` → `FTMOTIF_PROJECT` and `DNA032_RESULTS` → `FTMOTIF_RESULTS` (no fallback to the old names); the chat skill, `fetch_genome.sh`, the SOP (md and Word), the README, the LICENSE notice and the development record now point to `ADAorg/AISKILL_Ft_motif_search`; chat-skill clone folder renamed `/home/claude/dna032` → `/home/claude/ftmotif`. Entries below dated before today keep the old names, as history. *Files:* notebook, `SKILL.md`, chat-skill `SKILL.md`, `package_results.py`, `fetch_genome.sh`, `SOP.md`, SOP `.docx`, development record, `README.md`, `LICENSE`, `PROMPT_usage_tracking_and_feedback.md`.
- **USER** — Notebook paths made general: no personal absolute paths, `NOTEBOOK_NAME` set to `PromoterExtraction_motiffinding_rsatconda.ipynb`, RSAT environment taken from `RSAT_ENV` or `PATH`; stored outputs cleaned of the old name and path. README link fixed; merge-conflict markers removed from `.gitignore`.
- **USER** — Edits to both skills after Sara's read-through. *Local skill:* scripts called by full path (`.claude/skills/ft-motif-search-skill/scripts/...`); new step "Set up the notebook copy" (exact copy-and-strip command and an answer → variable → cell table: genes `NETWORK_GENES`, window `PROMOTER_UPSTREAM_BP`, p-value `PVAL`, motifs `MOTIFS`, all cell 4; only those four may be edited); manual `matrix_scan()` snippet removed; step 8 is now a single-select question (Build the zip / Change how the figure looks / No, the image is enough) with a change loop, and the zip is built last from the final state and rebuilt if a change follows; `requested_changes.md` added to the run-directory tree; description says Mus musculus (GRCm39, CIS-BP) only and drops "DNA_018 /"; promoter rule: first extraction in a session always from the genome, committed FASTA never used when the genome is available, a same-session rescan with the same genes and window may reuse that session's own FASTA, logged `--promoters reused:<path>` (checklist and "never reuse" section brought in line); step 7b moved into `references/` (`settings-and-locks.md`, `presentation-changes.md`, `run-records.md`) with one-line reminders left in `SKILL.md`; closing checklist trimmed. *Chat skill:* sections duplicating the repository skill removed (settable/locked lists, 5b, 6), sandbox-only content kept; the chat skill no longer builds the zip on its own and its checklist matches; "older clone" sentence deleted; description reworded and mentions the same-session FASTA rule; pinned versions kept with a line saying they were verified together on 2026-12-14. *Files:* both `SKILL.md`, new `references/*.md`, `SOP.md`, SOP `.docx`, development record `.docx` (revision 8), `CLAUDE.md` decision log.

### Not requested (assistant initiative)

- **ASSISTANT** — Superseded the same day by the USER entry above: the one-matrix-per-factor and ten-factor limits first written into step 3 were replaced by options (see below). The notebook copy gets two fixed code insertions in cell 7 (labels `<factor>_1`, `<factor>_2`; extra colours beyond ten motifs) because the committed notebook labels and colours motifs in a way that cannot take them; the code is in `references/motif-choice.md` and is logged in `requested_changes.md` each time. Making them part of the notebook is a maintainer change.
- **ASSISTANT** — `analysis.matrices` records the accession chosen for each factor in `my_settings.yaml`, `run_config.yaml` and `run_log.md`, so the choice stays unambiguous now that the option labels no longer carry it.
- **ASSISTANT** — To bring the local `SKILL.md` under 500 lines (now 499), two more self-contained blocks were moved into `references/` beyond step 7b: "Things that will bite" (`things-that-bite.md`) and the genome-download details of step 1 (`genome-setup.md`). The never-on-`PATH` and no-git-repair rules stay in `SKILL.md`. Not asked for by name; revert if you would rather cut elsewhere.
- **ASSISTANT** — The matching `python ... motifscan` import snippet was also removed from the chat skill's step 5, for the same reason as in the local skill (the render does the whole analysis).
- **ASSISTANT** — Step 3 now says the notebook copy can run only the four curated motifs (it has a colour and a logo for those labels only) and that another motif is logged under "For the maintainer". This states an existing limit that the old wording ("confirm before using it") left open. To be rewritten when the notebook lets users choose any transcription factor.
- **ASSISTANT** — The same-session reuse rule says to record `reused:<path>` only if the scan really read that file, because the notebook's `extract_sequences` cell rewrites the FASTA whenever it runs. Without a notebook change the reuse cannot actually skip extraction.

## 2026-11-09

### Requested by the user

- **USER** — Both skills pinned to run on Sonnet (`model: sonnet` added to each `SKILL.md`'s frontmatter), to stop the harness defaulting this well-specified, existing-code workflow to a costlier model. *Files:* both skills. Version bumped to 0.9.0 to match (the commit that added the field did not bump it).

## 2026-11-07

### Requested by the user

- **USER** — The zip no longer logs out-of-scope requests. `requested_changes.md` removed entirely: dropped from the chat skill and from `package_results.py`'s CONTRACT. *Files:* `package_results.py`, chat skill.
- **USER** — Promoter window question: `2 kb` labeled `(Recommended)` everywhere (it already was in the repository skill; added to the chat skill), and "published" wording removed from that question's text. *Files:* both skills, `SOP.md`.
- **USER** — Presentation changes to the site map now go through a new `restyle_sitemap.py` instead of editing the notebook's figure code each time: recolour, hide a gene, edit text, bold, resize text, change marker shape, all on the rendered SVG, with PNG/PDF re-exported to match. *Files:* `restyle_sitemap.py` (new), the notebook (`sitemap()` now tags elements with `gid` and uses `svg.fonttype: none`), both skills.
- **USER** — SOP and both Word docs re-synced after a second session had, in parallel, updated them to the pre-removal `requested_changes.md` design; brought back in line with the state above, development record advanced to Revision 5. *Files:* `SOP.md`, `SOP_FT_Motif_Search.docx`, `FT_Motif_Search_development_record.docx`.
- **USER** — Reconsidered, same day: `requested_changes.md` is back — a register of everything asked beyond the four questions, including refused or disallowed requests, so it can be confirmed later that nothing applied affected the result. Rebuilt more robustly than the version removed above: `restyle_sitemap.py --log` now writes its own "Applied" entries from what it actually changed and verified unchanged, rather than the agent transcribing them from memory; everything else (refusals, notebook-copy edits) is still added by hand. Reinstated in `package_results.py`'s CONTRACT, both skills, `SOP.md` (now v1.7) and both Word docs (development record now Revision 6). *Files:* `restyle_sitemap.py`, `package_results.py`, both skills, `SOP.md`, `SOP_FT_Motif_Search.docx`, `FT_Motif_Search_development_record.docx`.
- **USER** — Clarified the boundary on notebook-copy figure edits (the fallback for visual changes `restyle_sitemap.py` can't make): no automated check is added for that path, and no new restriction on what the edit may contain, because constraining it to be machine-checkable would also constrain what visual changes are possible. The only rule stays what it was — edit the figure-drawing cell only, never the analysis cells — and the `requested_changes.md` entry for such an edit is now the cell's actual new code, pasted in full, so a reader can check it themselves instead of trusting a description. Marker-size-meaning confirmed to stay locked alongside position. *Files:* both skills, `SOP.md` (now v1.8), `FT_Motif_Search_development_record.docx` (Revision 6, closed out).
- **USER (accepted)** — Made explicit, in the analysis-versus-presentation boundary itself, that a request to move a site or change what marker size means is refused and recorded in `requested_changes.md`'s "Refused or not possible" section exactly like a locked analysis setting — this was already true via the general refusal instructions in step 7b/section 6, but wasn't stated at the point where the two rules are named, so an agent reading only that paragraph could miss it. *Files:* both skills.
- **USER** — `SOP.md`'s version scheme brought in line with both skills: `1.8` → `0.8`. The whole project is a prototype, and `1.x` was the only document still signalling otherwise. *Files:* `SOP.md`, `SOP_FT_Motif_Search.docx`.

### Not requested (assistant initiative)

- **ASSISTANT** — Final consistency pass before the user's own test: `README.md` had drifted out of sync with everything else this round — still listed three run-record files (missing `requested_changes.md`), said "2 kb default" instead of "(recommended)", never mentioned `restyle_sitemap.py`, and never showed the `--write-config` command for `run_config.yaml`. Updated to match. *Files:* `README.md`. Also removed three stale items from "Open, not yet decided" below: the version-bump note (both skills are now actively bumped each round), and two items confirmed already done by reading the actual files (the repository skill already carries the analysis-versus-presentation rule; the notebook's `render_report` guard is already committed).
- **ASSISTANT** — `run_config.yaml` was never actually produced by any documented command: `save_run_record()` existed in `runconfig.py` but had no CLI flag, so `verify_run.py`/`package_results.py` (which both require the file) could only be satisfied by calling the function directly in Python — an undocumented workaround, hit in the 2026-11-06 run. Added `runconfig.py --write-config RUN_DIR --settings PATH` and documented the call in step 7b. *Files:* `runconfig.py`, repository `SKILL.md`.

## 2026-11-06

### Requested by the user

- **USER (accepted)** — Three problems from a test run, fixed as I judged best (you said "implement if you think is best"): the RSAT environment's `python3` shadowing the system one; the notebook's last cell running under nbclient and rendering the committed notebook over the run; and nothing noticing that the outputs belonged to the default panel. See the entries below. *Files:* `verify_run.py`, `package_results.py`, `render_report_cell.py`, both skills.
- **USER** — SOP updated to 1.5 and the development record to revision 4, to match this round. SOP: any visual change within the analysis-versus-presentation boundary, the new troubleshooting rows, `requested_changes.md` in the results table and the zip, the stage messages and early setup, the check before packaging, and the owner receiving `requested_changes.md`. Record: the second incident, the shadowing python, the 300-second limit, presentation versus analysis, change tracking, a refreshed open-items table. *Files:* `.claude/skills/ft-motif-search-skill/docs/SOP.md`, `SOP_FT_Motif_Search.docx`, `FT_Motif_Search_development_record.docx`.
- **USER (accepted)** — `verify_run.py`, called by `package_results.py` before it zips: compares the promoters, hits table and raw scan with the genes, window, p-value and motifs in the run's own `run_config.yaml`, and checks the repository is unchanged (modified tracked files, or new files outside the run directory). Tested on the committed results with six wrong configurations and four repository states. *Files:* `verify_run.py` (new), `package_results.py`.
- **USER (accepted)** — Notebook `render_report` cell guarded: with `DNA032_RESULTS` set, it refuses to render when `NOTEBOOK_PATH` is the committed notebook. Interactive use is unaffected. *Files:* `render_report_cell.py`, to paste over cell 16 of the notebook.
- **USER (accepted)** — The notebook copy is executed with `quarto render`, once, and never with nbclient, papermill or nbconvert; the command sets `DNA032_RESULTS`, `DNA032_PROJECT` and `QUARTO_PYTHON`. Quarto is installed in chat from PyPI, pinned to `1.11.9`, together with its Jupyter packages. *Files:* both skills.
- **USER (accepted)** — Never put the RSAT environment on `PATH`; use `python3 -m pip` and `python3`. If the repository changed, discard the clone and clone again instead of repairing it with git. *Files:* both skills.
- **USER** — Boundary for visual changes, made exact: any visual change is allowed except (1) where a motif lies in the promoter, which is the result itself, and (2) what marker size means, since size must keep following the p-value. Making everything larger or smaller together is allowed. *Files:* chat skill step 5b (rewritten); repository skill (new paragraph and checklist item, delivered as `ft-motif-search-skill_SKILL.md` for you to apply).
- **USER (accepted)** — Faster setup: RSAT install and genome fetch started detached (`setsid nohup`) right after the clone, in parallel, while the four questions are asked; each job writes `STAGE` lines to its own log; `rsat-core` pinned to `2026.10.08` (the version the committed scan was reproduced on); package cache cleared after the install. *Files:* chat skill (new "Start the setup first" section, steps 3 and 3b, checklist).
- **USER** — The agent may change how results *look*, but never the analysis. The notebook copy in the run directory can have its figure-drawing code edited (marker shape, font weight, colours, labels); the promoter extraction, matrix conversion, RSAT calls and hit table cannot. The repository itself stays untouched, and every such edit is recorded in `requested_changes.md` and `run_log.md`. *Files:* chat skill (new step 5b, checklist). The repository skill still says "parameter cell only" and needs the same wording.
- **USER** — A test run asked for circles, bold lettering and a blue/orange palette. None was applied. `runconfig.py` has no marker shape or font weight, and the notebook builds its colour dict as a literal inside the matrices cell, so nothing reads `figure.colors`. Recorded in that run's `requested_changes.md`; the rule above is the outcome.
- **USER (accepted)** — `requested_changes.md` written on every run, and shipped inside the zip. One line added to `CONTRACT` in `package_results.py`; the skill writes the file before the zip and falls back to delivering it beside the zip if the script does not list it. *Files:* `package_results.py`, chat skill.
- **USER (accepted)** — Progress messages before, during and after each stage; long steps run in the background and are checked in rounds of at most 4 minutes (a single command is stopped at 300 seconds); a table of expected times. *Files:* chat skill.

### Not requested (assistant initiative)

- **ASSISTANT** — Design change, yours to veto: the report is now built once, in step 7, by the same `quarto render` that runs the analysis. Step 9 no longer renders again, and a "no" to the zip now means "do not package" rather than "do not render". Reason: the old design executed the whole analysis twice, once by whatever executor the agent picked and once by Quarto. *Files:* repository skill steps 7 to 9, chat skill.
- **ASSISTANT** — Correction: revision 3 of the development record lacked the section on the run log and the closing checklists that I said I had added. The heading I anchored the edit to did not exist and the replacement failed silently; the section is now there. I also removed rows in its open-items table that were stale (the NCBI API route, "three gates", the 0.2.0 version note, `biopython`).
- **ASSISTANT** — Layout fix in `md2docx.js`: the first column of a table is now wide enough for file names such as `requested_changes.md`, which were breaking mid-word.
- **ASSISTANT** — Correction to my diagnosis: nbclient ignoring `eval: false` was only half of it. The notebook finds itself by its long file name, the skill names the copy `notebook.ipynb`, so `NOTEBOOK_PATH` fell back to the committed notebook. Both halves are now closed.
- **ASSISTANT** — Correction: I said the repository skill restricts notebook edits to "the parameter cell". It does not; that wording was in the chat skill's checklist. What the repository skill lacked was the *how* for presentation changes the settings do not cover, which is what the agent needed to apply the circles. The rule is now written into both skills.
- **ASSISTANT** — Correction: the `CONTRACT` line first offered had a third `True` field, but the repository's entries have two fields, so it would have failed. Replaced with the two-field line before it was used. *Files:* `package_results.py`.

---

## 2026-11-03

### Requested by the user

- **USER** — Upstream promoter length has no upper limit; the 1 kb minimum stays. *Files:* `runconfig.py`, repository `SKILL.md`, README, SOP.
- **USER** — The genome, background model, pseudo-counts, downstream promoter length (200 bp) and strand handling stay locked, and only the upstream length is settable. *Files:* chat skill 0.5.1, SOP.
- **USER** — SOP "Where to run it" rewritten as two equivalent routes (chat or your own machine); the server section and the comparison table removed; chat can extract promoters for new genes. *Files:* SOP.
- **USER** — SOP: predicted site needs ChIP *plus* evidence of transcription change; RefSeq Select rationale (most consensual gene definition, not the isoform-rich annotation); "Confirm final results with a local run" in the contact section. *Files:* SOP.
- **USER** — SOP 1.4: zip holds the site map as SVG, PNG and PDF plus the run record; `run_log.md` description expanded; `package_results.py` named as the authority on the file list; closing-checklist sentence. *Files:* SOP.
- **USER** — SOP: release tag `genome-GRCm39-GCF_000001635.27` named, and the 6 MB `genomic.refseq_select_mrna.gff` paragraph (same transcripts, ~11 GB of memory avoided). "Most of it reading the annotation" became "most of it the motif scan itself". *Files:* SOP.
- **USER** — Markdown contents table added to the SOP, replacing the empty one. *Files:* `SOP.md`.
- **USER** — Chat skill copy kept in the repository for safekeeping. *Files:* `docs/chat-skill/motif-scan-from-github/SKILL.md`.
- **USER** — Made on your side, seen in the uploaded files: `prefilter_gff.py` step and checklist item, `DNA032_RESULTS` environment variable, `package_results.py` wired in as step 9, version bumps. *Files:* repository `SKILL.md`, chat skill.

### Not requested (assistant initiative)

- **ASSISTANT** — Rebuilt the whole SOP Word file from `SOP.md` with a generator instead of patching it. Reason: the Word had drifted from the markdown and still said "between 1,000 and 10,000 bp". This also changed eleven passages you had not asked about (wording now matches your markdown). *Files:* `SOP_FT_Motif_Search.docx`, `md2docx.js` (new, optional, delete if unwanted).
- **ASSISTANT** — `package_results.py`, which refuses to build an incomplete zip. Reason: a packaging cell bundled four files while the contract listed seven. You adopted it afterwards, so it is now **USER (accepted)**.

---

## 2026-11-02

### Requested by the user

- **USER** — Genome delivered as a GitHub release (bgzipped FASTA, GFF, `.fai`, `.gzi`, `SHA256SUMS`) instead of through git or NCBI. *Files:* release `genome-GRCm39-GCF_000001635.27`, `fetch_genome.sh`.
- **USER** — `fetch_genome.sh` keeps the genome compressed (906 MB, not 3.7 GB); `.fai` added to the release after the first run aborted on its absence. *Files:* `fetch_genome.sh`.
- **USER** — README updated: setup, the agent, settable versus locked, known issues, troubleshooting. *Files:* `README.md`.
- **USER** — Development record (revision 2, then 3) and SOP created as Word documents, with contact. *Files:* `FT_Motif_Search_development_record.docx`, `SOP_FT_Motif_Search.docx`.
- **USER** — Chat skill: repository URL hardcoded; asks motifs (selection boxes), then genes, then p-value, then waits. *Files:* chat skill.
- **USER** — A fourth question, promoter length, added to the gates. *Files:* repository `SKILL.md`, chat skill, SOP.

### Not requested (assistant initiative)

- **ASSISTANT** — Closing "Checklist before finishing" in both skills. You liked it when it was described and asked for it, so it is **USER (accepted)**.

---

## 2026-10-30

### Requested by the user

- **USER** — The chat-side skill: clone the repository from GitHub and run it there, as a single `SKILL.md`. *Files:* `motif-scan-from-github`.
- **USER** — Skill name made readable. You asked for `FT_Motif_Search_skill`; the validator only accepts lowercase and hyphens, so it became `ft-motif-search-skill`, with display name "FT Motif Search".
- **USER** — The agent must never modify the repository; every run writes to `runs/<timestamp>/`. *Files:* repository `SKILL.md`.
- **USER** — Settings file for what users may change (colours, size, formats, TFs, genes, p-value). Anything locked is refused with a message to contact sara.salazar@gimm.pt. A file records the user's changes so they can hand it back. *Files:* `runconfig.py`.
- **USER** — The reference genome is locked (species, accession, assembly, annotation release). *Files:* `runconfig.py`, `check_genome.py`.
- **USER** — Repository skill and chat skill kept as two skills, chat copy installed in the profile only. *Files:* skills layout.

### Not requested (assistant initiative)

- **ASSISTANT** — Exact gene matching in `select_promoters()`, replacing the substring test, and an error when a requested gene has no promoter. Disclosed at the time; you confirmed the published results were unaffected (`Cat` never returned `Cat1`) and the fix stayed in as insurance. *Files:* `motifscan.py`.
- **ASSISTANT** — Alias map in `runconfig.py` (`genome`, `assembly`, `build`, `markov`, `window`, …) so a near-miss key gets the real refusal instead of "unknown setting". *Files:* `runconfig.py`.
- **ASSISTANT** — `check_genome.py` also verifies the annotation release, not only file sizes. *Files:* `check_genome.py`.

---

## 2026-10-29

### Requested by the user

- **USER** — Never reuse what is already there: always recompute, never hand back an earlier result, and only run against the full genome. *Files:* repository `SKILL.md`.
- **USER** — Progress messages at every stage. *Files:* `SKILL.md`, `motifscan.py`.
- **USER** — Gene gate: report genes not found, give UniProt links, ask for new names, re-test, only then continue. *Files:* `check_genes.py`, `SKILL.md`.
- **USER** — Ask for motifs first, in selection boxes, then genes, then p-value. *Files:* `SKILL.md`.
- **USER** — Only the four curated motifs for now (Spic, Nfe2l2_1, Nfe2l2_2, Bach1). *Files:* `SKILL.md`.
- **USER** — No Ensembl API: the reference must be the current RefSeq GRCm39 genome. Transcripts stay as the notebook handles them (all RefSeq Select records kept). *Files:* design decision.
- **USER** — Report and site map delivered as a zip, with the map also given on its own. *Files:* `SKILL.md`.

---

## Proposed by the assistant and not adopted

| Proposal                                 | Outcome                                      |
| ---------------------------------------- | -------------------------------------------- |
| Commit a small test fixture of promoters | Rejected: users must search any gene         |
| Git LFS for the genome                   | Rejected: 2 GB per-file cap, bandwidth quota |
| `package_skill.sh` in the repository   | Not needed for your workflow; left out       |
| Ensembl REST for promoter windows        | Rejected (see 2026-10-29)                    |

## Open, not yet decided

- `LICENSE` file for the public repository.
- ADA skill conventions: top-level `version` (both skills still nest it under `metadata`), a `references/` folder, a marked `CLAUDE.md` block.
- `pyranges.get_sequence()` against the bgzipped `.gz`: never run on its own.
- Time the stages in a real run (annotation filter, promoter extraction, report render) and put the numbers in the chat skill's expected-times table. Only the Quarto install is measured so far (33 s).
- Disk in a fresh sandbox: the RSAT environment measured 3.7 GB here and Quarto 420 MB, more than the roughly 3 GB `df` reported at the start, yet everything installed, so `df` is not a reliable budget. Watch for a disk error in a fresh run.
- A full user-style test run: new gene panel, non-default window and threshold, and an attempt to change a locked setting.
