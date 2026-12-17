# Setting up the notebook copy (step 7)

**Read this when** you reach step 7 of `SKILL.md`, before copying or editing the notebook. Script paths are from the repository root.

Copy the notebook into the run directory as `notebook.ipynb` and strip its
stored outputs, in one command from the repository root (it needs nothing
beyond Python, and it does not run any cell):

```bash
mkdir -p runs/<YYYYMMDD_HHMM>
python3 -I -c '
import json, sys
nb = json.load(open(sys.argv[1]))
for c in nb["cells"]:
    if c["cell_type"] == "code":
        c["outputs"], c["execution_count"] = [], None
json.dump(nb, open(sys.argv[2], "w"), indent=1, ensure_ascii=False)
' Notebooks/PromoterExtraction_motiffinding_rsatconda.ipynb runs/<YYYYMMDD_HHMM>/notebook.ipynb
```

Then edit the copy, only in the cell named below, to carry the user's answers:

| User's answer | Variable | Cell |
|---|---|---|
| Transcription factors (step 3a) | `FT_to_check`, a list of CIS-BP `TF_Name` strings | 4 (label `gene_subset`) |
| Genes (step 4) | `NETWORK_GENES` | 4 (label `gene_subset`) |
| Promoter length (step 5) | `PROMOTER_UPSTREAM_BP` | 4 (label `gene_subset`) |
| p-value (step 6) | `PVAL` | 4 (label `gene_subset`) |
| Matrices not chosen (step 3b) | `matrices_to_remove`, a list of accessions | 7 (label `analysis_setup_summary`) |

Cells are counted from 0 in the notebook's JSON (`genes` in the same cell follows
`NETWORK_GENES`). Notes on the table:

- `PROMOTER_UPSTREAM_BP` is committed as 5000, not the recommended 2000: always
  set it to the user's answer.
- `FT_to_check` is committed as `["Spic", "Nfe2l2", "Bach1"]`: always replace it
  with the factors from step 3, in the canonical spelling `check_motifs.py`
  returned. Cell 5 turns it into `MOTIFS_to_check` (every CIS-BP matrix of them).
- `matrices_to_remove` is committed as `['M01570_3.10', 'M10174_3.10']`, the
  choice made for the original panel: always replace it with the accessions not
  ticked in step 3b, or `[]`. Cell 7 drops them; colours and the RSAT matrix file
  follow from what is left. Leave the commented-out `#MOTIFS` block alone.

**Only these five variables may be edited in the copy** (plus the two cell 7 insertions in `references/motif-choice.md`, when needed). Do not touch
`PROMOTER_DOWNSTREAM_BP`, `MARKOV_ORDER`, `TSS_OFFSET`, the scan parameters or
any other cell. Figure edits are the one exception, and have their own rules in
`references/presentation-changes.md`. Do not run the matrix scan from Python
yourself: the render in step 7 of `SKILL.md` does the whole analysis, from promoter extraction to
the hits table.
