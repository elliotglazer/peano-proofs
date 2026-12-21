"""Run the full matching checks, comparing with the retained outputs."""
from pathlib import Path
from hashlib import sha256
from contextlib import redirect_stdout
from io import StringIO
import re,sys,runpy

root=Path(__file__).resolve().parent
def h(p):return sha256(p.read_bytes().replace(b'\r\n',b'\n')).hexdigest()
def insist(v,key):
 if not v:raise ArithmeticError(key)
def article():
 t=(root/'matching.tex').read_text(encoding='utf-8')
 labels=re.findall(r'\\label\{([^}]+)\}',t)
 refs=re.findall(r'\\(?:eqref|ref)\{([^}]+)\}',t)
 used=re.findall(r'\\cite(?:\[[^]]*\])?\{([^}]+)\}',t)
 bib=re.findall(r'\\bibitem\{([^}]+)\}',t)
 insist(set(used)==set(bib)=={'L','N'},'bibliography')
 insist(len(labels)==len(set(labels))and set(refs)<=set(labels),'references')
 stack=[]
 for op,env in re.findall(r'\\(begin|end)\{([^}]+)\}',t):
  if op=='begin':stack.append(env)
  else:insist(stack.pop()==env,'environments')
 insist(not stack and t.count('{')==t.count('}'),'nesting')
 for n in ['arcs.tex','cross.tex']:
  u=(root/n).read_text(encoding='utf-8')
  if n=='arcs.tex':u=u.split('This completes the proof')[0]
  insist(u in t,n)
 print('article',h(root/'matching.tex'),len(labels),'labels',len(refs),'references',len(used),'citations')
def task(filename,target,args):
 out=StringIO();old=sys.argv
 sys.argv=[filename,*args]
 try:
  with redirect_stdout(out):runpy.run_path(str(root/filename),run_name='__main__')
 finally:sys.argv=old
 def lines(t):return [r.rstrip()for r in t.strip().splitlines()]
 got=lines(out.getvalue())
 expect=lines((root/target).read_text(encoding='utf-8'))
 insist(got==expect and got[-1]=='PASS','output mismatch '+target)
 print(filename,'matched',target,len(got),'lines',flush=True)
def main():
 archive=str(Path(sys.argv[1]).resolve())
 article()
 task('geometry.py','verification.txt',[archive])
 task('solver.py','short.txt',[archive])
 task('cross.py','cross.txt',[])
 print('PASS')
if __name__=='__main__':main()
