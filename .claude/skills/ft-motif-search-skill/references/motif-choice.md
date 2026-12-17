# Choosing the transcription factors and matrices (step 3)

**Read this when** you reach step 3 of `SKILL.md`. Script paths are from the repository root.

Any transcription factor with a matrix in the CIS-BP *Mus musculus* collection
can be scanned for. There is no curated list: the user names the factors, the
way they name genes in step 4. Do not suggest a default set, pre-select, or
scan a factor the user did not name — which motifs are scanned is a scientific
choice that belongs to the user.

## 3a. Ask for the factors, check them, and stop

Ask in a plain message:
*"Which transcription factors should I scan for? (mouse symbols as written in
CIS-BP, e.g. Spic, Nfe2l2, Bach1; case does not matter)"*. The examples show the
format only; never offer names as answer options. Then:

```bash
python .claude/skills/ft-motif-search-skill/scripts/check_motifs.py Data/Mus_musculus_*_CISBP --tfs Spic Nfe2l2 Bach1 ...
```

It reads CIS-BP's `TF_Information.txt` (the table the notebook's
`get_motifs_from_FT_name` cell reads), matches names case-insensitively, and
returns the canonical spelling — use that spelling in `FT_to_check`, because the
notebook matches it exactly. For every matrix it reports the length, mean, max
and top-4 information content in bits, the level (Loose / Moderate / Strict, the
notebook's thresholds), `tf_status` (`D` direct evidence, `I` inferred from a
homologous factor), the motif type and source, and whether it duplicates an
earlier matrix of the same factor, forward or reverse complement.

**Report the check as its own block, before anything else.** Right after the
check, and before the matrix list in 3b, send one message that holds only the
result of the name check, as a separate block: one line per problem, each line
starting with `⚠️` and naming the factor and the problem (not in CIS-BP / in
CIS-BP with no matrix, then its UniProt link and any close names). Show the block
even when there is a single problem. When there is no problem, send the single
line *"No problems found with the names you gave."*, so the user can see that the
check ran. Do not fold the problems into the matrix list or into a paragraph.
Send the block again after every re-check of replacement names.

**If any name is missing**, stop, exactly as for genes in step 4. A name is
missing when it is not in the CIS-BP table, or when it is in the table with
**no matrix** (`Motif_ID` is `.`): nothing can be scanned for it, and the
notebook would fail reading it. Report which names, give the UniProt link the
script generates for each (symbols change; the alternative main name is usually
one click away) and any `did_you_mean` names, then ask one single-select
question: `Give replacement names` / `Leave them out and continue`. Replacements
are typed in a plain message and checked again; repeat until every name resolves
or the user leaves the rest out. Never drop a factor silently, and do not borrow
a matrix from another species or database. Log the outcome with
`runconfig.py --log ... --replaced Foo=Bar Baz=dropped` (the same option as for
genes).

## 3b. Choose the matrices, and stop again

