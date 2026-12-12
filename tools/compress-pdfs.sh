#!/bin/zsh
# Losslessly shrink built PDFs in place (object streams + max flate). Text, links,
# outline and fonts are unchanged; only the file's internal packing differs.
# Usage: tools/compress-pdfs.sh [file.pdf ...]   (default: every export/pdf/*.pdf)
set -e
cd "${0:A:h}/.."
files=("$@")
(( ${#files} )) || files=(export/pdf/*.pdf)
for f in $files; do
  before=$(stat -f%z "$f")
  qpdf --object-streams=generate --compression-level=9 --recompress-flate "$f" "$f.tmp"
  qpdf --check "$f.tmp" >/dev/null
  mv "$f.tmp" "$f"
  after=$(stat -f%z "$f")
  printf "%-48s %5.1f MB -> %5.1f MB\n" "${f:t}" $((before/1048576.0)) $((after/1048576.0))
done
