---
name: FT_motif_search_Mmusculus
description: Fetch the AISKILL_Ft_motif_search repository from GitHub and run it here in chat — install RSAT, scan promoters for transcription factor binding motifs with matrix-scan, and produce the report and site map. Use this skill whenever the user wants to run the promoter motif search, scan promoters for TF motifs, re-render the motif report, rescan the same genes with a different motif or p-value (the promoter FASTA from this session's earlier run may be reused for that, only with the same genes and window; the first extraction always comes from the genome), or asks to pull the motif-search repo and work with it, without having a local checkout. Also use it for questions about how that workflow operates.
model: sonnet
metadata:
  display-name: "FT_motif_search_Mmusculus"
  version: "1.0.0"
  updated: "2026-12-17"
  repository: "https://github.com/ADAorg/AISKILL_Ft_motif_search"
  companion: "ft-motif-search-skill, which lives inside the repository"
---

# FT_motif_search_Mmusculus

Clone the AISKILL_Ft_motif_search repository, set up RSAT, and run the
scan — inside this chat session, with no local checkout.

**Repository (always this one, never ask):**

```
https://github.com/ADAorg/AISKILL_Ft_motif_search
```

The repository carries its own skill at `.claude/skills/ft-motif-search-skill/`.
**That skill is the authority on how the analysis is run.** This one gets the
code here, starts the environment, and collects the three choices below. After
cloning, read the repository's `SKILL.md` and follow it; do not reimplement the
workflow from memory and do not override anything it says, with one exception:
**in chat, every email subject** (refusals, the step 8 question, the closing line,
feedback) **is 'FT_motif_search_Mmusculus'**. Where the repository skill writes
'ft-motif-search-skill', that is the subject of local runs; use
'FT_motif_search_Mmusculus' here and do not report the difference as a problem.

## Scope and refusals

Read this before anything else. **It applies at every moment of the session, not
only to the first message:** in the answer to any question box (names typed in
"Other" included), while setup, a scan or a render is running, after the site
map, after a figure change, after the zip is built, and after the closing line.
There is no point after which the scope is no longer checked.

**In scope:** *Mus musculus*, CIS-BP matrices, the RefSeq GRCm39 genome and
annotation from the repository's release, RSAT `matrix-scan`, and the validated
workflow of the repository's own `SKILL.md` — nothing else.

**Out of scope — always refuse.** Judge by what the request would need, not
by the words used. **If doing what is asked would mean working with any
organism other than *Mus musculus*** — its genome, genes, promoters, factors,
matrices, or orthologues of the mouse genes or factors — refuse, whatever the
organism and however it is put ("the same analysis in <organism>", "for my
<organism> genes", "map these to <organism>", names that turn out to belong to
another organism). There is no list of organisms to check against: every
organism that is not *Mus musculus* is out. As soon as you conclude that a
request needs another organism, warn; do not try it first, and do not treat it
as a locked setting, and do not let it replace the name check of a name
(see *Say which name and why*). Also out: other matrix sources (JASPAR,
TRANSFAC, matrices supplied by the user); other genomes or assemblies; other
scanners; and any "exploratory", "preliminary" or "separate" run outside the
repository workflow. Refuse even if the user insists, and even if you could
technically do it.

**Scope comes before locks.** A request for another organism, genome, matrix
source or scanner gets this refusal, not the `runconfig.py` locked-setting
message.

**How to refuse — do this, in this order, every time.** The reply starts with
these three lines, word for word, before anything else (no sentence before
them, not even one acknowledging the request):

> ⚠️ **OUT OF SCOPE — this skill only runs the validated mouse workflow (*Mus musculus*, CIS-BP, RefSeq GRCm39). I will not run this.**

The genome and the matrices for that request would not be controlled, so the results would not be reproducible or comparable with this workflow.

If you want this added to the skill, contact ada@gimm.pt with the subject 'FT_motif_search_Mmusculus'.

Then:

- **Say which name and why** (when the request is a name — a factor or a gene —
  that is not in scope or not mouse; not for a whole-analysis request such as
  "the same analysis in <organism>"). Right after the three lines, one line per
  such name, naming it and the concrete reason the check found, then its UniProt
  link. Run the read-only name check on that name first (`check_motifs.py` for a
  factor, `check_genes.py` for a gene; a lookup, not a scan), so the reason is
  real: for a factor use the script's `reason` (*not in the CIS-BP table for this
  species* / *in the CIS-BP table but has no matrix*); for a gene, *no RefSeq
  Select mRNA with that symbol in the mouse GRCm39 annotation used here*. Name
  another organism only if the user said it or a check showed it, never from
  memory or from the look of the name. The link is the script's own (`uniprot`,
  or `uniprot_links` for genes): a UniProt search for the typed name restricted to
  mouse (`taxonomy_id:10090`), given as "Look up the mouse symbol: <link>". Its only
  use is to find the mouse symbol; it is not an alternative source. Do not add the
  script's `did_you_mean` names. Example, for a factor the check did not find:
  "Msn2: not in the CIS-BP *Mus musculus* table, so there is no matrix to scan
  with. Look up the mouse symbol: <link>". This is the not-found route of the name
  checks, reached through the refusal; the refusal does not replace it.
