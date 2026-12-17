---
name: ft-motif-search-skill
description: Scan gene promoters of Mus musculus (GRCm39, CIS-BP matrices) only, for transcription factor binding motifs using RSAT matrix-scan, and produce a Quarto HTML report, a site map figure and a hits table packaged as a zip. Other species are not supported. Use this skill whenever the user wants to search for TF motifs or binding sites in mouse promoters, scan promoters with a PWM or position weight matrix, run matrix-scan, look for the motifs of any CIS-BP mouse transcription factor (for example Spic, Nfe2l2, Bach1) in a gene panel, regenerate or update the promoter motif report, or asks anything about the AISKILL_Ft_motif_search promoter motif workflow — even if they only say "run the motif search", "scan these genes", or hand over a gene list and a repo.
model: sonnet
metadata:
  display-name: "FT Motif Search"
  version: "1.0.0"
  updated: "2026-12-14"
  canonical: ".claude/skills/ft-motif-search-skill/ in the AISKILL_Ft_motif_search repository"
---

# FT Motif Search — promoter scan for transcription factor motifs

Extract promoter sequences for a panel of genes, scan them for transcription
factor motifs with RSAT matrix-scan, and package a report.

> **Never modify the repository.** Treat every tracked file — the notebook,
> the scripts, this skill, the CIS-BP matrices — as read-only input. A run
> writes only to its own output directory and touches nothing else. Do not run
> `git add`, `commit`, `push`, `checkout`, `stash`, `reset` or `clean`, and do
> not edit a tracked file even when asked to fix something: propose the change
> as a diff and let the user apply it. The repository is the record of a
> published method; a run must leave it byte-for-byte unchanged.
>
> In particular, never render the notebook in place. Copy it into the run
> directory first and render the copy, or the stored outputs of the committed
> notebook are destroyed.
>
> The copy in the run directory is not the repository. What may be edited in it
> is set out in step 7 (the five settings) and in
> `references/presentation-changes.md` (the figure).
>
> **This skill lives in the repository.** The copy under
> `.claude/skills/ft-motif-search-skill/` is the only one. Claude Code loads it
> from the repository root, and a sandbox uses it from a fresh clone of the
> GitHub repository, so there is no separate installed copy to keep in sync.

The analysis is driven by a Quarto notebook. This skill parameterises that
notebook, gates it on checks that are easy to skip and expensive to get wrong,
and hands back a zip.

**Paths.** Every script is in `.claude/skills/ft-motif-search-skill/scripts/`
and every command below is written from the repository root; only the
`quarto render` in step 7 runs from the run directory.

**Three things stay visible whatever else is read.** A request for another
organism, orthologues, other matrices, genomes or scanners gets the fixed
refusal of *Scope and refusals* below, at any moment of the run. A locked
setting is never changed or worked around: refuse it with the `runconfig.py`
message (`references/settings-and-locks.md`). And nothing ever touches where a
motif lies in a promoter, or what marker size means
(`references/presentation-changes.md`).

## Scope and refusals

Read this before anything else. **It applies at every moment of the run, in chat
and on a local machine alike, not only to the first message:** in the answer to any question box (names typed in
"Other" included), while setup, a scan or a render is running, after the site
map, after a figure change, after the zip is built, and after the closing line.
There is no point after which the scope is no longer checked.

**In scope:** *Mus musculus*, CIS-BP matrices, the RefSeq GRCm39 genome and
annotation from the repository's release, RSAT `matrix-scan`, and the validated
workflow of this skill — nothing else.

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

