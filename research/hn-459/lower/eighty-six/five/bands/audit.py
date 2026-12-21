"""Replay the order-86 supplement, checking the frozen ledgers and manuscript."""
from io import StringIO
from contextlib import redirect_stdout
from pathlib import Path
from fractions import Fraction as Q
import sys
import numpy as np
import verify,chain,second,exhaustive,assemble
root=Path(__file__).resolve().parent

def req(x,key):
 if not x:raise ArithmeticError(key)
def inputs():
 for line in (root/'INPUTS').read_text().splitlines():
  digest,rel=line.split('  ')
  req(assemble.pin(root/rel)==digest,'input '+rel)
 for d in ('active','fivesets'):
  folder=root.parent/d
  for line in (folder/'SHA256SUMS').read_text().splitlines():
   digest,rel=line.split('  ')
   req(assemble.pin(folder/rel)==digest,'input '+rel)
 print('input signatures verified')
def controls():
 _,s,d,y=chain.data(root/'profile.dat')
 # Lowering the degree-square coefficient gives a false inequality at
 # the actual three-chain maximum of sizes 2,2,3.
 rows=(root/'maxima.txt').read_text().splitlines()
 m={tuple(map(int,k)):int(v)for row in rows[1:]for k,v in [row.split()]}
 val=3*s+Q(1,2)*d+m[2,2,3]
 # d=7, t=4, u=7/2, so 2u-t=3 and t-u=1/2.
 want=lambda a:49*a+7*verify.bb+verify.cc
 req(want(1050000)<val<want(verify.aa),'coefficient control')
 req(want(verify.aa)-val==Q(112221,2),'slack')
 print('rejected coefficient 0.0105 at lengths 2,2,3')
 m=465
 D=2*(int(7140-4*Q(73*m-305*83,18))+m)
 u=Q(verify.aa*D+verify.bb*2*m+verify.cc*85,verify.H)
 req(verify.P*m+verify.PB*u/2>5,'edge-count control')
 print('rejected extension of the final numerical estimate to m=465')
 req(int(y.max())>0,'profile')
 try:chain.costs(y,7)
 except ArithmeticError:pass
 else:raise ArithmeticError('invalid angular divisor accepted')
 print('rejected a grid incompatible with the profile')
def replay(func,target):
 stream=StringIO()
 with redirect_stdout(stream):func()
 req(stream.getvalue().splitlines()==(root/target).read_text().splitlines(),'replay '+target)
 print('matched',target,flush=True)
def main():
 print('Python',sys.version.split()[0],'NumPy',np.__version__)
 inputs()
 assemble.audit((root/'order86.tex').read_text(encoding='utf8'))
 assemble.run()
 controls()
 replay(verify.run,'checks.txt')
 replay(exhaustive.main,'exhaustive.txt')
 replay(second.compare,'second.txt')
 print('PASS')
if __name__=='__main__':main()
