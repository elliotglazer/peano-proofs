"""Full numerical A5 instance, including the complete beta-code integer b.

Install gmpy2 2.2.1 for the large computation. No dependency on it for the
small tests. This module only implements the arithmetic of explicit inputs.
"""
from hashlib import sha256
from pathlib import Path
from math import lcm
from argparse import ArgumentParser
import json

from catalogue import permutation_table, alternating_hit, hit01, Hit
from cyclic import group, conjugates, make_ranks, natural, encode, beta, guard


def products(moduli):
    """Binary product tree. Leave unpaired odd entries as singletons."""
    levels=[list(moduli)]
    while len(levels[-1])>1:
        rows=levels[-1]
        levels.append([a*b for a,b in zip(rows[::2],rows[1::2])]+
                      (rows[-1:] if len(rows)%2 else []))
    return levels


def encode_tree(values,integer=int):
    """Exact CRT by the factorial identity explained in Packed.md."""
    size=len(values)
    if not size or not all(map(natural,values)):
        raise ValueError("expected a nonempty natural list")
    step=integer(lcm(*range(1,size+1)))
    step*=max(values)//step+1
    levels=products(1+j*step for j in range(1,size+1))
    # f=(j-1)! (-1)^(size-j) (size-j)! at j=1.
    f=integer(1)
    for k in range(1,size): f*=-k
    coeff=[]
    for j,(m,v) in enumerate(zip(levels[0],values),1):
        u=(v*pow(integer(j),size-1,m)*pow(f,-1,m))%m
        coeff.append(u)
        if j<size:
            f=-(f*j//(size-j))
    for layer in levels[:-1]:
        joined=[coeff[k]*layer[k+1]+coeff[k+1]*layer[k]
                for k in range(0,len(layer)-1,2)]
        if len(layer)%2: joined.append(coeff[-1])
        coeff=joined
    modulus=levels[-1][0]
    return coeff[0]%modulus,step,modulus


def reads(b,c,length):
    """Independent top-down calculation of every requested remainder."""
    if length==0: return []
    tree=products(1+j*c for j in range(1,length+1))
    results=[b % tree[-1][0]]
    for layer in reversed(tree[:-1]):
        results=[results[k//2]%m for k,m in enumerate(layer)]
    return [int(x) for x in results]


def decode(n,b,c):
    """Run In on the decoded numerical input. Return the group table or None."""
    if not natural(n) or n<=1 or b<0 or c<=0: return None
    raw=reads(b,c,2*n*n)
    table=tuple(tuple(raw[x*n:(x+1)*n]) for x in range(n))
    if not group(table): return None
    for a in range(1,n):
        first=n*n+a*n
        row=raw[first:first+n]
        if row[0]!=0 or max(row)>=n: return None
        # Find all endpoints h that have an allowed lower-rank predecessor.
        steps=conjugates(table,a)
        reached={table[x][d] for x in range(n) for d in steps
                 if row[x]<row[table[x][d]]}
        if reached!=set(range(1,n)): return None
    return table


def small(integer=int):
    cases=0
    for n in range(1,67):
        values=[(i*77+104729)//(1+i) for i in range(n)]
        a,c,m=encode_tree(values,integer)
        assert (int(a),int(c))==encode(values)
        assert 0<=a<m and reads(a,c,n)==values
        assert reads(a+1,c,n)==[int(beta(a+1,c,i)) for i in range(n)]
        cases+=1
    for n in (2,3,4,5,7):
        T=tuple(tuple((x+y)%n for x in range(n)) for y in range(n))
        R=make_ranks(T) if n!=4 else (tuple(range(n)),)*n
        raw=[v for row in T+R for v in row]
        a,c,_=encode_tree(raw,integer)
        for b in (a,a+1,0):
            assert (decode(n,b,c) is not None)==guard(n,int(b),int(c))
            cases+=1
    return cases


def relabel(T,phi):
    if sorted(phi)!=list(range(len(T))) or phi[0]!=0: raise ValueError("bad permutation")
    inverse={y:x for x,y in enumerate(phi)}
    return tuple(tuple(inverse[T[i][j]] for j in phi) for i in phi)


def instance(integer):
    n=60
    model=permutation_table(5)
    phi=[0]+[1+(17*k+11)%59 for k in range(59)]
    T=relabel(model,phi)
    R=make_ranks(T,unused=range(n,2*n))
    raw=[v for row in T+R for v in row]
    print("Encoding",len(raw),"cells",flush=True)
    b,c,m=encode_tree(raw,integer)
    assert 0<=b<m and reads(b,c,len(raw))==raw
    result=decode(n,b,c)
    assert result==T
    found=alternating_hit(result)
    assert found is not None and found.tag==1 and found.index==5
    assert list(found.mapping)!=list(range(n))
    answer=found.pack()
    assert hit01(result,answer)
    print("Passed actual input and tag 1. Bit lengths",*(x.bit_length() for x in (b,c,answer)),flush=True)
    # The following edits have disjoint intended failure modes.
    assert decode(n,b+1,c) is None
    idx=n*n+n
    bad=b+m//(1+(idx+1)*c)
    assert decode(n,bad,c) is None
    assert beta(bad,c,idx)!=beta(b,c,idx)
    assert decode(n,b,0) is None
    assert not hit01(T,answer+1)
    order=list(found.mapping)
    order[1],order[2]=order[2],order[1]
    assert not hit01(T,Hit(1,5,tuple(order)).pack())
    assert not hit01(T,Hit(1,4,found.mapping).pack())
    assert not hit01(T,Hit(0,60,found.mapping).pack())
    print("Rejected seven changes to the input, rank, stride, packing, map or family.")
    data=int(b).to_bytes((b.bit_length()+7)//8,"big")
    information={
        "n":n,"b_file":"a5.b","b_encoding":"unsigned big-endian, no leading zeroes",
        "b_bytes":len(data),"b_sha256":sha256(data).hexdigest(),
        "c_hex":format(int(c),"x"),"answer_hex":format(answer,"x"),
        "decoded_tag":1,"decoded_index":5,"decoded_labels":found.mapping}
    return data,information


def verify_files(folder,integer):
    info=json.loads((folder/"a5.json").read_text(encoding="ascii"))
    assert info["n"]==60 and info["b_file"]=="a5.b"
    data=(folder/"a5.b").read_bytes()
    assert len(data)==info["b_bytes"] and data[0]!=0
    assert sha256(data).hexdigest()==info["b_sha256"]
    b=integer(int.from_bytes(data,"big"))
    c=integer(int(info["c_hex"],16))
    w=int(info["answer_hex"],16)
    T=decode(info["n"],b,c)
    assert T is not None and hit01(T,w)
    actual=Hit.unpack(info["n"],w)
    assert actual.tag==info["decoded_tag"]==1 and actual.index==info["decoded_index"]==5
    assert list(actual.mapping)==info["decoded_labels"]
    print("Verified saved A5 instance",len(data),"bytes",sha256(data).hexdigest())


if __name__=="__main__":
    if not __debug__: raise RuntimeError("enable assertions")
    parser=ArgumentParser()
    parser.add_argument("--small",action="store_true")
    parser.add_argument("--generate",type=Path)
    parser.add_argument("--verify",type=Path)
    opt=parser.parse_args()
    if opt.small or not (opt.generate or opt.verify):
        print("Small comparisons passed",small())
    if opt.generate or opt.verify:
        from gmpy2 import mpz
        print("GMP cross-checks passed",small(mpz))
        if opt.generate:
            data,info=instance(mpz)
            opt.generate.mkdir(exist_ok=True,parents=True)
            (opt.generate/"a5.b").write_bytes(data)
            (opt.generate/"a5.json").write_text(json.dumps(info,indent=2)+"\n",encoding="ascii")
        if opt.verify:
            verify_files(opt.verify,mpz)
