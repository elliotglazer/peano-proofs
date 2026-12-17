"""Print a finite specification for a rational unit-distance graph.

The formula gives the full box before the optional minimality step.
The program never tries to allocate the box or its denominator.
"""
if not __debug__:
    raise RuntimeError('Run with Python assertions enabled')
from argparse import ArgumentParser
from fractions import Fraction
from math import lcm, prod
from pathlib import Path
import json

def recipe(d,table=False):
    if table:
        if not 5<=d<=24:
            raise ValueError("the numerical table covers dimensions 5 through 24")
        data=json.loads(Path(__file__).with_name('coefficients.json').read_text('utf8'))
        k=(1/Fraction(data[str(d)]['bound'])).__ceil__()-1
        crit=d%2 and d not in (7,11)
        U="2^(2^9822)" if crit else "2^9852"
        N="2^(2^(2^10000))" if crit else "2^(2^10000)"
        D=d
        K=str(k+1)
    else:
        if d<16:
            raise ValueError("Corollary 18 begins at dimension 16")
        D=d-d%4
        K=f"2^{D-6} + 1"
        U=f"2^{6*D**2}"
        N=f"2^(2^{7*d**2})"
    return [
        f"Ambient dimension {d}, grid dimension D = {D}. Append {d-D} zeros.",
        f"Chromatic number at least {K}. Order strictly less than {N}.",
        f"u = {U}",
        "M = 2^20 * u, P0 = 2^160 * D^5 * u^2",
        "H(l) = 2^floor(5*l/4) for l = 1,2,...",
        "Q = P0^6 * product over H(l) < M of lcm(1,...,2^l)^floor((M-1)/H(l))",
        "a = 2^67 * D^2 * u^5 * Q",
        "Vertices are v/Q for integer v in [-a,a]^D, followed by the zero coordinates.",
        "Join v/Q and w/Q exactly when sum_i (v_i-w_i)^2 = Q^2.",
        "For equality with the stated colour count, delete the first vertex in",
        "lexicographic order whose removal leaves no colouring by one fewer",
        "colours. Test all assignments, restarting after each deletion. Stop",
        "when no further deletion is possible."
    ]

def control():
    # Check the finite-product compression on very small numbers of refinements.
    for M in range(1,129):
        terms=[]
        i=1
        while 2**(5*i//4)<M:
            terms.append((2**(5*i//4),lcm(*range(1,1+2**i))))
            i+=1
        a=prod(c for j in range(1,M) for h,c in terms if j%h==0)
        b=prod(c**((M-1)//h) for h,c in terms)
        assert a==b
    for d in range(16,513):
        D=4*(d//4)
        assert D-6>=d-9
        assert recipe(d)[1].startswith(f"Chromatic number at least 2^{D-6} + 1.")
        assert recipe(d)[2]==f"u = 2^{6*D**2}"
    for d in range(5,25):
        U="2^(2^9822)" if d in (5,9,13,15,17,19,21,23) else "2^9852"
        assert recipe(d,True)[2]=="u = "+U
    print("128 denominator products, 497 uniform and 20 table specifications checked")

if __name__=='__main__':
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('d',type=int,nargs='?')
    parser.add_argument('--table',action='store_true')
    parser.add_argument('--check',action='store_true')
    arg=parser.parse_args()
    if arg.check:
        control()
    elif arg.d is None:
        parser.error('give a dimension or --check')
    else:
        try:
            print(*recipe(arg.d,arg.table),sep='\n')
        except ValueError as ex:
            parser.error(str(ex))
