"""Read and decode the delivered MP4s, then write a factual verification report."""
from pathlib import Path
import json,subprocess,struct,hashlib
ROOT=Path(__file__).resolve().parent.parent
results={}
for lang in ['FR','EN']:
    p=ROOT/f'Capsule artistique {lang}.mp4'
    probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(p)]))
    v=next(s for s in probe['streams'] if s['codec_type']=='video')
    a=next(s for s in probe['streams'] if s['codec_type']=='audio')
    assert (v['codec_name'],v['width'],v['height'],v['pix_fmt'],v['r_frame_rate'])==('h264',1080,1920,'yuv420p','30/1')
    assert int(v['nb_frames'])==1950 and abs(float(probe['format']['duration'])-65)<.05
    assert a['codec_name']=='aac' and a['sample_rate']=='48000'
    atoms=[]
    with p.open('rb') as f:
        while f.tell()<p.stat().st_size:
            pos=f.tell();header=f.read(8)
            size,kind=struct.unpack('>I4s',header)
            if size==1:size=struct.unpack('>Q',f.read(8))[0]
            if size==0:size=p.stat().st_size-pos
            atoms.append(dict(type=kind.decode(),offset=pos,size=size));f.seek(pos+size)
    assert next(x['offset'] for x in atoms if x['type']=='moov')<next(x['offset'] for x in atoms if x['type']=='mdat')
    decoded=subprocess.run(['ffmpeg','-v','error','-xerror','-i',str(p),'-f','null','-'],capture_output=True,text=True)
    assert decoded.returncode==0,decoded.stderr
    out=ROOT/'controles'/f'image-exportee-{lang}.png'
    subprocess.run(['ffmpeg','-v','error','-y','-ss','59','-i',str(p),'-frames:v','1',str(out)],check=True)
    results[lang]=dict(path=p.name,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),probe=probe,atoms=atoms,full_decode='PASS')
    print(lang,p.stat().st_size,'bytes; 1950 frames; full decode PASS',flush=True)
tracked=subprocess.check_output(['git','-C',str(ROOT.parent.parent),'diff','--name-only'],text=True).splitlines()
assert not tracked,'Existing tracked files changed: '+repr(tracked)
results['scope']='No pre-existing tracked file modified. New capsule directory only.'
(ROOT/'controles/verification-mp4.json').write_text(json.dumps(results,ensure_ascii=False,indent=2))
