set -eu
mkdir -p work
for l in FR EN; do
 ffmpeg -y -v error -i Capsule-artistique-$l.mp4 -an -c:v copy work/image-$l.mp4
 printf "file 'image-%s.mp4'\nfile '../Frise-%s.mp4'\n" "$l" "$l" > work/sequence-$l.txt
 ffmpeg -y -v error -f concat -safe 0 -i work/sequence-$l.txt -i Capsule-artistique-$l.mp4 -map 0:v -map 1:a -c:v copy -af apad=whole_dur=140 -c:a aac -b:a 256k -movflags +faststart -metadata comment="Signal to Noise (No Piano Melody), Scott Buckley, CC BY 4.0, www.scottbuckley.com.au — edited. Timeline CC BY-SA 3.0, photo MatthiasKabel." Capsule-complete-$l.mp4
done
