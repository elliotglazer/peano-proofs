"""Verify the exact TG-PC01 trace and its arithmetic consequences by direct division.

Usage: python3 -I -B checks/verify.py results/trace.json [--controls]
"""
from argparse import ArgumentParser
from copy import deepcopy
from functools import lru_cache
from hashlib import sha256
from json import dumps, loads
from math import isqrt
from pathlib import Path


class Rejected(Exception):
    pass


def require(ok, reason):
    if not ok:
        raise Rejected(reason)


def encode(t):
    return (dumps(t, sort_keys=True, separators=(",",":"))+"\n").encode("ascii")


@lru_cache(None)
def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))


def row_ints(row):
    return type(row) is list and all(type(entry) is int for entry in row)


def cover(anchors,bound,endpoint):
    reached=5
    max_gap=0
    last=1
    for q in anchors:
        require(last<q and q%2==1 and prime(q),"bad anchor")
        require(q+4<=reached+2,"uncovered odd "+str(reached+2))
        max_gap=max(max_gap,q-last)
        reached=q+bound
        last=q
    require(4<=endpoint-last<=bound,"endpoint")
    return max_gap,endpoint-last


def first_miss(candidates,start,stop,small):
    # Direct additions with all odd primes in the second slot.
    needed=set(range(start,stop+1,2))
    for q in candidates:
        needed.difference_update(q+p for p in small)
    return min(needed,default=0)


def verify(raw, show=False):
    try:
        t=loads(raw)
        require(encode(t)==raw,"noncanonical encoding")
    except (ValueError,TypeError,RecursionError):
        raise Rejected("JSON")
    require(type(t) is dict and set(t)=={"format","parameters","sieve","initial",
                                         "auxiliary","rows","trials"},"format")
    require(t["format"]=="TG-PC01","format")
    require(row_ints(t["parameters"]) and
            t["parameters"]==[67108863,7560,120960,120120],"parameters")
    X,W,B,H=t["parameters"]
    require(16*W==B and isqrt(B)==347 and isqrt(X)==8191 and X==558*H+81903,"roots")
    small=[q for q in range(3,8192,2) if prime(q)]
    require(len(small)==1027 and sum(p<=347 for p in small)==68,"prime counts")
    # Reconstruct the entire expected word from the most significant end.
    binary="".join("1" if prime(q) else "0" for q in range(8191,0,-2))
    require(format(int(binary,2),"01024x")==t["sieve"],"prime table")

    initial=t["initial"]
    require(row_ints(initial) and initial==small[:len(initial)] and 1<=len(initial)<=39,
            "initial prefix")
    miss=first_miss(initial,6,W,small)
    require(miss==0,"uncovered even "+str(miss))
    require(initial[-1]==173 and len(initial)==39 and prime(2) and
            first_miss(initial[:-1],6,W,small)==7426,"base stop")
    aux=t["auxiliary"]
    require(type(aux) is list and len(aux)==15,"auxiliary count")
    # Enumerate allowed offsets by prime factors, without the product gcds.
    low=[a for a in range(1,464) if all(a%p for p in [2,3,5,7])]
    require(len(low)==107,"auxiliary list")
    steps=taken=0
    end=[]
    for i,row in enumerate(aux,1):
        require(row_ints(row) and 0<len(row)<=107 and all(a in low for a in row),
                "auxiliary offset")
        require(all(prime(i*W-a) for a in row),"auxiliary composite")
        qlist=[i*W-a for a in row]
        lo,hi=i*W+2,(i+1)*W
        miss=first_miss(qlist,lo,hi,small)
        require(miss==0,"uncovered even "+str(miss))
        require(first_miss(qlist[:-1],lo,hi,small)>0,"late auxiliary stop")
        expect=[a for a in low if a<=row[-1] and prime(i*W-a)]
        require(row==expect,"auxiliary prefix")
        steps+=1+low.index(row[-1])
        taken+=len(row)
        end.append(row[-1])
    require(steps==1321 and taken==526 and max(end)==463,"auxiliary totals")

    high=[a for a in range(1,104) if all(a%p for p in [2,3,5,7,11,13])]
    require(len(high)==22,"large list")
    rows=t["rows"]
    require(row_ints(rows) and len(rows)==558,"row count")
    anchors=[3]
    trials=0
    for i,a in enumerate(rows,1):
        require(a in high,"row offset")
        q=i*H+a
        require(8191<q<=X-4 and prime(q),"composite anchor")
        require(all(not prime(i*H+b) for b in high if b<a),"not first prime")
        trials+=1+high.index(a)
        anchors.append(q)
    gap,rest=cover(anchors,B,X)
    require(gap==120222 and rest==81902,"geometry")
    require(row_ints(t["trials"]) and t["trials"]==[steps,trials] and
            trials==1831 and max(rows)==103,"trial totals")
    if show:
        print("trace bytes, sha256",len(raw),sha256(raw).hexdigest())
        print("table bits, odd primes, small odd primes",len(binary),len(small),sum(p<=347 for p in small))
        print("base and auxiliary shifts",len(initial),taken)
        print("last offsets",*end)
        print("trials",steps,trials,steps+trials)
        print("translated odd intervals, gap, remainder",len(anchors),gap,rest)
        print("even and odd counts",B//2-1,(X-7)//2+1)
    return t,anchors


def must_reject(name,call,reason):
    try:
        call()
    except Rejected as error:
        if str(error)!=reason:
            raise RuntimeError((name,str(error),reason))
        print("rejected",name,reason)
    else:
        raise RuntimeError(("invalid data accepted",name))


def mutations(raw,t,anchors):
    must_reject("truncation",lambda:verify(raw[:-8]),"JSON")
    must_reject("tail",lambda:verify(raw+b" "),"noncanonical encoding")
    def variant(name,update,reason):
        row=deepcopy(t)
        update(row)
        must_reject(name,lambda:verify(encode(row)),reason)
    variant("changed-X",lambda a:a["parameters"].__setitem__(0,67108861),"parameters")
    variant("49-as-prime",lambda a:a.__setitem__(
        "sieve",format(int(a["sieve"],16)^(1<<24),"01024x")),"prime table")
    variant("38-shifts",lambda a:a["initial"].pop(),"uncovered even 7426")
    variant("bad-shape",lambda a:a["initial"].__setitem__(0,True),"initial prefix")
    variant("no-463",lambda a:a["auxiliary"][4].pop(),"uncovered even 44788")
    variant("aux-17",lambda a:a["auxiliary"][0].insert(3,17),"auxiliary composite")
    variant("duplicate",lambda a:a["auxiliary"][0].insert(0,1),"auxiliary prefix")
    variant("remove-final",lambda a:a["rows"].pop(),"row count")
    variant("120137",lambda a:a["rows"].__setitem__(0,17),"composite anchor")
    variant("bad-302",lambda a:a["rows"].__setitem__(301,1),"composite anchor")
    variant("count",lambda a:a["trials"].__setitem__(0,1320),"trial totals")
    must_reject("miss-seven",lambda:cover(anchors[1:],120960,67108863),"uncovered odd 7")
    must_reject("gap-sized",lambda:cover(anchors,120222,67108863),"uncovered odd 36276345")
    must_reject("past-end",lambda:cover(anchors[:-1],120960,67108863),"endpoint")


def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("trace",type=Path)
    parser.add_argument("--controls",action="store_true")
    args=parser.parse_args()
    raw=args.trace.read_bytes()
    t,anchors=verify(raw,True)
    if args.controls:
        mutations(raw,t,anchors)
    print("all requested checks passed")


if __name__=="__main__":
    main()
