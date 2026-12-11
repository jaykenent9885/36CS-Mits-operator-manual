#!/usr/bin/env bash
# Builds the edited operator manual (HTML, PDF, DOCX) from manual/source/*.md.
# Requires: pandoc, Node.js with Playwright + Chromium, poppler-utils (pdftotext).
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
M="$ROOT/manual"; T="$M/tools"; OUT="$ROOT/docs/edited"; TMP="$(mktemp -d)"
NAME="GEN-TURN-36CS-Mitsubishi-Operator-Manual"
mkdir -p "$OUT"
cp -r "$M/images" "$TMP/images"; cp "$T/style.css" "$TMP/"
cd "$M"
pandoc -f markdown -t html5 -s --toc --toc-depth=2 --lua-filter="$T/admon.lua" \
  --css=style.css --include-before-body="$T/cover.html" \
  --metadata pagetitle="GEN TURN 36CS (Mitsubishi) Operator Manual" \
  --metadata toc-title="Contents" source/*.md -o "$TMP/manual.html"
# Pass 1: render, then find the page each chapter/section heading lands on.
node "$T/render.js" "$TMP/manual.html" "$TMP/pass1.pdf"
python3 "$T/toc_pages.py" "$TMP/manual.html" "$TMP/pass1.pdf" > "$TMP/toc.json"
# Pass 2: render with page numbers in the table of contents.
node "$T/render.js" "$TMP/manual.html" "$OUT/$NAME.pdf" "$TMP/toc.json"
# Word version
pandoc -f markdown -t docx --toc --toc-depth=2 --lua-filter="$T/admon.lua" \
  --reference-doc="$T/reference.docx" --resource-path="$M" \
  --metadata title="GEN TURN 36CS (Mitsubishi) Operator Manual" \
  --metadata subtitle="Expand Machinery, Edition 1.1" \
  source/*.md -o "$OUT/$NAME.docx"
rm -rf "$TMP"
echo "Built: $OUT/$NAME.pdf and .docx"
