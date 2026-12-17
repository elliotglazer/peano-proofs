"""Ranges of every radial center and radius, and exact reflection checks.

Only the live mode loads native code. Supply --root and the SHA-256 of a
trusted local build of the archived table.cpp with --load-build. A pinned
file hash identifies a binary, it does not authenticate an unknown binary.
"""
import argparse
import ctypes as ct
from fractions import Fraction as Q
from hashlib import sha256
import json
from pathlib import Path

import check156 as c
from coefficients156 import inputs

if not __debug__:
    raise RuntimeError("Assertions required")

M,N,A=1536,768,13
LO=(2*M-1,A,A,3)
HI=(9,N,A,A,3)
PATH="main/cert156/dual/"


def check(r):
    assert len(r["tables"])==8 and len(r["source"])==64 and len(r["build"])==64
    assert r["source"]==json.loads((c.DATA/"receipt.json").read_bytes())["generated_sha256"][PATH+"sums1536.bin"]
    for j,g in enumerate(r["tables"]):
        assert g["first"]==32*j and len(g["sha256"])==64
        assert len(g["max"])==4
        for x,limit in zip(g["max"],(10**10,1,10**10,1),strict=True):
            v=Q(float.fromhex(x))
            assert 0<v<limit
    cnt=256*A*A*3
    print("Radial size checks",cnt*(2*M-1),"low and",cnt*N*9,"high complex balls")
    print("Centers < 1e10 in component one-norm, radii < 1")


def live(w,root,approved):
    import numpy as np
    name=root/PATH/"libdual34v2.dylib"
    build=c.sha(name.read_bytes())
    assert build==approved and name.resolve().is_relative_to(root)
    sums=root/PATH/"sums1536.bin"
    h=c.sha(sums.read_bytes())
    assert h==json.loads((c.DATA/"receipt.json").read_bytes())["generated_sha256"][PATH+"sums1536.bin"]
    # Do not modify any original input or output.
    fun=ct.CDLL(str(name)).dual34_table
    fun.argtypes=[ct.c_int64]*4+[ct.c_int]*2+[ct.c_char_p,ct.c_void_p,ct.c_void_p,ct.c_int]+[ct.c_void_p]*4
    fun.restype=ct.c_int
    F,U=[np.array(w[key],np.int64) for key in ("f","u")]
    assert (F.size,U.size)==(13*106,13*95)
    data={"build":build,"source":h,"tables":[]}
    arrays=[np.empty(sz,dtype=ty) for sz in [LO,HI] for ty in ("<c16","<f8")]
    lo,lr,hi,hr=arrays
    for first in range(0,256,32):
        peaks=[0.]*4
        dg=sha256()
        for v in range(first,first+32):
            for z in arrays:
                z.fill(np.nan)
            code=fun(34,1,2*v,2,M,8,str(sums).encode(),F.ctypes.data,U.ctypes.data,0,
                     *(z.ctypes.data for z in arrays))
            assert code==0
            for i,z in enumerate(arrays):
                assert np.isfinite(z).all()
                if i%2==0:
                    t=(abs(z.real)+abs(z.imag)).max()
                    assert t<1.e9
                else:
                    assert z.min()>=0
                    t=z.max()
                    assert t<1
                peaks[i]=max(peaks[i],float(t))
                dg.update(memoryview(z).cast("B"))
            assert np.array_equal(lo[:M-1],lo[:M-1:-1].swapaxes(1,2))
            assert np.array_equal(lr[:M-1],lr[:M-1:-1].swapaxes(1,2))
            for j in range(9):
                assert np.array_equal(hi[j,1:N//2],(-1)**j*hi[j,:N//2:-1].swapaxes(1,2))
                assert np.array_equal(hr[j,1:N//2],hr[j,:N//2:-1].swapaxes(1,2))
        data["tables"].append({"first":first,"sha256":dg.hexdigest(),"max":[x.hex() for x in peaks]})
        print("Completed radial tables through",first+31,flush=True)
    return data


def main():
    p=argparse.ArgumentParser()
    p.add_argument("archive",type=Path)
    p.add_argument("--root",type=Path)
    p.add_argument("--load-build")
    p.add_argument("--save",type=Path)
    a=p.parse_args()
    assert bool(a.root)==bool(a.load_build) and (not a.save or a.root)
    w=inputs(a.archive)
    file=c.DATA/"radial.json"
    data=live(w,a.root.resolve(),a.load_build) if a.root else json.loads(file.read_bytes())
    check(data)
    if a.save:
        with a.save.open("x",encoding="ascii",newline="\n") as f:
            f.write(json.dumps(data,sort_keys=True,indent=2)+"\n")
    elif a.root:
        assert json.loads(file.read_bytes())==data


if __name__=="__main__":
    main()
