#!/bin/bash
set -e

cd "$(dirname "$0")/.."

echo "=== DyLB-IVF Thesis Build (Linux/macOS) ==="

xelatex -interaction=nonstopmode -output-directory=Tmp/MyThesis MyThesis/Thesis.tex
bibtex Tmp/MyThesis/Thesis
xelatex -interaction=nonstopmode -output-directory=Tmp/MyThesis MyThesis/Thesis.tex
xelatex -interaction=nonstopmode -output-directory=Tmp/MyThesis MyThesis/Thesis.tex

echo "=== Done: Tmp/MyThesis/Thesis.pdf ==="
