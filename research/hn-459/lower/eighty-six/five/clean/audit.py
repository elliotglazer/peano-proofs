"""Read-only audit for the pair manuscript and the standalone paper. Python 3.12, NumPy."""
from pathlib import Path
from contextlib import redirect_stdout
from io import StringIO
from fractions import Fraction as Q
import sys,re
import numpy as np
import endpoint,charges,degrees,matching
from endpoint import root,req
import strip,chain,assemble
sys.path.insert(0,str(root/'combination'))
import combine,limits

def inputs():
 for p in (root/'CALCULATIONS',root/'INPUTS',root.parent/'bands'/'SHA256SUMS',
           root.parent/'active'/'SHA256SUMS',root.parent/'fivesets'/'SHA256SUMS'):
  for line in p.read_text(encoding='utf8').splitlines():
   digest,rel=line.split('  ')
   req(assemble.pin(p.parent/rel)==digest,'input '+rel)
 print('all calculation pins and predecessor manifests matched')
def match(file,func):
 text=StringIO()
 with redirect_stdout(text):value=func()
 req(text.getvalue()==(root/file).read_text(encoding='utf8'),file)
 print(file,'matched')
 return value

def prices():
 q=next(l for l in (root/'degrees.txt').read_text().splitlines()if l.startswith('degree prices'))
 q=dict(enumerate(map(int,q.split()[4:]),5))
 req(set(q)==set(range(5,43)),'prices')
 for name in ('pairs466.tex','combination/lower.tex'):
  t=(root/name).read_text(encoding='utf8')
  rows=re.findall(r'q_d&([0-9&]+)',t)
  req([int(w)for row in rows for w in row.split('&')]==list(q.values()),name+' prices')
  req('250786' in t and '4998765595683' in t,'conclusion')
 # A feasible degree list in the relaxation. It need not be a unit-distance graph.
 seq=[48]+[22]*1+[14]*42+[6]*2+[5]*52
 req(len(seq)==98 and sum(seq)==930 and max(seq)<=(98-1)//2,'witness')
 req(all(sum(seq[:r])<=degrees.total(98,r)for r in range(1,99)),'prefix witness')
 high=sum(q[d] if d<=42 else 537*d for d in seq)
 req(high==250786,'relaxed optimum')
 need=Q(10270161*465,10**9)+Q(1779531*(high+30*52),2*10**12)
 req(need>5,'control for degree five')
 print('price tables, witness, and 30-unit increase of q_5 checked')

def main(proof,full=False):
 inputs()
 assemble.audit((root/'pairs466.tex').read_text(encoding='utf8'))
 combine.run()
 match('matching.txt',lambda:matching.check(Path(proof)))
 spec,s,b,z=chain.data(root.parent/'bands'/'profile.dat')
 req(spec==(2048,64,60,4,11)and int(z.max())==5560917,'apex dimensions')
 E=endpoint.load(root/'endpoint.dat')
 req(E.shape==(3,21600)and 0<=E.min()and E.max(axis=1).tolist()==[34747701,34747701,37535093],'endpoint dimensions')
 req(np.array_equal(E[0],E[1,::-1])and np.array_equal(E[2],E[2,::-1]),'reflections')
 req(not np.array_equal(E[0],E[0,::-1]),'control: missing mark swap')
 T=charges.load(root/'maxima.txt')
 req(sum(map(len,T.values()))==707,'angular row count')
 if full:
  print('regenerating inequalities on 21600 intervals',flush=True)
  a,c,u=strip.generate(*spec)
  req((a,c)==(s,b)and np.array_equal(z,u),'apex profile')
  req(np.array_equal(endpoint.raw(spec),E),'endpoint profile')
  req(charges.run(z,E)==T,'maxima')
  print('regenerated both profiles and all 707 angular entries')
 else:print('retained profiles and maxima read from pinned tables')
 rows=match('degrees.txt',degrees.main)
 req(max(rows)==(250786,98),'order maximum')
 prices()
 limits.main()
 print('PASS')
if __name__=='__main__':main(sys.argv[1],'--full' in sys.argv)
