#!/usr/bin/env bash
# Builds run/ from the repository's committed example results (kept out of evals/ for size).
set -eu
R="$(cd "$(dirname "$0")/../../../../.." && pwd)/Results"
mkdir -p run/results_report
cp -R "$R/matrix_scan" run/
cp "$R"/results_report/sitemap_* run/results_report/
cp "$R/results_report/PromoterExtraction_motiffinding_rsatconda_report.html" run/notebook_report.html
# the run was made with p 1e-4 and a 2 kb window
cat > run/run_config.yaml <<'YAML'
analysis:
  pvalue: 0.0001
  promoter_upstream_bp: 2000
YAML
