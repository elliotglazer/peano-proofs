# A finite layer for both large Ree actions

The two uses of the large Ree torus in [the offender argument](section.tex)
can be made over $\mathbb F_{q^{12}}$. The plane in B4.5 needs just
$\mathbb F_{q^4}$. This includes the simultaneous conjugator and all
normalizing elements. Here $f=2a+1$, $a\ge1$, $q=2^f$, $d=2^a$,
$s=2d$, so $q=2d^2$. The field-two Tits case is separate.

Use [the source pin of §5.3](../T20.md). In this note
B is Quasithin/Background and KLR and K128 are under RankThree/PartOne.
Yardstones/M64f425cd8476/Assembly 456–462 supplies B4.5 and B4.2.
B/SmithB45Holds 53–63, SmithB45Frontier 10–19 and SmithB45Tits
91–93 use the large Ree exclusion of SmithB45F4 98–124.
Its quasisimple $L$ acts faithfully and irreducibly on a finite
binary space $V$. The central kernel is odd by irreducibility and
trivial by the [large Ree multiplier calculation](../T16.md).
Use the resulting isomorphism onto $\Gamma={}^2F_4(q)$ throughout.

## One conjugator for the entire subgroup

Write $F=\Phi\,\mathrm{Fr}_2^a$ as in [Twists §§1,3](../T03/Twists.md).
For a digit string $w$ multiply the simple reflections in printed
order. Let $\sigma$ replace $i$ by $3-i$. In characteristic two
the canonical representatives $n(w)$ multiply as in the Weyl
group and $F(n(w))=n(\sigma w)$ by the generator formula in
KLR/Frame 17–44. The four strings below come from KLR/SectorTori
100–109,134–144 and K128/ReeTori 208–218,233–243.

| Case | $w$ | $(w\,\sigma w)^{m/2}$ | $m$ |
|---|---|---|---|
| $4-$ | 010210 | $-I$ | 4 |
| $4+$ | 010210213210213210 | $-I$ | 4 |
| $12-$ | 10 | $-I$ | 12 |
| $12+$ | 0123012010 | $-I$ | 12 |

For reproduction every matrix test here uses
$S_i=I-e_i C_{i,*}$ with the Cartan matrix
$$
C=\begin{pmatrix}
2&-1&0&0\\-1&2&-1&0\\0&-2&2&-1\\0&0&-1&2
\end{pmatrix}
$$
of Blueprint/Chevalley 31–43,52–53. For example the first two
products $w\,\sigma w$ differ by sign, with the first having rows
$(1,0,0,-1),(2,1,-1,-1),(2,2,-1,-2),(2,0,0,-1)$.

Use [Lang on the graph](../T03/Lang.md) once for $F(g)=g n(w)$.
Since $F^2$ raises entries to the $q$th power,
$$
 g^{[q^m]}=F^{2m}(g)=g\,n(w\,\sigma w)^m=g .
$$
Thus the entries are in $E=\mathbb F_{q^m}$. Here the fixed
entries give membership in the split root group over $E$ itself.
Indeed the unique Bruhat coordinates with restricted unipotent
factor are fixed by $q^m$-powering, and the torus coordinates on
simple roots lift to coroot parameters there since $\det C=1$.
The same argument applies over $\mathbb F_q$.

For every $x$ in the subgroup in question $n(w)F(x)n(w)^{-1}=x$,
so $gxg^{-1}$ is fixed by $F$ and lies in $\Gamma$ by this descent
and KLR/Embedding 134–155. K128/ReeSector 91–130 allows an
arbitrary source group and at 113 chooses preimages for every
element. In both applications the subgroup is generated inside
$\mathrm{GL}_{52}(E)$ by the lists below, so has at most
$q^{2704m}$ elements. The preimages are unique in the base table.
Restrict the single conjugation to that list and its products.

## Explicit torsion and normalizer

For $m=4,12$ choose $p$ with $\operatorname{ord}_p(2)=mf$.
The primitive divisor step at B/SmithB45TorF4 83 needs only the
following arithmetic. For $n=mf$ the integer $\Phi_n(2)$ exceeds
$2^{\varphi(n)}/4$ by the divisor product. Indeed the factors
$1-2^{-j}$ for $2\le j\le n$ have product at least
$1-\sum_{j=2}^n2^{-j}>1/2$. For an odd prime $r$ with
$e=\operatorname{ord}_r(2)$ the valuations of $2^{et}-1$ are
$v_r(2^e-1)+v_r(t)$ by binomial expansion. Summing with Möbius
signs over divisors gives positive valuation in $\Phi_n(2)$
only for $n=e$ or $n=e r^b$, $b>0$, with valuation one in the
latter case. Such an imprimitive prime must be the largest prime
divisor of $n$. Since $4\mid n$, $\varphi(n)\ge2(r-1)$ for any
odd $r\mid n$, and $2^{2r-4}>r$. Thus the imprimitive part cannot
exhaust $\Phi_n(2)$. Search divisors of $2^n-1$. In particular
$p>3$ and $E$ contains a primitive $p$th root $\zeta$.

