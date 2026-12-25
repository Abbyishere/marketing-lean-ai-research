#!/usr/bin/env zsh
set -euo pipefail

export PATH="/opt/homebrew/bin:/Library/TeX/texbin:${PATH}"

ROOT_DIR="$(cd "$(dirname "$0")" && pwd)"
mkdir -p "${ROOT_DIR}/.log"

python3 "${ROOT_DIR}/journal/sync_readme_config.py"

if command -v latexmk >/dev/null 2>&1; then
  (cd "${ROOT_DIR}/journal" && latexmk -pdf -interaction=nonstopmode -halt-on-error journal.tex > "${ROOT_DIR}/.log/journal-build.log" 2>&1)
elif command -v pdflatex >/dev/null 2>&1; then
  (
    cd "${ROOT_DIR}/journal"
    pdflatex -interaction=nonstopmode -halt-on-error journal.tex > "${ROOT_DIR}/.log/journal-build.log" 2>&1
    bibtex journal >> "${ROOT_DIR}/.log/journal-build.log" 2>&1
    pdflatex -interaction=nonstopmode -halt-on-error journal.tex >> "${ROOT_DIR}/.log/journal-build.log" 2>&1
    pdflatex -interaction=nonstopmode -halt-on-error journal.tex >> "${ROOT_DIR}/.log/journal-build.log" 2>&1
  )
else
  echo "LaTeX compiler (latexmk / pdflatex) not found in PATH. Synced journal/project-config.tex successfully." | tee "${ROOT_DIR}/.log/journal-build.log" >&2
  exit 1
fi
