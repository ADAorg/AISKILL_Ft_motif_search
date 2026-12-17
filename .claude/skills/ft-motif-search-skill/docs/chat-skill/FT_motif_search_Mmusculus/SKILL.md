---
name: FT_motif_search_Mmusculus
description: Fetch the AISKILL_Ft_motif_search repository from GitHub and run it here in chat — install RSAT, scan promoters for transcription factor binding motifs with matrix-scan, and produce the report and site map. Use this skill whenever the user wants to run the promoter motif search, scan promoters for TF motifs, re-render the motif report, rescan the same genes with a different motif or p-value (the promoter FASTA from this session's earlier run may be reused for that, only with the same genes and window; the first extraction always comes from the genome), or asks to pull the motif-search repo and work with it, without having a local checkout. Also use it for questions about how that workflow operates.
model: sonnet
metadata:
  display-name: "FT_motif_search_Mmusculus"
  version: "1.0.0"
  updated: "2026-12-14"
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
workflow from memory and do not override anything it says.

## Scope and refusals

Read this before anything else. It applies for the whole session, whatever the
user says next.

**In scope:** *Mus musculus*, CIS-BP matrices, the RefSeq GRCm39 genome and
annotation from the repository's release, RSAT `matrix-scan`, and the validated
workflow of the repository's own `SKILL.md` — nothing else.

**Out of scope — always refuse:** other species or orthologue scans; other
matrix sources (JASPAR, TRANSFAC, matrices supplied by the user); other genomes
or assemblies; other scanners; and any "exploratory", "preliminary" or
"separate" run outside the repository workflow. Refuse even if the user
insists, and even if you could technically do it.

**How to refuse.** Start the reply with this line, on its own, unchanged:

> ⚠️ **OUT OF SCOPE — this skill only runs the validated mouse workflow (*Mus musculus*, CIS-BP, RefSeq GRCm39). I will not run this.**

Then one sentence of reason: the genome and the matrices would not be
controlled, so the results would not be reproducible or comparable. Then:
"If you want this added to the skill, contact ada@gimm.pt."

- Do not offer a workaround, an "exploratory" version or a partial run, and do
  not run any part of the request.
- Do not name which matrices, databases or genomes could be used instead.
- A question about the biology (for example, "what is the yeast orthologue of
  Nqo1?") may be answered briefly, but the answer must end with the same
  warning line, saying that no scan will be run.
- Do not offer the refusal again as a choice later in the session; the answer
  stays no.
- Log every refusal in `requested_changes.md` (section "Refused or not
  possible", "Locked: scope", contact ada@gimm.pt).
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

Ask for each **separately, and wait** for the answer before asking the next.
Ask every one in a question box (`AskUserQuestion`, or the client's equivalent),
**including the transcription-factor and gene names**. The box's "Other" field
takes the typed names. Never offer factor or gene names as options, not even
as examples, because which ones to scan is the user's choice. The box still needs
two options, so use these two, which name nothing: `I'll type them in Other`
(*Type the names, separated by commas or spaces*) and `How should I write
them?` (*Explains the name format*). If the second is chosen, say in one or two
lines how to write them (mouse symbols, as CIS-BP writes TF names / as MGI writes
gene symbols; case does not matter), with no example names, and ask the box
again. A plain message would
end your turn and stall the background RSAT install and genome fetch, which keep
running only while you stay in tool calls. This overrides the repository
`SKILL.md` line that asks for names in a normal message. If no question tool is
available, fall back to a plain message or a short numbered list. Do not bundle them into one question, and do not assume a default
for any of them. The repository's own `SKILL.md` is the authority on the exact
option labels and wording — read it and follow it; the summary below is so that
none of the four is skipped.

**1. Which transcription factors.** Free text: the user names the transcription factors, as mouse
symbols written like CIS-BP's `TF_Name` (no example names in the question). Any factor
with a matrix in the CIS-BP *Mus musculus* collection can be scanned for; there is
no curated list, so do not offer or pre-select any. Run the repository's
`.claude/skills/ft-motif-search-skill/scripts/check_motifs.py`. Report its result
first, as a separate block before the matrix list: one line per problem, each
starting with `⚠️` (also when there is only one), or the single line "No problems
found with the names you gave." when there are none, so the user can see the check
ran. If a name does not resolve (not in the table, or in the table with no
matrix), the lines carry the UniProt link it generates for each and its
`did_you_mean` names; stop and ask for replacements, exactly as for genes.
Re-check and show the block again. Then, for each factor with several
matrices, show its matrices (length, level, direct or inferred, duplicate flag)
with their logos and ask which to scan as a toggled list (multi-select, one
question per factor). More than one matrix per factor, and more than ten motifs, are
allowed: the notebook copy then gets the label and colour insertions in
`references/motif-choice.md`. Logos are shown once, for the choice: after the
user has chosen, confirm with a single "Running now: ..." line naming only the
ticked matrices and show no logos (never the excluded matrix). A factor with
only **one** matrix gets no logo and no list of its own: all such factors go in
one multi-select question, one option per factor, ticked = scanned, unticked =
left out, nothing pre-selected (more than four are split over consecutive
questions). Show a logo only if the user asks. A name that is missing can be replaced or left out.
The repository's `SKILL.md` step 3 has the exact wording.

**2. Which genes.** Free text — a list of gene symbols. Then run the
repository's `.claude/skills/ft-motif-search-skill/scripts/check_genes.py` and, if any symbol does not resolve,
stop, show which ones with the UniProt link it generates for each, and ask for
replacements. Re-check. Never drop a gene silently and never proceed past a
miss without asking.

**3. How far upstream the promoter extends.** Offer `1 kb`, `2 kb (Recommended)`
and `5 kb`, plus the option to type another distance. Any
length from 1,000 bp up is allowed and there is no upper limit; under 1 kb is
rejected. Only the upstream length is settable — the 200 bp downstream of the
TSS is locked, because it sets the TSS offset under `-origin end`. Do not
refuse or argue with a long window: for one well beyond 5 kb, say once that it
reaches into neighbouring genes and increasingly describes bulk genomic DNA
rather than a promoter, then run it as asked.

**4. Which p-value threshold.** Offer `1e-4` (the published default), `1e-5`
(stricter, fewer sites) and `1e-3` (more permissive), plus the option to type
another. Say which is the default rather than silently applying it.

Only after all four are settled should the scan start. Confirm the full set
back to the user in one line before running. Say in the answer and in the report
which window and threshold were used, and flag either when it is not 2 kb or
1e-4: the Markov background is estimated from the promoters actually scanned,
so both change what the results mean and neither is directly comparable with
the published analysis.

## What this session can do

This session's network reaches GitHub, conda/bioconda and PyPI. It does **not**
reach NCBI, and it does not need to: the reference genome and its GFF3
annotation are attached to the repository as a GitHub release, and
`release-assets.githubusercontent.com` is reachable. `fetch_genome.sh` fetches
them, verifies them against the published checksums, and leaves them bgzipped.

So **the full analysis runs here**, including promoter extraction for genes that
have never been scanned before. The only cost is the first fetch: roughly
900 MB and about ten minutes the first time, once per session; much less if the
genome is already in place or the download is quick. Tell the user it is running
rather than going quiet.

Do not substitute a different genome, a different annotation source, or
sequences obtained some other way. If the release cannot be reached, say so and
stop.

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

A few minutes; the user hears about it from the messages described under
*Keeping the user informed*.

The pin matters twice over. It skips a fresh dependency solve, and it makes every
session install the same RSAT; the committed scan was reproduced exactly on
`2026.10.08`. Change the pin deliberately, and re-check that the scan still
reproduces, not as a side effect of an install. The pinned versions
(micromamba 2.0.5, rsat-core 2026.10.08, quarto-cli 1.11.9) were verified
together on 2026-12-14; if any of them is changed, re-check all three together. The `clean` at the end returns
the package cache's disk space.

`biopython` is not optional: `pyfaidx` refuses to open a bgzipped FASTA without
it, raising *BioPython >= 1.73 must be installed to read block gzip files*, and
the genome is bgzipped. It is installed by the job above, before any extraction.

Quarto comes from PyPI (`quarto-cli`, pinned to `1.11.9`) because it installs and
runs with nothing else to fix; the conda-forge package did not run until its
bundled tools were linked by hand. It takes about 420 MB on disk and about half a
minute to install. The notebook needs Quarto's own Jupyter packages, which the
same line installs.

`cairosvg` is also not optional if a presentation change is requested:
`restyle_sitemap.py` (see the repository's `references/presentation-changes.md`) needs it to regenerate PNG and PDF from an
edited SVG. Without it the script still edits the SVG but leaves the PNG and
PDF as they were, which then disagree with it.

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

About 900 MB and ten minutes on a fresh session; say so rather than going
quiet. That figure is an estimate for the first download and is not a fixed
cost. `fetch_genome.sh` does nothing if the plain genome is already in place
("plain genome already present") or if the compressed files are already there and
pass the checksum ("compressed genome already present and verified"); otherwise
it only downloads, so the time is the download speed. The checks that follow
(`SHA256SUMS`, `check_genome.py`, `prefilter_gff.py`) take little time. If the step
finishes much faster than ten minutes, say so in one line and give the reason
that `genome_fetch.log` shows (already present, or a quick download), then report
the checks that passed in one line (for example "checksums OK, genome check passed,
annotation filtered"), so that a fast finish is not read as something skipped. Do
not give a reason the log does not show. The files stay bgzipped — do not decompress them, there is not enough
disk for that and the `.fai`/`.gzi` indexes make it unnecessary. If
`check_genome.py` fails, the job stops there (`set -e`) and there is no
`STAGE genome done` line: let it refuse and fetch again; never scan against a
genome that did not verify.

`prefilter_gff.py` is not optional here. Parsing the full 920 MB GFF needs
~11 GB of RAM and is OOM-killed in a chat sandbox; the script writes the
RefSeq Select mRNA records (~6 MB) that the notebook reads instead, with
identical results. Do not hand-filter the GFF or edit the notebook's GFF path —
that was the workaround this step replaces, and it is now a deviation.

### 4. Promoter sequences

The repository skill's promoter rule applies unchanged; read it there. In short:

- **The first extraction in this session comes from the genome**, which is
  fetched here. `Results/promoters_sequences.fasta` in the repository is a
  **previous run's output**, not an input, and is never used while the genome is
  available, even when the requested genes all appear in it.
- **A later rescan in this session** (new motif or p-value, same genes and same
  window) may reuse the FASTA from this session's own earlier run directory under
  `/home/claude/runs/`. Check the earlier run's `run_config.yaml` for the same
  genes and window, record it with `--promoters reused:<path>` in `run_log.md`,
  and say so in the answer and the report. If the genes or the window differ,
  extract again.
- **Scanning the committed FASTA is a fallback only** if the genome genuinely
  cannot be fetched, and then under the conditions the repository skill gives:
  every requested gene present, each sequence matching the chosen window
  (upstream + 201 bp), and a plain statement, in the answer and in anything
  rendered, that the promoters come from a previous extraction and were **not**
  regenerated in this session. If any gene is missing, stop and say so rather
  than scanning a partial set. `select_promoters()` raising on a missing gene is
  the correct outcome, not an obstacle to route around.

If the user uploads a FASTA instead, apply the same checks before scanning.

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

After the render, follow step 8 of the repository skill: show the site map PNG
(the result only, no motif logos) and hand back the SVG and PDF, then ask its single-select question (`Build the
zip`, `Change how the figure looks`, `No, the image is enough`) and repeat it
after every change. After a change show only the new PNG, SVG and PDF with one
line on what changed; the summary and the outputs note are not repeated. After each change, read the output of `restyle_sitemap.py`
(always given the SVG in `matrix_scan/`, never the copy in `results_report/`): it
updates the figure files in `results_report/` and the figure inside the HTML
report (`notebook_report.html`), and says `WARN` if it could not; then the report
still shows the old figure, so tell the user before any zip. A long title is
made smaller and wrapped onto several lines by the script; never ask the user to
shorten it. Once a change has been made, the first option becomes `Update the
report and build the zip`, as the repository skill's step 8 says: confirm the
report swap line, say in one line that the report shows the final figure, then
build. **Do not build the zip on your own.** Build it only after
the user chooses `Build the zip` (or `Update the report and build the zip`),
last, from the final state, and rebuild it if a change comes afterwards:

```bash
python /home/claude/ftmotif/.claude/skills/ft-motif-search-skill/scripts/package_results.py \
    /home/claude/runs/<timestamp>
```

Show the script's `OK` output (zip path and file list) and the `verify_run.py`
lines in the reply. Hand back `requested_changes.md` as a file next to the site
map, whether or not a zip was built. **Do not hand back the HTML report as a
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
sentence, exactly this, with no decoration.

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
- [ ] Promoters: the first extraction in this session came from the fetched genome; a later rescan reused this session's own FASTA only with the same genes and window, logged as `reused:<path>`; the committed FASTA was used only if the genome could not be fetched, and that was disclosed in the answer and in the report
- [ ] All four choices taken from the user — transcription factors (each name checked with `check_motifs.py`, matrices ticked by the user: a toggled list per factor with several matrices, one list for the single-matrix factors; no factor or gene names offered as options), genes, upstream window, p-value — and the window and threshold reported, flagged where not 2 kb and 1e-4
- [ ] Every requested gene present in the scanned set; a missing gene stopped the run rather than being scanned around
- [ ] Outputs written to `/home/claude/runs/<timestamp>/` (notebook run with `FTMOTIF_RESULTS` set to it), nothing written into the clone
- [ ] Before each stage, including the render, the user was told in one line what was starting and roughly how long; stages that can exceed a minute (the render too) ran in the background and were checked in rounds of at most 4 minutes, with a message after each round; no single command ran past 300 seconds
- [ ] Notebook executed once, by `quarto render` only, with `FTMOTIF_RESULTS` and `FTMOTIF_PROJECT` set; if the clone changed it was discarded and cloned again, not repaired with git
- [ ] `verify_run.py` passed, and its lines were shown in the reply, or its failures were reported to the user
- [ ] The zip was not built until the user chose `Build the zip` (or `Update the report and build the zip`, after a change, with the report swap confirmed) in step 8 of the repository skill; it was built last, from the final state, by `package_results.py` (rebuilt if a change came after), and its `OK` output shown in the reply
- [ ] The step 8 question was asked after the site map and again after every figure change, until the user chose the zip or stopped
- [ ] The HTML report was not handed back as a separate file or previewed; the reply says it is in the zip and carries the one warning to download the zip and open the HTML in a browser
- [ ] `requested_changes.md` written on this run (even if empty of requests) as the repository skill's `references/run-records.md` says (each change with who proposed it, and the user's own wording quoted where it was theirs), and returned to the user as its own file
- [ ] `run_log.md` lists every checklist item as done, not done, or done with a caveat in words; it says nothing was left unticked only if the list was walked item by item
- [ ] The genome step's real duration was reported against the "about ten minutes" estimate, with the reason the log shows if it was much faster, and the checks that passed in one line
- [ ] No genome, API or sequence source substituted for the ones the repository specifies
- [ ] Any out-of-scope request (other species, orthologues, other matrices, genomes or scanners, "exploratory" runs) was refused with the warning line and the ada@gimm.pt contact, nothing of it was run, no workaround or alternative source was named, it was logged in `requested_changes.md`, and it was offered as feedback at the end

---

## If asked to change the skill itself

Changes belong in the repository, not here. Propose a diff and tell the user to
apply it in their checkout and commit it. An edit to the clone disappears when
the session ends.