Show, for **every** factor, whether it has one matrix or several, what the check
returned: a short table (accession, length, level, `D`/`I`, type and source,
duplicate flag) and the sequence logos, all **before** the first question box,
so the user decides with everything in view. A factor with a single matrix gets
the same table and logo as the others. Make the source a link to its study
(`source_url`, a PubMed page, for example
[Jolma 2013](https://pubmed.ncbi.nlm.nih.gov/23332764/)); CIS-BP itself has no
page that can be linked per factor or matrix. Draw the logos with the same
command plus `--logos runs/<YYYYMMDD_HHMM>/motif_logos` and display the PNGs in
the chat; if the script says it could not draw them (logomaker missing), say so
and carry on with the table, since the report will contain the logos anyway.
Every matrix has its logo, a duplicate included, so the user can compare it
with the matrix it repeats. Point out, without deciding for the user, a matrix
that is a duplicate of another.

**Weak matrices are marked at the start of their line.** `check_motifs.py` gives
three levels (`Loose / permissive`, `Moderate`, `Strict / well-conserved`) and
two evidence values (`D` direct, `I` inferred from a homologous factor). Only
`Strict / well-conserved` with `D` is unmarked. Any other matrix starts its line
with `⚠️` and the word, before anything else, in the table and in the question
option:

| Matrix is | Table row starts with | Option label starts with |
|---|---|---|
| `Loose / permissive` | `⚠️ **Loose / permissive**` | `⚠️ LOOSE` |
| `Moderate` | `⚠️ **Moderate**` | `⚠️ MODERATE` |
| inferred (`I`) | `⚠️ **Inferred**` | `⚠️ INFERRED` |

A matrix that is both gets both words after one sign (`⚠️ **Loose / permissive,
Inferred**`; `⚠️ LOOSE, INFERRED`). The label then goes on as usual, for example
`⚠️ LOOSE · Spic (M01570_3.10)`. Question labels are plain text, so the word is
in capitals there instead of bold. The rest of the row and the description stay
as they are.

Then ask for the matrices as a **toggled list**: multi-select questions in one
`AskUserQuestion` call (or the client's equivalent), nothing pre-selected, one
option per matrix with the accession in the label and length, level, `D`/`I` and
duplicate flag in the description.

- One question per factor that has several matrices, with the factor as the
  header. A factor with more than four matrices is split over consecutive
  questions (`Hnf4a 1/2`, `Hnf4a 2/2`).
- Factors with a single matrix are asked together, in one multi-select question
  headed `One matrix`: *"These factors have one matrix each. Tick the ones to
  scan."* One option per factor, labelled `<factor> (<accession>)`, with length,
  level, `D`/`I` and duplicate flag in the description. Ticked = scanned,
  unticked = left out; nothing is pre-selected. More than four such factors are
  split over consecutive questions (`One matrix 1/2`, `One matrix 2/2`). Their
  tables and logos were shown above, before the box.
- A call holds four questions; ask further calls in a row for more. It is one
  gate: wait for all the answers before going on.
- A factor with nothing ticked is left out; say so in the answer and log it as
  dropped. If no matrix at all is ticked, ask again.
- Without a multi-select tool (and always in the chat skill, which ends the
  turn here), give a numbered list and ask which numbers to scan: every matrix
  line starts with its number, the numbers run on across the factor blocks and
  the `One matrix each` block without restarting, a weak or inferred matrix has
  its `⚠️` and the word in bold right after the number, and the message says
  "Reply with the numbers", never "Tick".

**More than one matrix per factor is allowed.** The notebook labels each motif
with its factor's name, so the copy needs a label edit (below) and the labels
become `<factor>_1`, `<factor>_2`, … in the order `check_motifs.py` lists the
kept matrices; a factor with one kept matrix keeps its plain name. These labels
are what the scan, hits table and site map show, so they are what goes in
`analysis.motifs`, with the accession of each in `analysis.matrices`
(`{Nfe2l2_1: M09222_3.10, Nfe2l2_2: M10174_3.10}`). Tell the user the labels.

**More than ten motifs** (counting each matrix, not each factor): the notebook
palette has ten colours and draws any further motif in grey. Say that once, and
ask a single-select question: `Scan all <N> (extra colours are added)` / `Keep
ten — I will choose`. Colours get harder to tell apart as the number grows;
there is no upper limit. Do not argue with the choice.

**After the choice, show no logos, in any message, until the end of the run.**
The logos belong to the choice and are shown only in 3b, before the question,
where every matrix is still a candidate. Once the user has ticked (after the
last 3b answer, the more-than-ten question included), confirm with one text line
(for example *"Matrices chosen: Nfe2l2_1 (M09222_3.10), Nfe2l2_2 (M10174_3.10),
Bach1 (M10181_3.10)"*) listing only the ticked matrices, and nothing else; the
scan does not run yet (genes, window and p-value come next). Do not display,
attach or present any logo after that, from `motif_logos/` or anywhere else:
not with this line, not with the full-set confirmation before the run, not
with the site map.

## What step 7 writes into the notebook copy

Cell 4: `FT_to_check` (the factors that have at least one ticked matrix).
Cell 7 (`analysis_setup_summary`): `matrices_to_remove` (the accession of every
matrix of those factors that was **not** ticked, duplicates included). Two
insertions in cell 7 are also allowed, and only when needed. Insert each by
replacing the exact line named, and write the code you inserted in
`requested_changes.md` under *Applied*.

**Labels, when any factor keeps more than one matrix.** Insert before the line
`# color dictionary for consistency across plots (npg / Nature Publishing Group palette)`:

```python
# a factor with several kept matrices is labelled _1, _2, ... so the scan, hits table and site map tell them apart
_n = {}
for _tf in MOTIFS.values():
    _n[_tf] = _n.get(_tf, 0) + 1
_seen = {}
for _acc, _tf in list(MOTIFS.items()):
    if _n[_tf] > 1:
        _seen[_tf] = _seen.get(_tf, 0) + 1
        MOTIFS[_acc] = f"{_tf}_{_seen[_tf]}"
```

**Colours, when there are more than ten motifs.** Insert before the line
`# RSAT transfac matrices of the kept motifs (CIS-BP probabilities x100 so that`:

```python
# more motifs than palette colours: give the rest evenly spaced colours instead of grey
_extra = [m for m in MOTIFS.values() if m not in MOTIF_COLORS]
for _m, _c in zip(_extra, plt.cm.turbo(np.linspace(0.05, 0.95, max(len(_extra), 2)))):
    MOTIF_COLORS[_m] = "#%02x%02x%02x" % tuple(int(255 * v) for v in _c[:3])
```

Nothing else in the copy changes. The committed notebook is untouched; making
these two behaviours part of the notebook itself is a maintainer change.
