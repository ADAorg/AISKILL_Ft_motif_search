#!/usr/bin/env python3
"""Check which requested transcription factors have a CIS-BP matrix, and describe the matrices.

Run this BEFORE the scan, the same way check_genes.py is run for gene symbols. The
notebook looks a TF name up in the CIS-BP `TF_Information.txt` and, if the name is
not there, either fails late or reports it only when *nothing* was found. This
script answers the gate question up front: which names resolve, which matrices
each one has, and what to do about the ones that do not.

For every matrix it reports what the notebook's "Show matrices for user decision"
cell reports, computed the same way (same information-content formula, same
0.75 similarity threshold, same Loose / Moderate / Strict thresholds), so the
user can decide which matrices to drop before the render:

  * length, mean / max / top-4 information content (bits) and the level
  * TF_Status: D = direct evidence, I = inferred from a homologous TF
  * whether it duplicates (forward or reverse complement) an earlier matrix of
    the same TF -- the notebook flags these and the user decides

Matching is case-insensitive against `TF_Name`, but the canonical spelling is
returned because the notebook matches `TF_Name` exactly. A name that is in the
table but has no matrix (Motif_ID "."), or not in the table at all, is reported
as missing with a UniProt link, so the user can check whether the protein has
another main name.

Usage:
    python check_motifs.py <Mus_musculus_..._CISBP dir> --tfs Spic Nfe2l2 Bach1
    python check_motifs.py <cisbp dir> --tfs Spic --logos <dir>     # also draw logos (needs logomaker)

Prints a JSON report on stdout and a human summary on stderr. Exit 0 whether or
not names are missing -- deciding what to do is the agent's job. Exit 1 only on
a real error. Needs only the standard library and numpy; logos need logomaker
and matplotlib.
"""
from __future__ import annotations

import argparse
import csv
import difflib
import json
import sys
from pathlib import Path
from urllib.parse import quote

import numpy as np

SIM_THRESHOLD = 0.75   # same as the notebook (SIM_THRESHOLD)
COMP = {"A": "T", "C": "G", "G": "C", "T": "A"}


def uniprot_url(symbol: str, taxon: int | None = None) -> str:
    q = symbol if taxon is None else f"{symbol} AND (taxonomy_id:{taxon})"
    return f"https://www.uniprot.org/uniprotkb?query={quote(q)}"


def pubmed_url(pmid: str) -> str | None:
    """Link to the study a matrix comes from (CIS-BP's PMID column); None if absent."""
    pmid = (pmid or "").strip()
    return f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/" if pmid.isdigit() else None


def read_pwm(path: Path) -> np.ndarray:
    """Rows = positions, columns = A, C, G, T (CIS-BP probabilities)."""
    with open(path) as fh:
        rd = csv.reader(fh, delimiter="\t")
        header = next(rd)
        cols = [header.index(b) for b in "ACGT"]
        return np.array([[float(r[c]) for c in cols] for r in rd if r], dtype=float)


def info_per_position(p: np.ndarray) -> np.ndarray:
    """Bits per position, as logomaker's probability -> information transform
    (2 - entropy), with 0 log 0 = 0."""
    with np.errstate(divide="ignore", invalid="ignore"):
        h = -np.nansum(np.where(p > 0, p * np.log2(p), 0.0), axis=1)
    return 2.0 - h


def revcomp(p: np.ndarray) -> np.ndarray:
    # columns A, C, G, T -> complement is T, G, C, A; reverse the positions
    return p[::-1][:, [3, 2, 1, 0]]


def similar(m1: np.ndarray, m2: np.ndarray, thresh: float = SIM_THRESHOLD):
    """The notebook's is_similar_motif: correlation of the first n positions,
    forward and reverse complement. Returns (is_similar, orientation, score)."""
    def corr(a, b):
        n = min(len(a), len(b))
        if n == 0:
            return -1.0
        return float(np.corrcoef(a[:n].ravel(), b[:n].ravel())[0, 1])

    fwd, rc = corr(m1, m2), corr(m1, revcomp(m2))
    if rc > fwd and rc >= thresh:
        return True, "reverse_complement", rc
    if fwd >= thresh:
        return True, "forward", fwd
    return False, None, max(fwd, rc)


def level_of(mean_bits: float, max_bits: float, top4_bits: float) -> str:
    if mean_bits < 0.6 or max_bits < 1.2:
        return "Loose / permissive"
    if mean_bits < 0.9 or top4_bits < 1.5:
        return "Moderate"
    return "Strict / well-conserved"


