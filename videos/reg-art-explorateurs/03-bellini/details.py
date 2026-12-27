from PIL import Image
Image.MAX_IMAGE_PIXELS=850000000
im=Image.open("full.jpg")
assert im.size==(30000,26319)
im.load()
base=im.resize((3000,2632),Image.Resampling.LANCZOS,reducing_gap=3)
base.save('sources/vue-ensemble.jpg',quality=96,subsampling=0)
base.resize((1050,921)).save("hq.jpg",quality=95)
for name,box in [('rochers',(1150,1590,1850,2390)),('prairie',(50,720,1050,1780))]:
 crop=im.crop(tuple(int(i*10) for i in box))
 if name=='prairie':crop=crop.resize((5000,5300),Image.Resampling.LANCZOS)
 crop.save("sources/"+name+".jpg",quality=95,subsampling=0)
 crop.resize((box[2]-box[0],box[3]-box[1])).save(name+"-test.jpg",quality=96)
