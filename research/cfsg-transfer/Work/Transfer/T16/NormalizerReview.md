# The elementary eight in the double cover of $M_{22}$

**Verdict, 19 December 2026.** The calculation in [FixedFamilies §4](../FixedFamilies.md#L62-L92) proves the required positive assertion. I checked the resulting [paragraph in §24](section.tex#L233-L257), including surjectivity, the central kernel of order two, transport to every conjugate, the index $21$ and the final containment. It can stand as written. The earlier text ended the proof of Corollary 24.2 without this separate calculation. Identifying the generator $y^{11}$ alone would leave the restriction of an extension to the normalizer undetermined.

All links to the source below use AxiomMath/CFSG at `a41915e0ff87cecea74bdae2913db9b498a39c90`. Write [C48](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/Background/C48SporCoverM22.lean#L106-L111) for `C48SporCoverM22` and [C48Z](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/Background/C48SporCoverM22Z.lean#L199-L408) for the preceding centre bound. The replacement is for the **conclusion** of C48, lines 106–111. It needs neither the lifted-word stabilizer `stab8` invoked in [lines 146–227](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/Background/C48SporCoverM22.lean#L146-L227) nor any premise about the outcome of an inquiry into that certificate. It imposes no choice of the lifts of the two normalizer generators. [Edition §§2–5](Edition.md#L11-L108) gives the separate proof of the kernel and its marked generator used in [T20 §8.1](../T20.md#L237). Here one can start directly with a central double extension. Even the perfectness of its domain is unnecessary at this step.

## 1. The intersection calculation

Let $X=\langle A,B\rangle$ be the [native permutations](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Blueprint/NativeSporadic.lean#L37-L39) of degree 22. Multiplication is composition, $ab(i)=a(b(i))$. I compared the following data with [normalize22.py, lines 10–40](../Checks/normalize22.py#L10-L40).

* The three [basis words](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/Vol2/KGFactC31M22Data.lean#L45-L47) use $A,B$ in [the specified order](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/Vol2/KGFactC31M22RefBase.lean#L32-L64). Eight distinct square-free products, each squaring to one, give an elementary abelian subgroup $E$ since the pair products force commutation.
* The two [normalizer words](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/Background/C48SporCoverM22Data.lean#L13-L37) use $x,y$ of [the presentation](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Sporadic/Recognition/M22MultiplierInputs.lean#L12-L58). Denote their images by $g,h$. The conjugation masks $(1,4,2),(5,3,7)$ give $g,h\in N_X(E)$, and $|\langle g,h\rangle|=1344$. The orbit of $E$ has size $330$, so $|X|=443520$ gives $N_X(E)=\langle g,h\rangle=N$. This checks [C48, lines 57–104](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/Background/C48SporCoverM22.lean#L57-L104) without using any action of a central cover.

Take $P$ stabilizing the unordered pair $\{\{0,1\},\{2,9\}\}$. The orbit has size $3465$ and the full set of edge returns, including the identity, is closed under multiplication and has size $128$. Thus $P$ is Sylow. The following explicit choice attains the maximum in [line 39](../Checks/normalize22.py#L39).
$$
u=(BAB)^2,\qquad J=P\cap uNu^{-1},\qquad |J|=64.
$$
Indeed $64$ is the full $2$-part of $1344$. Any other intersection of order $64$ in that test is conjugate to $J$ in $X$ by Sylow conjugacy in the transported normalizers.

Let $q:Q\twoheadrightarrow X$ have central kernel $Z\simeq\mathbf F_2$. Choose lifts of the seven generators in [Edition §4](Edition.md#L67-L87) and take the descending word section on $P$. Each replacement of an offending pair contributes a central bit. Leftmost collection therefore gives the defect
$F(a,b)=C(a,b)\cdot r$ for one vector of 28 bits. An actual extension satisfies the associativity equations of [m22.py, lines 166–203](m22.py#L166-L203), here denoted $\mathcal A$ to distinguish them from the permutation $A$.

For $t\in X$ write $K_t=P\cap tPt^{-1}$. On $K_t$, conjugation by a lift of $t^{-1}$ fixes the kernel and compares two normalized sections. Thus
$$
 F(a,b)+F(t^{-1}at,t^{-1}bt)=f(a)+f(b)+f(ab),\qquad f(1)=0.
$$
Write $\mathcal T_t$ for the equations remaining after elimination of the $|K_t|-1$ auxiliary bits. For $L\le P$ let $\mathcal S_L$ denote the residual equations from $F(a,b)=f(a)+f(b)+f(ab)$ on $L$. These last equations are equivalent to a splitting on $L$, by multiplying the section value at $a$ by the kernel element corresponding to $f(a)$. Every test uses its own cochain. In [normalize22.py, lines 42–72](../Checks/normalize22.py#L42-L72) the additions in the first columns are exclusive-or, so repeated arguments cancel, and the omitted identity column imposes normalization.

Here are independent binary ranks. $\mathcal T$ combines the 42 nontrivial proper intersections in [m22.py, lines 205–229](m22.py#L205-L229). The single element $t=B^2A$ already suffices, with $|K_t|=8$. A sum means the span of the indicated rows.

| System $R$ | $\dim R$ | $\dim(R+\mathcal S_J)$ | $\dim(R+\mathcal S_P)$ |
|---|---:|---:|---:|
| $\mathcal A+\mathcal T_t$ | 22 | 22 | 24 |
| $\mathcal A+\mathcal T$ | 23 | 23 | 24 |

The individual ranks of $\mathcal A,\mathcal T_t,\mathcal S_J,\mathcal S_P$ are $18,6,18,24$. For the latter three projections the cochain nullity is three each. Thus all $2^{28-23}=32$ vectors of the full test pass on $J$, and $16$ pass on $P$, with $2^3$ cochains per passing vector. These agree with [the recorded output](../Checks/normalize22.txt). Equality of the ranks before and after imposing $\mathcal S_J$ is enough. In particular the argument requires no converse saying that every surviving vector is the restriction of a global extension. The single-intersection test avoids any dependence on the completeness of the double coset list.

## 2. Transfer and the actual caller

The inverse image of $J$ is a direct product with $Z$. Transport the splitting by any lift of a conjugator to obtain the same conclusion for a Sylow subgroup $S$ of any $aNa^{-1}$. Put $D=q^{-1}(aNa^{-1})$ and $D_2=q^{-1}(S)$. Projection $D_2\to Z$ fixing $Z$ factors through $D_2/D_2'$. Precompose with transfer from $D$. For $z\in Z$, every coset is fixed and every factor is $z$ since $z$ is central. Hence the composite sends $z$ to $z^{[D:D_2]}=z^{21}=z$. Its abelian target kills $D'$, giving $D'\cap Z=1$. This also proves splitting over $aNa^{-1}$. The variable transfer uses finite cosets, one factor per coset. Here $Q$ itself has order $2|X|$.

The target in [C48SporCoverDefs, lines 11–28](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/Background/C48SporCoverDefs.lean#L11-L28) is $V\cap Z(K)=1$ in case 3 with the specified $\operatorname{PSL}_3(2)$ quotient. Retain the full hypotheses there. Write $M_0$ for the normal closure of $L$ in $M$ and $\bar M_0$ for its image in $K/Z(K)\simeq X$. We have $M_0\le K$, $M\le N_H(K)$ and $V\le M_0$ with $V=[V,M_0]$. As in [C48, lines 269–332](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/Background/C48SporCoverM22.lean#L269-L332), $|M_0/O_2(M_0)|=168$ rules out the first two extension alternatives by divisibility. In the remaining case $\bar M_0$ has a normal elementary eight with quotient of order $168$ and so has order $1344$.

There is a short independent check of the required conjugacy in [C48, lines 229–267](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/Background/C48SporCoverM22.lean#L229-L267). The 35 involutions of $P$ are all in the orbit of $A$ under conjugation, which has size $1155$. Sylow conjugacy therefore exhausts the involutions of $X$. For $h$ above of order seven, none commutes with $h$, and precisely the seven elements of $E-\{1\}$ commute with all their $\langle h\rangle$-conjugates. Since $7^2\nmid |X|$, conjugate a Sylow seven of $\bar M_0$ to $\langle h\rangle$. Its normal elementary eight is then $E$, and $\bar M_0$ is $N$ in these coordinates. The computation also gives $C_X(E)=E$ by testing within $N$ and $C_X(N)=1$ by testing $g,h$ on $E$.

The order-four centre is excluded separately as described below. When the centre is trivial the target follows immediately. When it has order two, the composite of $K\to K/Z(K)$ with the fixed isomorphism to $X$ is the required $q$. Its image of $M_0$ lies in a conjugate of $N$, so $V=[V,M_0]\le D'$, giving the result at [C48, lines 353–384](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/Background/C48SporCoverM22.lean#L353-L384). This branch needs no splitting over a four-cover and no assertion on a three-cover. The separate $HS$ and $Ru$ cases in the assembly are unchanged.

## 3. A check of the preceding centre bound

Corollary 24.2 and the $2$-group hypothesis allow $|Z(K)|=1,2,4$, with cyclic centre. For the exclusion of four, [C48Z, lines 301–358](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/Background/C48SporCoverM22Z.lean#L301-L358) uses the size of the outer automorphism group. The following positive calculation gives the exact needed assertion directly, using only $X,E,N$ above.

**Assertion.** If $\alpha\in\operatorname{Aut}(X)$ preserves $N$ and induces the identity on $N/E$, then $\alpha^2=1$.

Indeed $\langle g,h,B\rangle=X$, by the orbit of $E$ of size 330 and its stabilizer containing $N$. Test the 64 pairs $(eg,jh)$ for $e,j\in E$ as images of $g,h$. Exactly 32 have orders $2,7$. Evaluate a fixed word for every element of $N$ on the new pair. Requiring a bijection and agreement on every left multiplication by $g,h$ leaves 16 maps $\phi$. All square to the identity on $N$. Every possible $\alpha|_N$ is among them.

Put $D_0=N\cap B^{-1}NB$ of order 32. For $k=\alpha(B)$ one must have
$$
 k\phi(d)k^{-1}=\phi(BdB^{-1})\qquad(d\in D_0).
$$
Choose one involution $d_0$ of $D_0$. For each involution $s$ let $t_s A t_s^{-1}=s$, taking $t_s$ from the conjugation orbit above. For the single equation at $d_0$ the entire list of $k$ is
$$
 t_{\phi(Bd_0B^{-1})}\,C_X(A)\,t_{\phi(d_0)}^{-1}.
$$
The edge returns in that orbit generate $C_X(A)$ of order $384$. Imposing all equations leaves 32 pairs $(\phi,k)$, and $|k|=4$ leaves 16. For each, choose the transporter word $w(g,h,B)$ carrying $E$ to $kEk^{-1}$ and put $n=w(g,h,B)^{-1}k\in N$. The check gives $w(\phi(g),\phi(h),k)\phi(n)=B$ in all 16 cases. Thus $\alpha^2(B)=B$. Together with its effect on $N$ this proves the assertion. No sufficiency of the filters for extending a partial map is used.

In the application each $x\in R$ normalizes $K,M_0$ and acts trivially on $M_0/O_2(M_0)$ by the Sylow and centralizer-section hypotheses. The image of $O_2(M_0)$ lies in the normal elementary eight since the quotient by it is nonabelian simple. Thus the induced automorphism satisfies the assertion, after the same conjugacy as in §2. Consequently $x^2$ centralizes $K/Z(K)$. It centralizes $K$ because an automorphism acting trivially modulo the centre has central difference a homomorphism $K\to Z(K)$, trivial by perfectness.

By [C48Z, lines 168–193](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/Background/C48SporCoverM22Z.lean#L168-L193), $Z(K)\le R$. Indeed it centralizes $V$, belongs to $M$ and is a normal $2$-subgroup of the centralizer of the section in $M$. If cyclic of order four, it contributes a nonidentity square to $C=\langle x^2:x\in R\rangle$. Then $C$ is nontrivial characteristic in $R$ and centralizes $K$. The control hypothesis on the normalizers in $H$ of such characteristic subgroups forces $K\le N_H(C)\le M$. Hence $M_0\trianglelefteq K$ and $\bar M_0\trianglelefteq X$, impossible since $1<1344<443520$ and $X$ is simple, as in [C48Z, lines 356–408](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/Background/C48SporCoverM22Z.lean#L356-L408). This excludes four before invoking the restriction calculation.

## 4. Independent reproduction

I reviewed both original programs and their stored outputs. For this check I ran the following short independent calculation, omitting the presentation enumeration and the higher-modulus computations. The first 28 bits encode the original coordinates. The auxiliary bits have larger indices and are eliminated first by highest-bit pivots. Thus the rows whose leading bits are below 28 span exactly the consequences on the original coordinates. The number of auxiliary variables minus the number of larger pivots gives cochain nullity. The restriction test needs only these fixed binary calculations.

Output with assertions enabled, exit status zero

```text
one intersection 18 22 22 24
all intersections 42 23 23 24
automorphism filters [32, 16, 32, 16]
```

```python
from itertools import product
I = tuple(range(22))
A = (12,7,15,11,4,21,16,1,9,8,13,3,0,10,14,2,6,17,18,19,20,5)
B = (21,17,20,12,11,10,14,13,8,7,6,4,1,19,5,15,18,3,16,9,0,2)

def m(a,b): return tuple(a[i] for i in b)
def inv(a): return tuple(map(a.index,I))
def c(a,b): return m(a,m(b,inv(a)))
def order(a):
    t, k = a, 1
    while t != I:
        k, t = k+1, m(t,a)
    return k

# New edges multiply transporters on the left. A path is stored in visit order.
def paths(start, action, gens=(A,B)):
    queue, rep = [start], {start:()}
    for point in queue:
        for i, g in enumerate(gens):
            image = action(g,point)
            if image not in rep:
                rep[image] = rep[point]+(i,)
                queue.append(image)
    return rep

def evaluate(path, gens=(A,B)):
    t = I
    for i in path:
        t = m(gens[i],t)
    return t

def word(s,a=A,b=B):
    return evaluate(reversed(s), {1:a,-1:inv(a),2:b,-2:inv(b)})

def flag(g,f):
    return tuple(sorted(tuple(sorted((g[i],g[j]))) for i,j in f))

base = ((0,1),(2,9))
T = {x:evaluate(w) for x,w in paths(base,flag).items()}
P = sorted({m(inv(T[flag(a,p)]),m(a,u)) for p,u in T.items() for a in (A,B)})
assert (len(T),len(P)) == (3465,128)
assert all(m(a,b) in P for a,b in product(P,repeat=2))

E = [I]
for s in ('2121212122212121221222122121222122',
          '121221212121212221212212121222122','1222122121'):
    E += [m(e,word(list(map(int,s)))) for e in E]
assert len(set(E)) == 8 and all(m(x,x)==I for x in E)
x = word([1,2,2,1,2,1,-2,1,2,2,1,2,1,2,1,-2,1,2,1,-2,1,-2])
y = word([1,2,1,-2,1,2,1,2,1,2,2,1,2,1,-2,1,-2,1])
g = word([-2,1,2,-1,-2,1,1],x,y)
h = word([1,-2,1,2,2,2,1,2],x,y)
assert [[E.index(c(a,E[i])) for i in (1,2,4)] for a in (g,h)] == [[1,4,2],[5,3,7]]
E = frozenset(E)
def move(a,F): return frozenset(c(a,e) for e in F)
N, F = paths(I,m,(g,h)), paths(E,move,(g,h,B))
assert len(paths(E,move)) == len(F) == 330 and len(N) == 1344
assert (order(g),order(h),order(B)) == (2,7,4)
u = word([2,1,2]*2)
J = [a for a in P if c(inv(u),a) in N]
assert len(J) == 64

# Binary collection and echelon storage, lowest numbered coordinate in bit zero.
G, W = [], {I:()}
for i in range(7):
    a = next(a for a in P if a not in W and m(a,a) in W and all(c(a,t) in W for t in W))
    G.append(a)
    W.update({m(a,z):(i,)+w for z,w in W.items()})
assert sorted(W) == P
def collect(a,b):
    w, r = list(W[a]+W[b]), 0
    for _ in range(36):
        k = next((i for i in range(len(w)-1) if w[i]<=w[i+1]),None)
        if k is None:
            assert tuple(w)==W[m(a,b)]
            return r
        i,j = w[k:k+2]
        r ^= 1 << (i+j*(j+1)//2)
        w[k:k+2] = W[m(G[i],G[j])]
    raise AssertionError
C = {(a,b):collect(a,b) for a,b in product(P,repeat=2)}
def enlarge(V, rows):
    R = V.copy()
    for r in rows:
        while r:
            i = r.bit_length()-1
            if i not in R:
                R[i] = r
                break
            r ^= R[i]
    return R

def projected(K,t=None):
    bit = {a:1<<(28+i) for i,a in enumerate(z for z in K if z!=I)}
    bit[I] = 0
    if t is not None:
        p = {a:c(inv(t),a) for a in K}
    def rows():
        for a,b in product(K,repeat=2):
            r = bit[a]^bit[b]^bit[m(a,b)]^C[a,b]
            if t is not None:
                r ^= C[p[a],p[b]]
            yield r
    R = enlarge({},rows())
    L = [v for k,v in R.items() if k<28]
    return L, len(K)-1-len(R)+len(L)

V = enlarge({},(C[a,b]^C[m(a,b),s]^C[b,s]^C[a,m(b,s)] for a,b,s in product(P,P,G)))
t = m(B,m(B,A))
D = [z for z in P if c(inv(t),z) in W]
U, Udim = projected(D,t)
L, Ldim = projected(J)
Q, Qdim = projected(P)
assert (len(D),len(U),len(L),len(Q),Udim,Ldim,Qdim) == (8,6,18,24,3,3,3)
Y = enlarge(V,U)
print('one intersection',len(V),len(Y),len(enlarge(Y,L)),len(enlarge(Y,Q)))
seen, count = set(), 0
for pt,z in T.items():
    if pt in seen:
        continue
    seen.update(flag(a,pt) for a in P)
    K = [a for a in P if flag(a,pt)==pt]
    if z!=I and len(K)>1:
        V = enlarge(V,projected(K,z)[0])
        count += 1
print('all intersections',count,len(V),len(enlarge(V,L)),len(enlarge(V,Q)))

# Nonidentity involutions and the order-seven test.
cl = {x:evaluate(w) for x,w in paths(A,c).items()}
invol = {a for a in P if a!=I and m(a,a)==I}
assert len(invol)==35 and len(cl)==1155 and invol <= set(cl)
assert all(c(h,a)!=a for a in cl)
assert {a for a in cl if all(m(a,b)==m(b,a) for b in paths(a,c,(h,)))} == E-{I}
assert {a for a in N if all(c(a,e)==e for e in E)} == E
assert {a for a in E if c(g,a)==c(h,a)==a} == {I}

# The auxiliary automorphism bound used before taking a double cover.
R = {m(inv(cl[c(a,x)]),m(a,w)) for x,w in cl.items() for a in (A,B)}
CA = paths(I,m,R)
assert len(CA)==384 and all(c(k,A)==A for k in CA)
D = [d for d in N if c(B,d) in N]
assert len(D)==32
d = next(d for d in D if d in cl)
stats = [0]*4
for e,j in product(E,repeat=2):
    a,b = m(e,g),m(j,h)
    if order(a)!=2 or order(b)!=7:
        continue
    stats[0]+=1
    f = {z:evaluate(w,(a,b)) for z,w in N.items()}
    if len(set(f.values()))!=1344:
        continue
    if any(f[m(k,z)]!=m(f[k],f[z]) for z in N for k in (g,h)):
        continue
    stats[1]+=1
    assert all(f[f[z]]==z for z in N)
    for v in CA:
        k = m(cl[f[c(B,d)]],m(v,inv(cl[f[d]])))
        if any(c(k,f[z])!=f[c(B,z)] for z in D):
            continue
        stats[2]+=1
        if order(k)!=4:
            continue
        stats[3]+=1
        w = F[move(k,E)]
        n = m(inv(evaluate(w,(g,h,B))),k)
        assert evaluate(w,(a,b,k)) == m(B,inv(f[n]))
print('automorphism filters',stats)
```

### Snapshots checked

SHA-256 of the files at review time, including the inserted paragraph in `section.tex`

| File relative to `Work/Transfer` | SHA-256 |
|---|---|
| `T16/section.tex` | `cfc55de9d6868e25cd1bf52706a7c358332a83d042c3e04f14c6e6c00c509066` |
| `T16/Edition.md` | `8605feec7d7e279ef72bf07720c26a1383f402f293d8652a83eaeac6bbb5c8e8` |
| `T16/m22.py` | `cec2d8555b53c439ecd223f1a0adadaf171545775cca3323f506961dbdcb2d84` |
| `T16/m22.txt` | `2f77c9f2f5d33395d041042ee032774452f12be5ee81c06539acab41549713cc` |
| `FixedFamilies.md` | `9a72b99992a21975f57185a73884a53d321991551c5999c2313d27ee95d2ae83` |
| `Checks/normalize22.py` | `7c2240f7e21cead762a44ee4f3d5611563b01d37f0152aa327acc985000d321e` |
| `Checks/normalize22.txt` | `3e72fdba856f6331196a74b658e47f1d8062268e5f55d1f729d8a73b3f0d88d9` |
| `T20.md` | `d33c108e34d03ece27b62bddc9106ca14ccb51e67df8eea6809363298fa17ab9` |