If you want this added to the skill, contact ada@gimm.pt with the subject 'ft-motif-search-skill'.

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
- **Then go back to where the run was:** if a question box was open, ask the
  same box again, unchanged, except in this case: **a list of names (genes or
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
- Do not offer the refusal again as a choice later in the run; the answer
  stays no.
- Log every refusal in `requested_changes.md` (section "Refused or not
  possible", "Locked: scope", contact ada@gimm.pt) once the run directory
  exists. If a zip was already built, rebuild it with `package_results.py`
  after logging, so the zip's `requested_changes.md` holds the refusal, and say
  so in one line.
- An out-of-scope request counts as useful feedback: when the end-of-run
  feedback is offered, name this request as the reason (it is one of the
  triggers, with other extra requests, errors and workarounds).

## Two rules that override convenience

**Never reuse a previous result.** Stored notebook outputs, a `Results/`
directory from last week, a cached `.ft` scan — none of it may be presented as
the output of this run. Strip stored outputs before rendering, render with
`--execute`, and write to a timestamped directory. If something cannot be
recomputed, say so plainly instead of serving the old artefact. Rendering a
notebook with `--no-execute` reformats someone else's run; that is exactly what
this rule forbids.

The rule separates inputs from outputs. The genome, the GFF and the CIS-BP
matrices are inputs: read them freely. The scan, the site map, the hits table
and the report are outputs: they must come from this run, always.

A promoter FASTA sits between the two — it is a previous extraction offered as
an input — so it has its own rule:

- **The first extraction in a session always comes from the genome.** The
  committed `Results/promoters_sequences.fasta` is never used when the genome is
  available, even when the requested genes all appear in it and re-extraction
  costs minutes. This is the normal case on a machine with the reference.
- **A later rescan in the same session may reuse this session's own FASTA.** If
  the user asks to rescan the same genes, with the same window, using a new
  motif or p-value, the FASTA from this session's earlier run directory may be
  copied into the new run directory instead of extracting again. Check the
  earlier run's `run_config.yaml` for the same genes and the same window; if
  either differs, extract from the genome. Record it with
  `--promoters reused:<path>` in `run_log.md` (see `references/run-records.md`),
  and say so in the answer and in the report. Only the FASTA is reused: the
  scan, site map, hits table and report are recomputed. Record `reused` only
  when the scan really read that file — the notebook's `extract_sequences` cell
  rewrites `PROMOTER_FASTA` whenever it runs, and if it ran, the promoters were
  re-extracted and the log must say `re-extracted`.
- **Genome unavailable: scanning the committed FASTA is permitted, with
  disclosure.** Say plainly, in the answer and in the report, that the promoters
  come from a previous extraction and were not regenerated in this run. First
  confirm it actually contains every requested gene and that each sequence is
  the expected length (upstream + 201 bp: 2201 bp for the default 2 kb window),
  and that it was extracted with the window the user chose; if any check fails,
  stop and say the promoters must be extracted instead.

**Never run against a partial genome.** A truncated FASTA still produces
promoters — shorter ones, or none for genes on the missing contigs — and the
scan succeeds without complaint. Run `check_genome.py` first and refuse if it
fails.

## Workflow

Follow these in order. Steps 3, 4, 5, 6 and 8 are conversation gates: ask,
stop, and wait for the user's answer before going on. Ask one question at a
time, in this order: transcription factors, genes, promoter length, p-value, then (after
showing the site map) what to do next.

**Ask with an option box whenever the answer is a choice.** Use the client's
multiple-choice question tool (`AskUserQuestion` in Claude Code, or the
equivalent ask-user / input tool in claude.ai). Only fall back to a plain
numbered list in the message if no such tool is available. Transcription factor
names and gene symbols are free text, so ask for those in a normal message.

Steps 1 and 2 need no input; do them first, quietly, reporting only failures.

### 1. Locate the project and verify the genome

Find the RefSeq directory (default `Data/ncbi_dataset_RefSeq_*`) and run:

```bash
python .claude/skills/ft-motif-search-skill/scripts/check_genome.py <refseq_dir> \
    --expect-annotation GCF_000001635.27-RS_2024_02
```

The expected accession, assembly and annotation release are locked values in
`runconfig.py`; take them from there rather than retyping them, so the gate
and the run record can never disagree.

It compares each file against the uncompressed sizes recorded in NCBI's own
`dataset_catalog.json` and reports the annotation release. The JSON it prints
carries `fasta` and `gff` paths — use those downstream rather than guessing.

If the genome is absent, read `references/genome-setup.md` and follow it: it
checks the Python packages first, then fetches the genome from the repo's GitHub
Release with `fetch_genome.sh` (~0.9 GB, left bgzipped; never decompress it), and
says what to tell the user if release downloads are blocked (do not improvise a
substitute). Either way, run `check_genome.py` afterwards. The genome is
deliberately not in the repo: GitHub rejects files over 100 MB.

Once the check passes, build the RefSeq Select annotation, on every machine:

```bash
python .claude/skills/ft-motif-search-skill/scripts/prefilter_gff.py <gff path printed by check_genome.py>
```

It writes `genomic.refseq_select_mrna.gff` (~6 MB) next to it: only the mRNA
lines tagged `RefSeq Select`, which the notebook reads when present (the full
GFF needs ~11 GB of RAM; results are byte-identical). It is part of the method,
not a deviation. Do not hand-filter the GFF or patch the notebook's GFF path
instead — use this script.

### 2. Check RSAT

`motifscan.RSAT()` discovers an environment from `$RSAT_ENV`, `PATH`, or the
usual conda env directories. If none exists:

```bash
conda create -n rsat -c bioconda -c conda-forge rsat-core
```

bioconda ships `rsat-core` for linux-64, linux-aarch64 and osx-64 but **not
osx-arm64**. On Apple Silicon use `CONDA_SUBDIR=osx-64` or a container, and
say so rather than letting the install fail opaquely.

### 3. Ask which transcription factors, check them, then choose the matrices — then stop

Any factor with a matrix in the CIS-BP *Mus musculus* collection can be scanned
for. There is no curated list: the user names the factors, as for genes in
step 4. Never suggest a default set or pre-select; which motifs are scanned is
the user's scientific choice. Read `references/motif-choice.md` and follow it.
In this step and in steps 4 to 6, an answer that asks for another organism,
orthologues, other matrices, genomes or scanners gets the refusal of *Scope and
refusals* first, then the same question again.

- **3a.** Ask for the names in a plain message, then run
  `scripts/check_motifs.py Data/Mus_musculus_*_CISBP --tfs ...`. Report the
  result first, as its own block before the matrix list: one line per problem,
  each starting with `⚠️`, even for a single problem, or the line "No problems
  found with the names you gave." when there is none (`references/motif-choice.md`
  has the wording). A name that is
  not in CIS-BP, or is listed without a matrix, is missing: **stop**, give the
  UniProt link and close names, and offer replacement names or leaving it out.
  Never drop a factor silently.
- **3b.** Every factor, with one matrix or several, gets its table and its
  logos, shown before any question box. Then ask, for each factor with several
  matrices, which to scan as a toggled list (multi-select, one question per
  factor); factors with a single matrix are asked together in one multi-select
  question, one option per factor, ticked = scanned. A matrix whose level is not
  Strict, or whose evidence is inferred (`I`), starts its table row and its box
  option with `⚠️` and the word (the reference gives the wording). Nothing is
  pre-selected. After the last choice, one "Matrices chosen: ..." line and no
  logo again, in any message, to the end of the run. More than one matrix per
  factor, and more than ten motifs, are both allowed; the reference gives the
  two notebook-copy insertions they need.

Step 7 writes the result into the notebook copy; the accessions chosen go in
`analysis.matrices`.

### 4. Ask for the gene symbols, check them, and stop again

Ask in a plain message: *"Which gene symbols should I scan? (mouse symbols, as
MGI writes them, e.g. Hmox1, Gclm, Nqo1; case does not matter)"*. The examples
show the format only; never offer names as answer options. Take the gene
symbols, then:

```bash
python .claude/skills/ft-motif-search-skill/scripts/check_genes.py <genomic.refseq_select_mrna.gff> --genes Spic Nfe2l2 Hmox1 ...
```

This looks only at mRNA lines tagged `RefSeq Select` — the same filter the
analysis uses. Point it at the prefiltered file from step 1 and it answers
instantly; the full GFF gives the same answer, just slower.

**If any symbol is missing**, stop. Report which ones, give the UniProt link
the script generates for each (symbols change; the alternative name is usually
one click away), and ask one single-select box, the same as for a missing
factor: `Give replacement names` / `Leave them out and continue`. Never ask
for the list again in a plain message. Re-check the new names. Repeat until
the user is satisfied, then proceed with the genes that resolved — never drop a
missing gene silently, and never proceed without asking.

If a symbol has more than one RefSeq Select transcript, mention it and keep all
of them. That matches the established analysis; the point is that the promoter
count is explained rather than surprising.

### 5. Ask for the promoter length (option box) — then stop

One single-select question: *"How far upstream of the TSS should the promoter
region extend?"*, with these options, in this order:

| Option label | Description to show | `promoter_upstream_bp` |
|---|---|---|
| `1 kb` | 1,000 bp upstream + 200 bp downstream (1,201 bp) | 1000 |
| `2 kb (Recommended)` | 2,000 bp upstream + 200 bp downstream (2,201 bp) — the default window for this analysis | 2000 |
| `5 kb` | 5,000 bp upstream + 200 bp downstream (5,201 bp) | 5000 |

