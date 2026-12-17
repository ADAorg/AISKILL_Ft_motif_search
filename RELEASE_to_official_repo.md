# Publishing an official release (dev repo → public repo without history)

Internal note, not published to the official repo (tracked in the dev repo since 2026-12-17; see "Before every release"). Written 2026-12-17.

## Why two repos, and their names

| | Name | Visibility | Holds |
|---|---|---|---|
| Dev repo (this one) | `ADAorg/AISKILL_Ft_motif_search` | **private** | all history, internal files, example results |
| Public repo | `ADAorg/AISKILL_Ft_motif_search_public` | public | one clean commit per release: what is needed to run, the SOP, the README |

The public name is the dev name plus `_public`, so ADAorg can see they are connected.
The dev repo keeps its name (no rename, no broken URLs for your own clone). Users and the
chat skill use the **public** repo only.

The old history of the dev repo is already public and cannot be cleaned without a
force-push, so the clean way is to stop using it as the public one (make it private)
and publish snapshots to the new repo. Copies others already made stay public.

## The rule that prevents the 404 we had

`fetch_genome.sh` downloads from
`https://github.com/<REPO>/releases/download/<TAG>/...`, with `REPO` hard-coded.
**A GitHub release belongs to one repo.** It is not copied by `git push`, a rename or a
clone. So every time a repo becomes the one users clone, it needs its own release with the
same tag and the same five assets **before** anyone uses it:

`GCF_000001635.27_GRCm39_genomic.fna.gz`, `.gz.gzi`, `.gz.fai`, `genomic.gff.gz`, `SHA256SUMS`

Keep a durable local copy of these five files (not in a temp or scratchpad folder), e.g.
`~/genome_release_assets/GCF_000001635.27/`, so the release can be recreated at any time.
The copy can be rebuilt from any repo that still holds the release (`gh release download`).

## One-time setup

Order matters: the public repo must exist with its release before the skill is announced.

1. **Nothing to edit in the dev repo.** The export step below rewrites the repo name
   to `_public` in the exported copy only (URLs, `fetch_genome.sh` `REPO=`, chat skill,
   SOP and its Word copy, README link). The dev repo keeps pointing at itself.
   Trade-off: the exported files differ from the dev ones by that rename, so the
   anonymous test of the *public* repo (below) is the test that counts.
2. **Create the public repo** `AISKILL_Ft_motif_search_public` (public, empty: no README,
   license or .gitignore; the export brings them).
3. **Export and push** (next section).
4. **Create the release on the public repo** (section after).
5. **Test anonymously** (last section).
6. **Upload the chat skill from the exported copy** (`$OUT/.claude/skills/ft-motif-search-skill/docs/chat-skill/FT_motif_search_Mmusculus/SKILL.md`, not the dev one: its clone URL is the `_public` one). Delete the older versions.
7. Only now **make the dev repo private** (Settings → Danger zone → Change visibility).

## Before every release: untrack the internal files

Since 2026-12-17 `CLAUDE.md`, `CHANGELOG.md`, `PROMPT_*.md`, this file and the development record `.docx` are tracked in
the dev repo (removed from `.gitignore` at Sara's request, together with the example
`Results/`). `git archive`
exports every tracked file, so before exporting, make them internal again:

```bash
# put the five lines back under the "# Internal project files" header, which must stay
# the last block of .gitignore (export step 1b deletes from that header to the end)
sed -i '/^# Internal project files/a CLAUDE.md\nCHANGELOG.md\nPROMPT_*.md\nRELEASE_to_official_repo.md\n.claude/skills/ft-motif-search-skill/docs/FT_Motif_Search_development_record.docx' .gitignore
git rm --cached CLAUDE.md CHANGELOG.md PROMPT_*.md RELEASE_to_official_repo.md \
  .claude/skills/ft-motif-search-skill/docs/FT_Motif_Search_development_record.docx   # keeps the files on disk
git add .gitignore
git commit -m "Untrack internal files before release"
git ls-files | grep -E '^(CLAUDE|CHANGELOG|PROMPT_.*|RELEASE_to_official_repo)\.md$|development_record'   # must print nothing
```

