"""Remove audio without re-encoding images. Current renderers are silent already."""
from pathlib import Path
import subprocess
ROOT=Path(__file__).resolve().parent.parent
for kind in ['Capsule artistique','Frise chronologique']:
    for lang in ['FR','EN']:
        p=ROOT/f'{kind} {lang}.mp4';tmp=ROOT/f'.silent-{kind}-{lang}.mp4'
        subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-i',str(p),'-map','0:v:0','-an','-c:v','copy','-map_metadata','-1',
                        '-metadata','title='+kind+' — '+lang,'-metadata','comment=Silent export. Artwork reproductions: public domain; see CREDITS.md.',
                        '-movflags','+faststart',str(tmp)],check=True)
        tmp.replace(p)
