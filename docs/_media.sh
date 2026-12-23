#!/usr/bin/env bash
# Rebuild the responsive images if the original screenshots change.
set -eu
cd "$(dirname "$0")/images"
mkdir -p responsive
for source in ui-*.png cover.png; do
  for width in 480 800 1536; do
    cwebp -quiet -q 89 -m 6 -sharp_yuv -resize "$width" 0 "$source" -o "responsive/${source%.png}-$width.webp"
  done
done
cwebp -quiet -q 88 -m 6 -resize 240 0 author.png -o responsive/author.webp