def draw_logo(p: np.ndarray, title: str, out: Path) -> bool:
    try:
        import logomaker
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        import pandas as pd
    except ImportError:
        return False
    df = pd.DataFrame(p, columns=list("ACGT"), index=range(1, len(p) + 1))
    info = logomaker.transform_matrix(df, from_type="probability", to_type="information")
    logo = logomaker.Logo(info, font_name="DejaVu Sans")
    logo.ax.set_ylabel("Information (bits)")
    logo.ax.set_title(title)
    logo.fig.savefig(out, dpi=150, bbox_inches="tight")
    plt.close(logo.fig)
    return True


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("cisbp", type=Path, help="CIS-BP folder holding TF_Information.txt and pwms_all_motifs/")
    ap.add_argument("--tfs", nargs="*", default=[])
    ap.add_argument("--tfs-file", type=Path, default=None,
                    help="one TF name per line; blank lines and # comments ignored")
    ap.add_argument("--taxon", type=int, default=10090,
                    help="NCBI taxon id used in the UniProt links (default mouse)")
    ap.add_argument("--logos", type=Path, default=None,
                    help="also write a PNG logo per matrix, duplicates included, into this folder (needs logomaker)")
    args = ap.parse_args()

    requested = list(args.tfs)
    if args.tfs_file:
        for line in args.tfs_file.read_text().splitlines():
            line = line.split("#", 1)[0].strip()
            if line:
                requested.append(line)
    requested = list(dict.fromkeys(requested))
    if not requested:
        print("FAIL  no transcription factors requested", file=sys.stderr)
        return 1

    info_path = args.cisbp / "TF_Information.txt"
    pwm_dir = args.cisbp / "pwms_all_motifs"
    if not info_path.is_file() or not pwm_dir.is_dir():
        print(f"FAIL  {args.cisbp} does not hold TF_Information.txt and pwms_all_motifs/", file=sys.stderr)
        return 1

    rows_by_name: dict[str, list[dict]] = {}
    with open(info_path, newline="") as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            rows_by_name.setdefault(r["TF_Name"], []).append(r)
    by_lower = {n.lower(): n for n in rows_by_name}

    found: dict[str, dict] = {}
    missing: list[dict] = []
    for req in requested:
        canon = by_lower.get(req.lower())
        if canon is None:
            close = difflib.get_close_matches(req, list(rows_by_name), n=5, cutoff=0.7)
            missing.append({"requested": req, "reason": "not in the CIS-BP table for this species",
                            "did_you_mean": close, "uniprot": uniprot_url(req, args.taxon)})
            continue
        seen, matrices, kept = set(), [], []   # kept: (motif_id, matrix) for the duplicate test
        for r in rows_by_name[canon]:
            mid = r["Motif_ID"]
            if mid in seen or mid == ".":
                continue
            seen.add(mid)
            path = pwm_dir / f"{mid}.txt"
            if not path.is_file():
                continue
            p = read_pwm(path)
            bits = info_per_position(p)
            mean_b, max_b, top4 = float(bits.mean()), float(bits.max()), float(np.sort(bits)[-4:].mean())
            dup = None
            for prev_id, prev_p in kept:
                ok, orient, score = similar(prev_p, p)
                if ok:
                    dup = {"of": prev_id, "orientation": orient, "similarity": round(score, 2)}
                    break
            if dup is None:
                kept.append((mid, p))
            matrices.append({
                "motif_id": mid, "length": int(len(p)),
                "mean_bits": round(mean_b, 2), "max_bits": round(max_b, 2), "top4_mean_bits": round(top4, 2),
                "level": level_of(mean_b, max_b, top4),
                "tf_status": r["TF_Status"],            # D direct, I inferred
                "motif_type": r["Motif_Type"], "source": r["MSource_Author"],
                "source_year": r.get("MSource_Year", ""),
                "source_url": pubmed_url(r.get("PMID", "")),   # the study the matrix comes from
                "duplicate": dup,
            })
            if args.logos:   # every matrix, duplicates included: each is offered in the choice
                args.logos.mkdir(parents=True, exist_ok=True)
                draw_logo(p, f"{canon} — {mid}", args.logos / f"{canon}_{mid}.png")
        if not matrices:
            missing.append({"requested": req, "canonical": canon,
                            "reason": "in the CIS-BP table but has no matrix (Motif_ID '.')",
                            "did_you_mean": [], "uniprot": uniprot_url(canon, args.taxon)})
            continue
        found[canon] = {"requested_as": req, "matrices": matrices}

    report = {
        "cisbp": str(args.cisbp),
        "requested": requested,
        "found": found,
        "missing": missing,
        "multiple_matrices": {tf: len(v["matrices"]) for tf, v in found.items() if len(v["matrices"]) > 1},
    }

    n_ok = len(found)
    print(f"      {n_ok}/{len(requested)} transcription factors have at least one matrix", file=sys.stderr)
    for tf, v in found.items():
        for m in v["matrices"]:
            flag = f"  DUPLICATE of {m['duplicate']['of']} ({m['duplicate']['orientation']}, " \
                   f"{m['duplicate']['similarity']})" if m["duplicate"] else ""
            print(f"      {tf:<10} {m['motif_id']}  len={m['length']:<2} mean={m['mean_bits']:.2f} "
                  f"{m['level']:<24} status={m['tf_status']} {m['motif_type']}{flag}"
                  f"  {m['source']} {m['source_year']} {m['source_url'] or ''}".rstrip(), file=sys.stderr)
    for m in missing:
        hint = f"  (did you mean: {', '.join(m['did_you_mean'])}?)" if m["did_you_mean"] else ""
        print(f"      missing: {m['requested']} — {m['reason']}{hint}", file=sys.stderr)
    if args.logos:
        print(f"      logos: {'written to ' + str(args.logos) if any(args.logos.glob('*.png')) else 'not drawn (logomaker/matplotlib missing)'}",
              file=sys.stderr)

    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
