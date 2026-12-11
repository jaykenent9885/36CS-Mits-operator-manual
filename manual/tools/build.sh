#!/usr/bin/env bash
# Builds the edited operator manual (HTML, PDF, DOCX) from manual/source/*.md.
# Requires: pandoc, Node.js with Playwright + Chromium, poppler-utils (pdftotext).
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
M="$ROOT/manual"; T="$M/tools"; OUT="$ROOT/docs/edited"; TMP="$(mktemp -d)"
NAME="GEN-TURN-36CS-Mitsubishi-Operator-Manual"
mkdir -p "$OUT"
cp -r "$M/images" "$TMP/images"; cp "$T/style.css" "$T/cover.html" "$TMP/"
cd "$M"
pandoc -f markdown -t html5 -s --toc --toc-depth=2 --lua-filter="$T/admon.lua" \
  --css=style.css \
  --metadata pagetitle="GEN TURN 36CS (Mitsubishi) Operator Manual" \
  --metadata toc-title="Contents" source/*.md -o "$TMP/manual.html"
# Pass 1: render, then find the page each chapter/section heading lands on.
node "$T/render.js" "$TMP/manual.html" "$TMP/pass1.pdf"
python3 "$T/toc_pages.py" "$TMP/manual.html" "$TMP/pass1.pdf" > "$TMP/toc.json"
# Pass 2: render with page numbers in the table of contents.
node "$T/render.js" "$TMP/manual.html" "$TMP/body.pdf" "$TMP/toc.json"
# Cover page (no header/footer), then join cover + body.
node "$T/render_cover.js" "$TMP/cover.html" "$TMP/cover.pdf" "$TMP/cover.png"
pdfunite "$TMP/cover.pdf" "$TMP/body.pdf" "$OUT/$NAME.pdf"
cat > "$TMP/00-cover.md" <<COVER
![]($TMP/cover.png){width=6.9in}

\`\`\`{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
<w:p><w:pPr><w:pStyle w:val="TOCHeading"/></w:pPr><w:r><w:t>Contents</w:t></w:r></w:p>
<w:p><w:r><w:fldChar w:fldCharType="begin" w:dirty="true"/></w:r><w:r><w:instrText xml:space="preserve"> TOC \\o "1-2" \\h \\z \\u </w:instrText></w:r><w:r><w:fldChar w:fldCharType="separate"/></w:r><w:r><w:t>Right-click and choose Update Field to show the table of contents.</w:t></w:r><w:r><w:fldChar w:fldCharType="end"/></w:r></w:p>
\`\`\`
COVER
# Word version
pandoc -f markdown -t docx --lua-filter="$T/admon.lua" \
  --reference-doc="$T/reference.docx" --resource-path="$M" \
  "$TMP/00-cover.md" source/*.md -o "$OUT/$NAME.docx"
rm -rf "$TMP"
echo "Built: $OUT/$NAME.pdf and .docx"
