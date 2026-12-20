#!/bin/bash
set -eu
cd "$(dirname "$0")"
if [ "${1:-}" != --finaliser ]; then
 python film.py test
 python frise.py test
 python film.py
 python frise.py
fi
for f in capsule-noel-*.mp4; do
 if [ "$(stat -c %s "$f")" -ge 104857600 ]; then
  ffmpeg -y -loglevel error -i "$f" -c:v libx264 -threads 3 -preset veryfast -crf 16 -maxrate 6200k -bufsize 8500k -movflags faststart "web-$f"
  mv "web-$f" "$f"
 fi
done
python verifier.py
