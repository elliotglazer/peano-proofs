"""Direct simplicity upgrades of the nine models in SmallImages §§1–3."""
from pathlib import Path
from hashlib import sha256
import sys
BASE=Path(__file__).resolve().parents[2]
src=BASE/'HighRank/balance/small_images.py'
assert sha256(src.read_bytes()).hexdigest()=='12e61adcc25baec8ab9fc668cd6154d1f6c72c3357b26e12ceed09657169f4c1'
sys.path.insert(0,str(src.parent))
import small_images as sim
files=['B5/eights.json','B6/rank-data.json','Shared/catalogue_data/words.json']
first,second,raw=[sim.load(BASE/f,d) for f,d in zip(files,sim.DIGESTS)]
orders={0:7920,1:95040,2:443520,3:10200960,4:244823040,5:175560,6:604800,9:44352000,10:898128000}
fusion={4:([0,290],2),6:([0,11,13,277],10),9:([0,3,32],10)}


def check_mod_two(words):
    for a,b in [(1,0),(0,1),(1,1)]:
        if not any(sum((a,b)[j//2] for j in w)%2 for w in words):
            raise ValueError('nonzero assignment')


def check_product(source,positions,n,target):
    v=sim.evaluate(positions,source)
    if sim.order(v)!=n or sim.power(v,n//2) not in target:
        raise ValueError('wrong product')


for i,name,seed,ci,j,m,zi,k in sim.CHOICES:
    row=raw['rows'][i]
    check_mod_two(row['words'])
    sim.one,sim.mul,gens=sim.operations(name,first,second)
    letters=sim.check_tuple(gens,row)
    h=sim.evaluate(seed,dict(zip('aAbB',letters)))
    assert sim.order(h)%2==0
    x=sim.power(h,sim.order(h)//2)
    total,classes=sim.cover_involutions(x,gens)
    assert total==orders[i]
    [(R,cg,C)]=[v for v in classes if len(v[0])%2]
    sim.odd_check(cg,C)
    A=classes[ci][0]
    triple=(A[0],A[j],classes[zi][0][k])
    sim.triple_check(total,A,triple)
    if i in fusion:
        assert len(classes)==2 and A is not R
        indices,n=fusion[i]
        check_product(R,indices,n,A)
        sim.reject(check_product,R,indices,n,R)
        print(i,'crossing',*indices,'order',n,'power',n//2)
    else:
        assert A is R
    print(i,name,'order',total,'odd class',len(R),'centralizer',len(C),'triple',ci,j,zi,k)

sim.reject(check_mod_two,[[0,0],[2,2]])
sim.reject(sim.triple_check,total,A,(triple[0],)*3)
print('rejected three incorrect target classes, double squares, repeated triple')
