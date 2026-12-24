#!/bin/sh
# Upload site-astro/public/pdf/*.pdf to the shared public bucket, under bonaventure/pdf/.
# Needs a live `npx wrangler login` first. Outward-facing: run only with Wilson's OK.
# Public URL: https://pub-f3e5babb712240c981d8afc263f23ecf.r2.dev/bonaventure/pdf/<file>
set -e
cd "$(dirname "$0")/../site-astro/public/pdf"
n=0
for f in bonaventure-*.pdf; do
  npx wrangler r2 object put "wroot-corpus-export/bonaventure/pdf/$f" --file "$f" --content-type application/pdf --remote >/dev/null
  n=$((n + 1)); printf '%s uploaded: %s\n' "$n" "$f"
done
echo "done: $n files"
