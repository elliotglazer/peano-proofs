"""Verify the three Corollary 18 proposals. Run from the handoff directory.
With --astra FILE, also check both patches against the public Astra baseline.
With --print, typeset the Peano patches and compare every rendered page.
Supply --six PATH with the six-shell harmonics.json to check the main new certificate.
"""
from argparse import ArgumentParser
from difflib import unified_diff
from hashlib import sha256
from pathlib import Path
import os
import re
from shutil import copyfile
from subprocess import run
import sys
from tempfile import TemporaryDirectory

here = Path(__file__).resolve().parent
base = here.parents[1] / "releases/v1.21.0/double.tex"
old = '87612683f9c632d49ed3a8bef9fd5dfdcd58289ac6d79e952e1697e532051614'
astra = '78e76bcd5abf9360fadc55a80f6eea899f4b11fc46824b24aed4689a7ab6918c'
hl = 'https://github.com/elliotglazer/peano-proofs/blob/public-v1.39.0/releases/v1.22.0/hopflight.pdf'


def need(value, what):
    if not value:
        raise RuntimeError(what)


def hashed(f):
    return sha256(f.read_bytes()).hexdigest()


def article(s):
    return '\n'.join(x.rstrip() for x in re.sub(r'\\href\{https://[^}]+\}', '', s).splitlines())


def adapt(baseline, new):
    old_bib = baseline[baseline.index(r'\bibitem{HX}'):baseline.index(r'\end{thebibliography}')]
    peano = new[:new.index(r'\bibitem{HX}')] + old_bib + new[new.index(r'\bibitem{HL}'):]
    peano = re.sub(r'https://github\.com/elliotglazer/astra-6-3-math/[^}]*?/hopflight\.pdf', hl, peano)
    need(article(peano)==article(new) and hl in peano, "Peano bibliography")
    return peano


def patched(original, path, folder, intended):
    f = folder/'double.tex'
    copyfile(original, f)
    run(['patch','-s','-p1','-i',str(path.resolve())],cwd=folder, check=True)
    need(f.read_bytes()==intended.encode('utf-8'), "patch "+path.name)
    print("applied",path.name,hashed(f),flush=True)


def printed(folder, expected, count):
    import pypdfium2 as pdf
    from pypdf import PdfReader
    from PIL import ImageChops
    env = dict(os.environ, SOURCE_DATE_EPOCH="1797490800")
    run(['tectonic',*(['-C'] if os.environ.get('TECTONIC_OFFLINE') else []),'--keep-logs','--keep-intermediates','double.tex'],cwd=folder,
        env=env,check=True,stdout=-1)
    log = (folder/'double.log').read_text()
    for s in ('Overfull', 'Missing character', 'undefined references', 'undefined citations', 'multiply defined'):
        need(s not in log,s)
    aux = (folder/'double.aux').read_text()
    for key,number in (('five',2),('uniform',17),('dimension',18)):
        need(r'\newlabel{'+key+'}{{'+str(number)+'}' in aux,key)
    a = pdf.PdfDocument(folder/'double.pdf')
    b = pdf.PdfDocument(expected)
    need(len(a)==len(b)==count, "page count")
    for i in range(count):
        first = a[i].render(scale=1.5).to_pil().convert("RGB")
        second = b[i].render(scale=1.5).to_pil().convert("RGB")
        need(first.size==second.size and ImageChops.difference(first,second).getbbox() is None,i+1)
    for f in [folder/'double.pdf',expected]:
        doc = PdfReader(f)
        dest = doc.named_destinations
        urls = set()
        for p in doc.pages:
            for pointer in p.get("/Annots",[]):
                obj = pointer.get_object()
                action = obj["/A"]
                if action['/S']=='/GoTo':
                    d = action['/D']
                    need(d in dest and doc.get_destination_page_number(dest[d]) in range(count),d)
                elif action['/S']=='/URI':
                    urls.add(action['/URI'])
                else:
                    raise ValueError(action['/S'])
        need(any(x.endswith('/hopflight.pdf') for x in urls),"HL")
        if f!=expected:
            need(hl in urls,hl)
    a.close()
    b.close()
    print("identical pages and checked internal destinations",count,flush=True)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--base',type=Path,default=base)
    parser.add_argument('--astra',type=Path)
    parser.add_argument('--print',action='store_true')
    parser.add_argument('--six',type=Path)
    parser.add_argument('--write-patches',action='store_true')
    args = parser.parse_args()
    need(hashed(args.base)==old,'Peano source pin')
    baseline=args.base.read_text()
    for name,ref,pages in [('editor/six','double.pdf',23),('short','build/double.pdf',23),('editor','double.pdf',24)]:
        src=here/name
        target=(src/'double.tex').read_text()
        need(target.split(r'\section{Introduction}')[0]==baseline.split(r'\section{Introduction}')[0],
             'title and abstract')
        peano=adapt(baseline,target)
        patch=''.join(unified_diff(baseline.splitlines(True),peano.splitlines(True),
                                   'a/double.tex','b/double.tex'))
        path=here/('peano-'+src.name+'.patch')
        if args.write_patches:
            path.write_text(patch)
        need(path.read_text()==patch,path)
        with TemporaryDirectory() as work:
            work=Path(work)
            if args.astra:
                need(hashed(args.astra)==astra,'Astra source pin')
                patched(args.astra,src/'cor18.patch',work,target)
                for file in ['assemble.py','cor18.tex']:
                    copyfile(src/file,work/file)
                run([sys.executable,'-B','-I','assemble.py',str(args.astra.resolve())],
                    cwd=work,check=True,stdout=-1)
                for file in ['double.tex','cor18.patch']:
                    need(hashed(work/file)==hashed(src/file),file)
            patched(args.base,path,work,peano)
            if args.print:
                printed(work,src/ref,pages)
    if args.six:
        f=args.six.resolve()
        need(hashed(f)=='f821934d5bdcbc3ad23c4be0e3212cf0d88da4b216a1fd209a2d1ac06b5ad14e','six-shell source')
        src=here/'editor/six'
        for script,receipt in [('verify_six','verified'),('controls','controls')]:
            data=run([sys.executable,'-B','-I',script+'.py',str(f)],cwd=src,check=True,stdout=-1).stdout
            need(data==(src/(receipt+'.txt')).read_bytes(),script)
            print('matched',script,sha256(data).hexdigest(),flush=True)
    for label in ['editor/six/dimension','short/check','editor/check','review/short-check/check_short',
                  'rank/check_dimension','review/check_cor18','review/check_simplex',
                  'review/eight-proof/verify_eight','review/eight-proof/controls']:
        name=here/label
        data=run([sys.executable,'-B','-I',name.name+'.py'],cwd=name.parent,
                 check=True,stdout=-1).stdout
        need(data==name.with_suffix('.txt').read_bytes(),label)
        print("matched",label,sha256(data).hexdigest(),flush=True)


if __name__=='__main__':
    main()