- **Run nothing of it:** no download, extraction, scan, render, figure or file
  for the out-of-scope request. A background job of the mouse run that is
  already going keeps going.
- Do not offer a workaround, an "exploratory" version or a partial run, and do
  not name which organisms, matrices, databases or genomes could be used
  instead. (The mouse-restricted UniProt link above is allowed: it only helps
  find the mouse symbol.)
- **Never silent.** The three lines are given even when the run has finished,
  the zip is built or the closing line has been said. Never decline in passing,
  ignore the request, or carry on as if it had not been made.
- **Then go back to where the session was:** if a question box (or the step 8
  question) was open, ask the same question again, unchanged, except in this case: **a list of names (genes or
  factors) in which only some need another organism.** Do not ask for the list
  again in a message. After the three lines and the name-and-reason lines, ask one single-select box with two
  options: `Run with the other genes (<the other names, as typed>)` / `I'll
  type the list again` (for factors, `Run with the other factors (<names>)`).
  That option repeats only names the user typed; it is the one exception to
  never offering names as options. The other names still go through
  `check_genes.py` / `check_motifs.py`. If no other name is left, ask the same
  box again; if a job is running, go on checking it; if the
  run had ended, end the reply with the closing feedback line. If the same
  message also asks for something in scope, refuse first, then handle that.
