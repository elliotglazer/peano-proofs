"""Compare four presentations and the integer inputs in 48-diagrams.md. Python 3."""
from hashlib import sha1, sha256
from pathlib import Path
from math import prod
import json


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def reject(f, *args):
    try:
        f(*args)
    except ValueError:
        return
    raise ValueError('negative control accepted')


def read(b):
    check(sha256(b).hexdigest() == '49deba8cdf3efdaafbc7f5da4c3053b41745c6ae8dbeac0a8806197c4fb5d198','sha256')
    blob = b'blob %d\0' % len(b) + b
    check(sha1(blob).hexdigest() == '8dc145b265aa4067c1d2eb3750293a5c09ed4f3b','git blob')
    return json.loads(b)['rows']


def coxeter(center,arms):
    nodes = sorted(center + ''.join(arms))
    check(len(set(nodes)) == len(nodes),'repeated vertex')
    edges = set()
    for arm in arms:
        for x,y in zip(center+arm, arm):
            edges.add(''.join(sorted(x+y)))
    words = [(x+y)*(3 if x+y in edges else 2) for i,x in enumerate(nodes) for y in nodes[i+1:]]
    return nodes, words


def direct(center,arms,extra):
    nodes, pairs = coxeter(center,arms)
    spider = ''.join(center+a[:2] for a in arms)*10
    words = [x+x for x in nodes] + pairs + [spider] + [w*9 for w in extra]
    return [[2*nodes.index(x) for x in w] for w in words]


def even():
    nodes, pairs = coxeter('D',['CBAKL','EFGJ','HI'])
    words = pairs + ['DCBAKLDEFGJDHI'*17,'L'+'HFEDCBA'*9]
    # AX is positive for X beyond A. Each pair XY rewrites to (AX)^-1 AY.
    check(all(len(w)%2==0 for w in words),'parity')
    return [[2*(nodes.index(x)-1)+((i+1+swap)%2) for i,x in enumerate(w) if x!='A']
            for w in words for swap in range(2)]


def compare(rows,i,name,count,words):
    row = rows[i]
    check(row['name']==name and row['generators']==count,'input row')
    check(sorted(words)==row['words'],'signed list mismatch')
    print(i,name,count,len(words),sum(map(len,words)))


def factor(n,spec):
    a = 1
    for s in spec.split():
        p,e = map(int,(s+'.1').split('.')[:2])
        check(p>=2 and e>=1 and all(p%d for d in range(2,p)),'factor')
        a *= p**e
    check(a==n,'wrong order')


rows = read((Path(__file__).resolve().parents[2]/'Shared/catalogue_data/words.json').read_bytes())
a = direct('d',['cba','efgj','hi'],['abcdefh'])
b = even()
c = direct('e',['dcba','fgh','ijk'],['edcfghi','edcfijk'])
d = direct('a',['bcde','fghi','jkl'],['ajklbcf'])
for i,name,count,words in [(19,'Fi23',10,a),(20,'Fi24Prime',11,b),(24,'B',11,c),(25,'M',12,d)]:
    compare(rows,i,name,count,words)
    reject(compare,rows,i,name,count,words[:-1])
bad = [list(w) for w in b]
bad[-1][-1] ^= 1
reject(compare,rows,20,'Fi24Prime',11,bad)

y222 = 3**5*2*(90*24*6*4*2//4)
y322 = y222*728
y332 = y322*28160
y432 = y332*31671
y333 = y332*2370830336
y433 = y333*27143910000
y443 = y433*97239461142009186000
factor(y222,'2.7 3.9 5')
factor(728,'2.3 7 13')
factor(28160,'2.9 5 11')
factor(31671,'3.4 17 23')
factor(2370830336,'2.20 7 17 19')
factor(27143910000,'2.4 3.4 5.4 23 31 47')
factor(97239461142009186000,'2.4 3.7 5.3 7.4 11 13.2 29 41 59 71')
n19 = prod([31671,28160,3159,288,35,3,8,3,2])
n20 = n19*306936
n24 = y433//4
n25 = y443//2
check(y432==2*n19 and y433==4*n24 and y443==2*n25,'central factors')
factor(n19,'2.18 3.13 5.2 7 11 13 17 23')
factor(n20,'2.21 3.16 5.2 7.3 11 13 17 23 29')
factor(n24,'2.41 3.13 5.6 7.2 11 13 17 19 23 31 47')
factor(n25,'2.46 3.20 5.9 7.6 11.2 13.3 17 19 23 29 31 41 47 59 71')
reject(factor,y433,'2.41 3.13 5.6 7.2 11 13 17 19 23 31 47')
for n,r in [(n19,25),(n20,49),(n24,49),(n25,169)]:
    check(n%n19==0 and n19>r*r*(r**4-1)//2,'lower bound')
    print(n)
