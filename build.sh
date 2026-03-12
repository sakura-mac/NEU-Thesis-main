#!/bin/bash

set -e

ROOT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$ROOT_DIR"

OUT_DIR="Tmp/MyThesis"
ENTRY_FILE="MyThesis/Thesis.tex"
ENTRY_BASE="Thesis"

mkdir -p "$OUT_DIR"

echo "=== Building thesis with XeLaTeX + BibTeX ==="
xelatex -interaction=nonstopmode -output-directory="$OUT_DIR" "$ENTRY_FILE"
bibtex "$OUT_DIR/$ENTRY_BASE"
xelatex -interaction=nonstopmode -output-directory="$OUT_DIR" "$ENTRY_FILE"
xelatex -interaction=nonstopmode -output-directory="$OUT_DIR" "$ENTRY_FILE"
echo "=== Done: $OUT_DIR/$ENTRY_BASE.pdf ==="



