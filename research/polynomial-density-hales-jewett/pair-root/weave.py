"""Check current article modules and arity source in the working proof."""
from pathlib import Path
from hashlib import sha256
import re
root=Path(__file__).resolve().parent
base=root.parent
modules=['pair-price/pair','pair-price/waves','pair-root/induction','pair-root/extreme',
         'pair-price/restore','pair-root/ambient','pair-price/split','lower-pair/select',
         'diffuse-pair/covariance','diffuse-pair/gaussian','diffuse-pair/edges','diffuse-pair/moments',
         'compact-pair/extract','energy-pair/purity','energy-pair/radical','atom-pair/atom',
         'pair-root/labels','poisson/poisson','pair-root/intensity','pair-root/counts']
optional=['pair-price/affine','compact-pair/reduce','pair-price/transport',
          'pair-root/orbit','finite-field/counts','lagrange/algebra','lagrange/linked',
          'frames/geometry','frames/frames','angular/angular','lower-pair/profile',
          'compact-pair/diagonal','pair-root/mix','pair-price/diagram','lower-pair/shear',
          'lagrange/law','finite-tail/tail','pair-root/transfer','pair-root/end']
build=root/'build'
build.mkdir(exist_ok=True)
source=base/'arity-join/drafts/02/arity-pa.tex'
raw=source.read_text()
assert sha256(raw.encode()).hexdigest().startswith('c32efcb6')
a,b=raw.split(r'\begin{thebibliography}')
a=a.replace(r'\date{17 December 2026. Conditional manuscript}',r'\date{17 December 2026. Conditional manuscript with working appendices}')
selections=[source]+[base/(m+'.tex') for m in modules+optional if (base/(m+'.tex')).exists()]
assert all(base/(m+'.tex') in selections for m in modules)
p=a+'\n\n'+r'\part{Working appendices on the pair hypothesis}'+'\n\n'
p+='\n\n'.join(m.read_text().rstrip() for m in selections[1:])
p+='\n\n'+r'\begin{thebibliography}'+b.replace(r'\end{thebibliography}',r"""\bibitem{R34}
\emph{Square changes in dense binary arrays in Peano arithmetic},
Peano Proofs v1.30.0, 17 December 2026.
\end{thebibliography}""")
p=p.replace(r'\part{Working appendices on the pair hypothesis}',r'\section*{Working appendices on the pair hypothesis}')
labs=re.findall(r'\\label\{([^}]+)\}',p)
refs=re.findall(r'\\(?:eq)?ref\{([^}]+)\}',p)
print('lines',len(p.splitlines()),'refs',len(refs),'labels',len(labs))
print('missing',sorted(set(refs)-set(labs)))
print('duplicate',sorted(set(i for i in labs if labs.count(i)>1)))
(build/'MANIFEST.txt').write_text(''.join(f'{sha256(m.read_bytes()).hexdigest()}  {m.relative_to(base)}\n' for m in selections))
(build/'combined.tex').write_text(p)

