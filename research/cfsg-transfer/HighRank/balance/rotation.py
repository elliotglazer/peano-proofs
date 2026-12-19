"""Finite certificates for Rotation.md. See section 5 for data and replay."""
import base64
from hashlib import sha256
import json
from pathlib import Path
import sys

import numpy as np

INPUTS = [
    ('B5/eights.json', '5d3a69d9b29b60a8b900ad3c90763c12c2dfe394e6e8b826e1a1178e5a1ce75a'),
    ('B5/more-images.json', '02181a2996b8e9e2156a4e6d7256b0e10a7c96b06e9fb3d9ed83798d8287c0b5'),
    ('B6/rank-data.json', 'dbcfd6ae9155a36900767df33b5a40d34851183703c76390785a647efbe5727d'),
    ('B7/data/ThImages.txt', 'cbcb459ea21d52abf86b66273669944dfc70d24445816f9d219de9f137e977cd'),
    ('Shared/catalogue_data/words.json', '49deba8cdf3efdaafbc7f5da4c3053b41745c6ae8dbeac0a8806197c4fb5d198'),
    ('HighRank/balance/rotation.json', '6ec27e747c579e960e30b555ec8aedfad190848c0eef2ad7b771e5bd177eb937')
]
GRAPHS = {
    19: ('Fi23', 'abcdefghij', 'ab bc cd de dh ef fg gj hi', 'jg fe dc ba'),
    20: ('Fi24Prime', 'bcdefghi', 'bc cd cg de ef fi gh', 'hg if ed cb'),
    24: ('B', 'abcdefghijk', 'ab bc cd de ef ei fg gh ij jk', 'hg fe dc ba'),
    25: ('M', 'abcdefghijkl', 'ab af aj bc cd de fg gh hi jk kl', 'hg fa bc de')
}
LETTERS = 'abcdefghijkl'


def require(ok, why):
    if not ok:
        raise ValueError(why)


def reject(test, *args):
    try:
        test(*args)
    except ValueError:
        return
    raise AssertionError('bad input accepted')


def read(root, path, digest):
    raw = (root / path).read_bytes()
    require(sha256(raw).hexdigest() == digest, 'input digest')
    return raw.decode('ascii').splitlines() if path.endswith('.txt') else json.loads(raw)


