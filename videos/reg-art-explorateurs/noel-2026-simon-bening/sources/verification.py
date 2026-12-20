import json, subprocess as sp, hashlib, sys
from pathlib import Path
from PIL import Image,ImageDraw
R=Path(__file__).resolve().parents[1]
TS=[4,10,17,23,28,33,37,41,46,53,60,66,72,80,86,92,96,100,107,111,116]
def probe(p):
    info=json.loads(sp.check_output(['ffprobe','-v','error','-show_format','-show_streams','-of','json',str(p)]));v=[s for s in info['streams'] if s['codec_type']=='video'];a=[s for s in info['streams'] if s['codec_type']=='audio'];assert len(v)==1 and not a
    q=v[0];assert (q['width'],q['height'],q['codec_name'],q['pix_fmt'],q['r_frame_rate'])==(1080,1920,'h264','yuv420p','30/1');r=sp.run(['ffmpeg','-hide_banner','-v','error','-xerror','-threads','2','-i',str(p),'-f','null','-'],capture_output=True);assert r.returncode==0,r.stderr.decode()
    return {'path':p.name,'duration_seconds':float(info['format']['duration']),'resolution':[q['width'],q['height']],'codec':q['codec_name'],'pixel_format':q['pix_fmt'],'fps':q['r_frame_rate'],'video_frames':int(q['nb_frames']),'audio':False,'decode_entire_file':'OK','bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
def sheet(p,times,dest,columns=5):
    import io
    w,h=216,384;out=Image.new('RGB',(columns*w,((len(times)+columns-1)//columns)*h),(12,24,44));
    for i,t in enumerate(times):
        data=sp.check_output(['ffmpeg','-v','error','-ss',str(t),'-i',str(p),'-frames:v','1','-vf',f'scale={w}:{h}','-f','image2pipe','-c:v','mjpeg','-q:v','2','-']);im=Image.open(io.BytesIO(data)).convert('RGB');d=ImageDraw.Draw(im);d.text((5,5),f'{t//60:02d}:{t%60:02d}',fill='white',stroke_width=1,stroke_fill='black');out.paste(im,(i%columns*w,i//columns*h))
    out.save(dest,quality=92)
if __name__=='__main__':
    root=Path(sys.argv[1]) if len(sys.argv)>1 else R
    results=[]
    for lang in ('fr','en'):
        a=root/f'explorateurs-noel-{lang}.mp4';b=root/f'frise-noel-{lang}.mp4'
        for p,target in [(a,120),(b,20)]:
            v=probe(p);assert abs(v['duration_seconds']-target)<.05;results.append(v)
        sheet(a,TS,R/'apercus'/f'capsule-{lang}.jpg');sheet(b,[1,5,9,12,17],R/'apercus'/f'frise-{lang}.jpg')
    (R/'controle/verification-technique.json').write_text(json.dumps(results,indent=2));
    import shutil;shutil.copyfile(R/'apercus/capsule-fr.jpg',R/'controle/controle-cadrages.jpg');shutil.copyfile(R/'apercus/capsule-en.jpg',R/'controle/controle-lisibilite.jpg')