The user can type any other length through "Other" — a whole number of bp,
at least 1,000, with no upper limit; accept "3 kb" as 3000; anything under
1 kb is rejected. Set it as
`analysis.promoter_upstream_bp` through `runconfig.py` and relay its error if
rejected, then ask again. Do not refuse or second-guess a long window; for one
much longer than 5 kb, mention once that it will reach into neighbouring genes
and intergenic sequence, then run it as asked.

Only the upstream length is settable. The 200 bp downstream is locked: with
`-origin end` the TSS sits at `-(downstream + 1)`, so keeping downstream fixed
is what lets the upstream length change without shifting any coordinate. If
the user asks to change the downstream length, it is a locked setting (see
`references/settings-and-locks.md`).

Say in the answer and the report which window was used, and flag it if it is
not 2 kb: the Markov background is estimated from the scanned promoters, so a
different window changes the background as well as the search space, and the
results are not directly comparable with the default 2 kb analysis.

### 6. Ask for the p-value (option box) — then stop

One single-select question: *"Which p-value threshold should matrix-scan
use?"*, with these options, in this order:

| Option label | Description to show |
|---|---|
| `1e-4 (Recommended)` | Published method default |
| `1e-3` | More permissive: more sites, more false positives |
| `1e-5` | Stricter: fewer, higher-confidence sites |

The user can type any other value through "Other". The p-value is settable,
but it must be a number in (0, 0.1]; set it through `runconfig.py` and relay
its error if the value is rejected, then ask again. Say in the answer and the
report which threshold was used, and flag it if it is not 1e-4, since results
at another threshold are not directly comparable with the published analysis.

### 7. Run

Create a run directory **outside the repository's tracked files** and write
everything there:

```
runs/<YYYYMMDD_HHMM>/
├── notebook.ipynb                 # a COPY, outputs stripped, rendered here
├── notebook_report.html           # the rendered report
├── promoters_sequences.fasta
├── motif_logos/                   # PNG logos shown in step 3b (not part of the zip contract)
├── motifs_coordinates_<name>.csv  # hits table (has a Motif_Name column)
├── matrix_scan/
│   ├── scanmotif_<name>.ft        # raw RSAT output, ';' header intact
│   └── sitemap_<name>.{svg,png,pdf}
├── results_report/                # the notebook's copies; package_results.py dedupes
├── my_settings.yaml               # what the user chose (shareable)
├── run_config.yaml                # settable + locked values
├── run_log.md                     # what was run, changes from defaults, unticked items
├── requested_changes.md           # everything asked beyond the four questions
└── results_<YYYYMMDD_HHMM>.zip    # built by package_results.py only (step 9)
```

These names are what the notebook writes when `FTMOTIF_RESULTS` is set, and
they are the names `package_results.py` requires. Do not rename them.

**Always run the notebook copy with `FTMOTIF_RESULTS` set to the run
directory.** Without it the notebook writes to the repository's `Results/`,
which both modifies tracked files and leaves the run directory without the
files the zip needs.

Use `runs/` at the repository root with `runs/` in `.gitignore`, or a path
outside the repository entirely. The timestamp makes "never reuse a previous
result" checkable: runs never collide and last week's output cannot pass as today's.

Extract promoters into the run directory under the promoter rule above. The
notebook extracts with the window chosen in step 5 (`promoter_upstream_bp`
upstream, 200 bp downstream of the TSS) and scans with the p-value chosen in
step 6; the other scan parameters are fixed by the published method: order-1
Markov background estimated from the input promoters, pseudo-count 1,
background pseudo-frequency 0.01, both strands, `-origin end`. Report progress
at each stage — silence reads as a hang. Check that the rendered report's
summary says the annotation was read from `genomic.refseq_select_mrna.gff`; if
it names `genomic.gff`, step 1's prefilter was skipped (the result is the same,
but the full parse needs ~11 GB of RAM).

#### Set up the notebook copy

Copy the notebook into the run directory as `notebook.ipynb` with its stored
outputs stripped, and set the user's answers in the copy, **exactly as
`references/notebook-copy.md` says** (read it now: the copy command, which cell
holds each variable, and the committed values that must always be replaced).
**Only five variables may be edited in the copy** (`FT_to_check`,
`NETWORK_GENES`, `PROMOTER_UPSTREAM_BP`, `PVAL`, `matrices_to_remove`), plus the
two cell 7 insertions in `references/motif-choice.md` when needed and figure
edits under `references/presentation-changes.md`. Do not run the matrix scan
from Python yourself: the render below does the whole analysis.