Write torus coordinates as powers of $\zeta$ with exponent vector
$b=(X,Y,Z,W)$ over $\mathbb F_p$. The twisted equation reads
$$
 b^{\mathsf T} w=(sW,sZ,dY,dX).
$$
For $m=4$, $p$ divides $q+1-s$ or $q+1+s$ since their product is
$q^2+1$. For the corresponding string the entire solution is

| String | $Z$ | $W$ |
|---|---|---|
| $4-$ | $(d-1)Y$ | $(d-1)X-dY$ |
| $4+$ | $dY$ | $dX-(1+d)Y$ |

Indeed columns 2 and 3 (numbered from zero) give these expressions
and the residual row is $(q+1\pm s)(Y-X,-Y,0,0)$.
This gives the full plane $R$, with exactly $p^2$ elements, in
B/SmithB45TorF4W 454–530,539–575. For $m=12$ the corresponding
factors are $q^2+q+1\pm s(q+1)$, with product $q^4-q^2+1$.
The following nonzero solutions give the cyclic subgroups of
B/SmithB42F4Lang 201–258 by substitution.

* $12-$ has $(1,-q-1,(1-d)(q+1),d)$.
* $12+$ has $(-s-1,-q-s-1,d+1,d(1-q))$.

The residual rows are the corresponding factors times $(0,1,0,0)$
and $(1,0,0,0)$ respectively. In the plus case the first two
coordinates differ by $q$, which is nonzero modulo $p$.
In both cyclic cases $-I$ inverts the torus and commutes with the
respective twisted-fixed element of order three given by the strings
0213210212321021 and 0102102321021232 (SmithB42F4Lang 64–92).
Here $-I$ denotes the Weyl element acting by inversion on the torus.

## The six lines and the two fixed indices

For the plane take $i,j,h,t$ from B/SmithB45TorF4W 105–112.
For each of the two strings $w$, matrix multiplication gives
$w\sigma(v)=vw$ on all four words $v$. Thus all four representatives
normalize the plane before conjugation. In the Weyl group with
$z=-I$ the same multiplication gives
$$
 i^2=j^2=[i,j]=z,\quad h^3=1,\qquad
 (hih^{-1},hjh^{-1})=(j,ij),\quad
 (tit^{-1},tjt^{-1})=(zj,i).
$$
On $R$, $z$ acts by $-1$. Thus $i,j$ anticommute, their projective
images generate a four, and $h,t$ induce the full symmetric group
on its three nonidentity elements. Its centralizer in
$\mathrm{PGL}_2(p)$ is the four itself. A centralizing matrix
conjugates $i,j$ to signed copies by their squares, and one can
cancel the signs by $i,j$. A matrix commuting with both is scalar
since over a splitting field $i$ has distinct eigenlines exchanged
by $j$. The projective image therefore has order 24. A lift there
of a three-cycle has cube fixed in the four, hence trivial. Lifts of
transpositions have fourth power one. A point stabilizer on the
projective line is cyclic, since the kernel of its ratio of diagonal
entries is a $p$-group and $p>3$. It has order at most four. This
gives the six distinct lines required in SmithB45TorF4 93–96.
One can save a word of length at most 23 for each chosen projective
transporter by breadth-first search. This avoids the integer exponents
in the auxiliary commutator test of SmithB45TorOrbit 627–637.

The descended involution $z$ has type T since it commutes with
an element of order three and the Z centralizer has order prime
to three (SmithB42F4Lang 305–332). Split $V$ on $R$ over $E$.
Faithfulness gives a nonzero weight, and its kernel has at least
six conjugates. For each such kernel the binary Frobenius orbit
of a weight has $4f$ terms. Inversion pairs these terms, so $z$
interchanges at least $2f$ pairs of equal-dimensional spaces per
kernel. On each pair the fixed space is a graph, giving codimension
at least one. Rank descends by row reduction, giving
$[V:C_V(z)]\ge2^{12f}$. This argument needs one orbit per kernel
and no basis choices outside $E$.

SmithB45TorF4 105–153 transports this to every T involution and
uses a T element which is a product of two conjugates of a given
Z involution to obtain $2^{6f}$ for Z. These exceed the respective
thresholds $2^{2(6f-1)}$ and $2^{2(3f-1)}$ of SmithB45TorCrit
160–174 with outer exponent zero. Thus the strict tests at
SmithB45F4 67–93 hold for the original action.
