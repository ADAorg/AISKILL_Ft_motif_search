# CLAUDE.md — AISKILL_Ft_motif_search

Instructions for Claude (Claude Code) when working in this project. Read at the start of every session.
Keep it short (under ~100 lines): only what Claude should always know. Fill in the project section and
delete what does not apply.

## This project (fill in)

- **Summary:** AISKILL_Ft_motif_search for general use, two option: as skill only, has claude code install
- **Requested by / group:** `<name, group>`
- **Question to answer:** `<the scientific or practical question, in plain words>`
- **Data:** `<what is in Data/, where it came from, date received, format>`
- **Expected outputs:** `<report, figures, tables, files for someone else>`
- **Methods decided so far:** `<e.g. normalisation, statistical test, thresholds, with the date decided>`
- **Deadline / status:** `<…>`
- **Kind of project:** analysis (default) · tool or skill → also follow
  `PROMPT_build_ai_tool_best_practices.md` · dashboard → `PROMPT_build_dashboard_best_practices.md`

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

## Decision log

| Date | Decision | Why |
|---|---|---|
| | | |
