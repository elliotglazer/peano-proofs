"""Supplementary geometric test for the 458-pair estimate. Standard library."""
import sys
from pathlib import Path
if __name__=='__main__' and len(sys.argv)>=2:
    sys.path.insert(0,str(Path(sys.argv[1]).resolve()))
from mixed import *

WIDTH=(143,145)

class Support(Mixed):
    def __init__(self,a):
        super().__init__(a,WIDTH)
        self.unforced=()
        self.skip=0

    def prepare(self,b,f,p):
        self.skip=1-len(f)
        rows=[]
        for i,j in set(b)-f:
            r=next(z for z in range(3) if abs(p[i][z]-p[j][z])==4)
            x,y=(r+1)%3,(r+2)%3
            a=self.delta[i,j][0]
            offset=sum((p[t][x]-p[t][y])*S for t in (i,j))
            rows.append((a+r,a+x,a+y,3*i+x,3*i+y,3*j+x,3*j+y,offset))
        self.unforced=rows

    def apex(self,l,h):
        miss=self.skip
        for er,ex,ey,ix,iy,jx,jy,z in self.unforced:
            e=max(h[ex]-l[ey],h[ey]-l[ex])
            v=max(0,l[ix]+l[jx]-h[iy]-h[jy]-z,l[iy]+l[jy]-h[ix]-h[jx]+z)
            if max(h[er],-l[er])<2*S+24 or (3*max(0,4*S-e)**2+(2*S+v)**2)*self.bottom>=4*self.top:
                miss-=1
                if miss<0:return False
        return True


    def coherent(self,l,h):
        conflicts={}
        forced={}
        sites={}
        allowed={}
        def fit(i,j,d,e):
            if d==e:return True
            key=(i,j,min(d,e),max(d,e))
            if key in conflicts:return conflicts[key]
            m=3*i;n=3*j
            def poss(c):
                if (i,j,c) not in sites:
                    sites[i,j,c]=[q for q in self.cells[i][c] if all(
                        max(l[m+r],l[n+r])-self.dmax-S<=q[r]<=min(h[m+r],h[n+r])+self.dmax+S
                        for r in range(3))]
                return sites[i,j,c]
            val=any(all(l[m+r]+l[n+r]-2*S<=q[r]+p[r]<=h[m+r]+h[n+r]+2*S for r in range(3))
                for q in poss(d) for p in poss(e))
            conflicts[key]=val
            return val
        left=self.rows
        for _ in range(4):
            mod=False
            nextrows=[]
            for row in left:
                cand=[]
                sat=False
                for t in row:
                    i,j,k,d=t
                    if t not in allowed:allowed[t]=self.possible(t,l,h)
                    if not allowed[t]:continue
                    have=forced.get((i,j,k),())
                    if d in have:sat=True;break
                    if have and (k>=0 or len(have)>=2 or not fit(i,j,d,next(iter(have)))):continue
                    cand.append(t)
                if sat:continue
                if not cand:return None
                if len(cand)==1:
                    i,j,k,d=cand[0]
                    forced.setdefault((i,j,k),set()).add(d)
                    mod=True
                else:nextrows.append(cand)
            if not mod:break
            left=nextrows
        cases=[]
        for (i,j,k),cols in forced.items():
            if k>=0:
                cases.append(((3*i,*self.delta[j,k]),(3*j,*self.delta[i,k])))
                cases[-1]=(cases[-1],self.cells[i][next(iter(cols))])
            elif (i,j) in self.delta:
                for d in cols:
                    opt=[]
                    for a,b in ((1,2),(2,1)):
                        for q in self.cells[i][d]:
                            if all(-h[3*i+(y+b)%3]-h[3*j+(y+a)%3]-S<=q[y]<=-l[3*i+(y+b)%3]-l[3*j+(y+a)%3]+S for y in range(3)):
                                opt.append((a,b,q))
                    if not opt:return None
                    for point,other,idx in ((i,j,1),(j,i,0)):
                        for r in range(3):
                            lower=[];upper=[]
                            for a,b,q in opt:
                                y=(r-(a,b)[idx])%3
                                z=3*other+(y+(a,b)[1-idx])%3
                                lower.append(-q[y]-S-h[z])
                                upper.append(-q[y]+S-l[z])
                            k0=3*point+r
                            l[k0]=max(l[k0],min(lower));h[k0]=min(h[k0],max(upper))
                            if l[k0]>h[k0]:return None
        return tuple(cases)

    def exclude(self,l,h,obligations,stats,depth=0):
        stats['boxes']+=1
        stats['depth']=max(stats['depth'],depth)
        if stats['boxes']>=self.limit:return False
        if self.skip==0:
            for er,*_ in self.unforced:
                if h[er]<0:h[er]=min(h[er],-2*S-24)
                if l[er]>0:l[er]=max(l[er],2*S+24)
        if any(lo>hi for lo,hi in zip(l,h)) or not self.apex(l,h):return True
        if not self.tighten(l,h,obligations) or not self.apex(l,h) or not self.cut_check(l,h):
            return True
        edge_only=self.skip==1 and len(self.unforced)<=1
        if depth>=(3 if edge_only else 1):
            tag=self.coherent(l,h)
            if tag is None:return True
            if tag:
                obligations=obligations+tuple(t for t in tag if t not in obligations)
                if not self.tighten(l,h,obligations):return True
        i=max(range(3*self.n if edge_only else 0,self.length),key=lambda j:h[j]-l[j])
        if h[i]-l[i]<=1 or depth>=110:
            self.fail=(l,h)
            return False
        m=(l[i]+h[i])//2
        u,v=h[:],l[:]
        u[i]=v[i]=m
        return (self.exclude(l,u,obligations,stats,depth+1) and
                self.exclude(v,h,obligations,stats,depth+1))

def run(force=None,which=()):
    counts=Counter()
    for i,(sh,a,c,f,W) in enumerate(candidate_list(1)):
        if which and i not in which:continue
        g=Support(a)
        g.limit=10**9
        rows=cuts(a,tuple(covers(paths(sh))))
        reachable=1
        for _ in a:
            for j in bits(reachable):reachable|=a[j]
        if reachable!=(1<<len(a))-1:rows=[]
        needs=[remaining_requirements(a,c,rows,w) for w in W]
        for b in representatives(sh,a,c,f,4):
            if force is not None and len(b)!=force:continue
            s=Counter()
            for p,pi in placements(a,c,set(b)):
                s['sites']+=1
                l,h=g.initial(p,not b)
                g.prepare(b,f,p)
                if not g.tighten(l,h,()) or not g.apex(l,h):continue
                g.cells=tests_at(p,pi)
                for w,r in zip(W,needs):
                    g.rows=r
                    if not g.exclude(l[:],h[:],tuple(g.obligations(p,pi,w)),s):
                        raise ArithmeticError(('budget' if s['boxes']>=g.limit else 'unresolved',i,b,p,pi,w))
            counts['cases']+=1
            counts['sites']+=s['sites']
            counts['boxes']+=s['boxes']
            counts['depth']=max(counts['depth'],s['depth'])
            print(i,b,s['sites'],s['boxes'],s['depth'],flush=True)
    print('passed',dict(counts),flush=True)
if __name__=='__main__':
    run(int(sys.argv[2]) if len(sys.argv)>2 else None,tuple(map(int,sys.argv[3:])))
