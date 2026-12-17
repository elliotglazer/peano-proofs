"""Experiment with sparse large layer and bounded certificate size."""
import sys
sys.path.insert(0,'finite')
import cover, sieve
from time import perf_counter
def test(e,w):
    h=1<<e
    W=1<<w
    C=8192
    blocks=(132000000000000-1)//(W*h)+1
    print('start',h,W,C,blocks, flush=True)
    t=perf_counter()
    lifts=cover.representatives(h)
    print('lift',max(lifts),perf_counter()-t,flush=True)
    A=sieve.progression(h,W+C)
    print('small',sum(A),perf_counter()-t,flush=True)
    S=int(A[::-1].translate(bytes.maketrans(b'\0\1', b'01')),2)
    count=mxc=0
    for b in range(blocks):
        D=(1<<W)-(1<<(1024 if b==0 else 0))
        for c in range(C):
            if (cover.witness(h,b*W-c) if b else A[c]):
                D &= ~(S>>c if b else S<<c)
                count+=1
                if not D:break
        if D:
            print('FAIL',b,D.bit_length(),flush=True)
            return
        mxc=max(mxc,c)
        if not b%100:print('b',b,'count', count, 'max', mxc, perf_counter()-t,flush=True)
    print('ok',h,W,blocks,max(lifts),count,mxc,perf_counter()-t,flush=True)
test(17,21)
test(16,21)
