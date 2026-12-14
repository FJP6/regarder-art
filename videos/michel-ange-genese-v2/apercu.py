from frise import *
for l,lang in enumerate(['FR','EN']):
 p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','360x640','-r','15','-i','-','-pix_fmt','yuv420p','-vcodec','libx264','-movflags','+faststart','-crf','16','controle/Apercu-'+lang+'.mp4'],stdin=subprocess.PIPE)
 for n in range(600):
  im=list(timeline(n/15))[l];p.stdin.write(im.resize((360,640),Image.Resampling.BILINEAR).tobytes())
 p.stdin.close();assert p.wait()==0
