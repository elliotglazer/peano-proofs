"""Refine the mesh in the H85 four-edge calculation, retaining the old integer cutoff."""
import sys
from pathlib import Path
from hashlib import sha256
from collections import Counter

pins={
    "verify":     "6e00a1beb72bacd496ce992125b742c53fd2ecc996e7497e24e70b4e311df3a4",
    "mixed":      "632d27c039499ac898d7127b1270f7a467fa534324ba97aa0d2387656f7a49ba",
    "geometry85": "cf5318c86c9ccb1518788d1c64f095d2df34c7f6bb93d4681b96903a73e4a7fa",
    "area85":     "90ebf352452863550ee7ac35324c8750af92c5f3702feeff0d1bae54c756a784"
}

def check(b,why):
    if not b:
        raise ArithmeticError(why)

def setup(folder, scale=8192):
    folder=Path(folder).resolve()
    for key,pin in pins.items():
        data=(folder/(key+'.py')).read_bytes()
        check(sha256(data.replace(b'\r\n',b'\n')).hexdigest()==pin, 'input digest '+key)
    sys.path.insert(0,str(folder))
    import verify, mixed, geometry85, area85
    for name in pins:
        mod=sys.modules[name]
        check(Path(mod.__file__).resolve()==folder/(name+'.py'), 'unexpected module')
        mod.S=scale
    return geometry85,area85

def enumerate_cases(folder, scale, special):
    g,_=setup(folder,scale)
    stats=Counter()
    for i,(sh,a,c,f,W) in enumerate(g.candidate_list(1)):
        if special and i not in special:continue
        G=g.Support(a)
        G.limit=10**8
        rows=g.cuts(a,tuple(g.covers(g.paths(sh))))
        reach=1
        for _ in a:
            for j in g.bits(reach):reach|=a[j]
        if reach!=(1<<len(a))-1:rows=[]
        reqs=[g.remaining_requirements(a,c,rows,w) for w in W]
        for b in g.representatives(sh,a,c,f,4):
            if len(b)<2:continue
            s=Counter()
            for p,pi in g.placements(a,c,set(b)):
                s['sites']+=1
                l,h=G.initial(p,False)
                G.prepare(b,f,p)
                if not G.tighten(l,h,()) or not G.apex(l,h):continue
                G.cells=g.tests_at(p,pi)
                for w,r in zip(W,reqs):
                    G.rows=r
                    if not G.exclude(l[:],h[:],tuple(G.obligations(p,pi,w)),s):
                        raise ArithmeticError(('unresolved',i,b,p,pi,w,dict(s)))
            stats['cases']+=1
            stats['sites']+=s['sites']
            stats['boxes']+=s['boxes']
            stats['depth']=max(stats['depth'],s['depth'])
            print(i,','.join(str(k)+'-'+str(l)for k,l in b),s['sites'],s['boxes'],s['depth'],flush=True)
    print('resolution',scale,'completed',dict(stats),flush=True)
if __name__=='__main__':
    enumerate_cases(sys.argv[1],int(sys.argv[2]),tuple(map(int,sys.argv[3:])))
