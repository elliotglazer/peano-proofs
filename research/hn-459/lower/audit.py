"""Connect manuscript data, exact arithmetic, prior sources, and recorded output."""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as Q
from contextlib import redirect_stdout
from io import StringIO
import csv, re, sys
import revision
import check_windows
import area, replay, refine

here=Path(__file__).resolve().parent
need=refine.check
text=revision.text

def audit(archive):
    print('Python',sys.version.split()[0])
    revision.main(archive,False)
    check_windows.run()
    for name in ('double','lower'):
        s=text(here/(name+'.tex'))
        need(s.count(r'\begin{document}')==s.count(r'\end{document}')==1,'document')
        bins=re.findall(r'\\bibitem\{(.*?)\}',s)
        need(len(set(bins))==len(bins),'bibliography')
        need(not re.search(r'(?i)(?:[cd]:\\|file:///|private-research|TODO|FIXME)',s),'source marker')
    base=archive/'research/hn-85/proof'
    old=text(archive/'releases/v1.44.0/double.tex')
    prior=text(archive/'releases/v1.46.0/double.tex')
    def main_part(s):
        return s[s.index(r'\section{Parameters and translation operators}'):
                 s.index(r'\section{Colour-labelled certificates in arbitrary dimension}')]
    need(main_part(old)==main_part(prior),'scope of earlier review')
    print('Prior planar proof in Sections 2 through 9 identical.')
    lo=text(here/'lower.tex')
    hi=text(here/'double.tex')
    need('at least 459 unit pairs' in lo and '$m(P)\\ge459$' in lo,'lower statement')
    need('2^{2^{2^{50}}}' in hi and r'$459$ unit pairs' in hi,'upper statement')
    need(text(here/'windows.tex') in hi,'overlap argument')
    need(r'2^{2^{2^{54}}}' not in hi,'superseded bound')
    need(r'2^{2^{2^{55}}}' not in hi,'superseded bit bound')

    runlog=text(here/'checks.txt')
    buf=StringIO()
    with redirect_stdout(buf):area.bounds(base,8192,2048,64)
    area_out=buf.getvalue().splitlines()
    need(all(row in runlog for row in area_out[:3]),'area replay')
    v=Q(area_out[2].split()[-1])
    j=Q(area_out[1].split()[-1])
    need(j==Q(195079346632099,524288000000000000),'integral')
    need(0<v<Q(10917,10**6)<Q(5,458),'strict rational comparisons')
    print('Rechecked J and p < 10917/1000000 < 5/458.')
    def read(path):
        with path.open(encoding='ascii') as fp:
            rows=list(csv.DictReader(fp,delimiter='\t'))
        keys=[(r['candidate'],r['marked_pairs']) for r in rows]
        need(len(set(keys))==len(keys),'duplicate table keys')
        return rows
    oldrows=read(base/'cases.tsv')
    newrows=read(here/'cases459.tsv')
    def sig(rows):
        return {(r['candidate'],r['marked_pairs'],r['assignments']) for r in rows}
    need(len(newrows)==257 and sig(newrows)==sig([r for r in oldrows if int(r['B'])>1]),'site coverage')
    rows=[r for r in oldrows if int(r['B'])<2]+newrows
    for b in range(6):
        part=[r for r in rows if b==5 or (int(r['B']) if 'B' in r else r['marked_pairs'].count(',')+1)==b]
        count=(len(part),sum(int(r['assignments']) for r in part),
               sum(int(r['boxes'])for r in part),max(int(r['depth'])for r in part))
        expr=r'\s*&\s*'.join(str(x)for x in count)
        need(re.search(expr,lo),'geometry table row '+str(b))
        print(b if b<5 else 'total',*count)
    print('All statements, geometry rows and strict comparisons matched.')
    print('PASS')

if __name__=='__main__':
    audit(Path(sys.argv[1]).resolve())
