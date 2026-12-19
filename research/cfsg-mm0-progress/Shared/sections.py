"""Enumerate subgroups and sections of one finite table. Pure Python.

Masks use bit i for label i. Subgroup 1 has mask 1. The order of a
subgroup is the number of set bits. The order of a section is |U|/|V|.
"""
from dataclasses import dataclass
from functools import cached_property
from collections import Counter

from cyclic import group, abelian, make_ranks, pack_input, produce, out0
from catalogue import Hit, alternating_hit, bijective_product


def require(ok,message):
    if not ok: raise ValueError(message)


def elements(mask):
    while mask:
        bit=mask & -mask
        yield bit.bit_length()-1
        mask-=bit


def mask(labels):
    data=0
    for a in labels: data|=1<<a
    return data


def contained(H,K):
    return H & K == H


def order(pair):
    return pair[0].bit_count()//pair[1].bit_count()


@dataclass
class Quotient:
    table: tuple
    reps: tuple
    projection: dict


class Lattice:
    def __init__(self,T):
        require(group(T),"input is not a finite group table with identity at zero")
        self.T=T
        self.n=len(T)
        self.full=(1<<self.n)-1
        self.inv=tuple(row.index(0) for row in T)
        self.inverses=tuple(T[i] for i in self.inv)
        self.labels=tuple(range(self.n))
        self._quotients={}

    def generated(self,gs):
        active=[0]
        visited=1
        for x in active:
            t=self.T[x]
            for g in gs:
                y=t[g]
                bit=1<<y
                if not visited & bit:
                    visited|=bit
                    active.append(y)
        return visited

    @cached_property
    def generators(self):
        # Search every extension <H,g>. One g per H-double coset suffices.
        queue=[1]
        basis={1:()}
        for H in queue:
            if H==self.full: continue
            members=tuple(elements(H))
            if H.bit_count()*2==self.n:
                g=next(elements(self.full^H))
                if self.full not in basis:
                    basis[self.full]=basis[H]+(g,)
                    queue.append(self.full)
                continue
            candidates=self.full ^ H
            while candidates:
                g=next(elements(candidates))
                gs=basis[H]+(g,)
                K=self.generated(gs)
                if K not in basis:
                    require(K.bit_count()>=2*H.bit_count(),"extension failed to double")
                    basis[K]=gs
                    queue.append(K)
                for a in members:
                    row=self.T[self.T[a][g]]
                    candidates &= ~sum(1<<row[b] for b in members)
        require(self.full in basis,"incomplete subgroup lattice")
        return basis

    @cached_property
    def conjugate(self):
        # conjugate[g][x] = g^{-1} x g
        return tuple(tuple(self.inverses[g][self.T[x][g]] for x in self.labels)
                     for g in self.labels)

    @cached_property
    def normalizer(self):
        return {H:mask(g for g,c in enumerate(self.conjugate)
                       if all((1<<c[x])&H for x in gs))
                for H,gs in self.generators.items()}

    @cached_property
    def normals(self):
        return {U:tuple(V for V,N in self.normalizer.items() if contained(V,U) and contained(U,N))
                for U in self.generators}

    @cached_property
    def slots(self):
        pairs=[(U,V) for U,row in self.normals.items() for V in row]
        pairs.sort(key=lambda pair:(order(pair),*pair))
        require(pairs[-1]==(self.full,1),"last slot is not the root")
        d=self.n.bit_length()-1
        require(all(len(x)<=d for x in self.generators.values()),"too many generators")
        require(len(pairs)<=min(3**self.n,self.n**(2*d)),"too many sections")
        return tuple(pairs)

    @cached_property
    def simple(self):
        return frozenset((U,V) for U,V in self.slots if U!=V and
                         not any(V!=W!=U and contained(V,W) for W in self.normals[U]))

    @cached_property
    def nonabelian_simple(self):
        return frozenset(pair for pair in self.simple if not abelian(self.quotient(pair).table))

    def quotient(self,pair,reverse=False):
        """Reverse all nonidentity cosets when exercising the transport map."""
        key=(pair,reverse)
        if key in self._quotients: return self._quotients[key]
        U,V=pair
        require(V in self.normals[U],"not a normal pair")
        reps=[]
        proj={}
        labels=list(elements(U))
        if reverse: labels[1:]=reversed(labels[1:])
        subgroup=tuple(elements(V))
        for x in labels:
            if x not in proj:
                for v in subgroup:
                    y=self.T[x][v]
                    require(y not in proj,"overlapping cosets")
                    proj[y]=len(reps)
                reps.append(x)
        require(len(reps)==order(pair) and len(proj)==len(labels),"bad partition")
        T=tuple(tuple(proj[self.T[x][y]] for y in reps) for x in reps)
        result=Quotient(T,tuple(reps),proj)
        self._quotients[key]=result
        return result

    def required(self,pair):
        """Exactly the nonabelian simple subquotients with proper top in U/V."""
        U,V=pair
        return sorted(((W,Z) for W,Z in self.nonabelian_simple
                       if W!=U and contained(W,U) and contained(V,Z)),key=lambda p:(order(p),*p))

    def check_table(self,pair):
        Q=self.quotient(pair)
        T=Q.table
        require(group(T),"bad quotient group")
        for x,i in Q.projection.items():
            for y,j in Q.projection.items():
                require(Q.projection[self.T[x][y]]==T[i][j],"bad projection")
        return Q


