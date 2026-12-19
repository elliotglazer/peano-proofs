"""A centralizer test using the coset action verified by action.c."""
from array import array
from pathlib import Path
from hashlib import sha256
import json
import sys

N = 8835156
ABC = "aAbBcCdDeEzZ"
DIGEST = "49deba8cdf3efdaafbc7f5da4c3053b41745c6ae8dbeac0a8806197c4fb5d198"


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def reject(fn, *args):
    try:
        fn(*args)
    except ValueError:
        return
    raise ValueError("unexpected acceptance")


def inverse(s):
    return s[::-1].swapcase()


def word(s):
    return tuple(ABC.index(x) for x in s)


def check_words(data):
    require(sha256(data).hexdigest()==DIGEST, "catalogue data")
    w = json.loads(data)['rows'][22]['words']
    rel = [None] + [''.join(ABC[k] for k in row) for row in w]
    g = 'CACacAca'
    p = 'ABab'
    expected = {1:'a'*8,3:'AABaab',4:'AAcaacc',6:p*3,
                11:'A'+g+'a'+inverse(g)*2,12:'b'*5,21:'c'*5,22:g*5,
                28:('d'+g)*5,29:'ddAAAA',31:'DadAAA',36:'ee',
                44:'zzAA'}
    for i,v in expected.items():
        require(v==rel[i], "mismatched word %d"%i)
    def exponent(i,x):
        return rel[i].count(x)-rel[i].count(x.upper())
    require(rel[32].startswith("eaae") and
            set(rel[32][4:])<=set("aAbBcC") and
            exponent(32,'a')%2==1, "kill a")
    for i,x,q in [(30,'e',-3),(15,'z',3)]:
        require(set(rel[i])<=set('aAbBcCdD'+(x+x.upper())), "alphabet")
        require(exponent(i,x)==q, "exponent")
    require(rel[38].replace('c','').replace('C','')=='EbebBbBBb', "kill b")
    return g,p


def move(i,w):
    for j in w:
        i=rows[12*i+j]
    return i


def orbit(seed,letters,limit):
    bag=[seed]
    seen={seed}
    for x in bag:
        for k in letters:
            y=rows[12*x+k]
            if y not in seen:
                require(len(seen)<limit, "orbit overflow")
                seen.add(y)
                bag.append(y)
    return seen


def subset_test(seed, domain, generators, target):
    # All images are sorted tuples of positions in one H-orbit.
    # An orbit of these subsets bounds the size of the H-class of t
    # from below, without needing a faithful permutation action.
    pos={v:i for i,v in enumerate(sorted(domain))}
    require(len(pos)==19530 and len(seed)==66 and
            set(seed)<=domain and len(set(seed))==66, "base subset")
    tables=[]
    for k in generators:
        f=[pos[rows[12*v+k]] for v in pos]
        require(sorted(f)==list(range(len(pos))), "restriction")
        tables.append(f)
    first=tuple(sorted(pos[y] for y in seed))
    bag=[first]
    seen={first}
    for x in bag:
        for f in tables:
            y=tuple(sorted(map(f.__getitem__,x)))
            if y not in seen:
                require(len(seen)<target, "subset cap")
                seen.add(y)
                bag.append(y)
    require(len(seen)==target, "final subset count")
    return len(seen)


def fixed_test(fixed,points,h):
    require(len(fixed)==2772 and all(0<=v<N for v in fixed), "fixed count")
    first=points[0]
    require(any(first[i]!=v for i,v in enumerate(fixed)), "trivial")
    require(len(h)==len(points)==9 and len(set(h))==9,"list size")
    for i in range(len(h)):
        cp=points[i]
        require(len(cp)==len(fixed) and set(cp)==set(fixed), "conservation")
        p=dict(zip(fixed,cp))
        require(all(p[p[p[v]]]==v for v in fixed), "cube")
        for j in range(i):
            q=dict(zip(fixed,points[j]))
            require(all(q[p[q[p[v]]]]==v for v in fixed), "pair")


def main(args):
    global rows
    require(len(args)==2,"give words.json and the checked binary action")
    g,p=check_words(Path(args[0]).read_bytes())
    rows=array('I')
    require(rows.itemsize==4 and sys.byteorder=='little',"array format")
    with open(args[1],'rb') as f:
        rows.fromfile(f,N*12)
        require(not f.read(1),"extra bytes")
    print('action',sha256(rows).hexdigest())
    t=word('aaaa')
    fixed=[i for i in range(N) if move(i,t)==i]
    h=['','b','z','dz',g+'dz',inverse(g)+'dz','bbaB','z'+g+'dz','Z'+g+'dz']
    pairs=[word(s+p+inverse(s)) for s in h]
    points=[[move(i,w) for i in fixed] for w in pairs]
    fixed_test(fixed,points,h)
    x=next(i for i in range(N) if move(i,t)!=i)
    y=move(x,(pairs[0]+pairs[1])*2)
    require(y!=x and y==move(x,t),"split")
    print('fixed',len(fixed),'generators',len(pairs),'pairs',36,'moved',x,y)
    reject(check_words,b'[]')
    reject(fixed_test,fixed[:-1],points,h)
    reject(fixed_test,fixed,[fixed]+points[1:],h)
    reject(fixed_test,fixed,[points[0]]+points[:-1],h)
    H=[0,2,4,6,8]
    O=orbit(1,H,19530)
    A=tuple(sorted(O.intersection(fixed)))
    print('orbit',len(O),'fixed inside',len(A),flush=True)
    reject(subset_test,A[:-1],O,H,406875)
    reject(subset_test,A,O,H,40)
    reject(subset_test,A,O,[],406875)
    print('subset orbit',subset_test(A,O,H,406875))
    print('negative checks 7')


if __name__=="__main__":
    main(sys.argv[1:])