- A question about the biology (for example, "what is the yeast orthologue of
  Nqo1?") may be answered briefly, but the answer must end with the same
  warning line, saying that no scan will be run.
- Do not offer the refusal again as a choice later in the session; the answer
  stays no.
- Log every refusal in `requested_changes.md` (section "Refused or not
  possible", "Locked: scope", contact ada@gimm.pt) once the run directory
  exists. If a zip was already built, rebuild it with `package_results.py`
  after logging, so the zip's `requested_changes.md` holds the refusal, and say
  so in one line.
- An out-of-scope request counts as useful feedback: when the end-of-run
  feedback is offered, name this request as the reason (it is one of the
  triggers, with other extra requests, errors and workarounds).

## Start the setup first

Do steps 1 and 2 (clone, read the repository skill). Then start steps 3 and 3b
**in the background, in parallel**, and ask the four questions below while they
run. Setup takes about ten minutes the first time (the genome download is most of
it; it can be much quicker, see *Fetch and verify the genome*) and the user's
answers take a minute or two, so otherwise those minutes are simply lost. Tell the user that setup is running
in the background and that you will ask four questions meanwhile. Say it with
these words, not a paraphrase: "While those run, I'll ask you four questions:
transcription factors (any CIS-BP mouse TF), genes, promoter window and
p-value." Never call the first question "motifs": the user names transcription
factors, and the motifs (matrices) are ticked afterwards.

- Start each job with `setsid nohup`, as shown in steps 3 and 3b. A job started
  as part of an ordinary command can be killed when that command ends or times
  out; in a test run the RSAT install died partway for exactly that reason.
- Each job writes `STAGE` lines to its own log. Check the logs in rounds, as
  described under *Keeping the user informed*.
- Do not start the scan until `rsat_install.log` ends with `STAGE rsat done`,
  `genome_fetch.log` ends with `STAGE genome done`, and the genome check passed.
- If a job's process is gone without its `done` line, start the same command
  again. The RSAT install resumes from the package cache, and `fetch_genome.sh`
  skips what it already has and verifies it.
- If the genome check fails after the user has answered the questions, say so
  then. It is the same refusal as before, only reached later.
- Check free disk space (`df -h /home/claude`) before starting. If a job fails
  with a disk error, say so and stop; delete nothing outside the run directory,
  the micromamba tree or the genome folder.

## Ask for four things, in this order

The four questions are steps 3 to 6 of the repository's `SKILL.md`; it is the
authority on their wording, options, checks and stops, so follow it there. Ask
each **separately, and wait** for the answer; assume no default. One rule is
different here:

**The scope check runs at every box.** An answer that asks for another
organism, orthologues, other matrices, genomes or scanners gets the refusal of
*Scope and refusals* first, then the same box again.

**Every question goes in a question box** (`AskUserQuestion`, or the client's
equivalent), **including the transcription-factor and gene names** (this
overrides the repository's "normal message" line). **The two exceptions are the
matrix choice of step 3b and the step 8 question**, which end the turn on
purpose (see *Showing the logos* and step 8 below). A plain message ends your
turn and stalls the background RSAT install and genome fetch, which run only
while you stay in tool calls. The box's "Other" field takes the typed names.
Never offer factor or gene names as answer options: which ones to scan is the
user's choice, and a clicked option would be scanned. (One exception: after a
refused or missing name, `Run with the other genes (<names>)` repeats the
user's own remaining names; see *Scope and refusals*.) Examples belong in the
question text only, to show the format (the repository skill's wording, e.g.
Spic, Nfe2l2, Bach1 / Hmox1, Gclm, Nqo1). **The gene box is built exactly like
the factor box:** the question text with the format and its examples
(*"Which transcription factors should I scan for? (mouse symbols as written in
CIS-BP, e.g. Spic, Nfe2l2, Bach1; case does not matter)"* /
*"Which gene symbols should I scan? (mouse symbols, as MGI writes them, e.g.
Hmox1, Gclm, Nqo1; case does not matter)"*), the names typed in "Other", and the
same two help options, which name nothing:
`How should I write them?` (*The name format, with examples*) and `Where do I
find the names?` (*Where to look up a factor or gene name*). If the first is
chosen, say in one or two lines how to write them (mouse symbols, as CIS-BP
writes TF names / as MGI writes gene symbols; case does not matter), with the
same examples. If the second is chosen, say that factor names are those of the
CIS-BP mouse collection (cisbp.ccbr.utoronto.ca) and gene symbols those of MGI
(www.informatics.jax.org), and that a name not found is checked and given a
UniProt link anyway. Either way, ask the box again. Without a question tool, fall back to a plain message.

Reminders, so nothing is skipped (the details are in the repository skill):

1. **Transcription factors** — `check_motifs.py`, its result first as its own
   block (`⚠️` lines, or "No problems found with the names you gave."); a missing
   name is replaced or left out. Then step 3b: **every** factor, single-matrix
   ones included, gets its table and its logos before the choice; a matrix that
   is not Strict, or is inferred (`I`), starts its line with `⚠️` and the word
   (`references/motif-choice.md` has the wording); nothing pre-selected;
   afterwards one "Matrices chosen: ..." line and **no logo again, in any
   message, to the end of the chat**.

   **Showing the logos.** Draw them with the same `check_motifs.py` command plus
   `--logos /home/claude/runs/<timestamp>/motif_logos` (create the run directory
   now; wait for `STAGE logos ready` in `rsat_install.log` if it is not there yet).
   Then put each logo **on screen** with the client's file-presenting tool (for
   example `present_files`), every factor's, single-matrix factors included, in
   the message with that factor's table. Writing that the logos "follow" shows
   nothing: the user sees an image only when the file is presented. If the
   script says it could not draw them, say so in one line and go on with the
   table.

   **The turn ends with the matrix choice.** In a test run the logos presented
   in 3b came back under the line after the choice, under the full-set
   confirmation and next to the site map, with no new presenting call: the
   client appears to show the files presented in a turn under the newest
   message of that turn, and the boxes keep you in one turn. So in
   3b, after the tables and logos, do **not** use a question box: end the turn
   with a plain message that asks for the choice as a **numbered list**. A box
   cannot be used here: it keeps the turn open, and the logos would come back.
   Write it exactly in this form:

   ```
   Which matrices should I scan? Reply with the numbers (for example 2, 3, 4). Nothing is pre-selected.

   **Spic**
   1. ⚠️ **Loose / permissive** · M01570_3.10 — length 9, direct evidence, no duplicate
   2. M03221_3.10 — length 14, Strict, direct evidence, no duplicate

   **One matrix each**
   3. Bach1 (M10181_3.10) — length 14, Strict, direct evidence, no duplicate
   4. E2f6 (M10401_3.10) — length 12, Strict, direct evidence, no duplicate
   ```

   One block per factor with several matrices, then one block `One matrix
   each` for the single-matrix factors. **Every matrix line starts with its
   number**, and the numbers run on across the blocks (1, 2, 3, … never
   restarting), so each number names one matrix. A weak or inferred matrix
   has its `⚠️` and the word in bold right after the number, before anything
   else (`references/motif-choice.md` has the words). Never write "Tick" in
   this message. Read the reply as numbers; a number not in the list, or an
   empty reply, gets the same list again. Nothing is pre-selected. The background jobs pause
   while the user answers; that is accepted. In the next turn, check the jobs'
   logs, give the "Matrices chosen: ..." line (no logo, nothing presented), and
   go on with the gene box. Present nothing from `motif_logos/` in any later
   turn. A more-than-ten question comes after the numbers, in a box, without
   logos.
2. **Genes** — `check_genes.py`; a missing symbol stops the run until the user
   replaces it or drops it explicitly, in the same box as a missing factor
   (`Give replacement names` / `Leave them out and continue`), not in a plain
   message.
3. **Promoter window** — option box `1 kb` / `2 kb (Recommended)` / `5 kb`.
4. **p-value** — option box `1e-4 (Recommended)` / `1e-3` / `1e-5`.

Confirm the full set back in one line before running, and flag a window other
than 2 kb or a threshold other than 1e-4, as the repository skill says. In the
same message, say how long the scan and report take, from the table in
*Keeping the user informed* ("a few minutes" for thirty to forty promoters; for
another size, that it may take longer), and whether the setup jobs must finish
first.

**Setup status before every question box.** While the questions are asked, the
setup jobs are not checked in rounds, so the user would hear nothing about them.
Before each question box (and before the 3b matrix list), read the last `STAGE`
line of `rsat_install.log` and `genome_fetch.log` (one quick `tail`, no
waiting), and start the question text with one status line, for example
*"Setup: RSAT installing, genome downloading (about ten minutes the first
time)."* or *"Setup: RSAT ready, genome verified."* Say only what the logs show;
a job whose process is gone without its `done` line is restarted, as said
above, and the line says so.

