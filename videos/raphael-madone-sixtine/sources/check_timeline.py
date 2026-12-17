from pathlib import Path
import shutil
import frise_ample as f
f.proofs()
shutil.copyfile(f.OUT/'controles.json',f.R/'controle/intersections-frise.json')
print('600 images par langue, axe pleine hauteur, intersections : passed')