#### Render

**Execute the notebook copy with `quarto render`, once, and with nothing
else.** `FTMOTIF_PROJECT` is the repository root; the notebook needs it when the
run directory is outside the clone, or it falls back to a path on the
maintainer's server.

```bash
cd runs/<YYYYMMDD_HHMM>
FTMOTIF_RESULTS="$PWD" FTMOTIF_PROJECT="<repository root>" QUARTO_PYTHON="$(command -v python3)" \
    quarto render notebook.ipynb --to html --execute --output notebook_report.html
```

Never execute the copy with nbclient, papermill or `jupyter nbconvert
--execute`. The notebook's last cell (`render_report`) is marked `eval: false`,
which only Quarto honours; any other executor runs it. That cell finds the
notebook by its long file name, and the copy is called `notebook.ipynb`, so it
resolves the **committed** notebook and renders that: it re-runs the default
panel (37 genes, 5 kb) over the run's outputs and modifies a tracked file. This
happened in a test run. One `quarto render` also runs the analysis once;
executing first and rendering afterwards runs it twice.

After the render, run `grep -c 'cdn.jsdelivr.net' runs/<YYYYMMDD_HHMM>/notebook_report.html`
(the report this render wrote; `results_report/` holds no report).
If it finds links, say once, in the closing message, what `references/things-that-bite.md`
says to say (two helper scripts not embedded; the tables should still work);
do not edit the report or render again. If it finds none, say nothing.

#### Settings and run records

Read `references/settings-and-locks.md` for what is settable or locked and for
saving `my_settings.yaml` and `run_config.yaml` (required by `verify_run.py` and
`package_results.py`, so write it before step 9), and `references/run-records.md`
for `run_log.md` and `requested_changes.md`, written on every run.

### 8. Show the site map, then ask what next (option box) — then stop

Return the site map image (the PNG) to the user, displayed in the chat, with
a short summary underneath: motifs scanned, number of promoters, number of
sites per motif, the promoter window, the p-value, and any genes with no
site. Present **only the PNG**: do not hand back the SVG and PDF here. They
come in the zip, or together at the end if the user chooses `No, the image is
enough`, so an SVG or PDF handed back early can never be mistaken for the final
figure after a change. The final message shows only the result: the site
map and the summary. Do not show the motif logos again (not the files in
`motif_logos/`, not the logo figures in the rendered report or the notebook
output); they were shown once, in step 3b, for the choice. From `matrix_scan/` hand
back only the `sitemap_*` files, never the notebook's `motif_logo_*.svg`.

Between the summary and the question, add this note, in these words and no
others, headed **Things to know about the outputs**:

- *Hits table:* one row per site, with the motif name (`Motif_Name`), its
  sequence, position in the promoter, distance to the TSS, genomic coordinates and
  p-value.
- *File names:* the notebook gives every output file the same fixed label, whatever
  factors and genes you chose; the contents are those of this run.

Do not name the label, and do not add other notes.

Then ask one single-select question: *"What would you like to do next?"*
The question text always ends with the fixed feedback line, as one plain
sentence after the question: *"What would you like to do next? Any suggestions
or problems? Send them to ada@gimm.pt with the subject 'ft-motif-search-skill'."*
This applies to every showing of the box: the first one and the one asked again
after each figure change (where one line on what changed may come before the
question).

| Option label | Description to show |
|---|---|
| `Build the zip` | Package the HTML report with the site map, hits table, raw scan output and run record |
| `Change how the figure looks` | Colours, marker shapes, text, title, lanes, size or layout; I will show the result and ask again |
| `No, the image is enough` | Stop here; the run files stay in the run directory |

A request typed instead of an option, or made after a figure change, the zip or
the closing line, that asks for another organism, orthologues, other matrices,
genomes or scanners (for example "the same analysis in <another organism>")
gets the
refusal of *Scope and refusals* first; then this question is asked again, or,
if the run had ended, the reply ends with the closing line.

If the user chooses **Change how the figure looks**, ask what they want
changed, apply it as `references/presentation-changes.md` says
(`restyle_sitemap.py`, or an edit of the notebook copy followed by another
`quarto render`), show the new PNG only (*Showing the map after a change*,
below), with one line on what changed (not the summary or the *Things to know
about the outputs* note again: they were shown with the first site map), and
ask this same question again. Repeat until the user picks one of the other two options. Log
every change in `requested_changes.md`, and write `run_log.md` again from the
final state.

