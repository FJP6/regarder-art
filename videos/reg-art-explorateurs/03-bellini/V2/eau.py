from PIL import Image
Image.MAX_IMAGE_PIXELS=850000000
im=Image.open('../full.jpg')
im.crop((50,15900,5350,24200)).resize((3180,4980),Image.Resampling.LANCZOS).save('eau.jpg',quality=97,subsampling=0)
