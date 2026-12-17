"""Finite diagnostics for the integrated Hales-Jewett paper (no PA proof oracle)."""
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import combinations, product
from math import comb, factorial, gcd
from math import isqrt
import subprocess
import sys

from protocol_a import OPTIONS
from release_text import ROOT, require, reject

H = ROOT / 'research/polynomial-density-hales-jewett'
FU = H / 'finite-uniform'


def prior(name):
    args = ['checks/'+name+'.py']
    if name == 'counts':
        args += ['../join/drafts/02/ordered-squares.tex']
    p = subprocess.run([sys.executable, *OPTIONS, *args], cwd=FU,
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    data = p.stdout.replace(b'\r\n', b'\n')
    require(p.returncode == 0 and data == (FU/'checks'/(name+'.txt')).read_bytes(),
            'earlier check ' + name + '\n' + data.decode('utf8','replace')[-450:])
    print(name,sha256(data).hexdigest(),flush=True)


def positions(n, symmetric):
    return [(i,j) for i in range(n) for j in range(n) if not symmetric or i <= j]


def mask(n, B, symmetric):
    return sum(1 << k for k,(i,j) in enumerate(positions(n,symmetric)) if i in B and j in B)


def verify_patch(x, y, m):
    require(x ^ y == m and y & m == m and m != 0,'principal square')


def change():
    # Encode both physical cubes, allowing unequal logical block sizes only
    # in the ordered-tuple multiplicity test below.
    total = 0
    for symmetric,n,h in product((True,False),range(1,4),range(1,4)):
        cells = positions(n,True)
        addr = {v:k for k,v in enumerate(cells)}
        bits = [addr[tuple(sorted((i//h,j//h)))] for i,j in positions(n*h,symmetric)]
        def lift(x):
            return sum(((x>>k)&1) << j for j,k in enumerate(bits))
        for selection in range(1,1<<n):
            B = [i for i in range(n) if selection>>i & 1]
            b = mask(n,B,True)
            side = {j for j in range(n*h) if j//h in B}
            physical = mask(n*h,side,symmetric)
            require(len(side)==h*len(B),'union')
            for x in range(1 << len(cells)):
                if not x & b:
                    verify_patch(lift(x),lift(x|b),physical)
                    total+=1
    reject('principal square',verify_patch,0,0b1101,0b1111)
    reject('principal square',verify_patch,0b1111,0,0b1111)
    reject('principal square',verify_patch,0,0,0)
    print(total,'binary lifts. Rejected one orientation, reversed fillings and empty change.')


def successive():
    # At two sites enumerate every family. After requiring both values on
    # the first singleton, average over the mixed bits. At a second singleton
    # both completions must pass under one and the same mixed assignment.
    tested = squares = mixed = 0
    for sym in (False, True):
        a,b = (mask(2,[i],sym) for i in (0,1))
        words = range(1 << len(positions(2,sym)))
        choices = [x for x in words if not x & (a|b)]
        changes = [a,b,mask(2,[0,1],sym)]
        for family in range(1<<len(words)):
            good = [bool((family>>x)&1) for x in words]
            after = [good[x&~a] and good[x|a] for x in words]
            counts = [int(after[x])+int(after[x|b]) for x in choices]
            require(2*sum(counts)==sum(after) and max(counts)*len(counts)>=sum(counts),
                    'mixed average')
            successes = sum(all(good[x|z] for z in (0,a,b,a|b)) for x in choices)
            require(successes==counts.count(2),'common exterior')
            squares += successes
            mixed += (not successes and any(after[x] for x in choices)
                      and any(after[x|b] for x in choices))
            # Compare the sum of C_B with the mean over *all* words,
            # including the already forced coordinates.
            for m in changes:
                count = sum(good[x] and good[x|m] for x in words if not x&m)
                full = sum(good[x&~m] and good[x|m] for x in words)
                require(full == count << m.bit_count(), 'exterior mass')
            tested+=1
    require(mixed>0,'different exteriors control')
    print(tested,'families,',squares,'simultaneous completions,',mixed,
          'counterexamples to using different exteriors.')


def ordered_weights():
    # Different levels have independent letters, including repeated sites.
    total = 0
    for n in range(1,5):
        for d in range(1,5):
            cells = [tuple(product(range(n),repeat=j)) for j in range(1,d+1)]
            for bits in range(1,1<<n):
                B = {i for i in range(n) if bits>>i & 1}
                sizes = [sum(set(c)<=B for c in layer) for layer in cells]
                for q in (1,2,4,5):
                    for coeff in product(range(q), repeat=d):
                        left = sum(a*c for a,c in zip(sizes,coeff))%q
                        right = sum((len(B)**j)*c for j,c in enumerate(coeff,1))%q
                        require(left==right,'weight')
                        total+=1
    require(len(positions(2,True)) != 2**2,'orbit multiplicity control')
    for r in range(1,8):
        n = 2*(r+1)*factorial(r)
        moduli = [1+factorial(r)*(2*n//factorial(r)+j) for j in range(1,r+1)]
        require(all(2*n <= m <= 3*n for m in moduli) and
                all(gcd(i,j)==1 for i,j in combinations(moduli,2)), 'cyclic moduli')
    for n in range(1,11):
        for a,b in product(range(1,n+1),repeat=2):
            for t in range(-n+1,n):
                require(((a+t-b)%(2*n)==0)==(a+t==b),'no wrap')
    require((3+1-1)%3==0 and 3+1!=1, 'wrap control')
    for q in range(1,13):
        for d in range(1,6):
            for h in range(1,28):
                v = tuple(pow(h,j,q) for j in range(1,d+1))
                o = (0,)*d
                require(len({(o,o),(v,o),(o,v)}) == (3 if h%q else 1), 'corner')
    print(total,'ordered weight identities. Checked box embeddings, incorrect orbit count and wrap.')


def lower_mean():
    # For a two-site alphabet {0,1}, all words and every size, compare
    # a translated product against a direct stationary finite sum.
    cases = 0
    cells = [(0,),(1,),*positions(2,False)]
    W = 1 << len(cells)
    for q in range(1,5):
        for a,b in product(range(q),repeat=2):
            pay = [a,a,b,b,b,b]
            def weight(x):
                return sum(v for i,v in enumerate(pay) if x>>i & 1)%q
            ws = [weight(x) for x in range(W)]
            for B in ({0},{1},{0,1}):
                m = sum(1<<i for i,c in enumerate(cells) if set(c)<=B)
                t = (a*len(B)+b*len(B)**2)%q
                pairs = [(ws[x&~m],ws[x|m]) for x in range(W)]
                require(all((y-z)%q==t for z,y in pairs),'outside shift')
                for f in product(range(3),repeat=q):
                    translated = sum(f[(x+z)%q]*f[(x+y)%q]
                                     for z,y in pairs for x in range(q))
                    direct = W * sum(f[x]*f[(x+t)%q] for x in range(q))
                    require(direct==translated,'stationary mean')
                    cases+=1
    for h in range(1,17):
        for n in range(1,45):
            pairs = Counter(s*t for s in range(1,n//h+1) for t in range(1,h+1))
            require(all(0 < x <= n and y <= h for x,y in pairs.items()), 'multiplicity')
    # Scaled by 4 times the list length, the strict hypothesis of §85
    # forces enough entries at least delta/2 for the density theorem.
    for d in range(1,10):
        for entry in product(range(11),repeat=4):
            if sum(entry)>3*d:
                require(10*sum(2*x>=d for x in entry)>=d,'threshold')
    print(cases,'stationary sums. Checked dilation multiplicities and the density threshold.')


def triples():
    # On two sites the readout D0,D1,E01,F01,F10 uses five independent
    # physical bits. Loop pair letters and E10 are ignored.
    def read(z):
        return z[0],z[1],z[4],z[5],z[7]
    fibers = Counter(map(read,product((0,1),repeat=10)))
    require(len(fibers)==32 and set(fibers.values())=={32},'readout')
    triples = list(product((0,1),repeat=3))
    trials = 0
    for x,y in product(triples,repeat=2):
        for i,j,b in product((0,1),repeat=3):
            A,B,C = (x,y)[i],(x,y)[j],(x,y)[b]
            fixed = A[0],B[0],C[1],C[2],C[2]
            require(fibers[fixed]==32, 'fixed logical matrix')
            if i==j==b:
                require((fixed==(x[0],x[0],x[1],x[2],x[2]))==(i==0 or x==y),
                        'distinct triple')
            trials+=1
    for q in (1,2,3,8,32):
        for s in range(1,9):
            numer = sum(comb(s,i)*(q-1)**(s-i)*(i*q-s)**2 for i in range(s+1))
            require(Fraction(numer,s*s*q**s)==Fraction(q-1,s),'normalized probability')
        for d in (Fraction(1),Fraction(2,3),Fraction(1,13)):
            x = 4*q/(d*d)
            s = 1 + (x.numerator+x.denominator-1)//x.denominator
            require(Fraction(q,s) < d*d/4, 'strict margin')
    require(Fraction(2,8)==Fraction(1,4),'equality without extra list')
    print(trials,'prescribed matrices, all triple collisions and exact variance tests.')


def descriptions():
    def pair(x,y):
        return (x+y)**2+x
    def unpair(z):
        d = isqrt(z)
        x = z-d*d
        require(x <= d, 'pair')
        return x,d-x
    def carry(tree, level, i):
        require(0<=i<2**level, 'address')
        for j in range(level-1,-1,-1):
            tree=unpair(tree)[(i>>j)&1]
        return tree
    def check(sigma,record):
        size,s=unpair(sigma)
        depth=(size-1).bit_length()
        require(len(record)<=size,'length')
        for j,x in enumerate(record):
            require(x==carry(s,depth,j),'specified instruction')
    for n in range(1,34):
        cells=[pair(i%4,3*i+1) for i in range(n)]
        layer=cells+[0]*((1<<(n-1).bit_length())-n)
        while len(layer)>1:
            layer=[pair(a,b) for a,b in zip(layer[::2],layer[1::2])]
        root=pair(n,layer[0])
        for i in range(n+1):
            check(root,cells[:i])
        for i in range(n):
            bad=list(cells)
            bad[i]=pair(i%4,3*i+2)
            reject('specified instruction',check,root,bad)
        reject('length',check,root,cells+[0])
    require(5*2**20+20 < 2**23 and
            2**24*sum(2**(16*i) for i in range(33)) < 2**537 and 537 < 2**20,
            'syntax margins')
    require((ROOT/'releases/v1.39.0/density.tex').stat().st_size < 2**24, 'site count')
    print('Checked paired prefix reads of lengths 1 through 33. Rejected 561 changed rows and 33 longer records.')


def allowance():
    # Independent check of the constraints on counts. The grouping of the
    # proof into entries is a mathematical argument, not a program output.
    totals = [8*m+32*l+96 for m,l in [(18,0),(30,4),(30,1)]]
    require(totals==[240,464,368] and max(totals)<=480,'test levels')
    require(max(totals)+32==496 and 512-(max(totals)+32)==16,'reserve')
    for j in (16,32,2**40):
        for r in (1,min(512,j),j):
            t = 2*j+r+8
            require(4*t+2+r+4 < 20*j+100, 'tail')
    require(sum(totals)+32>512 and max(totals)+2*32>512,'restart control')
    print('Three rank totals',*totals,'and logical reserve 32. Adding another lift exceeds 512.')


if __name__=='__main__':
    require(__debug__ and sys.version_info >= (3,11),'use Python 3.11+ with assertions')
    for name in ('cutoffs','trace'):
        prior(name)
    from math_replay import capture, bookkeeping, digest, COUNTS, verify
    verify('rank arithmetic', capture(bookkeeping), digest(COUNTS), False)
    print('Checked 33 ordered-square anchors and the rank arithmetic in the public sources.')
    allowance()
    descriptions()
    ordered_weights()
    lower_mean()
    change()
    successive()
    triples()
