"""Replace only the soundtrack; preserve the corrected video stream exactly."""
from pathlib import Path
import subprocess,runpy,json
m=runpy.run_path(str(Path(__file__).with_name('render.py')))
ROOT=m['ROOT']
source=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_format','-show_streams','-of','json',str(m['MUSIC'])]))
(ROOT/'sources'/'musique-suno-metadonnees.json').write_text(json.dumps(source,ensure_ascii=False,indent=2))
for lang in ['FR','EN']:
    p=ROOT/f'Capsule artistique {lang}.mp4';tmp=ROOT/f'.audio-{lang}.mp4'
    cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-i',str(p),'-i',str(m['MUSIC']),'-map','0:v:0','-map','1:a:0',
         '-map_metadata','-1','-c:v','copy','-af','volume=0.65,afade=t=in:st=0:d=2,afade=t=out:st=59:d=6',
         '-c:a','aac','-b:a','192k','-ar','48000','-t','65','-movflags','+faststart',
         '-metadata','title='+('Fra Angelico : Peindre le silence' if lang=='FR' else 'Fra Angelico: Painting Silence'),
         '-metadata','comment='+m['MUSIC_CREDIT']+' Music excerpt 0-65s. Painting: Fra Angelico; reproduction Gleb Simonov, Wikimedia Commons, public domain.',str(tmp)]
    subprocess.run(cmd,check=True);tmp.replace(p)
    print(lang,'musique Suno intégrée sans réencoder les images',flush=True)
