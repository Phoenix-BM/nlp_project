#!/usr/bin/env bash
# Reproduction code for the result tables and figures, starting from the files in results/. No API access is needed.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"
PYTHON="${PYTHON:-python3}"

"${PYTHON}" analysis/make_tables.py            # main table (printed) and results/*.csv
"${PYTHON}" analysis/make_appendix_tables.py   # LaTeX tables of the appendix
"${PYTHON}" analysis/make_figures.py           # results/*.pdf and *.png
"${PYTHON}" analysis/make_figures.py --poster  # larger type for the poster
"${PYTHON}" analysis/score_audit.py            # judge against the blinded second rater
