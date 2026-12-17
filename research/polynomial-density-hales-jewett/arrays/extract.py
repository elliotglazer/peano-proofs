"""Optional search aid on a local copy of the manuscript."""
from pathlib import Path
import subprocess
d=Path('source')
p=d/'hexagon.pdf'
out=subprocess.check_output(['pdftotext','-layout',str(p),'-']).decode()
pages=out.split('\f')
for i,t in enumerate(pages):
 if t.strip(): (d/('%03d.txt'%(i+1))).write_text(t)
(d/'hexagon.txt').write_text('\n\n'.join('## PAGE %d\n\n%s'%(i+1,t) for i,t in enumerate(pages) if t.strip()))
print('Pages',len([p for p in pages if p.strip()]))
