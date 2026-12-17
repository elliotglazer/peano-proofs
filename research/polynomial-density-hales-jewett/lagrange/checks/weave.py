"""Compile-check fixture for the local files of the shared working manuscript."""
from hashlib import sha256
from pathlib import Path
here=Path(__file__).resolve().parent.parent
root=here.parent
base='arity-join/drafts/02/arity-pa.tex'
body, references = (root/base).read_text().split(r'\begin{thebibliography}')
sources=[base]+[s+'.tex' for s in """
pair-price/pair pair-price/waves pair-root/induction pair-root/extreme
pair-price/restore pair-root/ambient pair-price/split lower-pair/select
diffuse-pair/covariance diffuse-pair/gaussian diffuse-pair/edges diffuse-pair/moments
compact-pair/extract energy-pair/purity energy-pair/radical atom-pair/atom
pair-root/labels poisson/poisson pair-root/intensity pair-root/counts
pair-price/affine compact-pair/reduce pair-price/transport
pair-root/orbit finite-field/counts lagrange/algebra lagrange/linked
frames/geometry frames/frames angular/angular lower-pair/profile
compact-pair/diagonal pair-root/mix pair-price/diagram lower-pair/shear
lagrange/law finite-tail/tail pair-root/transfer pair-root/end
""".split()]
texts = {s:(root/s).read_bytes() for s in sources}
body += '\n'.join(texts[s].decode() for s in sources[1:])
body += '\n'+r'\begin{thebibliography}'+references.replace(r'\end{thebibliography}',r"""\bibitem{R34} \emph{Square changes in dense binary arrays in Peano arithmetic}, Peano Proofs v1.30.0.
\end{thebibliography}""")
build=here/'build'
build.mkdir(exist_ok=True)
(build/'read.tex').write_text(body)
(build/'inputs.sha256').write_text(''.join(sha256(data).hexdigest()+'  '+s+'\n' for s,data in texts.items()))
print(sha256(body.encode()).hexdigest(), ' build/read.tex')
