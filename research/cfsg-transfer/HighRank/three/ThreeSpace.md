# The elementary Sylow quotient is impossible

**Theorem.** Use [Primitive, §4](Primitive.md) with $G$ nonabelian simple of characteristic two type, the catalogue condition on proper simple sections, $r_2(G)\ge3$, $e(G)=3$ and three the only prime attaining elementary rank three in a 2-local. Let $H$ be a maximal 2-local containing a Sylow three of $G$, strongly 3-embedded, with
$$
          X\text{ a 2-local},\qquad r_3(H\cap X)\ge2
                              \quad\Longrightarrow\quad X\le H .
$$
There is no case
$$
     H/O_{3'}(H)=P\rtimes\Sigma,\qquad P\text{ a Sylow three of rank three},
                 \qquad\Sigma\text{ elementary of rank two or three}.
$$
In particular the self-centralizing branch of [Elementary, §4](Elementary.md) leading to that quotient is excluded. The centralizer alternative of Elementary, §5 and the earlier production of $H$ are separate issues.

We use the lift notation of [CentralStrict](CentralStrict.md) and the conclusions through [FourSpace](FourSpace.md). In particular, $U$ is Sylow at two in $K=O_{3'}(H)$, $T=UT_1$ is Sylow at two in $G$, $P$ denotes also the chosen lift normalizing $U$, and $\pi:T\to\Sigma$ is the restriction of the abelian projection from $H$. We have $A=\Omega_1 Z(U)$, $Z=\Omega_1 Z(T)=C_A(T)$ and
$$
 \begin{gathered}
      \Sigma=C_2^3,\quad J(T)=J(U),\qquad
             N_G(J(T))\le H,\qquad C_G(Z)\not\le H .
 \end{gathered}                                                       \tag{1}
$$
Indeed $I=1$ by FourSpace and these conclusions are [NormalPlane, §2](NormalPlane.md). In $C_G(Z)$ take the minimal escaping $X$ over $T$, $R=O_2(X)$ and $M=X\cap H$, as in [RegularSigns](RegularSigns.md). Thus $X$ fixes $Z$ pointwise. Take the largest elementary subgroup $L\le T$ from RegularSigns, §1, so $A\le L\le U$ and $j=r_2(LR/R)>0$.

## 1. A single orbit in the derived subgroup

Choose the $\Sigma$-invariant normal elementary triple $B$ of $P$ by [Elementary, §1](Elementary.md), using rank three. In a suitable basis of $B$ all diagonal sign changes occur. Since $U'\ne1$ by [Lifts, §3](Lifts.md), its intersection with $Z$ is nonzero by the $T$-action. Choose a minimal nonzero binary submodule $D$ for $B\rtimes\Sigma$ inside $A\cap U'$.

The possible $D$ are precisely restricted to orbits of individual weights of size four or eight, each of multiplicity one. To check this, extend scalars to the field of four elements. RegularSigns, §2 excludes orbits of length one and two by the absence of subspaces of $Z$ normalized by a plane. Take an occurring weight $\lambda$ and let $J$ be its stabilizer in $\Sigma$. An element $u\in\Sigma$ inverts $B$. On the space of weight $\lambda$ the commuting operators of $J$ and $u$ times scalar Frobenius constitute a 2-group of binary linear operators. Choose a nonzero vector $w$ fixed by this group. Its distinct translates by $\Sigma$ have distinct weights and their span over the field of four elements is stable under scalar Frobenius since $w$ is sent by Frobenius to $w^u$. Hence it descends to a nonzero binary submodule, equal to $D$ by minimality. Equivalently on each pair of opposite translates take their sum and a sum with conjugate primitive ternary coefficients for the binary basis. This proves the assertion.

Put $S=\Sigma/J$ and write $\sigma$ for the projection through $\pi$ to this quotient. This notation is local to this proof. As a binary $S$-module $D$ is regular, of dimension $2^b$ with $b=r_2(S)\in\{2,3\}$. Indeed after scalar extension it is regular on the displayed basis and the one-dimensional coinvariant space yields the binary regular module as in RegularSigns. Regard its vectors as functions on the binary space $S$, writing
$$
     Z_0=C_D(T)\le Z,\quad |Z_0|=2,\qquad
     D_2=\{\text{affine functions}\},\quad
     D_3=\{\text{functions of degree at most two}\}.
$$
Functions have their unique expression in square-free monomials, either by induction on the number of coordinates or by evaluating on subsets of a basis. For $b=2$ we have $D_3=D$.

For every $t\in S^\#$,
$$
                 [D,t]\le D_3,\qquad C_G([D,t])\le H .              \tag{2}
$$
The first inclusion follows by taking a difference, which lowers degree. For the second, use the calculation of NormalPlane, §1 **on $D$ itself**. A lift of $t$ moves an individual weight of $B$ in this single regular orbit. The difference on the binary pair space at that weight is normalized by the plane on which the weight and its image agree. This needs only $B,T$-invariance of $D$, not $P$-invariance.

## 2. Quadratic functions lie in $R$

We have $D_2\le R$ by the triangularity argument in RegularSigns, §3 using $[D_2,R]\le Z_0$ and $Z_0$ fixed by $X$. If $\sigma(R)=1$, then $D$ centralizes $R$ and $D\le R$ since $C_X(R)\le R$. Otherwise $[D_2,R]=Z_0$ by the affine functions, so $Z_0\le\Phi(R)$.

For any $a\in D_3$ we have $[T,a]\le D_2$. If $a$ were outside $R$ its image would be a central involution in $T/R$, belonging also to the derived subgroup since $D\le U'$. On $R/\Phi(R)$ its displacement is fixed by $T$ since $[D_2,T]\le Z_0$. Moreover this displacement has dimension at most two. Indeed modulo constants the first differences of a quadratic function are linear functions in the image of its alternating polar form, of rank at most two on a space of dimension two or three. For dimension three the determinant of an alternating $3$-by-$3$ matrix vanishes by direct expansion. Thus [FourSpace, §1](FourSpace.md), on the faithful Frattini module of $R$, gives a contradiction. We conclude $D_3\le R$ in all cases.

For $b=2$ the displacements on $D_3$ at ranks one and two are $2,3$. For $b=3$ they are
$$
                  \begin{array}{c|ccc}
                      \text{rank}&1&2&3\\\hline
                      d_{D_3}&3&5&6 .
                  \end{array}                                        \tag{3}
$$
Indeed $D_3$ has dimension seven in this case and a subgroup of rank $a>0$ fixes exactly the functions on the quotient of dimension $3-a$, all of degree at most two. Thus displacement is strictly greater than rank. It follows as in RegularSigns, §3 that
$$
           V_3=\langle D_3^X\rangle\le\ker\sigma,\qquad
                           V_2=\langle D_2^X\rangle\le V_3 .
$$
Explicitly, for two translates $D_{3i},D_{3h}$ the image of $D_{3h}$ at the quotient $S_i$ acts with fixed codimension at most the rank of the image of $D_{3i}$ at $S_h$, since the kernel on $D_{3i}$ of that second projection centralizes $D_{3h}$. Both translates lie in $R$, so the two comparisons are defined. Strictness excludes nonzero images, giving commutation. We also have $[V_3,R]\le V_2$ and $[V_2,R]\le Z_0$.

Now $D$ centralizes $V_3$ and $[R,D]\le D_3\le V_3$. Thus $D\le R$ by the triangularity argument again, this time using the image of $V_3$ in $R/\Phi(R)$. The full $D$ has displacement $2^b-2^{b-a}$ at rank $a>0$. In particular it still has strict displacement, and the same reciprocal test gives
$$
                  V=\langle D^X\rangle\ \text{elementary},\qquad
                              V_3\le V\le\ker\sigma .
$$

## 3. The alternating forms must move

Define $B_0=L\cap R$ and $k=r_2(B_0/C_{B_0}(V))$. We have
$$
                  d_V(L)\le k+j,\qquad d_{V_2}(B_0)=k .             \tag{4}
$$
The first estimate is comparison with $C_L(V)V$. For the second use the scalar commutator pairing of $V_2$ with $B_0$ into $Z_0$. The first differences of the affine functions recover every coordinate of $\sigma$ on $R$, and likewise on each translate. Thus the kernel on $B_0$ is its centralizer of $V$, since each nonzero direction acts nontrivially on affine functions and the full $D$ action factors through the same projection.

If $\sigma(R)$ has rank at most one it is contained in $\langle t\rangle$ for some $t\in S^\#$. Then $[D,t]\le D_3\le R$ centralizes $R$, as $t$ is involutory. Its $X$-span belongs to $\Omega_1 Z(R)$ with action kernel in $M$ by (2). Comparing $L$ with its intersection with $R$ times this span gives an offender. By RegularSigns, §1 we have $LR=T$, impossible since $\sigma(L)=1$. Thus $\sigma(R)$ has rank at least two.

Write $F_1\le(R/\Phi(R))^*$ for the space of functionals from $\sigma|_R$. The second differences on $V_3$ define the $X$-equivariant map
$$
     V_3\longrightarrow \operatorname{Alt}^2(R/\Phi(R)),\qquad
                v\longmapsto ((r,h)\mapsto [[v,r],h]) ,
$$
identifying $Z_0$ with the binary field. Its image $\mathcal D$ is a quotient of $V_3/V_2$ generated by the translates of $\bigwedge^2 F_1$. Indeed on $D_3$ the map gives all alternating polar forms from this space since coordinate products yield the elementary wedges. The same is true on the translates by $X$-invariance of the central line. The target is an $X/R$-module.

Suppose the image of $X$ on $\mathcal D$ is a 2-group. Since $T$ fixes every member of $\bigwedge^2 F_1$, $X$ fixes them also. Their contractions span $F_1$ since its dimension is at least two. Consequently $X$ preserves $F_1$ and acts trivially on it, since the kernel on $F_1$ contains $T$ and a proper normal subgroup cannot contain $T$. Thus $[R,X]\le\ker\sigma$. This puts $R\cap\ker\sigma$ in the centralizer of every translate of $D$, and $k=0$ by $L\le U$.

For precision, the common kernel argument of RegularSigns, §5 now uses $D$ and $V$ in place of $A_*$ and $V_*$. The kernel on $V$ lies in $M$ by (2). Thus the bound $j$ in (4) gives $LR=T$ and just one simple factor on $V$ with image other than a 2-group by RegularSigns, §1. But $R$ acts on $V$ by operators commuting with $X$ since $[R,X]$ centralizes $V$. For each $r\in R$, the image of $r-1$ is isomorphic to a quotient of $V$ by a submodule containing that image, since $R$ acts by commuting involutions. Hence no such factor occurs in this image. Thus $O^2(X)$, generated by odd-order elements, centralizes $[V,R]$.

Since $LR=T$, $R$ projects onto $S$. Thus $[V,R]$ contains $[D,t]$ for each $t\in S^\#$, putting $O^2(X)$ in $H$ by (2). Then $X=O^2(X)T\le H$, impossible.

## 4. The two dimension tests

Therefore $X$ acts through more than a 2-group on $\mathcal D$, and
$$
              k+j\ge d_V(L)\ge d_{V_2}(L)+d_{\mathcal D}(L)
                            \ge k+j                                \tag{5}
$$
by (4) and RegularSigns, §1. This gives $LR=T$, $X/R=\operatorname{SL}_2(q)$ with $q=2^j$, and $M=N_X(T)$ by the offender rule. We have equality $C_{V_2}(L)=C_{V_2}(B_0)$.

If $b=3$ take also the module $F$ generated by the $X$-translates of $F_1$. This is a quotient of $V_2$ by the first commutator map $v\mapsto(r\mapsto[v,r])$ with values in $Z_0$. The group $X$ acts on $F$ through more than a 2-group since $\mathcal D$ is a submodule of its alternating square. Thus $k=d_{V_2}(L)\ge j$ by RegularSigns, §1. But the displacements on the **full** $D$ at ranks one, two, three are $4,6,7$, each greater than twice the rank. Successively passing to the kernels of $B_0$ on the translates of $D$ therefore gives
$$
                        d_V(B_0)>2k\ge k+j
$$
since $k\ge j>0$. At each kernel drop the common fixed space increases by at least the displacement on that particular translate. This contradicts (4).

If $b=2$ use the contraction argument of [FourSpace, §5](FourSpace.md). We specify the transport to avoid assuming $M$ normalizes $D$. At the $q+1$ labels $M\backslash X$ the planes $F_i$ and forms $d_i$ are well defined as transports of $F_1$ and its unique nonzero elementary wedge, since $M$ normalizes $R$ and preserves each original functional through the abelian projection of $H$. At a label other than $1$ choose any representative for transporting $D,D_2$. The group $B_0$ projects onto the full $S$ there, since otherwise a nonconstant affine vector there would be fixed by $B_0$ and hence by $L$. Together with $Z_0$ it spans a difference space $[D_i,t]$ at this label. By (2) the group $L$ would then lie in $H_i$, impossible since its translations move $i$. Thus $F_i$ evaluates on $B_0$ with full rank, while $F_1$ vanishes there. By transitivity on ordered pairs these $q+1$ planes are pairwise disjoint off zero. Restricting the first argument of the $q$ other alternating forms to $B_0$ gives $q$ distinct nonzero maps with respective images $F_i$. Their span has dimension at least $j+1$. The second commutator map with this restriction kills $C_V(B_0)$ and $V_2$, since now $V=V_3$. Thus $d_V(B_0)\ge k+j+1$, again impossible.

This excludes both possibilities in §1 and proves the theorem.

### Checks and dependencies

* Formula (3) is used for placing the conjugates of the degree-two space in the kernel of the signs. It is the displacement on all eight dimensions which then exceeds twice the rank. The two calculations have different domains.
* The alternating forms are obtained on $V_3$ only. For $b=3$ the degree-three monomial has second differences that need not be constant, so no map to these scalar forms on the full $V$ is presumed.
* Every occurrence of a normalizer here concerns a finite subgroup, including the difference **subspace** in (2). Its nonzero vectors need not be fixed pointwise by a common plane. No choice of lifts normalizing all transported modules simultaneously is made.
* The proof uses [MovingExclusion](MovingExclusion.md), [OtherShear](OtherShear.md), [NormalPlane](NormalPlane.md), [RegularSigns](RegularSigns.md) and [FourSpace](FourSpace.md) in this order and their earlier hypotheses. It does not deduce strong 3-embedding, the local containment property or the catalogue inputs from the numerical rank alone.