Then add a row to the `CLAUDE.md` decision log (rule 8). The export block below also
deletes all of them from the exported copy as a second safeguard. Anyone who cloned the
dev repo while they were tracked still has them, and they stay in the dev history.

## Every release (export to the official repo)

Run from the dev repo, on a clean `main` with everything committed. `git archive`
exports only tracked files, so the gitignored internal files never go out.

```bash
VERSION=1.0.0                      # the skill version in SKILL.md
OUT=$(mktemp -d)/AISKILL_Ft_motif_search_public
mkdir -p "$OUT"
git archive HEAD | tar -x -C "$OUT"

cd "$OUT"
# 1. things tracked in dev that must not be public (adjust after review)
# safeguard: everything on the "Do not publish" list is deleted from the exported copy,
# even if it is tracked in dev (see the untrack step above); a missing file is not an error
rm -f CLAUDE.md CHANGELOG.md PROMPT_*.md RELEASE_to_official_repo.md
rm -f .claude/skills/ft-motif-search-skill/docs/FT_Motif_Search_development_record.docx
rm -rf runs .env .env.* *.token
sed -i '/CLAUDE\.md/d' README.md        # the README folder tree lists CLAUDE.md
# must print nothing: no internal file is left in the export
find . -path ./.git -prune -o \( -name 'CLAUDE.md' -o -name 'CHANGELOG.md' -o -name 'PROMPT_*' \
  -o -name 'RELEASE_to_official_repo.md' -o -name '*development_record*' -o -name '.env*' -o -name 'runs' \) -print
rm -rf Results/*            # example results of the original gene panel
touch Results/.gitkeep
# 1b. .gitignore is tracked, so it is exported; drop the lines that name internal files
sed -i '/^# Internal project files/,$d' .gitignore
# 1c. point everything at the public repo name (exported copy only)
PUB=AISKILL_Ft_motif_search_public
perl -pi -e "s{ADAorg/AISKILL_Ft_motif_search(?!_public)}{ADAorg/$PUB}g" \
  .claude/skills/ft-motif-search-skill/scripts/fetch_genome.sh \
  .claude/skills/ft-motif-search-skill/docs/SOP.md README.md \
  .claude/skills/ft-motif-search-skill/docs/chat-skill/FT_motif_search_Mmusculus/SKILL.md
perl -pi -e "s{AISKILL_Ft_motif_search(?!_public)}{$PUB}g" \
  .claude/skills/ft-motif-search-skill/SKILL.md \
  .claude/skills/ft-motif-search-skill/docs/chat-skill/FT_motif_search_Mmusculus/SKILL.md
# the SOP Word copy is a zip: rewrite the text inside document.xml
python3 - <<'PY'
import zipfile, shutil, re
f = ".claude/skills/ft-motif-search-skill/docs/SOP_FT_Motif_Search.docx"
src = zipfile.ZipFile(f); out = zipfile.ZipFile(f + ".new", "w", zipfile.ZIP_DEFLATED)
for i in src.infolist():
    data = src.read(i.filename)
    if i.filename == "word/document.xml":
        data = re.sub(rb"AISKILL_Ft_motif_search(?!_public)", b"AISKILL_Ft_motif_search_public", data)
    out.writestr(i, data)
out.close(); shutil.move(f + ".new", f)
PY
# check: every repo reference is now _public (LICENSE and the README project title are meant to stay)
grep -rnE 'ADAorg/AISKILL_Ft_motif_search($|[^_])' --exclude-dir=.git . | head   # must print nothing
grep -n 'REPO=' .claude/skills/ft-motif-search-skill/scripts/fetch_genome.sh        # must end in _public
# 2. strip stored outputs from the notebook (they contain the example run)
jupyter nbconvert --clear-output --inplace Notebooks/PromoterExtraction_motiffinding_rsatconda.ipynb
# 3. leak check: must print nothing you do not want public
grep -rniE 'sara|gimm|DNA_032|DNA032|@' --exclude-dir=.git . | grep -v LICENSE | head -20

# fresh history, one commit
git init -q -b main
git add -A
git commit -q -m "FT motif search v${VERSION}"
git remote add origin https://github.com/ADAorg/AISKILL_Ft_motif_search_public.git
git push -u --force origin main     # --force only so a re-export replaces the single commit
git tag "v${VERSION}" && git push origin "v${VERSION}"
```

