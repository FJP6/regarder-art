from acquire import get,C,R,A
from pathlib import Path
import re,json,hashlib,shutil
s=(C/'giotto-page.html').read_text();m=re.search(r'<div class="fullImageLink"[^>]*>\s*<a href="([^"]+)"',s)
if m:print(get(('giotto.jpg',m.group(1).replace('&amp;','&'))))
