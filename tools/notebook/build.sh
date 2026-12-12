#!/usr/bin/env bash
# Build a notebook PDF and the page images used by the flipbook.
# Needs: node + playwright (Chromium), poppler-utils (pdftoppm), python3 + Pillow.
# Usage: tools/notebook/build.sh [slug]   (run from the repository root; slug: circuits | digital-electronics)
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
slug=${1:-circuits}
out=notes/$slug
tmp=$(mktemp -d)
node "$here/build.js" "$tmp" "$slug"
mkdir -p "$out/pages"
rm -f "$out"/pages/*.webp
cp "$tmp/$slug-notes.pdf" "$out/$slug-notes.pdf"
pdftoppm -r 150 -png "$tmp/$slug-notes.pdf" "$tmp/p"
python3 - "$tmp" "$out/pages" <<'PY'
import sys, glob, os
from PIL import Image
src, dst = sys.argv[1], sys.argv[2]
files = sorted(glob.glob(os.path.join(src, "p-*.png")))
for i, f in enumerate(files, 1):
    Image.open(f).convert("RGB").save(os.path.join(dst, "%03d.webp" % i), "WEBP", quality=80, method=6)
print(len(files), "pages", Image.open(files[0]).size)
PY
rm -rf "$tmp"
