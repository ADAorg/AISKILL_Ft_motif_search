# Genome setup: fetching the genome when it is absent

**Read this when** `check_genome.py` finds the genome absent or incomplete (step 1 of `SKILL.md`). Script paths are from the repository root.

If the genome is absent, first confirm the Python environment can read the
compressed files, so a missing package surfaces before the ~0.9 GB download
rather than at promoter extraction:

```bash
python -c "import pyranges, pyfaidx, Bio, logomaker"   # Bio = biopython, needed for bgzipped FASTA; logomaker draws the motif logos
```

Install whatever is missing (`pip install "pyranges<1" pyfaidx biopython logomaker`),
then fetch it from the repo's GitHub Release:

```bash
bash .claude/skills/ft-motif-search-skill/scripts/fetch_genome.sh <refseq_dir>
```

This works from sandboxes that cannot reach NCBI. It downloads the bgzipped
FASTA with its `.gzi` and `.fai` indexes and the gzipped GFF (~0.9 GB),
verifies them against the release's `SHA256SUMS`, and **leaves them
compressed** — unpacking needs ~3.7 GB, more than a sandbox usually has free.
Do not decompress them yourself: everything downstream reads the `.gz` files
directly (pyfaidx/pyranges for the FASTA and GFF, `check_genes.py` for the
GFF), and a disk that fills mid-unpack leaves a truncated genome behind.
`check_genome.py` recognises this layout and verifies the SHA-256 sums in
place of the uncompressed sizes; use the `fasta` and `gff` paths it prints,
which then point at the `.gz` files. Plain files, where they exist, are
preferred and checked by size as before. If GitHub release downloads
are also blocked, do not improvise a substitute; tell the user to fetch it
from NCBI instead:

```bash
datasets download genome accession GCF_000001635.27 --include genome,gff3
```

Either way, run `check_genome.py` afterwards. The genome is deliberately not
in the repo: GitHub rejects files over 100 MB and these are 2.7 GB and
920 MB. A clone will not have them.
