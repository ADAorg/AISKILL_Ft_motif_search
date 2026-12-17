# Settings: what the user may change

**Read this when** the user asks for anything beyond the four answers, asks for
something that might touch the method, or when you save `my_settings.yaml` and
`run_config.yaml`. Script paths are from the repository root; the scripts are in
`.claude/skills/ft-motif-search-skill/scripts/`.

`runconfig.py` holds the boundary. **Do not implement it by judgement — load the
config through that module and let it decide**, so the same answer comes back
every time.

Settable: which transcription factors (and which of their matrices), which genes, the p-value, the upstream
promoter length, and everything about the figures (motif colours, width, row
height, dpi, output formats, title, sort order, font size, legend) and the zip
contents.

Locked: the reference genome (species, accession, assembly, annotation
release), background model and Markov order, pseudo-counts, strand handling,
coordinate origin, downstream promoter length, transcript filter, matrix
scaling, gene matching. These define the method — altering one produces results
that look valid but are not comparable with previous runs or the published
analysis.

If a user asks for a locked change, do not do it and do not work around it by
editing the scripts. Explain which setting it is and why it is fixed, then
point them at **ada@gimm.pt** to discuss it. `runconfig.py` raises
with that message already; relay it rather than inventing your own.

**Exception — scope first.** A request that would need any organism other
than *Mus musculus* (whichever organism, however it is asked), orthologues,
another genome or assembly, other matrices or another scanner is not handled here: it
gets the fixed refusal of *Scope and refusals* in `SKILL.md` (warning line,
reason, ada@gimm.pt), at whatever moment of the run it comes.

Requests that sound like analysis but are actually presentation — "make the
Spic markers bigger", "sort the promoters alphabetically", "I want it as a
PDF" — are all allowed. When unsure which side something falls on, check
whether it would change the sites reported. If it would, it is locked. For the
presentation boundary itself, read `presentation-changes.md`.

## Saving what the user chose

Save what the user chose so they can reuse and share it:

```bash
python .claude/skills/ft-motif-search-skill/scripts/runconfig.py --init my_settings.yaml   # starter file
python .claude/skills/ft-motif-search-skill/scripts/runconfig.py --check my_settings.yaml  # validate
```

Write their settings to `my_settings.yaml` in the run directory and tell them
it is there. That file contains only the settable part, so handing it to a
colleague reproduces their run without carrying hidden method differences.
Every run also writes `run_config.yaml` with the settable **and** locked
values together, so the report always records the parameters that produced it.
Nothing writes it on its own — call `runconfig.py` explicitly:

```bash
python .claude/skills/ft-motif-search-skill/scripts/runconfig.py \
    --write-config runs/<YYYYMMDD_HHMM> \
    --settings runs/<YYYYMMDD_HHMM>/my_settings.yaml
```

`verify_run.py` and `package_results.py` both require `run_config.yaml`; skip
this call and the run cannot be packaged.