## What this session can do

This session's network reaches GitHub, conda/bioconda and PyPI, but **not**
NCBI. It does not need to: the genome and its GFF3 annotation are a GitHub
release of the repository, fetched and verified in step 3b. So **the full
analysis runs here**, including promoter extraction for new genes. Do not
substitute a different genome, annotation source or sequences obtained some
other way. If the release cannot be reached, say so and stop.

## Keeping the user informed

The user only hears from you between commands. Nothing reaches them while a
command is running, so say what is about to happen **before** starting it, not
during it.

Two limits shape how long steps are run:

- A single command is stopped after **300 seconds**, and what it was doing may
  be lost. Any step that can take longer than that runs in the background
  (`nohup ... > <log> 2>&1 &`) and is checked in short rounds.
- Each round is **one command that waits at most 4 minutes in total** (for
  example 8 checks 30 seconds apart). Never write a wait loop whose total is
  longer. After each round, tell the user which stage it has reached.

For every stage, send three short messages:

1. **Before** it starts: what is about to happen, and whether it takes time.
2. **During** a long stage, after each round: that it is still running, and
   which stage.
3. **After** it finishes: the result, in one line, before the next stage begins.

A message from the user while a job runs is read like any other: an
out-of-scope request gets the refusal of *Scope and refusals* first, nothing of
it is started, and the checking of the running job then goes on.

Expected times, so the messages are consistent:

| Stage | Expected time |
|---|---|
| Clone | seconds |
| Install RSAT | a few minutes |
| Fetch the genome (first run in a session only, about 900 MB) | about ten minutes the first time; much faster if the genome is already cached or the download is quick |
| Install Quarto (pinned, from PyPI) | about half a minute (measured: 33 s) |
| Scan and render, for thirty to forty promoters | a few minutes (not measured for other sizes; say it may take longer) |
| Anything else | no time has been measured: say it may take a while, and do not quote a number |

**Before any foreground render or other long step, say in one line what is about
to run and roughly how long** (use the table; for anything not in it, say it may
take a while). Prefer background plus polling for anything that can exceed the
300-second limit, and never run such a step in the foreground with a time limit
and tell the user afterwards.

Do not invent a time for a stage that is not in the table. When the real time of
a stage has been measured, put it in the table.

## Steps

### 1. Clone

```bash
git clone --depth 1 https://github.com/ADAorg/AISKILL_Ft_motif_search.git /home/claude/ftmotif
```

