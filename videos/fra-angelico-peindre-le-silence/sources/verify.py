"""Read and decode the delivered MP4s, then write a factual verification report."""
from pathlib import Path
import json,subprocess,struct,hashlib
ROOT=Path(__file__).resolve().parent.parent
results={}
for kind,duration in [('Capsule artistique',65),('Frise chronologique',26)]:
  for lang in ['FR','EN']:
    key=f'{kind} {lang}'
    p=ROOT/f'{key}.mp4'
    probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(p)]))
    v=next(s for s in probe['streams'] if s['codec_type']=='video')
    assert not any(s['codec_type']=='audio' for s in probe['streams']),'Unexpected audio stream: '+key
    assert (v['codec_name'],v['width'],v['height'],v['pix_fmt'],v['r_frame_rate'])==('h264',1080,1920,'yuv420p','30/1')
    assert int(v['nb_frames'])==duration*30 and abs(float(probe['format']['duration'])-duration)<.05
    atoms=[]
    with p.open('rb') as f:
        while f.tell()<p.stat().st_size:
            pos=f.tell();header=f.read(8)
            size,atom_kind=struct.unpack('>I4s',header)
            if size==1:size=struct.unpack('>Q',f.read(8))[0]
            if size==0:size=p.stat().st_size-pos
            atoms.append(dict(type=atom_kind.decode(),offset=pos,size=size));f.seek(pos+size)
    assert next(x['offset'] for x in atoms if x['type']=='moov')<next(x['offset'] for x in atoms if x['type']=='mdat')
    decoded=subprocess.run(['ffmpeg','-v','error','-xerror','-i',str(p),'-f','null','-'],capture_output=True,text=True)
    assert decoded.returncode==0,decoded.stderr
    points=[30,38,46,47,55,59,61,63] if duration==65 else [8,13,20]
    for t in points:
        out=ROOT/'controles'/f'export-{kind}-{lang}-{t}s.png'
        subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',str(p),'-frames:v','1',str(out)],check=True)
    comment=probe['format'].get('tags',{}).get('comment','')
    assert 'Silent export' in comment and all(s not in comment for s in ['Dust on the Score','Suno','Reverie','Scott Buckley'])
    results[key]=dict(path=p.name,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),probe=probe,atoms=atoms,full_decode='PASS')
    print(key,p.stat().st_size,f'bytes; {duration*30} frames; full decode PASS',flush=True)
tracked=subprocess.check_output(['git','-C',str(ROOT.parent.parent),'diff','--name-only'],text=True).splitlines()
assert all(p.startswith('videos/fra-angelico-peindre-le-silence/') for p in tracked),'Files changed outside capsule: '+repr(tracked)
results['scope']='Changes limited to videos/fra-angelico-peindre-le-silence/.'
(ROOT/'controles/verification-mp4.json').write_text(json.dumps(results,ensure_ascii=False,indent=2))
