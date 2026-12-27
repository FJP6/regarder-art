"""Détourage manuel, sans modèle génératif : masque tracé sur la reproduction réelle.
Le contour conserve la peinture à l'intérieur de la silhouette, sans reconstituer de partie.
"""
from PIL import Image,ImageDraw,ImageFilter
from pathlib import Path
root=Path(__file__).resolve().parents[2]
im=Image.open(root/'images/giorgione/portrait.jpg').convert('RGBA')
# Repères relevés dans le fichier original 1110 × 1330.
points=[(8,1330),(25,1240),(45,1150),(65,1080),(108,1010),(143,952),(178,913),(217,883),(192,866),(167,847),(169,807),(190,754),(202,700),(218,634),(230,570),(244,510),(262,454),(279,391),(289,331),(313,282),(345,241),(388,211),(433,192),(481,176),(529,169),(581,176),(632,190),(680,219),(720,254),(754,282),(782,310),(805,343),(818,382),(826,418),(840,447),(842,477),(850,505),(848,525),(868,552),(882,573),(884,592),(866,603),(864,623),(870,641),(866,668),(850,692),(823,717),(814,748),(811,783),(840,804),(901,821),(955,845),(1011,875),(1054,918),(1084,971),(1109,1028),(1109,1330)]
scale=3;mask=Image.new('L',(im.width*scale,im.height*scale));ImageDraw.Draw(mask).polygon([(x*scale,y*scale) for x,y in points],fill=255)
mask=mask.resize(im.size,Image.Resampling.LANCZOS).filter(ImageFilter.GaussianBlur(1))
im.putalpha(mask);im.save(root/'images/giorgione/portrait-detoure.png',optimize=True)
