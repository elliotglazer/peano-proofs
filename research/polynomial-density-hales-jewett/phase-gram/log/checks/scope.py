from pathlib import Path
import re,sys
files=sys.argv[1:]
s='\n'.join(Path(f).read_text() for f in files)
refs=set(re.findall(r'\\(?:eq)?ref\{(.*?)\}',s))
labels=re.findall(r'\\label\{(.*?)\}',s)
stub='\n'.join('\\label{'+x+'}' for x in sorted(refs-set(labels)))
bib=set(t for x in re.findall(r'\\cite(?:\[.*?\])?\{(.*?)\}',s) for t in x.split(','))
post='\n\\begin{thebibliography}{99}\n'+'\n'.join('\\bibitem{'+x+'} '+x for x in sorted(bib))+'\n\\end{thebibliography}' if bib else ''
Path('build/scope.tex').write_text(Path('../../arity/preamble.tex').read_text()+'\n\\begin{document}\n\\setcounter{section}{0}\n\\section{Stub}'+stub+'\n'+s+post+'\n\\end{document}\n')
print(f'{files} labels {len(labels)} refs {len(refs)} duplicate {len(labels)-len(set(labels))}')
