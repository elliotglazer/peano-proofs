"""Rational integration for the extended midpoint test."""
from refine import check,setup
from fractions import Fraction as Q
import sys

def bounds(folder,scale,M,K):
    _,a=setup(folder,scale)
    w,u=a.w,a.u
    p0=16*a.atan(Q(1,5),10)-4*a.atan(Q(1,239),11)
    p1=16*a.atan(Q(1,5),11)-4*a.atan(Q(1,239),10)
    t0=2*a.atan(Q(1,12),8)
    check(0<a.rho0 and a.rho0**2<3<a.rho1**2, 'root')
    check(3<p0<p1<4 and 0<t0<1 and w*w+u*u==1 and u/(1+w)==Q(1,12),'parameters')
    I=(Q(7,4)*w*u+(Q(1,4)-2*w*w)*t0+(2*w*w+Q(1,2))*p1/6
                     -a.rho0*(Q(5,4)*w*w-Q(3,2)*w+1))
    J,cells=a.area(M,K)
    value=4*(I-J/2)/(p0*w*w)
    print('mesh',scale,'subdivision',M,K,'boxes',cells)
    print('J >=',J,flush=True)
    print('p <=',value,flush=True)
    print('5/p >=',float(5/value),flush=True)
    check(0<value and 458*value<5, '459-pair comparison')

if __name__=='__main__':
    bounds(sys.argv[1],*map(int,sys.argv[2:]))
