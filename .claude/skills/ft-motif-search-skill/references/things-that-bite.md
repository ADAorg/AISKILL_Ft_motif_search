# Things that will bite

**Read this when** matrix-scan or RSAT fails or behaves oddly, when a gene count looks wrong, when coordinates look shifted, or when the repository changed during a run. Nothing here is optional background: each item is a failure that happened.

**`-bginput` is broken.** matrix-scan's built-in background estimation fails
with "the sum must be strictly positive" and then divides by zero in
`RSAT/matrix.pm`. Confirmed in bioconda rsat-core 2025.04.04 and still present
in 2026.10.08 — permanent, not a patch awaiting a fix. `motifscan.py` estimates
the background with `oligo-analysis` and passes it via `-bgfile`: same
estimator, same sequences, made explicit.

**matrix-scan can fail while exiting 0**, printing `Error` to stdout. Checking
the return code alone is not enough; `RSAT.__call__` greps for it. Do not
simplify that away.

**The report may link to `cdn.jsdelivr.net` when rendered in a sandbox.** Quarto adds
`requirejs` and `jquery` to any report with a `text/html` output (every ITables
table) and embeds them when it can reach the CDN; a sandbox that blocks it (HTTP
403) leaves two `<script src="https://cdn.jsdelivr.net/…">` links. The ITables
code itself is embedded and does not use them, so the tables should still work;
say so once and do not edit the report. Wording: *"Two helper scripts (requirejs, jquery) could not be embedded in the report because the sandbox cannot reach cdn.jsdelivr.net. The tables carry their own code, so the report should still work; if a table shows empty when you open it, open the report with internet access."* This is not the "Failed to fetch
dynamically imported module" error of the in-Claude viewer.

**There is no `matrix-scan` on PATH.** rsat-core dispatches through a single
`rsat` entry point. The `matrix-scan-quick` binary that *is* on PATH is a
different program. The env's `bin` must lead `PATH` or the Perl shebang picks
the system interpreter and the tool dies on missing modules.

**Gene matching is exact, deliberately.** The original notebook selected
promoters with `any(g.lower() in header.lower() for g in genes)`, which is safe
only because an earlier exact filter had already narrowed the FASTA to the
requested panel. Given an arbitrary gene list it would pull `Cat1` in alongside
`Cat` with nothing in the output to reveal it. `select_promoters()` matches the
gene field exactly and raises on any requested gene that finds no promoter.

**`-origin end` couples to `TSS_OFFSET`.** Positions are negative from the
sequence end, so the TSS sits at `-(downstream_bp + 1)`. Changing the
downstream length without changing the offset silently shifts every reported
coordinate; that is why downstream is locked. The upstream length is free to
change: it only moves where the sequence starts, not where the TSS sits.

**Choosing the transcription factors — what the notebook does not guard.**
The notebook looks `FT_to_check` up with an exact `isin` on CIS-BP's `TF_Name`,
which is why `check_motifs.py` returns the canonical spelling. It does not
catch these, so the skill handles them first: a name absent from the table is
reported only if *no* name resolves (and that message names an undefined
variable); a `TF_Name` whose `Motif_ID` is `.` (491 rows) has no matrix and
would fail reading `..txt`, so it is treated as not found and the user may
leave it out; two matrices kept for one factor get the same label, so the scan,
hits table and site map cannot tell them apart, hence the `_1`, `_2` label
insertion in the notebook copy; colours come from a ten-colour palette in order,
so an eleventh motif is drawn grey, hence the colour insertion. Both insertions
are in `references/motif-choice.md`. The RSAT matrix file is always called
`motif_matrices_SpiC_Nfe2l2_Bach1.tf` whatever was scanned; the name is cosmetic
and the contents are right. A matrix the notebook flags as a duplicate is
skipped in the logo cell only; it stays in the scan unless it is in
`matrices_to_remove`, which is why step 3b puts every unticked matrix there.

**Never put the RSAT environment on `PATH`.** It ships its own `python3`, which
has none of the packages installed into the system Python (`pyfaidx`,
`biopython`, `pyranges`, the Jupyter stack Quarto needs) and silently shadows
it. Do not `micromamba activate rsat`; use `RSAT_ENV`. `motifscan.RSAT` and the
notebook build a private `PATH` for the RSAT subprocesses only. Call
`python3 -m pip` and `python3 …`, not bare `pip` or `python`.

**If the repository changed during a run, do not repair it with git.**
`checkout`, `restore`, `reset`, `stash` and `clean` are forbidden. In a sandbox
the clone is disposable: discard it, clone again, and redo the run. On a user's
machine, tell them which tracked files changed and let them restore them.