Note: the first export has no history, so later exports replace it. That is intended:
the official repo is a snapshot, the dev repo is where history lives.

## Create the genome release on the official repo

```bash
cd ~/genome_release_assets/GCF_000001635.27     # your durable copy of the five files
sha256sum -c SHA256SUMS                          # must say OK for the four data files

gh release create genome-GRCm39-GCF_000001635.27 \
  -R ADAorg/AISKILL_Ft_motif_search_public --target main \
  --title "GRCm39 RefSeq genome + GFF3 (GCF_000001635.27)" \
  --notes "bgzipped NCBI RefSeq files for the motif scan; fetch with fetch_genome.sh" \
  GCF_000001635.27_GRCm39_genomic.fna.gz GCF_000001635.27_GRCm39_genomic.fna.gz.fai \
  GCF_000001635.27_GRCm39_genomic.fna.gz.gzi genomic.gff.gz SHA256SUMS
```

The tag and `REPO` in `fetch_genome.sh` must match what you create. If the tag ever
changes (new annotation release), change it in `fetch_genome.sh`, `check_genome.py`
expectations, the SOP and the chat skill together.

## Test anonymously before announcing

No gh token, empty folders, as a stranger would run it:

```bash
env -u GH_TOKEN -u GITHUB_TOKEN bash -c '
B=https://github.com/ADAorg/AISKILL_Ft_motif_search_public/releases/download/genome-GRCm39-GCF_000001635.27
for f in SHA256SUMS GCF_000001635.27_GRCm39_genomic.fna.gz GCF_000001635.27_GRCm39_genomic.fna.gz.gzi \
         GCF_000001635.27_GRCm39_genomic.fna.gz.fai genomic.gff.gz; do
  printf "%s " $f; curl -fsIL "$B/$f" -o /dev/null -w "%{http_code}\n"; done'   # five 200s

T=$(mktemp -d); git clone https://github.com/ADAorg/AISKILL_Ft_motif_search_public.git "$T/clone"
cd "$T/clone"
bash .claude/skills/ft-motif-search-skill/scripts/fetch_genome.sh
python3.10+ .claude/skills/ft-motif-search-skill/scripts/check_genome.py Data/ncbi_dataset_RefSeq_GCF_000001635.27   # "ok": true
```

Best final test: one real run of the chat skill in a fresh chat session.

## Do not publish (stays in the dev repo only)

`CLAUDE.md`, `CHANGELOG.md`, `FT_Motif_Search_development_record.docx`, `PROMPT_*.md`,
this file, `Results/` of the original gene panel, stored notebook outputs, `runs/`,
any `.env`/token. The export block deletes all of these (and the `CLAUDE.md` line in the
README folder tree) from the exported copy; the `Results/` descriptions in the README that
assume example output still have to be checked by hand before exporting.

## Checklist per release

- [ ] `CLAUDE.md`, `CHANGELOG.md`, `PROMPT_*.md`, the development record `.docx` and this file untracked and gitignored again in the dev repo (`git ls-files` shows none)
- [ ] SOP, SOP Word copy, skill versions, dev changelog and development record updated (dev repo only for the last two)
- [ ] exported `fetch_genome.sh` `REPO` ends in `_public` and `TAG` matches the release
- [ ] Export done, leak check clean
- [ ] Official repo is **public**; release exists with five assets, not draft
- [ ] Anonymous curl, `fetch_genome.sh` and `check_genome.py` pass
- [ ] Chat skill upload (if its `SKILL.md` changed) re-uploaded