Once at least one change has been made, the first option of the repeated
question becomes `Update the report and build the zip` (description: *The HTML
report gets the final figure, and the zip holds every file in its final state*).
Choosing it is the same as `Build the zip`, with one check first: the last
`restyle_sitemap.py` output must contain the line `swapped the site map embedded
in notebook_report.html`. Then say in one line that the report now shows the
final figure, and build the zip (step 9). Pass the SVG in `matrix_scan/` to
`restyle_sitemap.py`, never the copy in `results_report/` (the script refuses it).

After every change, read `restyle_sitemap.py`'s output: it updates the figure
files in `results_report/` and the figure inside the HTML report
(`notebook_report.html` in the run directory). On a `WARN` (or
`--no-sync-report`, or no cairosvg) the report still shows the old figure: tell
the user, and build no zip until they decide. After a notebook-copy edit and
`quarto render`, the report is rebuilt with the figure. A long title never needs
shortening: the script makes it smaller and wraps it onto several lines.

The zip is built **last, from the final state**. Never build it before the user
has chosen it, and never build one while a change is still pending. If a change
comes after a zip already exists, rebuild the zip: `package_results.py` writes
the same name and overwrites it, so no stale copy is left.

#### Showing the map after a change or a rescan

Show **only the new site map PNG, once**, and only after everything is written:
`restyle_sitemap.py` has printed `OK` (it writes every file before printing it;
never run it in the background) and, for a rescan or a notebook-copy edit, the
render has ended (`STAGE render exit 0`). Do not attach the SVG, the PDF or
`requested_changes.md` in this loop: they are in the zip.

In the claude.ai chat the step 8 question must end the turn (a numbered plain
message, not a box): the chat client shows every file presented in a turn under
the newest message of that turn, and a box keeps the turn open, so the first
map's PNG, SVG and PDF came back next to each new map. The chat skill gives the
exact message. In Claude Code the step 8 question stays a box.

The notebook gives every run the same file names, and `restyle_sitemap.py`
rewrites the PNG in place under the same name. Show a copy with a name of its
own, kept outside the run directory (so `package_results.py` never sees it and
the zip keeps the standard names), and show that one:

```bash
mkdir -p runs/shown
cp runs/<YYYYMMDD_HHMM>/matrix_scan/sitemap_*.png runs/shown/sitemap_<YYYYMMDD_HHMM>_v<n>.png
```

`<n>` counts the maps shown in this chat (1, 2, 3, …). Say the run folder the
map comes from. If the user chooses `No, the image is enough` (with or
without changes), hand back the final SVG, PDF and `requested_changes.md` of the
current run once, in one go, as the last thing shown; with `Build the zip` they
are in the zip.

#### A step 8 request that changes the analysis (rescan)

Anything typed in step 8 that changes the p-value, the promoter window, the
factors or matrices, or the genes is **not a figure change**: it needs a new
scan. Split the request. The analysis part is a rescan; the presentation part
(colours, shapes, title) is applied afterwards to the new figure, as
`references/presentation-changes.md` says. Both are logged.

1. **A vague value is asked before anything runs.** "More strict", "less
   strict", "bigger", "longer", "shorter", "wider" give no number. Do not
   choose one. Ask for the exact value in a box (`AskUserQuestion`), with the
   values allowed by step 5 or 6 in the direction asked, the next step in that
   direction marked `(Recommended)`, and `Other` for a number of the user's own
   (p-value in (0, 0.1]; window a whole number of bp, at least 1,000). For
   "more strict" than 1e-4 that is `1e-5 (Recommended)`, `1e-6`; for "longer"
   than 2 kb, `5 kb (Recommended)`, `10 kb`. Ask only for the vague values; a
   value given as a number ("5 kb", "1e-5") is not asked again. Run nothing,
   start no job and write no file until the user answers.
2. **A rescan is a new run.** Steps 5 to 7 again with the new values, in a new
   timestamped run directory. The promoter rule applies: the FASTA of the
   earlier run may be reused only if the genes **and** the window are the same
   (a new p-value or motif alone); a new window or new genes means extraction
   from the genome. Log it with `--promoters reused:<path>` or `re-extracted`
   and say which in the one line on what changed. Keep the comparability
   warning of steps 5 and 6 (a window or threshold other than 2 kb / 1e-4
   is not comparable with the published analysis).
