# CLAUDE.md — AISKILL_Ft_motif_search

Instructions for Claude (Claude Code) when working in this project. Read at the start of every session.
Keep it short (under ~100 lines): only what Claude should always know. Fill in the project section and
delete what does not apply.

## This project

- **Summary:** AISKILL_Ft_motif_search for general use, two option: as skill only, has claude code install
- **Requested by / group:** Sara, ADA group (owner of the project; all requests come from her)
- **Data:** `Data/` holds the CIS-BP *Mus musculus* motif matrices (`Mus_musculus_2026_09_17_11_49_am_CISBP/`, downloaded 2026-09-17) and the NCBI RefSeq GRCm39 annotation and genome (`ncbi_dataset_RefSeq_GCF_000001635.27/`; the large FASTA/GFF come from the GitHub Release via `fetch_genome.sh` and are gitignored)
- **Expected outputs:** for the user of the skill: an HTML report, a site map (SVG/PNG/PDF), a hits and coordinates table and the raw scan, packaged as a zip per run (`runs/<timestamp>/`)
- **Methods decided so far:** RSAT matrix-scan on CIS-BP matrices, p ≤ 1e-4, order-1 Markov background from the scanned promoters (`oligo-analysis` + `-bgfile`), promoter window 2000 bp upstream / 200 bp downstream of the TSS (upstream length settable), RefSeq Select transcripts, exact gene-symbol matching; reproduced the original results exactly (98/98 sites, 2026-11)
- **Kind of project:** tool or skill (also follow `PROMPT_build_ai_tool_best_practices.md`)

## Folders

- `Data/` — input data as received. **Read-only:** never edit, rename, overwrite or delete these files.
  Cleaned or derived data go to `Results/` (or a `Data/processed/` folder, if I ask for one).
- `Notebooks/` — analysis notebooks (Jupyter / Quarto). Must run top to bottom on a fresh kernel.
- `Results/` — everything the analysis produces (tables, figures, reports).

## Rules

1. **Look before acting.** At the start of a task, read the relevant data and notebooks and say what you
   found and what you are unsure about. Ask when a choice changes the results; do not guess.
2. **Never change the data silently.** Odd values, duplicates, missing values, mismatched sample names:
   report them and ask. Every exclusion or correction is written down (what, why, how many rows).
3. **Reproducible:** fixed random seeds; package versions recorded (session info at the end of each
   notebook); relative paths only, no personal absolute paths in code.
4. **Change only what I ask.** No unrelated refactors or renames. Propose larger changes in words first.
5. **Git:** do not commit, push, or change branches unless I ask. Data in `Data/` may be committed,
   but before any commit I request, check `git status` and warn me (and wait) if it would add a large
   file (over ~50 MB; GitHub refuses over 100 MB), possibly identifying personal data, or data to a
   public repo. Never commit tokens, keys or `.env` files.
6. **Privacy:** the data and project details are private. Never send them to external services, and
   never put sample names, patient data or tokens in prompts to other tools or in public places.
7. **Ask before anything outside this folder:** eLabFTW, Notion, GitHub, shared drives, emails.
8. **Keep this file current yourself.** When we decide something (a method, a threshold, a sample to
   exclude, a change of plan), add a dated row to the decision log below and tell me in one line what
   you added. When you learn a lasting project fact (data details, conventions), update the project
   section. Do not log routine steps, and never delete past entries.
9. **Keep the skill documents in step.** When the method or the skill changes, update
   `.claude/skills/ft-motif-search-skill/docs/SOP.md` and its Word copy, add an entry to `CHANGELOG.md`
   (what changed, who asked), and add a revision to `FT_Motif_Search_development_record.docx` (why,
   what was verified, what is still open). Tell me which you touched.

## Decision log

