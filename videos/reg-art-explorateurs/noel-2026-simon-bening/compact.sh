#!/bin/bash
set -e
cd "$(dirname "$0")"
for lang in fr en; do
 while ! ffprobe -v error -show_entries format=duration -of csv=p=0 "explorateurs-noel-$lang.mp4" 2>/dev/null | grep -q '^120'; do sleep 2; done
done
for lang in fr en; do
 ffmpeg -y -hide_banner -loglevel error -i "explorateurs-noel-$lang.mp4" -an -c:v libx264 -preset veryfast -threads 3 -b:v 695k -maxrate 735k -bufsize 1470k -pix_fmt yuv420p -movflags +faststart "compact/explorateurs-noel-$lang.mp4" &
done
wait
ls -lh compact/*.mp4