def tree(data, row):
    name, letters, links, steps = data
    require(row['name'] == name, 'graph name')
    signed = [''.join(LETTERS[j//2].upper() if j%2 else LETTERS[j//2]
                      for j in w) for w in row['words']]
    require(all(x+x in signed or (x+x).upper() in signed for x in letters), 'squares')
    words = {w.lower() for w in signed}
    if name == 'Fi24Prime':
        require(row['generators'] == 11 and
                {'aaa','jjj','kk','aCaC','aBaBaB','cJcJ'} <= set(signed),
                'extra relations')
    else:
        require(letters == LETTERS[:row['generators']] and len(letters)==row['generators'], 'graph coverage')
    edges = links.split()
    require(len(set(edges)) == len(edges) == len(letters)-1, 'edge count')
    for i,x in enumerate(letters):
        for y in letters[i+1:]:
            k = 3 if x+y in edges else 2
            require((x+y)*k in words or (y+x)*k in words, 'pair relation')
    joined = {letters[0]}
    for _ in letters:
        for x,y in edges:
            require(x < y and {x,y} <= set(letters), 'invalid edge')
            if {x,y} & joined:
                joined.update([x,y])
    require(joined == set(letters), 'disconnected')
    remaining = {x for y,x in steps.split()}
    require(len(remaining)==4 and remaining <= joined, 'wrong selection')
    require(all(not {x,y} <= remaining for x,y in edges), 'selected edge')
    for y,x in steps.split():
        hits = {z for z in remaining if y+z in edges or z+y in edges}
        require(y in joined and hits=={x}, 'peel test')
        remaining.remove(x)
    require(not remaining, 'unexamined letter')


def decode(record):
    n,p = record['n'],record['p']
    require(1 <= n <= 154 and p in (2,3,5,7), 'matrix size or prime')
    bits = (p-1).bit_length()
    for b64 in record['out']:
        b = base64.b64decode(b64, validate=True)
        require(len(b) == (n*n*bits+7)//8, 'input size')
        a = np.unpackbits(np.frombuffer(b,dtype=np.uint8), bitorder='little')
        require(not a[n*n*bits:].any(), 'padding')
        digits = a[:n*n*bits].reshape(n,n,bits)
        v = np.zeros((n,n),np.uint16)
        for k in range(bits):
            v += digits[:,:,k].astype(np.uint16) << k
        require(v.max()<p, 'bad digit')
        yield v


def th_images(lines):
    require(len(lines) == 248*8 and all(len(x)==62 for x in lines), 'Th data length')
    for i in range(8):
        bits = [[(int(z,16)>>k)&1 for z in line for k in range(4)]
                for line in lines[248*i:248*i+248]]
        yield np.array(bits,np.uint16)


def equal(x,y):
    return np.array_equal(x,y)


def multiply(x,y,p):
    # The maximum dot product is at most 248*(7-1)^2 < 65536.
    return (x @ y) % p


def check_assignment(row, gens, p, identity):
    require(row['generators'] == len(gens), 'letter count')
    signed = []
    for g in gens:
        v = identity
        for _ in range(256):
            w = multiply(g,v,p)
            if equal(w,identity):
                break
            v = w
        else:
            raise ValueError('no power inverse')
        require(equal(multiply(v,g,p),identity), 'right inverse')
        signed.extend([g,v])
    require(any(not equal(g,identity) for g in gens), 'trivial tuple')
    for word in row['words']:
        v = identity
        for j in word:
            require(0 <= j < len(signed), 'bad signed word')
            v = multiply(v,signed[j],p)
        require(equal(v,identity), 'relator failure')


def check_subgroup(prog, gens, p, identity, fourth):
    steps, out = prog
    reg = list(gens)
    require(len(steps)<=151 and len(out)==4, 'program bounds')
    for i,j in steps:
        require(0 <= i < len(reg) and 0 <= j < len(reg), 'register')
        reg.append(multiply(reg[i],reg[j],p))
    require(all(0 <= i < len(reg) for i in out), 'output index')
    x = [reg[i] for i in out]
    for i in range(4):
        for j in range(i):
            require(equal(multiply(x[i],x[j],p),multiply(x[j],x[i],p)), 'commutation')
    products=[identity]
    for u in x[:3 if fourth else 4]:
        require(equal(multiply(u,u,p),identity), 'involution')
        products += [multiply(u,v,p) for v in products]
    require(len(set(v.tobytes() for v in products)) == len(products), 'dependence')
    if fourth:
        square = multiply(x[-1],x[-1],p)
        require(not equal(square,identity) and equal(multiply(square,square,p),identity),
                'order four')
        where = [j for j,v in enumerate(products) if equal(v,square)]
        return 'eight with commuting order four, square mask '+str(where)
    return 'sixteen'


def main(root):
    a,b,c,th,words,data = [read(root,*source) for source in INPUTS]
    rows=words['rows']
    covered=set()
    for i,test in GRAPHS.items():
        tree(test,rows[i])
        print(i, test[0], 'tree',test[-1])
        covered.add(i)
    for name,(i,steps,out) in data.items():
        row=rows[i]
        require(row['name']==name and i not in covered, 'row mismatch')
        if name in ('M22','M23','M24'):
            points = a[name]['perms']
            n,p = len(points[0]),2
            require(n<=24 and all(sorted(w)==list(range(n)) for w in points),'permutation row')
            gens = [np.eye(n,dtype=np.uint16)[:,w] for w in points]
        elif name=='Th':
            n,p,gens=248,2,list(th_images(th))
        else:
            rec=a[name] if name in a else b[name] if name in b else c['groups'][name]
            n,p,gens=rec['n'],rec['p'],list(decode(rec))
        identity=np.eye(n,dtype=np.uint16)
        check_assignment(row,gens,p,identity)
        answer=check_subgroup((steps,out),gens,p,identity,name=='ONan')
        print(i,name,'dim',n,'field',p,'relators',len(row['words']),
              'products',len(steps),'outputs',*out,answer,flush=True)
        covered.add(i)
        if name=='Co2':
            reject(check_assignment,row,[identity]*2,p,identity)
            reject(check_assignment,dict(row,words=[[0]]),gens,p,identity)
            reject(check_subgroup,(steps,[out[0]]*4),gens,p,identity,False)
            reject(check_subgroup,([[0,2]],out),gens,p,identity,False)
            reject(check_subgroup,(steps,out),gens,p,identity,True)
    reject(tree,GRAPHS[19],dict(rows[19],words=[]))
    require(covered == set(range(26))-{0,1,5}, 'row coverage')
    print('PASS',len(covered),'rows, six negative controls')


if __name__ == '__main__':
    sys.stdout.reconfigure(newline='\n')
    main(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[2])