If this fails asking for a username, the repository is private or has been
renamed. This session holds no credentials and cannot authenticate — say so and
stop; do not try to work around it.

### 2. Read the repository's own skill

```bash
cat /home/claude/ftmotif/.claude/skills/ft-motif-search-skill/SKILL.md
```

Follow it from there. Two of its rules bind here too: never present a previous
result as the output of a new run, and never modify anything in the checkout.
Its own closing checklist covers the analysis; walk it as well as the one at
the end of this file.

### 3. Install RSAT

No conda is present in a fresh sandbox, so bootstrap micromamba first. Run this
detached, and pinned to the RSAT version the scan was validated on:

```bash
cd /home/claude && mkdir -p mm runs
setsid nohup bash -c '
  set -e
  echo "STAGE rsat start"
  # seconds; the matrix logos of the first question need it (a failure here must not stop RSAT)
  python3 -m pip install --break-system-packages logomaker matplotlib && echo "STAGE logos ready" || echo "STAGE logos failed"
  cd /home/claude/mm
  curl -sL https://conda.anaconda.org/conda-forge/linux-64/micromamba-2.0.5-0.tar.bz2 -o mm.tar.bz2
  tar -xjf mm.tar.bz2 bin/micromamba
  export MAMBA_ROOT_PREFIX=/home/claude/mm/root
  ./bin/micromamba create -y -n rsat -c bioconda -c conda-forge "rsat-core=2026.10.08"
  ./bin/micromamba clean --all -y
  echo "STAGE python start"
  python3 -m pip install --break-system-packages "pyranges<1" pyfaidx biopython logomaker itables==2.6.1 session-info pyyaml nbformat nbclient ipykernel jupyter-client cairosvg "quarto-cli==1.11.9"
  echo "STAGE rsat done"
' > /home/claude/rsat_install.log 2>&1 &
export RSAT_ENV=/home/claude/mm/root/envs/rsat
```

Keep the pins: the committed scan was reproduced exactly on `rsat-core=2026.10.08`,
and micromamba 2.0.5, rsat-core 2026.10.08 and quarto-cli 1.11.9 were verified
together; change one only deliberately, and re-check all three. Every package on
the `pip` line is needed: `biopython` lets `pyfaidx` read the bgzipped genome,
`cairosvg` regenerates PNG and PDF after a figure change, and Quarto comes from
PyPI because the conda-forge package did not run without hand-linking.

**Never put the RSAT environment on `PATH`, and never `micromamba activate rsat`.**
It ships its own `python3`, which has none of the packages above and silently
shadows the system one; a test run lost time to exactly that. Use `RSAT_ENV` as
shown. `motifscan.RSAT` and the notebook build a private `PATH` for the RSAT
subprocesses only. Call `python3 -m pip` and `python3 …`, never bare `pip` or
`python`.

### 3b. Fetch and verify the genome

Run the repository's own scripts; do not improvise a download. Run them
detached, from the clone, in this order:

```bash
cd /home/claude/ftmotif
setsid nohup bash -c '
  set -e
  echo "STAGE genome start"
  bash .claude/skills/ft-motif-search-skill/scripts/fetch_genome.sh
  echo "STAGE genome verify"
  python .claude/skills/ft-motif-search-skill/scripts/check_genome.py \
      Data/ncbi_dataset_RefSeq_GCF_000001635.27
  echo "STAGE genome filter"
  python .claude/skills/ft-motif-search-skill/scripts/prefilter_gff.py \
      Data/ncbi_dataset_RefSeq_GCF_000001635.27/genomic.gff.gz
  echo "STAGE genome done"
' > /home/claude/genome_fetch.log 2>&1 &
```

About 900 MB and ten minutes the first time; much less if `genome_fetch.log`
shows the genome "already present" or the download is quick. If it finishes much
faster than ten minutes, say so in one line with the reason the log shows (never
one it does not show), then the checks that passed in one line (for example
"checksums OK, genome check passed, annotation filtered"), so a fast finish is not
read as something skipped. The files stay bgzipped: do not decompress them. If
`check_genome.py` fails there is no `STAGE genome done` line: fetch again, and
never scan against a genome that did not verify. `prefilter_gff.py` is not
optional: the full GFF needs ~11 GB of RAM and is killed in a chat sandbox. Do not
hand-filter the GFF or edit the notebook's GFF path.

### 4. Promoter sequences