| Date | Decision | Why |
|---|---|---|
| 2026-12-14 | Track skill usage with GitHub repo traffic (clones / unique cloners of `DNA_032_FTmotif_search_for_agent`), not the genome release download count | Preferred by Sara; traffic counts every chat run's clone. Needs a scheduled snapshot since GitHub keeps only 14 days |
| 2026-12-14 | Add opt-in feedback at the end of each run (out-of-scope requests, refusals, errors), sent by the user via email (default) or GitHub issue; plan in `PROMPT_usage_tracking_and_feedback.md`, not yet implemented | Method repo is public (issues visible to all); users may have no git or GitHub account |
| 2026-12-14 | Feedback order changed: GitHub issue first (Recommended), email second for users without a GitHub account | Sara's preference; the issue is filed by the user in their browser, so the sandbox needs no credentials |
| 2026-12-14 | Feedback email subject fixed as `[FT-MOTIF-FEEDBACK] v<version> <date> <chat\|local>`, body identical to the issue body | So emails can be filtered and later moved into GitHub issues without retyping |
| 2026-12-14 | Skill judges whether feedback is useful (extra requests, refusals, errors, workarounds, unticked items, user confusion) and explains why before offering; on a clean run it offers without recommending. Emails → issues by hand for now | Sara's request; keeps feedback relevant without pressuring users |
| 2026-12-14 | Feedback issues and weekly usage counts stored in a dedicated public repo (e.g. `ADAorg/ft-motif-search-feedback`), not the method repo; replaces the private usage repo planned earlier today | Keeps feedback separate from the published method; transparent to users |
| 2026-12-14 | `CHANGELOG.md` and the development record are both kept: the changelog says what changed and who asked; the record says why, what was verified and what is open. Rule 9 added to keep them, the SOP and its Word copy in step | Sara's request; they are not redundant |
| 2026-12-14 | Project fully disconnected from DNA_032: env vars `FTMOTIF_PROJECT` / `FTMOTIF_RESULTS` (no fallback), chat skill clones `ADAorg/AISKILL_Ft_motif_search`, genome release to be hosted there. Supersedes the traffic and feedback rows above that name the DNA_032 repo | Sara: the repo will be cloned as a separate skill |
| 2026-12-14 | Versioning restarts at 1.0.0 (skills) and 1.0 (SOP); 0.x was the DNA_032 project for a specific group | Sara: this repository is the general release, open to everyone |
| 2026-12-14 | Promoter FASTA: the first extraction in a session always comes from the genome and the committed `Results/promoters_sequences.fasta` is never used when the genome is available; a later rescan in the same session (same genes and window, new motif or p-value) may reuse that session's own FASTA, logged `--promoters reused:<path>`. Step 8 is a three-option question (Build the zip / Change how the figure looks / No, the image is enough) with a change loop; the zip is built last from the final state and rebuilt if a change follows; the chat skill never builds it on its own | Sara's request after reading both skills; keeps first runs reproducible from the reference while letting a rescan skip the slow extraction, and stops the zip going out before the figure is final |
| 2026-12-14 | Motifs are no longer a curated four: the user names any CIS-BP mouse TF, the skill checks the names with `check_motifs.py` (not found or no matrix → UniProt link and replacement, as for genes), shows each factor's matrices with logos and asks for one matrix per factor (≤ 10 factors per run) | Sara's request, following the notebook change in commit 56a1209 (`FT_to_check`, `matrices_to_remove`); the one-per-factor and ten-factor limits come from the notebook labelling and colouring motifs by factor name |
| 2026-12-14 | Revises the previous row: several matrices per TF are allowed (labels `<TF>_1`, `<TF>_2`), more than ten motifs are allowed (extra colours), matrices are chosen from a toggled list, and a TF that is missing or has no matrix may be left out. Done by two fixed code insertions in cell 7 of the run's notebook copy (`references/motif-choice.md`); the committed notebook is unchanged. Skill version stays 1.0.0 | Sara's request; this is the release of the any-TF search, so no version bump |
| 2026-12-17 | Genome release re-created on `ADAorg/AISKILL_Ft_motif_search` (tag `genome-GRCm39-GCF_000001635.27`, five assets, checksums verified, DNA_032 release left alone). Public repo keeps only what is needed to run, the SOP and example data: `CLAUDE.md`, `CHANGELOG.md`, the development record and the `PROMPT_*.md` files are untracked and gitignored | Sara: the chat skill got a 404 because the new repo had no release; build-specific material should not be public |
| 2026-12-17 | New scope rule for the chat skill: it always refuses anything outside the validated mouse workflow (other species or orthologues, other matrix sources, other genomes, other scanners, "exploratory" runs), with a fixed warning line, no workaround, and the contact ada@gimm.pt; a refusal counts as a feedback trigger | A chat run offered and ran an exploratory yeast scan (JASPAR, uncontrolled genome); results outside the controlled genome and matrices are not reproducible or comparable |
| 2026-12-17 | `CLAUDE.md` and `CHANGELOG.md` are tracked and pushed to the public repo for now (removed from `.gitignore`), together with the example `Results/`; Sara will take them out again when she releases to the official repo. Supersedes the "untracked and gitignored" part of the genome-release row above | Sara's explicit confirmation after the public-repo warning (rule 5) |
| 2026-12-17 | `PROMPT_*.md` and `RELEASE_to_official_repo.md` also removed from `.gitignore` (tracked in the dev repo, which is public); the steps to untrack all four internal files (with `CLAUDE.md`, `CHANGELOG.md`) before a release stay in `RELEASE_to_official_repo.md`. The development record `.docx` stays gitignored | Sara's request; she will untrack them herself when releasing to the official repo |
| 2026-12-17 | Chat-sandbox report links to `cdn.jsdelivr.net` (requirejs, jquery, added by Quarto) are only reported to the user, not removed from the report; after any figure change `restyle_sitemap.py` swaps the PNG embedded in the HTML report and updates `results_report/`, with no re-render; a new title gets its own strip above the plot | Sara's answers to the proposal: message only for the CDN, swapping the embedded figure is acceptable; the tables carry their own code and the notebook and tracked `Results/` stay untouched |
| 2026-12-17 | The development record `.docx` also removed from `.gitignore` (tracked in the dev repo); `RELEASE_to_official_repo.md` now lists it among the files to untrack and gitignore again before a release (export step still deletes it) | Sara's request; she will untrack it herself when releasing to the official repo |
| 2026-12-17 | Feedback by email uses the exact skill name as subject (`FT_motif_search_Mmusculus` in chat, `ft-motif-search-skill` local) instead of `[FT-MOTIF-FEEDBACK] v<version> <date> <chat\|local>`; version, date and route go in the body. Both skills end every chat with one fixed line: "Any suggestions or problems? Send them to ada@gimm.pt with the subject '<skill name>'." Supersedes the 2026-12-14 row that fixed the old subject | Sara's request; simpler for users, filterable by skill name |
| 2026-12-17 | No factor or gene names are ever offered as options (the chat name boxes offer only "I'll type them in Other" / "How should I write them?"); factors with one matrix are ticked together in one multi-select; any title fits (shrink to 9px, then wrap); after a figure change step 8 offers "Update the report and build the zip" | Sara's decisions after the code review of the 2026-12-17 commits |
| 2026-12-17 | No example factor or gene names in any question wording either (format only); after a figure change the summary and the outputs note are not shown again | Sara, after the test run of the review fixes |
| 2026-12-17 | The chat skill keeps only chat-specific rules and points to the repository skill (read in full on every chat run) for the rest; long procedural detail in the repository skill goes into `references/` with a mandatory pointer | Sara asked to trim both skills where it carries no risk; keeps the two from drifting apart |
| 2026-12-17 | Example names are shown again in the factor and gene question text (format only); names are still never answer options in the boxes. The two box options are `How should I write them?` / `Where do I find the names?`. Supersedes the "no example names in question wording" part of the row above | Sara: examples help users see the format |
| 2026-12-17 | Chat skill states the logo rule itself: motif logos appear once, in step 3b; after the scan only the site map, summary and outputs note; `motif_logos/` and `matrix_scan/motif_logo_*.svg` are never attached; the report's own logo figures (from the notebook, not removable without changing it) are mentioned in one line at most, never shown separately | A chat run showed the logos again after the scan; the chat skill only pointed to the repository rule |
| 2026-12-17 | The feedback line "Any suggestions or problems? Send them to ada@gimm.pt with the subject '<skill name>'." also ends the question text of every step 8 box (first showing and after each figure change), one sentence after the question; it stays the last line of the chat and is never shown twice in one message | A chat run ended on the box after a figure change without the line: it was defined only as the closing line, and a box is not the end of the chat |
| 2026-12-17 | Out-of-scope refusal fires at any moment of the chat (question boxes, running jobs, step 8, after a figure change, the zip or the closing line); the list names any non-mouse organism (zebrafish, human, yeast…) and “the same analysis in <organism>”; scope comes before locks; the reply starts with three fixed lines (warning, reason, ada@gimm.pt with the skill name as subject), runs nothing of the request, is never silent, then returns to the open question or ends | A chat test asking for the same analysis in zebrafish got neither the warning nor the contact: the rule was checked only at the start and a species request could take the locked-setting route (sara.salazar@gimm.pt) |
| 2026-12-17 | No organism list in the scope rule: whenever the agent concludes that a request needs any organism other than *Mus musculus* (whatever it is and however it is asked), it gives the refusal; ada@gimm.pt is the contact for every refusal (scope and locked settings, `runconfig.py` included); a refusal after the zip was built is logged and the zip rebuilt. Supersedes the organism list in the row above | Sara: users can ask for any species, so a list is not a solution |
| 2026-12-17 | Step 3b: every factor, single-matrix ones included, gets its table and logos before the choice (single-matrix factors still ticked together); a `Loose / permissive`, `Moderate` or inferred (`I`) matrix starts its line with ⚠️ and the word (bold in tables, capitals in option labels), Strict + `D` unmarked; the line after the choice is “Matrices chosen: …”; no logo in any message after the choice. In chat the 3b choice is a numbered list that ends the turn. Revises the single-matrix “no logos unless asked” part of the row on factors with one matrix | Chat test run: single-matrix factors could not be judged, and logos re-appeared after the choice, most likely because the client shows a turn's presented files under its newest message and 3b to step 8 was one turn |
