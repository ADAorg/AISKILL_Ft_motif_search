# PROMPT — usage counting and opt-in feedback for the FT Motif Search skill

Paste this into a new Claude Code session opened in `AISKILL_Ft_motif_search/`.
Written 2026-12-14. Read `CLAUDE.md`, `CHANGELOG.md` (rules at the top), both
skills and the SOP before starting.

---

I want two additions to the FT Motif Search skill. Read the files below, tell me
what you found and anything that conflicts with this plan, and propose the
changes in words before editing anything. Ask before any action on GitHub.

## Context

- Users run the skill in two ways: **Claude chat** (the chat skill clones the
  public repo `ADAorg/AISKILL_Ft_motif_search` into its sandbox) or
  **locally** with Claude Code. Chat users do not need git or a GitHub account;
  local users may not have them either (they may download the ZIP).
- The repository is **public**.
- A run must never modify the repository (`SKILL.md`, "Never modify the
  repository"), and `verify_run.py` checks this before packaging. Keep it so.
- Every run already writes `requested_changes.md` (requests beyond the four
  questions, refusals) and `run_log.md` (what was done, where it stopped).
- Files: `.claude/skills/ft-motif-search-skill/SKILL.md`,
  `.claude/skills/ft-motif-search-skill/docs/chat-skill/FT_motif_search_Mmusculus/SKILL.md`,
  `scripts/package_results.py`, `scripts/verify_run.py`, `docs/SOP.md`, `CHANGELOG.md`.

## Part A — count usage from GitHub repo traffic (no change to the skill)

GitHub keeps clone/view traffic for 14 days only. Set up a weekly snapshot:

1. A new **public** repo dedicated to usage and feedback, e.g.
   `ADAorg/ft-motif-search-feedback` (separate from the method repo so its
   checkout does not count as a clone and feedback stays out of the method's
   history). The usage counts stored there are public.
2. A fine-grained token scoped to `AISKILL_Ft_motif_search` only, with
   **Administration: Read**, stored as secret `TRAFFIC_TOKEN` in the usage repo.
   I create the token myself; never write a token into a file or a remote URL.
3. `.github/workflows/traffic.yml` in the usage repo: Mondays 06:00 UTC plus
   manual run; `gh api repos/<SRC>/traffic/clones` and `/traffic/views`; merge
   per day into `clones.csv` and `views.csv` (`date,count,uniques`), newer value
   wins for a date already present; commit only if changed.
4. Run it once manually and show me the CSVs.

Known limits, to state in the SOP's maintainer notes (not to users): chat runs
are counted (each clones); a local user who clones once counts once; ZIP
downloads are not counted as clones; uniques are anonymous and cannot be summed
across days; my own clones are included.

## Part B — opt-in feedback to the maintainer, by email or GitHub issue

Goal: learn what users ask for outside the skill, what it refuses, and where it
fails, to improve it. Opt-in on every run; nothing is sent without the user's yes.

1. New script `scripts/feedback_report.py <run_dir>` that builds
   `feedback_report.md` deterministically from the run's own files:
   date, skill version, route (chat/local), requests beyond the four questions
   (verbatim, from `requested_changes.md`), refusals with the locked setting,
   errors / the step where the run stopped (first line each, from `run_log.md`),
   unticked checklist items, and an optional comment the user types.
   **Never include** gene names, sequences, results, file paths or usernames;
   redact gene names that appear inside the user's quoted requests.
   It also prints two links:
   - `mailto:sara.salazar@gimm.pt?subject=…&body=…` (URL-encoded; keep the body
     under ~1,800 characters; if longer, truncate and say "full report:
     feedback_report.md in your results zip — please attach it").
     **Subject, fixed:** the exact name of the running skill
     (`FT_motif_search_Mmusculus` in chat, `ft-motif-search-skill` locally), so
     emails can be filtered and later turned into GitHub issues. The skill
     version, the date and chat|local go in the body, not the subject. The
     email body is the **same text as the issue body**, so an email can be
     copied into an issue as-is, and its first line is `feedback-format: 1` so
     a future script can recognise and parse it.
   - a prefilled GitHub issue link on the **feedback repo** (Part A, not the
     method repo) with label `usage-feedback`.
2. Add `feedback_report.md` to `CONTRACT` in `package_results.py`.
3. New last step in **both** skills, after the zip. First judge whether
   feedback would be useful, and say why in one or two plain sentences that
   name the specific item(s):
   - **Useful — recommend sending** when the run had any of: a request outside
     the four questions; a refusal; something "not possible here" or "for the
     maintainer"; an error, retry or early stop; a workaround the agent had to
     use; an unticked checklist item; or the user seemed confused or unhappy
     with a step. Example: *"This run had two things the skill couldn't do (a
     human promoter set, and circles instead of triangles). Sending them helps
     the maintainer decide whether to add them."*
   - **Nothing notable — offer, don't push** when none of the above happened:
     *"This run went as designed, with no extra requests or errors. Send
     feedback only if you have a comment."* In this case put **No** first.
   Base the judgement on `feedback_report.py`'s output, which also prints
   `notable: yes|no` and the list of reasons, so the decision is the same every
   time; the agent may add "user seemed confused" from the conversation, and
   says so. Never pressure: one recommendation, one sentence, then the box.
   Then show the report text and an option box:
   *Send this feedback to the maintainer? Only what is shown above is sent.*
   - **GitHub issue (Recommended)** — first option. Opens the prefilled issue
     in the user's own browser, submitted under their own GitHub account (the
     sandbox has no GitHub credentials and must never be given any). Warn that
     the repo is public, so the issue is **visible to anyone**.
   - **Email** — for users without a GitHub account; give the mailto link, and
     say: if it does not open a mail app, copy the text and email it, or attach
     `feedback_report.md` from the zip.
   - **No** — nothing leaves the machine; the report stays in the zip.
   The agent never sends anything itself (chat has no mail access); the user
   clicks and sends. Add a checklist item for this step.
4. SOP: a short "Feedback" section for users (what is in the report, that it is
   optional, the public-issue warning). Changelog entries per its rules.

## Part C — later, only if I ask: from feedback emails to issues

Now: a mail filter on the subject (the exact skill name) puts the emails in
one folder, and I copy them into issues by hand (subject → title, body → text,
label `usage-feedback`). Later options, not to build unless I ask:
(a) a local script that reads that folder and creates the issues with `gh`;
(b) a scheduled job that does it automatically (needs mailbox access).
Note: copying an email into an issue on the public repo makes it public.

## Test before delivering

- `feedback_report.py` on the committed results (expect `notable: no`) and on a
  run with refusals and an early stop (expect `notable: yes` with both reasons); confirm no gene name or path leaks, links open and decode,
  long-body truncation works.
- `package_results.py` / `verify_run.py` still pass; the repository is unchanged.
- Show me the final report text and both links from one test run.
