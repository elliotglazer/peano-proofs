"""FR-T5. Noncyclic subgroup tables for scaled pairing and radical identities."""
from itertools import product
from math import lcm


def require(value,reason):
    if not value:raise ValueError(reason)


def run(dims):
    e=lcm(*dims)
    V=list(product(*map(range,dims)))
    def dot(x,y):return sum((e//k)*a*b for k,a,b in zip(dims,x,y))%e
    def mul(t,x):return tuple(a*t%k for a,k in zip(x,dims))
    def add(x,y):return tuple((a+b)%k for a,b,k in zip(x,y,dims))
    cases=neg1=neg2=0
    for seed in range(1,13):
        G=list(product(V,repeat=2))
        steps=[G[(seed**(i+2)+17*i+5*seed)%len(G)] for i in range(3)]
        zero=G[0]
        both=lambda f,x:tuple(f(a) for a in x)
        plus=lambda x,y:tuple(add(a,b) for a,b in zip(x,y))
        mult=lambda t,x:both(lambda a:mul(t,a),x)
        S={zero}
        for u in steps:S={plus(s,mult(i,u)) for i,s in product(range(e),S)}
        # Two-site edges, possibly nonzero extra symmetric polar.
        for C in range(2):
            def polar(x,y):
                return ((seed%4)*dot(x[0],y[0])+(seed//2)*dot(x[1],y[1])
                        +(seed%2+C)*(dot(x[0],y[1])+dot(x[1],y[0])))%e
            D={x for x in S if not any(polar(x,y) for y in steps)}
            for t in range(1,e+1):
                image={mult(t,x):x for x in S}
                F={mul(t,u) for u in V}
                rad={z for z,x in image.items()
                     if not any(t*polar(x,y)%e for y in steps)}
                J={z for z in D if all(a in F for a in z)}
                wrong={z for z in image if not any(polar(z,mult(t,y)) for y in steps)}
                require(rad==D&set(image) and rad<=J,'radical equality')
                neg1+=int(wrong!=rad)
                neg2+=int(rad!=J)
                cases+=1
    print('FR-T5',dims,'radical identities',cases,'wrong restriction',neg1,
          'strict upper comparisons',neg2)
    return neg1,neg2


if __name__=='__main__':
    totals=list(zip(*(run(dims) for dims in [(2,4),(3,3),(4,4),(2,6),(2,2,4)])))
    require(all(sum(K)>0 for K in totals),'negative controls failed')
