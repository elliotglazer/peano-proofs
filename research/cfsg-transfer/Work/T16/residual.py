"""Check all distinguished members of the remaining inner fours."""
import signed as s


def scan(idx,data):
    s.setup(idx,data)
    for j,(cl,cg,c) in enumerate(s.entry):
        t=cl[0]
        for orb in s.classes(sorted(y for y in c if y!=t and y in s.lookup),cg):
            u=orb[0]
            v=s.mul(t,u)
            if j>min(s.lookup[u],s.lookup[v]) or s.pass_pair(t,u):
                continue
            F=(t,u,v)
            G=[g for x in F for g in s.oddgens(x)]
            sizes=[len(s.orbit(x,G)[0]) for x in F]
            s.require(max(sizes)<=16 and all(s.lookup[x]==j for x in F),'residual')
            print('  residual',j,len(orb),sizes)


if __name__=='__main__':
    s.sys.stdout.reconfigure(newline='\n')
    files=('B5/eights.json','B6/rank-data.json','Shared/catalogue_data/words.json')
    data=[s.load(s.root/f,d) for f,d in zip(files,s.DIGESTS)]
    for i in (2,3,4,6):
        scan(i,data)