3. **One current set of outputs.** Nothing is deleted. In the earlier run
   directory write `SUPERSEDED.md` ("Replaced by `runs/<new>` on <date>: <what
   changed>"); from then on only the new run is shown, zipped or handed back,
   and a zip already built from the earlier run stays as it was. Copy the
   earlier `requested_changes.md` into the new run directory **before** the new
   run's records are written, so it stays one file with every change appended
   in order: first a "Rescan" entry (the user's words quoted, who proposed it,
   old → new values, the earlier run folder, promoters re-extracted or reused),
   then the presentation entries `restyle_sitemap.py --log` appends.
4. Then show the map as *Showing the map after a change or a rescan* says, and
   ask the step 8 question again, whose first option is
   `Update the report and build the zip`.

### 9. Package (only if the user chose "Build the zip" or "Update the report and build the zip")

The report was built in step 7 by the same `quarto render`; do not render again.
Build the zip with `package_results.py`:

```bash
python .claude/skills/ft-motif-search-skill/scripts/package_results.py runs/<YYYYMMDD_HHMM>
```

Before it zips anything, `package_results.py` runs `verify_run.py`, which
compares what the run produced with what the run's own `run_config.yaml` says
was asked for (the genes, the window, the p-value, the motifs) and checks the
repository was left unchanged. A failure there means the run is wrong even
though every file is present: do not zip it anyway. Show its lines in the reply.

**Build the zip only with `package_results.py`.** It holds the contract — the
list of files every zip must contain — as code, and refuses to build a zip
that is missing any of them, naming what is absent. If it refuses, produce the
missing files and run it again. Never assemble a zip by hand, never zip a
directory yourself, and never describe a partial zip as complete. The
notebook does not package; any zip it left in `Results/` is not the
deliverable.

`--allow-missing <pattern>` exists for a file that legitimately cannot be
produced in this run. Use it only after telling the user which file and why;
the script prints every waived file, and that output goes in the reply.

Show the user the script's `OK` output — the zip path and the file list — so
they can see what the zip holds. The raw `.ft` file keeps its `;` header: that
header is the authoritative record of the background model and pseudo-counts,
and `pd.read_csv(..., comment=";")` discards it.

If the user chose "No, the image is enough", do not package. The report stays
in the run directory with the other files; tell them where it is, and that they
can ask for the zip later from the same run.

**Last line of the chat, in every case** (zip built or not): *"Any suggestions or
problems? Send them to ada@gimm.pt with the subject 'ft-motif-search-skill'."*
One sentence, exactly this, with no decoration. It appears once in any one
message: if the chat ends on a step 8 box, the line in the box text is the last
line and is not repeated below it.

## Things that will bite

Read `references/things-that-bite.md` when RSAT fails or behaves oddly, a gene
count looks wrong, or coordinates look shifted (`-bginput` is broken, matrix-scan
can fail while exiting 0, gene matching is exact, `-origin end` couples to
`TSS_OFFSET`). Two rules stay here:

- **Never put the RSAT environment on `PATH`**, and never `micromamba activate
  rsat`; use `RSAT_ENV`. It ships its own `python3` that silently shadows the
  system one. Call `python3 -m pip` and `python3 …`, not bare `pip` or `python`.
- **If the repository changed during a run, do not repair it with git.**
  `checkout`, `restore`, `reset`, `stash` and `clean` are forbidden. In a sandbox
  the clone is disposable: discard it, clone again, redo the run. On a user's
  machine, tell them which tracked files changed and let them restore them.

## Files

Scripts, in `.claude/skills/ft-motif-search-skill/scripts/`: `fetch_genome.sh`,
`check_genome.py`, `check_genes.py`, `check_motifs.py`, `prefilter_gff.py`, `motifscan.py`,
`runconfig.py` (settable vs locked; writes `run_config.yaml` and `run_log.md`),
`restyle_sitemap.py` (presentation-only edits to the site map SVG; never touches
a position), `package_results.py` (the results contract; builds the zip or
refuses and names what is missing) and `verify_run.py` (runs inside
`package_results.py`).

References, in `.claude/skills/ft-motif-search-skill/references/`: `settings-and-locks.md`,
`presentation-changes.md`, `run-records.md`, `genome-setup.md`,
`motif-choice.md`, `notebook-copy.md` and `things-that-bite.md`, each opened from the step that names it.

## Checklist before finishing

Walk this before reporting back. It is an instruction, not documentation: check
each item against what actually happened in this session. Items that only
repeat a rule stated above are not listed; the rules still bind.

**Any item that cannot be ticked must be reported to the user**, naming which
one and why. An unticked box nobody is told about is the failure this checklist
exists to prevent — silence reads as success.

This skill owns the analysis. When it is run through `FT_motif_search_Mmusculus`,
that skill's checklist covers the clone and the environment; walk both.

- [ ] `check_genome.py` passed before anything was extracted or scanned — or, if no genome was available, that was said before the run started
- [ ] `prefilter_gff.py` run after the genome check, and the report's summary names `genomic.refseq_select_mrna.gff` as the annotation read
- [ ] Transcription factors, matrices, genes, promoter length and p-value each came from the user (steps 3–6) and those exact values reached the notebook copy; every factor or gene miss was resolved by the user — replaced or dropped explicitly, never silently skipped; the matrices were ticked by the user after seeing every factor's table and logos (a toggled list per factor with several matrices, one list for the single-matrix factors; weak levels and inferred evidence marked `⚠️`), no logo shown after the choice, labels are unique, and the accessions chosen are in `my_settings.yaml`
- [ ] Promoters handled by the promoter rule: **first extraction** from the genome, committed FASTA ignored; **same-session rescan** reused only with the same genes and window and logged as `reused:<path>`; **genome unavailable** → committed FASTA checked and its reuse disclosed in the answer and in the report
- [ ] Notebook copied into the run directory with stored outputs stripped, only the five variables edited (plus the cell 7 insertions and figure edits, each under its own rules), executed once by `quarto render` with `FTMOTIF_RESULTS` set and the RSAT environment never on `PATH`; the committed notebook was never rendered in place
- [ ] No locked setting changed or worked around; any request for one was refused with the `runconfig.py` message
- [ ] Any out-of-scope request (other species, orthologues, other matrices, genomes or scanners, "exploratory" runs) was refused at whatever moment it came with the three refusal lines first (warning, reason, ada@gimm.pt with the subject 'ft-motif-search-skill'), nothing of it was run, the run went back to its open question (a refused or not-found name got, right after the three lines, its own line with the concrete reason the check found and the mouse-restricted UniProt link, then — for a list with some refused names — the `Run with the other …` / `I'll type the list again` box, not a request to retype) (or ended with the closing line), no workaround or alternative source was named, and it was logged in `requested_changes.md` (the zip rebuilt if it already existed)
- [ ] Any visual change stayed within `references/presentation-changes.md`: no site position changed, the size-to-significance mapping intact, and for a notebook-copy edit the new cell's actual code (not a description) is in `requested_changes.md`
- [ ] All outputs written to `runs/<YYYYMMDD_HHMM>/` (or a path outside the repository); `git status` shows the repository unchanged
- [ ] `my_settings.yaml`, `run_config.yaml`, `run_log.md` and `requested_changes.md` written (the last two on every run, `run_log.md` by `runconfig.py --log` with the true promoter source, genome check result, gene replacements and every item from this list that is not done or done with a caveat, the caveat in words, passed as `--checklist <file>` as `references/run-records.md` says, never "none unticked" unless checked item by item), and the user told where the settings files are
- [ ] A step 8 request that changes the analysis was treated as a rescan: a vague value ("more strict", "longer") was asked in a box with the allowed values and a recommended one before anything ran; a new window or new genes meant re-extraction (reuse only for the same genes and window); the earlier run directory holds `SUPERSEDED.md`; `requested_changes.md` is one file carried forward and appended in order; after the change only the new PNG was shown, once, under a name of its own, with no SVG, PDF or `requested_changes.md` in the loop
- [ ] Site map PNG shown in the chat with its summary, alone (the SVG and PDF only in the zip, or together at the end after `No, the image is enough`), before any packaging; the step 8 question asked after every change until the user chose to build the zip or stop
- [ ] Zip built last, from the final state, only after the user chose "Build the zip" (or "Update the report and build the zip" after a change, with the report swap confirmed), only by `package_results.py` (rebuilt if a change came after), `verify_run.py` passed or its failures were reported, and the `OK` output (zip path and file list, plus any waived file) shown in the reply
