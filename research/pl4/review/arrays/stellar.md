# Tests at arbitrary intermediate subcomplexes

17 December 2026 UTC. Independent attack on §§3 and 32 of A6 `drafts/a6/pl4.tex`, SHA-256 `b3cb9215c4a5cc6e0e8cd48fbb8407648ac9d73dbb9beef8661506174b1d9748`, checked through A7 `drafts/a7/pl4.tex`, SHA-256 `54f31193a633f7bc67c7a50a367c93839d116e23fae25825c2e1a7e76daa8175`. References below use A7 lines. The PL arguments in these sections are unchanged. The section on assembly has moved by 32 lines since A6. I use the cap operations, product cut and number predicate of `cl:cap`, `cl:product` and `cl:finite` as internal inputs and test the hypotheses for their use. This pass does not independently prove the local category statements.

## ARL4-L1. The support when all the vertices are already present

For a deliberately troublesome test in \(K=\partial\Delta^5\), take \(U'\) with edges \(01,12,20,24,34\) and isolated vertex \(5\). Add \(23\) and \(234\) to get \(U\). The pair \(23,234\) is free in \(U\). It is nonfree in the ambient \(K\), and every vertex of both simplices is already in \(U'\). The first component of \(U'\) has a cycle. Any argument identifying \(U'\) by the set of original vertices, or requiring the whole intermediate object to be a ball, would fail on this test.

