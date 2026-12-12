"""Render both languages with identical camera frames and copy the existing audio.

Run from any directory: python sources/render-bilingual.py
The existing delivery MP4s supply the audio, without re-encoding it.
Results are written under sources/fr/ and sources/en/ for verification first.
"""
from concurrent.futures import ThreadPoolExecutor
import importlib.util
from pathlib import Path
import subprocess

ROOT=Path(__file__).parent
DELIVERY=ROOT.parent

def load(lang):
    spec=importlib.util.spec_from_file_location('capsule_'+lang,ROOT/lang/'render.py')
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

def main():
    modules={lang:load(lang) for lang in ('fr','en')}
    processes={}
    for lang,module in modules.items():
        module.previews()
        name=f'calomnie-botticelli-{lang}-100s.mp4'
        cmd=['ffmpeg','-hide_banner','-loglevel','warning','-y',
             '-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-',
             '-i',str(DELIVERY/name),'-map','0:v','-map','1:a','-map_metadata','1',
             '-c:v','libx264','-preset','fast','-crf','19','-pix_fmt','yuv420p',
             '-threads','2','-c:a','copy','-t','100','-movflags','+faststart',
             str(ROOT/lang/name)]
        processes[lang]=subprocess.Popen(cmd,stdin=subprocess.PIPE)

    def frames(i):
        t=i/30
        base=modules['fr'].camera(t) if t<87 else None
        return {lang:module.frame(t,base=base).tobytes() for lang,module in modules.items()}

    try:
        with ThreadPoolExecutor(max_workers=2) as pool:
            for batch in range(0,3000,12):
                for pair in pool.map(frames,range(batch,min(batch+12,3000))):
                    for lang,data in pair.items():
                        processes[lang].stdin.write(data)
                if batch%120==0:print(f'FR + EN : {batch/30:g}/100 s',flush=True)
        for process in processes.values():process.stdin.close()
        codes=[process.wait() for process in processes.values()]
        if any(codes):raise RuntimeError(('FFmpeg failed',codes))
    finally:
        for process in processes.values():
            if process.poll() is None:process.terminate()

if __name__=='__main__':main()
