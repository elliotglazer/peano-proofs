"""Joint laws in several nonstandard coordinates over F2, F3 and F4."""
from algebra import Field
from collections import Counter
from itertools import product


class Tables(Field):
    def neg(self, x):
        return x if self.q in (2,4) else -x % self.q

    def minus(self, a, b):
        return tuple(self.add(x,self.neg(y)) for x,y in zip(a,b))

    def dot(self, a, b):
        assert len(a) == len(b)
        c = 0
        for i,j in zip(a,b):
            c = self.add(c,self.mul(i,j))
        return c

    def mat(self, a, b):
        return tuple(self.dot(r,b) for r in a)

    def rank(self, rows):
        piv = {}
        for row in rows:
            for k,u in enumerate(row):
                x = row[k]
                if not x:
                    continue
                if k in piv:
                    row = self.minus(row,self.multiple(x,piv[k]))
                else:
                    inv = next(y for y in self.e if self.mul(x,y)==1)
                    piv[k] = self.multiple(inv,row)
                    break
        return len(piv)

    def forms(self, n, alt):
        diag = [0] if alt else [x for x in self.e if x == self.bar(x)]
        for d in product(diag, repeat=n):
            for b in product(self.e, repeat=n*(n-1)//2):
                a = [[0]*n for _ in range(n)]
                h = iter(b)
                for i in range(n):
                    a[i][i] = d[i]
                    for j in range(i+1,n):
                        a[i][j] = next(h)
                        x = self.bar(a[i][j])
                        a[j][i] = self.neg(x) if alt else x
                yield tuple(tuple(row) for row in a)


def axis(k,n):
    return tuple(int(i==k) for i in range(n))


def check(q,alt):
    F = Tables(q)
    cases,draws,slots = 0,0,0
    # Full ambient N=2, three compressed coordinates. J=(I,v).
    N = 2
    v = (q-1,1)
    t = q-1
    basis = list(F.forms(N,alt))
    shear = basis[-1]
    for m in range(N+1):
        for r in range(N-m+1):
            # Underlying normalized (d,x,0) / (y,0,z).
            def coord(x,y):
                # x'=T x, y'=(T^dagger)^-1 y + D x', with T a transvection
                u,w = x
                x2 = (F.add(u,F.mul(t,w)), w)
                a,b = y
                y0 = (a,F.add(b,F.neg(F.mul(F.bar(t),a))))
                y2 = F.plus(y0,F.mat(shear,x2))
                # compressed pullback at (x',0)
                return x2+(0,), y2+(F.dot(tuple(F.bar(b) for b in v),y2),)
            coordinate_u = []
            for k in range(m,N):
                e = axis(k,N)
                zero = (0,)*N
                coordinate_u.append((e,zero) if k < m+r else (zero,e))
            def compressed(raw):
                # all representatives plus (v,-1) in kernel J
                return [coord(x,y) for x,y in raw]+[(v+(F.neg(1),),(0,0,0))]
            def unlift(raw):
                return [(x[:m+r],y[:m+r]) for x,y in raw[:r]] + [
                    (x[:m+r],y[:m+r]) for x,y in raw[N-m:]] + [
                    ((0,)*(m+r)+(1,),(0,)*(m+r+1))]
            def target(raw):
                out = unlift(raw)
                return [(x+(0,),y+(0,)) if len(x)==m+r else (x,y)
                        for x,y in out]
            def vertical(raw):
                return len(raw)-F.rank(x for x,y in raw)
            def count(a,b):
                return len(b)-F.rank(F.minus(F.mat(a,x),y) for x,y in b)
            members = []
            for d in F.forms(m,alt):
                members.append([(axis(i,N),tuple(row[i] for row in d)+(0,)*(N-m))
                                for i in range(m)])
            members.append([((0,)*N,axis(i,N)) for i in range(m)])
            if m:
                # individual one-dimensional deficiencies
                members.extend([member[:-1] for member in members[:2]])
            raws = [coordinate_u+member for member in members]
            for raw in raws:
                assert vertical(raw)==vertical(compressed(raw))
            lhs = Counter()
            rhs = Counter()
            for g in F.forms(N+1,alt):
                joint = tuple(count(g,compressed(raw)) for raw in raws)
                lhs[joint] += 1
                draws += 1
                slots += len(raws)
                if alt:
                    for c,raw in zip(joint,raws):
                        if len(raw) == N:
                            assert (c+vertical(raw)-(N+1))%2 == 0
            for g in F.forms(m+r+1,alt):
                rhs[tuple(count(g,target(raw)) for raw in raws)] += 1
            a,b = sum(lhs.values()),sum(rhs.values())
            assert {k:b*v for k,v in lhs.items()} == {k:a*v for k,v in rhs.items()}
            cases += 1
    print("order",q,"type","alternating" if alt else
          ("Hermitian" if q==4 else "symmetric"),"joint laws", cases,
          "draws", draws, "slot tests", slots)


if __name__ == '__main__':
    for q,alt in ((2,True),(3,True),(3,False),(4,False)):
        check(q,alt)
