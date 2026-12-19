"""Tag 3 in cfsg-v2.0.0 §3. Raw signed moves and the three lists.

Reference code for finite examples. The word problem for an arbitrary
presentation is not a subroutine. The checker reads the paths provided.
Very large numerical records can require correspondingly large resources.
"""
from dataclasses import dataclass
from functools import lru_cache
from hashlib import sha256
from pathlib import Path
import json
from cyclic import natural, group, encode, triple, split3, beta
from catalogue import bijective_product

def inverse(w):
    return tuple(a^1 for a in reversed(w))

def word(w,letters):
    return type(w) is tuple and all(natural(a) and a<letters for a in w)

@dataclass(frozen=True)
class Presentation:
    generators: int
    relators: tuple
    def __post_init__(self):
        if (not natural(self.generators) or type(self.relators) is not tuple or
                any(not word(w,self.alphabet) for w in self.relators)):
            raise ValueError("invalid presentation")
    @property
    def alphabet(self):
        return 2*self.generators
    @property
    @lru_cache(40)
    def moves(self):
        return (frozenset((i,i^1) for i in range(self.alphabet)) |
                frozenset(self.relators) | frozenset(map(inverse,self.relators)))
    def step(self,u,v):
        if not (word(u,self.alphabet) and word(v,self.alphabet)): return False
        if len(u)>len(v): u,v=v,u
        d=len(v)-len(u)
        return any(u[:j]==v[:j] and u[j:]==v[j+d:] and v[j:j+d] in self.moves
                   for j in range(len(u)+1))
    def derives(self,path,source,target):
        return (type(path) is tuple and len(path)>=1 and path[0]==source and
                path[-1]==target and word(path[0],self.alphabet) and
                all(self.step(a,b) for a,b in zip(path,path[1:])))

@lru_cache(1)
def catalogue():
    data=(Path(__file__).resolve().parent/"catalogue_data"/"words.json").read_bytes()
    if sha256(data).hexdigest()!="49deba8cdf3efdaafbc7f5da4c3053b41745c6ae8dbeac0a8806197c4fb5d198":
        raise ValueError("wrong relator file")
    rows=json.loads(data)["rows"]
    if len(rows)!=26: raise ValueError("wrong catalogue length")
    return tuple(Presentation(r["generators"],tuple(map(tuple,r["words"]))) for r in rows)

def encode_list(xs):
    xs=tuple(xs)
    return triple(len(xs),*encode(xs))
def decode_list(t,expected=None):
    size,b,c=split3(t)
    if c==0 or (expected is not None and size!=expected):
        raise ValueError("list stride or length")
    return tuple(beta(b,c,i) for i in range(size))

def signed(T,images):
    return tuple(a for x in images for a in (x,next(y for y in range(len(T)) if T[x][y]==0)))

def evaluate(T,symbols,w):
    h=0
    for a in w: h=T[h][symbols[a]]
    return h

@dataclass(frozen=True)
class Paths:
    images: tuple
    lifts: tuple
    transitions: tuple
    def accepts(self,T,P):
        n=len(T)
        if (not group(T) or any(type(a) is not tuple for a in
                (self.images,self.lifts,self.transitions)) or
                len(self.images)!=P.generators or len(self.lifts)!=n or
                len(self.transitions)!=n*P.alphabet or
                any(not natural(x) or x>=n for x in self.images) or self.lifts[0]!=()):
            return False
        symbols=signed(T,self.images)
        if any(evaluate(T,symbols,w)!=0 for w in P.relators): return False
        if any(not word(w,P.alphabet) or evaluate(T,symbols,w)!=h
               for h,w in enumerate(self.lifts)): return False
        for h in range(n):
            for a,g in enumerate(symbols):
                path=self.transitions[h*P.alphabet+a]
                if not P.derives(path,self.lifts[h]+(a,),self.lifts[T[h][g]]):
                    return False
        return True

    def payload(self):
        rows=encode_list(encode_list(map(encode_list,path)) for path in self.transitions)
        return triple(encode_list(self.images),encode_list(map(encode_list,self.lifts)),rows)
    @classmethod
    def unpack(cls,n,P,t):
        a,b,c=split3(t)
        images=decode_list(a,P.generators)
        lifts=tuple(map(decode_list,decode_list(b,n)))
        transitions=tuple(tuple(map(decode_list,decode_list(x)))
                          for x in decode_list(c,n*P.alphabet))
        return cls(images,lifts,transitions)
    def transport(self,T,Y,phi,P):
        if not self.accepts(T,P) or not bijective_product(T,Y,phi):
            raise ValueError("source certificate or isomorphism")
        back=[None]*len(T)
        for i,j in enumerate(phi): back[j]=i
        obj=Paths(tuple(phi[x] for x in self.images),tuple(self.lifts[h] for h in back),
                  tuple(self.transitions[h*P.alphabet+i] for h in back for i in range(P.alphabet)))
        if not obj.accepts(Y,P): raise ArithmeticError("certificate transport failed")
        return obj

def hit3(T,z):
    if not natural(z): return False
    try:
        f,i,payload=split3(z)
        if f!=3 or i>=26: return False
        P=catalogue()[i]
        return Paths.unpack(len(T),P,payload).accepts(T,P)
    except ValueError: return False

def compare(T,first,Y,second,P):
    """The two evaluation maps in v2 §3, for supplied numerical path lists."""
    if not (first.accepts(T,P) and second.accepts(Y,P)):
        raise ValueError("invalid presentation certificate")
    a,b=signed(T,first.images),signed(Y,second.images)
    f=tuple(evaluate(Y,b,w) for w in first.lifts)
    g=tuple(evaluate(T,a,w) for w in second.lifts)
    if not (bijective_product(T,Y,f) and bijective_product(Y,T,g)
            and all(g[y]==x for x,y in enumerate(f))):
        raise ArithmeticError("comparison failed")
    return f,g