def pullback(root,pair,local,smaller,reverse=True):
    """Use only the quotient map U->Y and a pair D normal in B < Y."""
    Y=root.quotient(pair)
    B,D=smaller
    require(local.T==Y.table and D in local.normals[B] and B!=local.full,"bad smaller section")
    W,Z=(mask(x for x,y in Y.projection.items() if M&(1<<y)) for M in (B,D))
    result=(W,Z)
    require(W!=pair[0] and contained(W,pair[0]) and Z in root.normals[W],"bad preimage")
    require(2*order(result)<=len(Y.table) and order(result)==order(smaller),"half-size violation")
    source=root.quotient(result)
    target=local.quotient(smaller,reverse)
    phi=tuple(target.projection[Y.projection[w]] for w in source.reps)
    for w,i in source.projection.items():
        require(phi[i]==target.projection[Y.projection[w]],"not independent of representative")
    require(bijective_product(source.table,target.table,phi),"preimage map is not an isomorphism")
    return result,target,phi


def solve_small(T):
    """Examples only. Every returned result is checked by a separate predicate."""
    if abelian(T):
        X=pack_input(T,make_ranks(T,unused=range(len(T),2*len(T))))
        w=produce(*X)
        require(out0(*X,w),"invalid cyclic result")
        return Hit.unpack(len(T),w)
    return alternating_hit(T)


def certify(root,producer=solve_small,check_inactive=False):
    """Sort by quotient order and transport each requested earlier witness.

    Return the records and diagnostics. Unknown active groups raise an error.
    """
    hits={}
    counts=Counter()
    position={p:i for i,p in enumerate(root.slots)}
    for j,pair in enumerate(root.slots):
        active=pair in root.simple
        needed=root.required(pair)
        if needed and (active or check_inactive):
            Y=root.quotient(pair)
            local=root if pair==(root.full,1) else Lattice(Y.table)
            # Re-enumerate the actual quotient's subgroups as a separate check.
            asks=[p for p in local.nonabelian_simple if p[0]!=local.full]
            used=set()
            for ask in asks:
                key,target,phi=pullback(root,pair,local,ask)
                require(key in hits and position[key]<j,"forward dependency")
                supplied=hits[key].transport(root.quotient(key).table,target.table,phi)
                require(supplied.matches(target.table),"transported witness rejected")
                used.add(key)
                counts["active_transports" if active else "stress_transports"]+=1
                counts["changed_indices"]+=int(tuple(range(len(phi)))!=phi)
                counts["nontrivial_kernel"]+=int(key[1]!=1)
            require(used==set(needed),"quotient lattice and root lattice disagree")
        if not active: continue
        table=root.quotient(pair).table
        hit=producer(table)
        require(isinstance(hit,Hit) and hit.matches(table),f"no valid witness for active slot {j}")
        hits[pair]=hit
        counts[f"tag{hit.tag}"]+=1
    require(set(hits)==root.simple,"incomplete simple-section answers")
    counts["subgroups"]=len(root.generators)
    counts["pairs"]=len(root.slots)
    counts["active"]=len(root.simple)
    return hits,dict(sorted(counts.items()))
