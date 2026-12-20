#!/bin/sh
# Produce transfer-size copies from the full-quality rendering.
# Run from the episode directory, with the original render files present.
set -eu
mkdir -p compact
for lang in fr en; do
  ffmpeg -y -i "capsule-noel-$lang.mp4" -an -c:v libx264 -preset veryfast -b:v 680k -maxrate 720k -bufsize 1440k -pix_fmt yuv420p -movflags +faststart "compact/capsule-noel-$lang.mp4"
done