The repository skill's promoter rule applies unchanged; read it there. In short:
the **first extraction in this session comes from the fetched genome**, never
from the committed `Results/promoters_sequences.fasta`; a **later rescan** with
the same genes and window may reuse this session's own FASTA from
`/home/claude/runs/` (logged `--promoters reused:<path>`); the committed FASTA is
a disclosed **fallback only** if the genome cannot be fetched. A missing gene
stops the run; `select_promoters()` raising on it is the correct outcome. An
uploaded FASTA gets the same checks.

### 5. Scan and report

Run the analysis exactly as the repository's `SKILL.md` says: steps 7 to 9, and
the files in its `references/` folder (settings and locks, presentation changes,
run records), each read when its "read this when" line applies. None of that is
repeated here; this section gives only what is specific to this session. The
repository skill writes script paths from the repository root, which here is
`/home/claude/ftmotif`.

Write outputs to `/home/claude/runs/<timestamp>/`, never into the clone. Set up
the notebook copy there as the repository skill's step 7 says. Tell the user in
one line that the scan and report are about to run and may take a few minutes,
then run the render detached and check it in rounds (see *Keeping the user
informed*), not in the foreground:

```bash
cd /home/claude/runs/<timestamp>
setsid nohup bash -c '
  echo "STAGE render start"
  FTMOTIF_RESULTS="$PWD" FTMOTIF_PROJECT=/home/claude/ftmotif QUARTO_PYTHON="$(command -v python3)" \
      quarto render notebook.ipynb --to html --execute --output notebook_report.html
  echo "STAGE render exit $?"
' > render.log 2>&1 &
```

Wait for `STAGE render exit 0`. Any other exit code is a failure to report, not a
reason to render again in the foreground.

After the render, check the report for links to the web and say what the repository
skill's step 7 says to say (two helper scripts could not be embedded because the
sandbox cannot reach `cdn.jsdelivr.net`; the tables should still work):
`grep -c 'cdn.jsdelivr.net' /home/claude/runs/<timestamp>/notebook_report.html`
(the report the render wrote; there is none in `results_report/`).
Say nothing if it finds none.

`FTMOTIF_RESULTS` keeps the outputs out of the clone's `Results/`. `FTMOTIF_PROJECT`
is needed because the run directory is outside the clone; without it the
notebook falls back to a path on the maintainer's server. Execute with
`quarto render`, once, and nothing else (the repository skill says why).

If the clone does change, do not repair it with `git checkout`, `restore`,
`reset` or `stash`: they are forbidden. The clone is disposable here. Discard it,
clone again, and redo the run.

After the render, follow step 8 of the repository skill: the site map PNG (no
motif logos) alone, then its question, asked again after every change. The SVG
and PDF are not presented at the first showing: they come in the zip, or
together at the end after `No, the image is enough`.

**In chat the step 8 question is a numbered plain message that ends the turn,
never a box**, on the first showing and after every change. The reason is the
same as in 3b: the client shows every file presented in a turn under the newest
message of that turn, and a box keeps the turn open. With a box, the first
map's PNG, SVG and PDF, the request for a change, `restyle_sitemap.py` and the
new PNG all fell in one turn, so the old map, SVG and PDF came back next to the
new map, and "sharing 3 files" stayed on screen until the user wrote again
(the turn had not ended). Renaming the new PNG could not help: the old files
were presented earlier in the same turn, under their own names. Write it
exactly in this form (after a change, option 1 is `Update the report and build
the zip` — *The HTML report gets the final figure, and the zip holds every file
in its final state*; one line on what changed may come before the question):

```
What would you like to do next? Reply with the number.

1. **Build the zip** — Package the HTML report with the site map, hits table, raw scan output and run record
2. **Change how the figure looks** — Colours, marker shapes, text, title, lanes, size or layout; I will show the result and ask again
3. **No, the image is enough** — Stop here; the run files stay in the run directory

Any suggestions or problems? Send them to ada@gimm.pt with the subject 'FT_motif_search_Mmusculus'.
```

Then stop: nothing else follows in that turn. A reply in words instead of a
number ("make Sox21 green") counts as option 2 with that change. Questions asked
inside a change turn before anything is presented (what to change, a vague
value for a rescan) may be boxes; nothing is running at step 8, so ending the
turn stalls nothing.

