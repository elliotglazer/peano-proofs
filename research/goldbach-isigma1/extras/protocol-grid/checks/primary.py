#!/usr/bin/env python3
"""Independent replay for the 4096-bit cover.
Use the sole 3152-bit hex word in a source or the isolated finite section.
Direct trial division and subsets of small integers replace the shifted sieve.
"""
import argparse, hashlib, math, pathlib, re

def check(x, key):
    if not x:
        raise ValueError(key)

def prime(n):
    if n < 2:
        return False
    return all(n % d for d in range(2, math.isqrt(n)+1))

def parse(path):
    matches = []
    for block in path.read_text(encoding='utf8').split(r'\begin{verbatim}')[1:]:
        h = ''.join(block.split(r'\end{verbatim}')[0].split())
        if re.fullmatch('[a-fA-F0-9]{788}', h):
            matches.append(h)
    check(len(matches)==1, 'hex block count')
    return matches[0].lower()

def audit(bits, detail=False):
    W = 7560
    B = 16*W
    H = 120120
    X = (1<<26)-1
    check(math.isqrt(X)==8191, 'root')
    P = {k for k in range(3,8192,2) if prime(k)}
    check(len(P)==1027,'prime count')
    check(len([p for p in P if p<=173])==39,'initial count')
    small = {4} | {p+q for p in P for q in P if q<=173}
    check(set(range(4,W+1,2))<=small,'initial even interval')
    ptr = 0
    def active():
        nonlocal ptr
        check(ptr < len(bits), 'word exhausted')
        b = bits[ptr]
        ptr += 1
        return int(b)
    A = [a for a in range(1,464) if math.gcd(a,W)==1]
    G = [a for a in range(1,104) if math.gcd(a,H)==1]
    first, later = [], []
    rows = []
    for i in range(1,16):
        start = ptr
        unmet = set(range(2,W+1,2))
        picked = []
        for a in A:
            if active():
                p = i*W-a
                check(prime(p),'composite even offset')
                picked.append(p)
                unmet = {t for t in unmet if t+a not in P}
            if not unmet:
                break
        check(not unmet, 'unfinished even interval')
        rows.append((i,ptr-start,len(picked)))
        (first if i==1 else later).extend(picked)
    check((ptr,len(first),len(later))==(1321,34,492),'first rows')
    check(set(first)<=P,'root row')
    shifts = [3]
    for i in range(1,559):
        for a in G:
            if active():
                p = i*H+a
                check(prime(p),'composite odd shift')
                shifts.append(p)
                break
        else:
            raise ValueError('unfinished odd shift')
    check((ptr,len(shifts))==(3152,559),'final rows')
    test = later+shifts[1:]
    check(len(test)==1050 and 8191<min(test) and max(test)<=X,'range')
    A0, M = math.prod(test), math.prod(P)
    check(A0 < (1<<(26*1050)) and math.gcd(A0,M)==1,'product')
    gaps = [y-x for x,y in zip(shifts,shifts[1:])]
    check(len(gaps)==558 and min(gaps)>0 and max(gaps)<=H+102<=B-2,'gaps')
    check(X-558*H==81903 and 4<=X-shifts[-1]<=B,'end')
    if detail:
        print('small primes',len(P),'bits of M',M.bit_length())
        print('rows (index,bits,ones)', rows)
        print('even and odd retained',len(first)+len(later),len(shifts)-1)
        print('large primes range',min(test),max(test),'bits of product',A0.bit_length())
        print('gcd',math.gcd(A0,M),'gaps',min(gaps),max(gaps),'terminal',X-shifts[-1])
        print('bits consumed',ptr,'ones',bits.count('1'))

def run():
    ap = argparse.ArgumentParser()
    ap.add_argument('source',type=pathlib.Path)
    a = ap.parse_args()
    h = parse(a.source)
    bits = format(int(h,16),'03152b')[::-1]
    print('SHA256 lowercase hex, no whitespace',hashlib.sha256(h.encode()).hexdigest())
    audit(bits,True)
    for name,word in (('reverse',bits[::-1]),('truncation',bits[:-1]),
                      ('zero word','0'*len(bits)),('one word','1'*len(bits)),
                      ('first bit',str(int(bits[0])^1)+bits[1:])):
        try:
            audit(word)
        except ValueError as e:
            print('rejected',name,str(e))
        else:
            raise ValueError('unexpected acceptance '+name)
if __name__ == '__main__':
    run()
