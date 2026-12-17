"""HL-T2. Coordinate lines, signed dependence and monomial controls over F2."""
from fractions import Fraction as Q
from itertools import product
from math import prod

def require(ok):
    if not ok:
        raise ArithmeticError("line relation failed")

def lines(n,p):
    # An independent sign at each vertex. Multiplication is XOR of bit masks.
    verts = list(product(range(p),repeat=n))
    axis = []
    all_lines = []
    for j in range(n):
        for x in product(range(p),repeat=n-1):
            axis.append(j)
            all_lines.append(sum(1<<h for h,y in enumerate(verts)
                                 if y[:j]+y[j+1:] == x))
    require(len(axis)==n*p**(n-1))
    basis = {}
    rejected = parallel = 0
    for i,v in enumerate(all_lines):
        w = v
        support = 1<<i
        while w:
            lead = w.bit_length()-1
            if lead not in basis:
                basis[lead] = (w,support)
                break
            old, coeff = basis[lead]
            w ^= old
            support ^= coeff
        if w:
            continue
        rejected += 1
        pieces = [0]*p
        other_parallel = 0
        for k in range(i):
            if (support>>k)&1:
                edge = all_lines[k]
                if axis[k] == axis[i]:
                    require(not edge&v)
                    other_parallel += 1
                else:
                    require(len({x[axis[i]] for h,x in enumerate(verts) if edge>>h&1})==1)
                for h,x in enumerate(verts):
                    if edge>>h&1:
                        pieces[x[axis[i]]] ^= 1<<h
        # Other parallel terms cancel their own detecting products.
        # The projected right side must have exactly one sign per endpoint.
        for letter, piece in enumerate(pieces):
            expected = sum(v&(1<<h) for h,x in enumerate(verts) if x[axis[i]]==letter)
            require(piece == expected and piece>0)
        parallel += (other_parallel>0)
    require(len(basis)==len(verts)-(p-1)**n)
    return len(axis),len(basis),rejected,parallel

def controls():
    # Six independent signs, one cell of size 7 in a nonlinear quantizer.
    bits = list(product((-1,1),repeat=6))
    cell = [x for x in bits if sum(x)>=4]
    require(len(cell)==7)
    bias = [Q(sum(x[j] for x in cell),len(cell)) for j in range(6)]
    riesz = [prod(1+s*v/2 for s,v in zip(bias,x)) for x in bits]
    require(sum(riesz)==len(bits))
    dep = [x[0]*x[1] for x in bits]
    extra = Q(sum(x[0]*x[1] for x in cell),len(cell))
    require(sum(u*(1+extra*v/2) for u,v in zip(riesz,dep))!=len(bits))
    signs = [(a,b,a*b) for a,b in product((-1,1),repeat=2)]
    require(all(sum(r[j] for r in signs)==0 for j in range(3)))
    require(all(sum(r[i]*r[j] for r in signs)==0 for i,j in ((0,1),(0,2),(1,2))))
    require(sum(prod(r) for r in signs)==4)
    # Two equal biased signs are perfect. Proper independence is vacuous at m=2.
    require(Q(sum((1,1,1,-1)),4)==Q(1,2))
    bad = ((1,1),(1,-1))
    require(sum(map(sum,bad))!=0 and bad[0][0]*bad[1][1]!=bad[1][0]*bad[0][1])

def main():
    for p in (1,2,3):
        for n in range(1,5):
            size, rank, rejected, nontrivial = lines(n,p)
            print(f"p={p} n={n} lines={size} rank={rank} relations={rejected} parallel={nontrivial}")
    controls()
    print("Riesz mean on independent family = 1; dependent, full-role, m=2 and nonsplit controls passed")

if __name__=='__main__':
    main()
