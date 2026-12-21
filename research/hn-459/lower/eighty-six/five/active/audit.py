"""Protocol replay. Python 3.11 or later, standard library only."""
from pathlib import Path
from hashlib import sha256
from io import StringIO
from contextlib import redirect_stdout
import re,runpy,sys
root=Path(__file__).resolve().parent
def digest(p):
 return sha256(p.read_bytes().replace(b'\r\n',b'\n')).hexdigest()
def req(x,desc):
 if not x:raise ArithmeticError(desc)
def article():
 t=(root/'triangles.tex').read_text(encoding='utf8')
 b=re.findall(r'\\bibitem\{([^}]+)\}',t)
 c=re.findall(r'\\cite(?:\[[^]]*\])?\{([^}]+)\}',t)
 refs=re.findall(r'\\(?:eqref|ref)\{([^}]+)\}',t)
 labels=re.findall(r'\\label\{([^}]+)\}',t)
 req({k for r in c for k in r.split(',')}==set(b)=={'M','L','N'},'bibliography')
 req(set(refs)<=set(labels)and len(set(labels))==len(labels),'references')
 S=[]
 for op,name in re.findall(r'\\(begin|end)\{([^}]+)\}',t):
  if op=='begin':S.append(name)
  else:req(S.pop()==name,'environment')
 req(not S and t.count('{')==t.count('}'),'formats')
 print('manuscript',digest(root/'triangles.tex'),len(c),'citations',len(refs),'references')
def pins():
 for line in (root/'INPUTS').read_text().splitlines():
  sig,f=line.split('  ')
  req(digest(root/f)==sig,'pin '+f)
 print('relative inputs verified')
def controls():
 import forcing as fg
 from relative import boost
 import arc
 from fractions import Fraction as Q
 from math import floor,ceil
 fg.solver.setup(sys.argv[1])
 arc.controls()
 A=fg.solver.A
 S=fg.solver.S;R=A.R
 T=boost(fg.solver)((2,5,2))
 i=0
 for m in range(-30,31):
  for n in range(-30,31,3):
   def pt(a):
    t=Q(a,17)
    v=(t-1,1,-t)
    w=Q(6*R)*(1-t)/sum(z*z for z in v)
    return tuple(x+w*z for x,z in zip((2*R,-R,-R),v))
   p,q=pt(m),pt(n)
   if p==q:continue
   pts=(p,(0,0,0),q,p,tuple(-z for z in q))
   l=[floor(z)for x in pts for z in x];h=[ceil(z)for x in pts for z in x]
   result=T.compute(0,2,l,h)
   for value in ((0,0,0),tuple(x+y for x,y in zip(p,q))):
    req(any(all(L<=u<=H for L,H,u in zip(lo,hi,value))for lo,hi in result),'lost common point')
   i+=1
 print('relative controls',i,'rational paths')
 # A nonedge with direct and two-step bounds separated cannot survive.
 h[0]=l[0]=10*R
 req(not T.compute(0,2,l,h),'path control')
 print('rejected inconsistent path')
def replay():
 import forcing
 out=StringIO()
 with redirect_stdout(out):forcing.main(sys.argv[1])
 req(out.getvalue().splitlines()==(root/'checks.txt').read_text().splitlines(),'geometry replay')
 print('geometry matched checks.txt')
if __name__=='__main__':
 pins();article();controls()
 runpy.run_path(str(root/'area.py'),run_name='__main__')
 replay()
 print('PASS')