A nonempty simplex of \(\operatorname{sd}^2 K\) is a chain \(\mathcal F_0\subset\cdots\subset\mathcal F_r\) of nonempty flags. Its carrier in \(K\) is the largest entry of \(\mathcal F_r\). Its block indices are *all entries of* \(\mathcal F_0\). Thus for any subcomplex \(L\) one has
\[
 H_K(\alpha)\cap L=
 \begin{cases}H_L(\alpha)&\alpha\in L,\\
 \varnothing&\alpha\notin L,\end{cases}
 \quad N_K(U)\cap L=N_L(U\cap L),\quad
 R_K(U)\cap L=R_L(U\cap L).
\]
This is equality on the subdivided complexes, including on intersections of the two pieces. Subdivision has made \(\operatorname{sd}U\) full on the **faces** of \(U\). In the example the omitted triangle interior cannot produce a spurious incidence of \(H_K(234)\) with \(U'\). There can and must be incidences with the *blocks* of its proper faces.

For a paste \(K=K_1\cup_S K_2\) the carrier test puts the entire chain on at least one bank. Hence the block of a shared face is exactly the union of its two bank blocks along the \(S\)-block. For \(U_i\supseteq S\) we obtain the equality of marked supports
\[
 N_K(U_1\cup U_2)=N_{K_1}(U_1)\cup_S N_{K_2}(U_2).
\]
This proves the support assertion even for terminal omissions with every proper face retained. An exterior block can meet the *top* of the initial collar but is disjoint from the entire base \(S\). Thus commuting past the gluing of the bases in `pl:glue` requires only disjoint commutations (663–702, 20619–72).

## ARL4-L2. Side walls, closed components and sphere complements

The straightenings of 704–37 preserve every simplex of \(\operatorname{sd}K\). A frontier point has a mixed carrier. On that carrier one can vary the total height by swapping mass between vertices of opposite marks while keeping all complementary barycentric coordinates fixed. This free direction survives on every original boundary stratum containing the carrier. For \(0<a<b<1\) the slab \(a\le h\le b\) has faces given by surviving vertices of each color and by endpoint equalities. Its order product supplies a PL collar. A bilinear formula for varying height and rescaling barycentric coordinates would not itself justify a PL map.

In the stronger collar of 739–832 the potentially circular instance occurs at a face on the seam of two boundary patches. Let \(D\) be the ambient link and \(P,Z\) the two patches of its boundary. All are balls in the seam case by the given product charts and the transverse link calculation. The prescription from the larger faces on \(N_D(P)\) is forced by splitting flags at this face. The extra indices outside \(P\) in the minimal flag must come above every index in \(P\), placing just their interface at level one. On the \(Z\) side the restriction in L1 gives \(N_Z(\partial P)\). To extend the map, the only unfilled regions on the bases are first \(R_Z(\partial P)\), then \(R_D(P)\). Both are balls by collar absorption in **smaller ambient dimension**. This also works at \(\dim D=1\), where \(P,Z\) are distinct endpoints, \(N_Z(\partial P)\) is empty, the entire \(Z\) is the upper endpoint of the vertical side and \(R_D(P)\) is the remaining interval. A closed component of the boundary patch uses the construction with \(P=\partial D\) and no vertical side. Each extension over a ball can respect the already prescribed entire boundary. None extends a boundary map over the earlier \(U'\).

In 834–84 the local product conclusion for a codimension-zero submanifold of a closed manifold comes from the smaller-dimensional ball complement conclusion on links. The latter uses a **given ball with its PL identification**, and a small inner simplex affine in both identifications. Removing the small simplex leaves one explicitly collared ball on the sphere side. On the submanifold side it gives the desired exterior plus a collar, absorbed using the previous construction. The induction never infers a ball from an arbitrary embedded hypersphere. For an attaching patch in \(\partial N_K(U')\) only product charts on its rim are needed. Its exterior in that boundary may have unrelated topology.

The lateral condition in 20570–20606 can be tested directly. With \(T_r\) as there, \(T_r(t)\le0\) for \(t\le0\) and for \(0\le t\le a/4\) at \(r=a/4\). Thus \(\tau_1(r)^{-1}\tau_0(r)\) fixes the temporary side pointwise and at the end identifies the initial positive strips. The old boundary outside the base need not be fixed. Transport of every later attaching map by \(g f^{-1}\) is essential. The side itself lies on the exterior, so there is no discontinuous extension over an interior wall.

## ARL4-L3. A free pair can lie entirely in the old boundary

The case \(\sigma,\tau\subseteq\partial K\) in 20674–20759 looks particularly dangerous. In the notation there, the disk \(H_{\operatorname{lk}_K\sigma}(\tau\setminus\sigma)\) can touch the edge of the base of \(B_K(\sigma)\). The complementary ball assertion must be applied in the full sphere \(\partial B_K(\sigma)\), which also includes the coned edge of that base. In this sphere the disk is a codimension-zero ball. Its parametrization can be fixed first, then extended over the complementary ball and the whole normal ball. Similarly the shared lower disk in \(\partial D_\tau\) is fixed before extending. By the middle and upper flag factors in `pl:block-face` these two prescriptions use exactly the same coordinates on their product. For the smallest test take a single tetrahedral boundary face of a four-simplex and a triangle on it. The disk in the link is an initial subinterval with one endpoint on the old boundary. Using only the link interval in place of the whole boundary of its cone would lose the returning side of the required chart.

All incident cofaces of \(\sigma\) except \(\tau\) are absent from \(U\) regardless of how many exist in \(K\). Thus L1 and comparability exclude extra intersections with \(P=N_K(U')\). In particular the nonball example of L1 really has the two disjoint rectangles, after removing the last product direction, on the first attachment at \(d=1\). Gluing two three-balls at these two disks need not give a ball. The second attachment uses the annulus \(\partial(D^1\times[-1,0])\times D^1\) in the resulting boundary. At \(d=0\) the first operation is a disjoint union and the second uses two disks. At \(d=2\) the first uses an annulus and the second a closed sphere. The two-sided product-cut hypothesis in `cl:product` allows each of these cases. Indeed the patches on the respective boundaries are embedded codimension-zero surfaces, with edge charts from the two-dimensional case of `pl:complement`. After identification their interiors have two opposite normals and the edge has the half-chart of 630–42. The patches carry a common product interval. In all three cases the two new pieces together form the box, enlarged by the collar over a disk on its boundary. Only this final local union has to be a ball. For \(d=3\) there is no spare interval, but the common locus is exactly \(S^2\times\{0\}\) and the other edge is at height 1. This meets the closed-surface reassociation hypothesis.

## ARL4-L4. Crossing planes, interior circuits and an arbitrary coface complex

At 960–1086 the test is stronger than comparing subdivisions of one ball in isolation. Let \(C\) be any positive-dimensional sign cell, with its cofaces having arbitrary incidence. On a plane, every simplex with both signs has a crossing edge. Splitting it inserts only edges touching the plane. Processing all such edges therefore terminates, retaining the preceding separations. Faces of every dimension are included via the affine hull equations. In `pl:prescribe-sphere` this step alone suffices on the simplex model. Each resulting simplex lies in one linearity simplex for the inverse identification and pulls back affinely to a simplex of a refinement of the prescribed boundary.

For the regularity argument, on any original simplex containing the edge the height drop \(\epsilon\) at the new vertex gives a gap \(\epsilon/\theta\) at the omitted endpoint in the daughter interpolation, where \(\theta>0\) is that endpoint's barycentric coefficient in the edge split. An unchanged maximal simplex has at least one endpoint absent, hence a strict old gap in the interpolated height at the split point. Finitely many tests suffice. No height function exhibiting the whole given subdivision \(L\) as regular over \(K\) is required. Regularity on a smaller sign cell follows by restricting a support from one original simplex containing that cell. If the supporting simplex had another vertex in the cell, its join with the given maximal restricted simplex would still be in the cell by convexity, contradicting maximality.

At an event lowering the interior vertex, average the two equal convex expressions on the sign sets \(A,B\). This gives a strictly positive expression on the full-dimensional circuit and so a point interior to its support, also interior to \(C\) by the positive weight on the chosen vertex. Any extra coface of \(A\) in \(C\) would enter the interior of that circuit at this point. That is impossible in a triangulation. Any copy of \(B\) would intersect \(A\) at this same point, also impossible. In the coned cofaces of \(C\) the relevant part of the triangulation is a join by the order complex \(J\) of strict cofaces currently coned. To verify this even for disjoint branches of cofaces, strip off the apex of the largest cell of a simplex containing \(A\), repeating until the simplex lies in \(C\). At each step the remaining carrier contains \(C\) since it contains a point of its relative interior. Conversely each strict chain gives the join by these apexes. The stars across an exchange therefore have precisely the extra factor \(J\). Subdividing \(A\) and \(B\) gives the same \(w*\partial A*\partial B*J\), including a singleton sign set interpreted by renaming. The new point can use that common barycentric intersection, with a fresh vertex name. This argument does not require \(J\) to be a sphere or ball.

The special edge move in a three-dimensional link at 1097–1124 has a useful last-step check. The new vertex \(w\) has only met the cyclic pairs \((v_i,v_{i+1})\) for \(i<m\). Even for \(m=3\) both edges to \(v_1,v_m\) may exist but the triangle \(wv_mv_1\) cannot occur. The remaining tetrahedra at the old edge correspond exactly to its three boundary edges. Hence the final exchange has the required entire link and missing simplex.

## ARL4-L5. Shared boundary versus support touching an omitted facet

For a full-dimensional ball \(D\) in a closed triangulated manifold, let \(E\) consist of the facets outside \(D\) and their faces. An interior face of \(D\) has all its incident facets in \(D\), by the link adjacency argument of 843–51, with the zero-dimensional link case using both points. Conversely every boundary face belongs to a boundary ridge and the latter has a second incident facet outside. Hence \(D\cap E=\partial D\) as complexes. Applied to two adjacent facets, their common ridge is internal while every proper subface of it lies on the boundary of the union. Restoring one facet attaches it on the exact disk specified at 20783–93.

Applied to \(D=A*\partial B\) the boundary is \(\partial A*\partial B\). The new support \(\partial A*B\) meets the unchanged exterior there, since no exterior face contains the missing \(B\). For the stellar replacement use freshness of the apex in the same argument. One may use the same outside facet \(F\) on both sides. In \(\partial\Delta^5\), even a move on one facet has every outside facet meeting the support along a tetrahedron. Nevertheless \(H_K(F)\) misses the whole support by L1. This is why 20795–20814 can commute the omitted block past the common paste without any hypothesis on the distance between the original facets. The cap replacement in that paste is on a ball with its *entire* parametrized boundary. Both sides can achieve that parametrization by the orientation-preserving sphere isotopy. Any opposite overall endpoint orientation is separately admitted at the standard sphere.

## ARL4-L6. A carrier proof of the collapse simulation

This checks 20824–58 independently of any ambient manifold. Let the split edge be \(e=\{a,b\}\), the new vertex \(w\). If an old complex \(X\) no longer contains \(e\), take the split to be the identity. In either case a set \(f\) on the enlarged vertex set is a split face exactly when
\[
 e\not\subseteq f,\qquad
 c(f)=\begin{cases}
 f&w\notin f,\\
 (f\setminus\{w\})\cup e&w\in f
 \end{cases}\in X .
\]
This follows by writing out the link of \(e\) in the stellar formula. The map \(c\) is monotone. A face \(g\) free in \(X\) has no lift acquiring cofaces over other old faces than \(g\) and its unique proper coface. Write \(z^*= (z\setminus e)\cup\{w\}\) for \(z\supseteq e\). The whole fiber over \(z\) consists of \(z^*,z^*a,z^*b\), where juxtaposition adds a vertex. All other old faces have their singleton unchanged fiber.

Let \(\sigma,\tau=\sigma p\) be a collapse pair. If \(e\not\subseteq\tau\) the two singleton fibers collapse unchanged. If \(e\subseteq\sigma\), first collapse \((\sigma^*a,\tau^*a)\), then \((\sigma^*b,\tau^*b)\), then \((\sigma^*,\tau^*)\). If \(e=\{a,p\}\subseteq\tau\), first collapse \((\sigma,\tau^*a)\), then \((\tau^*,\tau^*p)\). Each first entry has the second as its sole remaining proper coface by the fiber list and monotonicity. All first entries are nonempty, including \(\{w\}\) when \(e\) itself vanishes. These operations delete exactly the two fibers, so the result equals the split of \(X\setminus\{\sigma,\tau\}\) even if other incident faces of \(e\) remain. This proves the required state invariant at every step of the old collapse.

For splitting a puncture facet \(T\supseteq e\), deleting just \(T^*a\) leaves \(T^*,T^*b\) as a free pair. Deleting both daughters directly would instead leave the extra \(T^*\). After the prescribed pair the complement is the split of the previous complement. Thus refinement may proceed with a recorded puncture and collapse list, without choosing new punctures by recognition. At 20903–14 each coned pair is still free relative to \(W_0\), since no simplex of \(W_0\) contains the new apex. After the final apex edge collapses, every base face remains, including \(T\).

## ARL4-L7. What survives an arbitrarily long comparison

At 20873–20920 the order of steps matters. Resolve every self-paste by a separate cylinder first. A later paste along disjoint parts of two distinct inputs identifies pairs of points in different inputs, each with a unique mate. It is injective on each input even when the common region is disconnected. Refining constituent boundaries together, then coning each with a private vertex, prevents coincident interior simplices. This preserves the intended PL charts by extension across each ball. A change by a base identification on a product acts on both ends and the side. The only reparametrization needed after reducing a *whole ball cap* is on a sphere. Sphere isotopy at 888–950 uses the finite local affine changes and coning. On a piece \(f(x)=Ax+b\) of a supported change, \(t f(x/t)=Ax+tb\), jointly PL to the tip. No smooth extension or isotopy theorem is required.

A change in a context asks first for comparison over the whole exterior of the changed piece. Restricting merely to its empty value would not suffice. Given that comparison, filter the simultaneous bar by the lengths in the remaining context, including attachment edges. At the largest length of a proposed cycle in its comparison cone, each summand has the pointwise cone tensored with unchanged factors. A primitive is available by splitting over the field. Subtract its full differential, decreasing the maximal length. This uses a number induction on finite vectors and a fixed list of kernel tables, even in unbounded homological degree. In particular the test of `cl:finite` is on the **final** empty trivial boundary at each stage. Through 20607–17 and 20929–end there is no need to induct on the existence of coherent comparisons or a choice of surviving basis classes through every move. Number induction builds and uses lists of finite PL data, with orientations transported along common subdivisions. The target also permits the reverse orientation at the standard endpoint.

I found no failing implication in the designated PL passage given the cited internal cap statements. This checks the no-smooth-input conclusion for this passage. The number test uses legal four-dimensional moves directly. The extra conclusion uses a supplied rational PL isomorphism, and would not in itself assert anything about an arbitrary topological homeomorphism.

## ARL4-L8. Supplementary finite checks

The proof in L6 does not use the following samples. This independent test extends the isolated-simplex examples by allowing every outside face of size at most five on three extra vertices that does not violate freeness, for \(|\tau|=2,3,4,5\). The three bins count edges outside \(\tau\), in \(\sigma\), and in \(\tau\) meeting \(p\). The second experiment starts on the boundary of a four-simplex with a tetrahedron punctured. It tries every edge split at each depth up to three, branching at a split puncture for both daughter choices. It checks every resulting free pair and the full relative cone over a second filling. Two negative controls distinguish leaving the shared face behind and inferring freeness in the ambient complex.

I ran this code as standard input to `python3 -` with Python 3.9.6, assertions enabled, no input files or external packages. The source below and the output record are embedded here for replay.

```python
from itertools import combinations, permutations
F=frozenset
def simplex(t):
    return {F(g) for k in range(len(t)+1) for g in combinations(t,k)}

def split(K,e,j):
    w=F([j])
    assert w not in K
    return {f for f in K if not e<=f} | {f|w for f in K if not e<=f and f|e in K}

def cancel(K,a,b):
    assert a and a in K and {f for f in K if a<f}=={b} and len(b)==len(a)+1
    return K-{a,b}

def pairs(a,b,e,j):
    w=F([j])
    if not e<=b:
        yield a,b
    elif e<=a:
        for x in e:
            yield a-{x}|w,b-{x}|w
        yield a-e|w,b-e|w
    else:
        yield a,a|w
        yield b-e|w,b-(e&a)|w

count=[0]*3
for n in range(2,6):
    b=F(range(n)); a=b-{0}
    K={f for f in simplex(range(n+3)) if not a<=f and len(f)<=5}|simplex(b)
    L=cancel(K,a,b)
    for e in K:
        if len(e)!=2: continue
        count[0 if not e<=b else 1 if e<=a else 2]+=1
        H=split(K,e,-1)
        for u,v in pairs(a,b,e,-1):
            H=cancel(H,u,v)
        assert H==split(L,e,-1)
print("maximal outside",count)
def walk(K,T,seq,depth):
    H=K-{T}
    for u,v in seq:
        H=cancel(H,u,v)
    assert len(H)==2 and F([4]) in H
    V=F([-1]); W=K|{f|{-2} for f in K}
    Y=W|{f|V for f in K if f!=T}
    for u,v in seq: Y=cancel(Y,u|V,v|V)
    assert cancel(Y,V,V|{4})==W
    counts[depth]+=1
    if depth==3: return
    for e in K:
        if len(e)!=2: continue
        j=5+depth; w=F([j])
        A=split(K,e,j)
        seq1=[p for u,v in seq for p in pairs(u,v,e,j)]
        if e<=T:
            for x in e:
                y,=e-{x}
                walk(A,T-{x}|w,[(T-e|w,T-{y}|w)]+seq1,depth+1)
        else:
            walk(A,T,seq1,depth+1)
counts=[0]*4
T=F(range(4)); K=simplex(range(5))-{F(range(5))}
seq=[(f,f|{4}) for f in sorted(simplex(T)-{T,F()},key=len,reverse=True)]
walk(K,T,seq,0)
print("punctures and relative cones",counts)

e=F([0,1]); w=F([5])
A=split(K,e,5)
team=[T-{x}|w for x in e]
# Losing both top faces while retaining their shared face is wrong.
assert (A-set(team))-split(K-{T},e,5)=={T-e|w}
# A free pair in a smaller U need not be free in K.
u=F([0,1]); v=F([0,1,2])
try:
    cancel(K,u,v)
except AssertionError:
    pass
else:
    raise ValueError("nonfree ambient pair")
print("negative cases distinguished")
```

```text
maximal outside [51, 10, 10]
punctures and relative cones [1, 16, 320, 7824]
negative cases distinguished
```
