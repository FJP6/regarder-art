set -eu
mkdir -p work
ffmpeg -v error -y -i sources/sb_signaltonoise_nomelody.mp3 -f lavfi -i "aevalsrc=0.055*sin(2*PI*38*t)*exp(-2.2*mod(t\,4))*min(1\,mod(t\,4)*10)+0.022*sin(2*PI*37*t)*sin(0.7*t):d=76:s=48000" -filter_complex "[0:a]asplit=3[a][b][c];[a]atrim=0:48,asetpts=PTS-STARTPTS[x];[b]atrim=232:266,asetpts=PTS-STARTPTS[y];[c]atrim=323:353,asetpts=PTS-STARTPTS[z];[x][y]acrossfade=d=6:c1=qsin:c2=qsin[m];[m][z]acrossfade=d=6:c1=qsin:c2=qsin,volume=0.78[v];[1]afade=in:d=15,afade=out:st=64:d=12[p];[v][p]amix=inputs=2:normalize=0,afade=in:d=4,afade=out:st=90:d=9.8,alimiter=limit=0.83:level=false:latency=true" -ar 48000 -c:a aac -b:a 256k work/audio.m4a
for l in FR EN; do
 f=Capsule-artistique-$l.mp4
 ffmpeg -loglevel error -y -i "$f" -i work/audio.m4a -map 0:v -map 1:a -c copy -metadata comment="Signal to Noise (No Piano Melody), Scott Buckley, CC BY 4.0, www.scottbuckley.com.au — edited" -movflags +faststart work/$f
 mv work/$f "$f"
done
