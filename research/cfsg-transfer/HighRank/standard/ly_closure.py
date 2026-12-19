"""Triangle propagation for the 3-local graph. Uses ly_flags data."""
import numpy as np
from ly_flags import head,flip,swaps,states
from small_images import require,reject
reg=np.array([s.reg for s in states])
size=np.array([s.size for s in states])
near=np.array([s.near for s in states])
sets=[np.unique(u) for u in reg]
rep=[np.unique(u,return_index=True)[1] for u in reg]
hist=np.bincount(reg.ravel())
require(len(head)==2772 and len(sets)==68 and swaps.shape==(38880,90),'table sizes')
for s,A in enumerate(sets):
    require(np.array_equal(A,np.arange(A[0],A[-1]+1)) and np.all(head[A]==s),'interval')
init={0:1,1:0,2:2,3:7,7:3,4:15,15:4,5:30,30:5}
def possible(s,t,U):
    if size[s]!=size[t] or len(sets[s])!=len(sets[t]):return []
    A=sets[s]
    if len(set(head[U[A][U[A]>=0]])-{t}):return []
    # All remaining point maps are induced by source and target frame choices.
    fs=U[A]
    used=fs>=0
    I=np.arange(len(swaps))
    for k in np.where(used)[0]:
        I=I[reg[t][swaps[I,rep[s][k]]]==fs[k]]
        if not len(I):return []
    small=reg[t][swaps[I][:,rep[s]]]
    keep=np.all(hist[small]==hist[A],axis=1)
    small=small[keep]
    I=I[keep]
    if not len(I):return []
    keep=np.all(small[:,reg[s]-A[0]]==reg[t][swaps[I]],axis=1)
    small=np.unique(small[keep],axis=0)
    if t==s:
        small=[w for w in small if np.array_equal(w[w-A[0]],A)]
    return small

def candidates(s,U):
    A=U[sets[s]]
    dest=sorted(set(head[A[A>=0]]))
    if len(dest)>1:return []
    if s in init:
        if dest and dest[0]!=init[s]:return []
        dest=[init[s]]
    if not dest:return None
    return possible(s,dest[0],U)
if __name__=='__main__':
    blank=np.full(len(head),-1,dtype=int)
    print('seed sizes',[(j,len(candidates(j,blank))) for j in init])

class Conflict(Exception):
    pass
def mark(U,a,b):
    if np.any((U[a]>=0)&(U[a]!=b)) or np.any((U[b]>=0)&(U[b]!=a)):raise Conflict
    U[a]=b
    U[b]=a
    if np.any(U[U[a]]!=a):raise Conflict
def braid(U):
    while True:
        before=np.sum(U>=0)
        a=np.where((U>=0)&(U[flip]>=0))[0]
        for p,q in zip(flip[U[a]],flip[U[flip[a]]]):
            if U[p]==q:continue
            if U[p]>=0 or U[q]>=0:raise Conflict
            U[p]=q;U[q]=p
        if np.sum(U>=0)==before:break
def search(U,depth=0,cap=60):
    global cnt
    cnt+=1
    if cnt>5000: raise RuntimeError('cap')
    try:
        while True:
            braid(U)
            best=None
            before=np.sum(U>=0)
            for s,A in enumerate(sets):
                if np.all(U[A]>=0) and (s in seenfull and U[A].tobytes() in seenfull[s]):continue
                L=candidates(s,U)
                if L is None:continue
                n=len(L)
                if not n:raise Conflict
                if n==1:
                    mark(U,A,L[0])
                    seenfull.setdefault(s,set()).add(U[A].tobytes())
                elif best is None or n<best[0]:best=(n,s,L)
            if before==np.sum(U>=0):break
        if best is None:
            require(np.all(U>=0),'partial outcome')
            yield U
            return
        n,s,L=best
        if depth<2: print('  '*depth,'choose',s,n,'steps',cnt,'assigned',np.sum(U>=0))
        if depth>=cap: raise RuntimeError("depth cap")
        for y in L:
            V=U.copy()
            try:mark(V,sets[s],y)
            except Conflict:continue
            yield from search(V,depth+1,cap)
    except Conflict:
        return

def certify(V):
    require(len(V)==len(head) and np.all(V>=0) and np.all(V<len(head)),'full reversal')
    require(np.array_equal(V[V],np.arange(len(head))),'involution')
    require(np.array_equal(V[flip[V]],flip[V[flip]]),'braid')
    rev=head[V[[u[0] for u in sets]]]
    for j,A in enumerate(sets):
        require(np.all(head[V[A]]==rev[j]),'common target')
        require(len(candidates(j,V))==1,'permitted transition')
    active=near.copy()
    counts=[]
    while True:
        old=active.copy()
        active[rev[old]]=True
        # Edge ab at observer x follows from ac and bc at that observer.
        active[head[old[head[flip]] & old[head[flip[V]]]]]=True
        counts.append(int(np.sum(active)))
        if np.array_equal(old,active):break
    require(counts==[31,47,66,68,68] and np.all(active),'triangle saturation')
    return rev,counts

if __name__=='__main__':
    seenfull={}
    cnt=0
    solutions=set()
    for V in search(blank.copy(),cap=12):
        rev,counts=certify(V)
        require(V.tobytes() not in solutions,'duplicate')
        solutions.add(V.tobytes())
        print('nodes',cnt,'states',rev,'closure',counts)
        bad=V.copy();bad[0]=-1
        reject(certify,bad)
        bad=V.copy();bad[0]=0
        reject(certify,bad)
        reject(certify,np.arange(len(V)))
    require(cnt==629 and len(solutions)==4,'complete search')
    print('tested',cnt,'solutions',len(solutions),'PASS including negative checks')
