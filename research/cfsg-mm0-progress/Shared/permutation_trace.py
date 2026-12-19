"""Build and replay the bounded tag-1 witness for the saved numerical A5 input."""
from pathlib import Path
from hashlib import sha256
from itertools import permutations
from argparse import ArgumentParser
from catalogue import Hit, even, hit01
from packed import encode_tree, reads, decode
from cyclic import group, natural, split3
import json

def add_pair(x,y): return (x+y)**2+x
def unpack(t,root):
    u=root(t)
    a=t-u*u
    if a>u: raise ValueError("not a pair")
    return a,u-a

def trace(i):
    result=[]
    rows=[]
    for p in permutations(range(i)):
        if even(p):
            result.extend(p)
            rows.append(p)
    for p in rows:
        count=0
        result.append(count)
        for j in range(i):
            for k in range(i):
                count+=int(j<k and p[j]>p[k])
                result.append(count)
    f=1
    result.append(f)
    for j in range(i):
        f*=j+1
        result.append(f)
    return result

def accepts(T,i,phi,L):
    n=len(T)
    if not natural(i) or not 5<=i<=n or not group(T): return False
    if len(phi)!=n or not all(map(natural,phi)) or sorted(phi)!=list(range(n)): return False
    s=i*i+1
    base=n*i+n*s
    if len(L)!=base+i+1 or not all(map(natural,L)): return False
    if L[base]!=1 or L[-1]!=2*n or any(L[base+j]>2*n or
            L[base+j+1]!=L[base+j]*(j+1) for j in range(i)): return False
    rows=[L[j*i:(j+1)*i] for j in range(n)]
    for x,p in enumerate(rows):
        if sorted(p)!=list(range(i)): return False
        if x and rows[x-1]>=p: return False
        c=L[n*i+x*s:n*i+(x+1)*s]
        if c[0]!=0 or c[-1]%2 or c[-1]//2>=s: return False
        for k in range(s-1):
            a,b=divmod(k,i)
            if c[k]>=s or c[k+1]!=c[k]+(a<b and p[b]<p[a]): return False
    return all(rows[phi[T[x][y]]][j]==rows[phi[x]][rows[phi[y]][j]]
               for x in range(n) for y in range(n) for j in range(i))

def verify(T,Z,root):
    try:
        raw,rec=unpack(Z,root)
        f,fields=unpack(raw,root)
        if f!=1: return False
        i,record=unpack(fields,root)
        n,p=unpack(record,root)
        B,C=unpack(p,root)
        length,p=unpack(rec,root)
        P,Q=unpack(p,root)
        if n!=len(T) or i<5 or i>n or C<=0 or Q<=0: return False
        if length!=n*i+n*(i*i+1)+i+1: return False
        return accepts(T,int(i),reads(B,C,int(n)),reads(P,Q,int(length)))
    except ValueError: return False

def target(folder,write):
    from gmpy2 import mpz,isqrt
    info=json.loads((folder/"a5.json").read_bytes())
    data=(folder/"a5.b").read_bytes()
    assert sha256(data).hexdigest()==info["b_sha256"]
    n=info["n"]
    T=decode(n,mpz.from_bytes(data,"big"),mpz(info["c_hex"],16))
    raw=int(info["answer_hex"],16)
    assert T and hit01(T,raw)
    h=Hit.unpack(n,raw)
    L=trace(h.index)
    P,Q,_=encode_tree(L,mpz)
    assert reads(P,Q,len(L))==L
    z=add_pair(mpz(raw),add_pair(len(L),add_pair(P,Q)))
    print("A5 trace",len(L),"cells, P",P.bit_length(),"bits, Q",Q.bit_length(),"bits")
    print("Packed answer and trace",z.bit_length(),"bits")
    out=z.to_bytes((z.bit_length()+7)//8,"big")
    digest=sha256(out).hexdigest()
    print("Unsigned big-endian bytes",len(out),"SHA-256",digest)
    assert verify(T,z,isqrt)
    assert not verify(T,z+1,isqrt)
    assert not verify(T,add_pair(mpz(raw),add_pair(len(L)-1,add_pair(P,Q))),isqrt)
    assert not verify(T,add_pair(mpz(raw),add_pair(len(L),add_pair(P+1,Q))),isqrt)
    assert not verify(T,add_pair(mpz(raw),add_pair(len(L),add_pair(P,mpz(0)))),isqrt)
    path=folder/"a5.trace"
    if write: path.write_bytes(out)
    assert path.read_bytes()==out
    print("Input, ordinary answer, trace and packed integer agree. Rejected four numerical edits.")

def tests():
    from catalogue import permutation_table
    T=permutation_table(5)
    L=trace(5)
    phi=list(range(60))
    assert len(L)==1866 and accepts(T,5,phi,L)
    for j in range(len(L)):
        bad=L[:]
        bad[j]+=1
        assert not accepts(T,5,phi,bad),j
    swap=L[:]
    swap[:10]=L[5:10]+L[:5]
    swap[300:352]=L[326:352]+L[300:326]
    assert not accepts(T,5,phi,swap)
    duplicate=L[:]
    duplicate[:5]=duplicate[5:10]
    duplicate[300:326]=duplicate[326:352]
    assert not accepts(T,5,phi,duplicate)
    T_op=tuple(zip(*T))
    assert not accepts(T_op,5,phi,L)
    inv=[row.index(0) for row in T]
    assert accepts(T_op,5,inv,L)
    assert not accepts(T,6,phi,L)
    print("1866 cell increments rejected, plus row order, duplicate, degree and composition tests.")
if __name__=="__main__":
    if not __debug__: raise RuntimeError("enable assertions")
    a=ArgumentParser()
    a.add_argument("--write",action="store_true")
    a.add_argument("--a5",type=Path)
    a.add_argument("--small",action="store_true")
    args=a.parse_args()
    if args.a5: target(args.a5,args.write)
    if args.small or not args.a5: tests()