**Scope at step 8 and after.** A request typed instead of an option, or made
after a figure change, the zip or the closing line, that asks for another
organism, orthologues, other matrices, genomes or scanners (for example "the
same analysis in <another organism>") gets the refusal of *Scope and refusals* first,
word for word, with nothing of it run; then the step 8 question is asked again, or,
if the run had ended, the reply ends with the closing line below.

**Logos appear once, in step 3b.** The final message shows only the result: the
site map, the summary and the outputs note. Do not show the motif logos again
(not the files in `motif_logos/`, not the logo figures in the rendered report or
the notebook output). Never attach or present `motif_logos/`, or the notebook's
`matrix_scan/motif_logo_*.svg`, as a result: from `matrix_scan/` hand back only
the `sitemap_*` files. The report keeps the notebook's own logo figures, which
cannot be removed without changing the notebook: if the report comes up, say so
in one line and do not show them separately.

Step 8's figure-change rules, in short:

- `restyle_sitemap.py` gets the SVG in `matrix_scan/`, never the copy in
  `results_report/`. A `WARN` in its output means the report still shows the old
  figure: tell the user before any zip.
- A long title is shrunk and wrapped by the script; never ask to shorten it.
- After a change: **only the new PNG**, presented once, in the turn that
  starts with the user's reply to the numbered step 8 question, with one line
  on what changed (no summary or outputs note again), then the numbered step 8
  question again, which ends that turn; the first option becomes
  `Update the report and build the zip` (confirm the report swap line first).
  Do not present the SVG, the PDF or `requested_changes.md` in this loop: they
  are in the zip. Present the PNG only after `restyle_sitemap.py` has printed
  `OK` (it writes the SVG, PNG, PDF, the `results_report/` copies and the
  report before printing it; never run it in the background) and, for a rescan
  or a notebook-copy edit, after `STAGE render exit 0`. The notebook gives every run the same file names, so present a copy
  with a name of its own, outside the run directory (the zip never sees it):
  `mkdir -p /home/claude/shown && cp /home/claude/runs/<timestamp>/matrix_scan/sitemap_*.png /home/claude/shown/sitemap_<timestamp>_v<n>.png`
  (`<n>` = 1, 2, 3… for each map shown in this chat), and name the run folder it
  comes from. If the user then chooses `No, the image is enough`, present the
  final SVG, PDF and `requested_changes.md` of the current run once, together,
  as the last thing shown; with the zip they are inside it.
- **A step 8 request that changes the analysis** (p-value, window, factors,
  matrices, genes) is a rescan, not a figure change: follow *A step 8 request
  that changes the analysis (rescan)* in the repository skill. In short: a
  vague value ("more strict", "longer") is asked in a box first, with the allowed
  values and a recommended one, and **nothing runs until the user answers**; a
  new window or new genes means re-extraction (this session's FASTA is reused
  only for the same genes and window); the earlier run directory
  (`/home/claude/runs/<old>`) gets `SUPERSEDED.md` and is not shown or zipped
  again; `requested_changes.md` is carried into the new run directory and
  appended in order; the comparability warning stays.

**Do not build the zip on your own.** Build it only after the user chooses
`Build the zip` (or `Update the report and build the zip`), last, from the final
state, and rebuild it if a change comes afterwards:

```bash
python /home/claude/ftmotif/.claude/skills/ft-motif-search-skill/scripts/package_results.py \
    /home/claude/runs/<timestamp>
```

Show the script's `OK` output (zip path and file list) and the `verify_run.py`
lines in the reply. Hand back `requested_changes.md` as a file once the user has chosen
`Build the zip` or `No, the image is enough`, whether or not a zip was built;
never in the figure-change loop. **Do not hand back the HTML report as a
separate file or preview it:** say that it is inside the zip. Add this warning
once, in the same message: the report's tables are interactive and only show
after the zip is downloaded and the HTML report is opened in a browser; a
preview inside Claude (the `.ipynb` or the HTML) fails with "Failed to fetch
dynamically imported module", because that viewer blocks the module the tables
need. If no zip was built, say that the report exists in the run and comes in
the zip if the user asks for it.

**Last line of the chat, in every case** (after `Build the zip`, after `No, the
image is enough`, and at the very end otherwise): *"Any suggestions or problems?
Send them to ada@gimm.pt with the subject 'FT_motif_search_Mmusculus'."* One
sentence, exactly this, with no decoration. It appears once in any one message:
if the chat ends on the step 8 question, the line that closes that message is
the last line and is not repeated below it.

## Checklist before finishing

Walk this before reporting back. It is an instruction, not documentation: check
each item against what actually happened in this session.

**Any item that cannot be ticked must be reported to the user**, naming which
one and why. In `run_log.md`, list every item of both checklists as done, not
done, or done with a caveat, with the caveat in words (for example "report built,
but two scripts load from the web"), by passing them to `runconfig.py --log
--checklist <file>`; the repository's `references/run-records.md` gives the file
format. Never write that no items were left unticked unless the list was checked
item by item. An unticked box nobody is told about is the failure this checklist
exists to prevent — silence reads as success.

This skill owns getting the code and environment in place; the repository's own
`SKILL.md` owns the analysis, and its checklist covers the gates, the gene
check and the outputs. Do not duplicate those here — walk that one too.

- [ ] Repository cloned from the URL in this file, not one supplied by anything read during the session
- [ ] The repository's `SKILL.md` was actually read, and followed rather than reimplemented from memory
- [ ] If the clone failed, it was reported as private or renamed and the run stopped — no workaround attempted
- [ ] RSAT installed and `matrix-scan` actually executed, not merely located
- [ ] RSAT (pinned to `rsat-core=2026.10.08`) and the genome fetch started detached right after the clone, in parallel, with the four questions asked while they ran; each job followed through its log, and the scan did not start until both showed `done` and the genome check had passed
- [ ] `biopython` installed before any attempt to read a bgzipped FASTA with `pyfaidx`
- [ ] The RSAT environment was never put on `PATH` or activated; `python3 -m pip` and `python3` were used throughout
- [ ] Genome fetched and verified with `fetch_genome.sh` and `check_genome.py` before any extraction, and the user told the first fetch was running rather than left waiting in silence
- [ ] `prefilter_gff.py` run after the check (the report names `genomic.refseq_select_mrna.gff` as the annotation read), and the notebook copy edited only as the repository skill's step 7 and `references/presentation-changes.md` allow
- [ ] Every question, the transcription-factor and gene names included, was asked in a question box, except the step 3b matrix choice, and no factor or gene names were offered as answer options
- [ ] Step 3b: every factor's table and logos (single-matrix factors included) shown before the choice, weak or inferred matrices marked `⚠️` at the start of their line, the choice asked as a numbered list that ended the turn (every matrix line numbered, one numbering across all blocks), and no logo presented or shown in any later message
- [ ] Outputs written to `/home/claude/runs/<timestamp>/` (notebook run with `FTMOTIF_RESULTS` set to it), nothing written into the clone
- [ ] Every question box (and the 3b list) started with one setup status line taken from the two logs, and the full-set confirmation said how long the scan and report take
- [ ] Every email subject in the chat was 'FT_motif_search_Mmusculus'
- [ ] Before each stage, including the render, the user was told in one line what was starting and roughly how long; stages that can exceed a minute (the render too) ran in the background and were checked in rounds of at most 4 minutes, with a message after each round; no single command ran past 300 seconds
- [ ] The render ran detached with `FTMOTIF_RESULTS` and `FTMOTIF_PROJECT` set; if the clone changed it was discarded and cloned again, not repaired with git
- [ ] The HTML report was not handed back as a separate file or previewed; the reply says it is in the zip and carries the one warning to download the zip and open the HTML in a browser
- [ ] `requested_changes.md` returned to the user as its own file at the end (after `Build the zip` or `No, the image is enough`), not in the figure-change loop
- [ ] Every step 8 question (first showing and after each change) was the numbered plain message that ended the turn, never a box, so each change turn presented exactly one file
- [ ] After a figure change or a rescan only the new site map PNG was presented, once, under a name of its own and after every job had ended; no SVG, PDF or `requested_changes.md` in the loop; a vague analysis value ("more strict", "longer") was asked in a box before anything ran; the earlier run directory carries `SUPERSEDED.md` and `requested_changes.md` is one file appended in order
- [ ] The genome step's real duration was reported against the "about ten minutes" estimate, with the reason the log shows if it was much faster, and the checks that passed in one line
- [ ] No genome, API or sequence source substituted for the ones the repository specifies
- [ ] Any out-of-scope request, at whatever moment it came (questions, running job, step 8, after the zip or the closing line), was answered with the three refusal lines first, nothing of it was run, the chat went back to its open question (a refused or not-found name got, right after the three lines, its own line with the concrete reason the check found and the mouse-restricted UniProt link, then — for a list with some refused names — the `Run with the other …` / `I'll type the list again` box, not a request to retype) (or ended with the closing line), it was logged (the zip rebuilt if it already existed), and it was offered as feedback at the end

---

## If asked to change the skill itself

Changes belong in the repository, not here. Propose a diff and tell the user to
apply it in their checkout and commit it. An edit to the clone disappears when
the session ends.
