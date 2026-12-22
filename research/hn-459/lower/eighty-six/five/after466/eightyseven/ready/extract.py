"""Numerical extraction of a rational certificate. Only the output is needed for verification."""
from pathlib import Path
from math import factorial
import numpy as np
from scipy.special import jv
import ada3

def extract(source,target):
    a=ada3.Shape(B=7,K=10,H=12,J=32,mode='pow',g=0)
    a.reload(source)
    p=10**17
    def scaled(row):return [round(float(x)*p)for x in row]
    rows=[[10,16,96,p],[10000,-39422,423526],[10**9]+[round(float(x)*1e9)for x in a.x[2:a.W]]]
    for k,G in enumerate(a.gram):
        d,Q=np.linalg.eigh(G)
        keep=d>1.e-7
        V=Q[:,keep]*np.sqrt(d[keep])
        F=a.factors[k]@V[:-1]
        rows.append([k,V.shape[1]])
        rows.append(scaled(V[-1]))
        t=.955*np.arange(1,a.B)
        def jet(i):
            r=i/16
            if i:
                f=jv(k,t*r)/r**k
                u=-t*jv(k+1,t*r)/r**k
                v=t**2*jv(k+2,t*r)/r**k+u/r
            else:
                f=(t/2)**k/factorial(k)
                u=np.zeros_like(t)
                v=-f*t*t/(2*(k+1))
            return np.r_[1.,f]@F,(np.r_[0.,u]@F)/16,(np.r_[0.,v]@F)/256
        for i in range(96):
            l,u,v=jet(i)
            r,x,y=jet(i+1)
            B=[l,l+u/5,l+2*u/5+v/20,r-2*x/5+y/20,r-x/5,r]
            rows.append(scaled(np.asarray(B).ravel()))
    raw='\n'.join(' '.join(map(str,r))for r in rows)+'\n'
    target.write_bytes(raw.encode('ascii'))

if __name__=='__main__':
    extract(Path('ada3.npz'),Path('witness.txt'))
