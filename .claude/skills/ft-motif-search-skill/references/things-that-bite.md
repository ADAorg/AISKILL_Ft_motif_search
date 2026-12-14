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
