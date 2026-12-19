# The rank-one maximum and the actual quaternion entry

## 1. The two inputs and the indices

Take a finite nonabelian simple $G$ of two-rank at least three.
Write $H_i=C_G(i)$, $B_i=O_{2'}(H_i)$ and $X_i=H_i/B_i$.
Either of the following inputs suffices.

* **Q.** Let $m$ be the largest $|J/Z(J)|$ as $J$ runs over the
  components of the $X_i$ at all involutions. Fix any occurring
  simple type $S$ of order $m$. Take a component $M$ of largest
  order **over this type**, with $r_2(M)=1$.
* **A.** There is an actual quasisimple $L$ with generalized
  quaternion Sylow subgroup, central involution $z$,
  $L\lhd H_z$, and $r_2(C_G(L))=1$.

In Q no maximum on odd-order subgroups and no actual component
of $H_i$ are required. The necessary supports all stay over $S$.
This sharpens the input in [quaternion §5](../../HighRank/quaternion/README.md).
In A there is no maximum. This join uses the indicated internal
results in Parts I–IV and the local papers below. There is no use
of a catalogue assumption on proper simple sections.

Use tag 2 with the following indices of the
[fixed specification](../../../../releases/cfsg-v2.0.0/cfsg.tex#L446-L590).
Here $u=p^e$ is the parameter in the last column.

| Case | Group on the input table | Index | $u$ |
| --- | --- | --- | --- |
| Preserved planes, equal sizes $q=r$ | $G_2(q)$ | $(10,0,p,e)$ | $q\ge5$ |
| Preserved planes, $q=r^3$ | $\,{}^3D_4(r)$ | $(12,0,p,e)$ | $r\ge3$ |
| Interchanged planes, first fusion, $q\equiv5\bmod8$ | $\operatorname{PSL}_4(q)$ | $(0,3,p,e)$ | $q\ge5$ |
| Interchanged planes, first fusion, $q\equiv3\bmod8$ | $\operatorname{PSU}_4(q)$ | $(1,3,p,e)$ | $q\ge11$ |
| Interchanged planes, second fusion | $\operatorname{PSp}_4(q)$ | $(2,2,p,e)$ | $q\ge5$ |

Only the first two rows are needed in A. All displayed parameters
are odd.

## 2. The precise support comparison

For distinct commuting $i,j$ put $F=H_i\cap H_j$.
It maps onto $C_{X_i}(jB_i)$ with odd kernel by parity on
fixed cosets. Thus the two descriptions of $F/O(F)$ agree
after taking odd cores in the fixed subgroups. Start with
a component $J_0$ of $F/O(F)$ of simple quotient $S$ and
take the terminal derived subgroup $J$ of its preimage in
$C_{X_i}(jB_i)$. It maps onto $J_0$ with odd kernel. Every
nontrivial quotient of $J$ has a further quotient isomorphic to
$S$. Indeed otherwise the kernel maps onto $J_0$, leaving a
perfect quotient of a soluble odd group.

By [FixedAction §§7–8](../../HighRank/outer/FixedAction.md)
$J\le E(X_i)$. For $Y=O_2(X_i)E(X_i)$ the normal subgroup
$C_Y(jB_i)$ in the fixed group has image containing or
centralized by $J_0$. In the former case $J\le Y$ by
perfectness modulo a soluble group. In the latter
$[C_Y(jB_i),J]\le O(C_Y(jB_i))$. The strengthened action
theorem on $Y$, where $O(Y)=1$, gives $[Y,J]=1$. Use
the self-centralizer inclusion in [Components §3.1](../../B5/Components.md)
and perfectness to get $J\le E(X_i)$ in both cases.
A nontrivial simple coordinate projection thus has order
at least $m$ in a group of order at most $m$. It is onto,
its target is $S$, and the odd kernel of $J\to J_0$
projects trivially on it. Thus that kernel lies in the
two-group centre of the layer and is trivial.

For each orbit of $jB_i$ on these supporting components
the fixed product is subnormal in the fixed group by
intersection of chains. On a singleton the automorphism
is trivial by full projection on the simple quotient and
central displacement on a perfect group. On a pair the
diagonal $\{xx^j:x\in L\}$ for either member $L$ is the
terminal derived subgroup of the fixed product, as seen
on its two simple coordinates with remaining central
kernel. Each orbit therefore gives a component of the fixed
group and cannot commute with $J$. By the component lemma
it equals $J$, forcing a single supporting orbit.
If $|J_0|=|M|$ the central epimorphism $L\to J$ on a pair
is an isomorphism by the type-relative maximum.
A nontrivial intersection of the factors, central of
two-power order, would have an involution fixed by the
interchange and killed by this map. Thus the pair is direct.
For a smaller simple diagonal the comparison only bounds
the cover orders. The same argument works at $j$.

This supplies the support assertion in
[Universal §§1–2](../../HighRank/lifting/Universal.md),
[DistinctCenters §2](../../HighRank/outer/DistinctCenters.md)
and [CommonCentre §2](../../HighRank/lifting/CommonCentre.md)
even where older text lists the outer-action hypothesis A.
At the second-fusion transfer of
[25](../../HighRank/quaternion/25-second.md) the simple
diagonal has type $S$ and the supporting covers have
order at most $|M|$. Thus the same change applies there.

## 3. Choosing the central involution

Under Q the centre of $M$ is a two-group by subnormality.
It has order two. Indeed $S$ contains a four by Parts I
and II, and a Sylow two-group of $M$ is generalized
quaternion by rank one and perfectness, excluding cyclic
Sylow by transfer. The central involution is a square.
Write $K$ for the terminal derived subgroup of the full
preimage of $M$ in $H_i$. A Sylow two-group of $K$ maps
isomorphically onto one of $M$. Let $z$ be its involution.

If $i=z$ this gives the entry. Otherwise restrict to
$C_K(z)^{(\infty)}$, which maps onto $M$ with odd kernel
and contains $z$ by odd index in $C_K(z)$. It gives a
component in the common quotient by Universal §1. For single
support at $z$ the canonical lift there contains $z$ by
perfectness in the preimage. For a pair use Universal §5.
Choose an $i$-invariant Sylow group in the full preimage
at $z$ of the direct product. The two coordinates commute
and $z=uu^i$ is the diagonal of their central involutions.
Take $y$ in the second coordinate with $y^2=u^i$.
These coordinate groups belong to the respective canonical
lifts by odd index. Reapply the comparison at the first
coordinate at $z$, using $u$ as the next involution.
Now $y$ centralizes $u$ and normalizes the first lift,
so preserves the resulting support at $u$. The permutation
induced by $z=uy^2$ on this support cannot be a transposition,
since $u\in Z(H_u)$. Hence the support is single and its
lift contains $u$. Both maxima are preserved.

Rename the resulting involution $z$ and its component $M$.
By [01 §1](../../HighRank/quaternion/01-crossings.md) and
Part III, $M$ is $\operatorname{SL}_2(q)$, $q\ge5$ odd,
or the specified double cover of $A_7$. Mark components
isomorphic to $M$ whose central involution lifts to a member
of $\mathcal Z=z^G$. By DistinctCenters §§2–8 all marked
components at $z$ have central involution $zB_z$. Its
selected-character columns require only III.1 and the odd
completion in its §4 is on an eight. The comparison in §2
applies to both single coordinates and diagonals there.

If there is a marked component fixed by $H_z$,
CommonCentre §2 items 3–4 supply the two restrictions of
[lifting/Quaternion §§2–6](../../HighRank/lifting/Quaternion.md).
Only $z$ of its class centralizes the chosen component in
the quotient, and two commuting distinct members of its class
cannot both have their chosen components centralized by a
third involution. Transport to that third centralizer
would give different marked centres there, contrary to
item 4. Thus the preserved argument applies even at equal
sizes, as in CommonCentre §3. The second simple quotient,
when present, has order at most $m$, so its parameter is
at most $q$ by strict increase of $n(n^2-1)/2$.
If no marked component is fixed, CommonCentre §§4–6
exclude three or more and give the pair in §5 below.

## 4. Factors preserved individually

In Q, the preserved argument gives in $X_i$ the normal
central product of $\operatorname{SL}_2(q)$ and
$\operatorname{SL}_2(r)$ over $\langle iB_i\rangle$,
$q\ge r\ge3$, $q\ge5$. The two families are transported,
there is a single class of involutions, and the kernel of
the two projective actions has order two. The determinant
bits are simultaneous and both signs occur, with remaining
odd field image. For $\epsilon,\eta$ congruent to $q,r$
respectively modulo four and equal to $\pm1$, put
$h=(q-\epsilon)_2=(r-\eta)_2\ge4$.

Here the quotient calculations of [04 §§1–2](../../HighRank/quaternion/04-planes.md)
suffice for the incidence of inner fours and eights. Use
[Rotation](../../HighRank/lifting/Rotation.md) on those inner
fours to get $B_i=1$. Its local test is worth specifying.
In $X=N_G(P)/O(N_G(P))$ for the nontrivial odd $l$-group
$P$ chosen there, the image $R$ of the Sylow group of the
four centralizer has abelian base $T=C_h\times C_h$ of
index two and the other coset inverts $T$. It is Sylow in
the centralizer of the four in $X$ by odd lifting. Its
two-index is at most two since $|G|_2=4h^2$. Exactly at
the prime selected from the nontrivial projected linear
part in Rotation §5, [RotationTransfer](../../HighRank/lifting/RotationTransfer.md)
gives a binary character nontrivial on $R-T$. This suffices
for [Toral §5](../../HighRank/outer/Toral.md). In its almost
simple case the simple normal subgroup has rank two, and the
four is internal by the dihedral argument there. Only the
cyclic odd cores in its involution centralizers from Parts
III–IV enter. Hence the local test has no dependency on the
sporadic test of Toral §§1–4. Once inner balance holds use
[Lines §§3,5,6](../../HighRank/lifting/Lines.md), including
the simple eight completion. This works also at $r=3$.

For input A, [SQ §§2,4](../../HighRank/standard/StandardQuaternion.md)
supplies these same individually preserved data. In fact the
central involution $z$ of $L$ is the unique involution of its
centralizer by rank one. Every commuting conjugate of $L$
would have the same central involution, hence be $L$ by
normality in $H_z$, impossible. Each involution centralizing
$L$ therefore has $L$ as a normal component there. These are
the singleton assumptions of the actual-lift argument.
The rank-two alternatives of SQ §3 are excluded by hypothesis.
One can name the larger parameter first even if the original
component is the smaller one.

The data after odd-core removal agree with
[07, opening](../../HighRank/quaternion/07-tori.md)
or [16, opening](../../HighRank/quaternion/16-soluble.md).
For $q>r\ge5$ the plane section of 07 and the tensor
dimension argument of [08](../../HighRank/quaternion/08-parameters.md)
force $q=r^3$. The paired comparison in
[09](../../HighRank/quaternion/09-triality.md) and
[10](../../HighRank/quaternion/10-identification.md) uses
the field of size $r^3$ on the outer three nodes and the
field of size $r$ on the central node. At $r=3$ use 16
instead, giving $q=27$ and separating the coincident
norm weights by the two signs. The decreasing-length
step in 10 uses at three that opposed translation groups
in the positive half would both lie in its normal
three-subgroup since the torus has order 52. They
generate a group with an involution, impossible.

For $q=r$ in characteristic at least five use
[11](../../HighRank/quaternion/11-equal.md) including its
separate torus calculation at five. In characteristic
three the required commuting pair for
[12](../../HighRank/quaternion/12-three.md) and
[13](../../HighRank/quaternion/13-cubic.md) follows from
[14](../../HighRank/quaternion/14-no-pair.md) at
$q=3^f,\ f\ge3$, and from
[15](../../HighRank/quaternion/15-nine.md) at $q=9$.
The final string comparison of 13 uses the integral
coefficients of the four positions before reduction.
In particular the upper-right $a^3$ survives at three.
This gives exactly the first two rows of §1.

## 5. Interchanged factors

In Q let $D_i$ be the product of the two marked factors
in $X_i$ for $i\in\mathcal Z$. The crossing diagonals
of CommonCentre §6 agree initially in the common quotient.
There is one $H_i$-class of involutions lifting those
in $D_i-\langle iB_i\rangle$, by
[SwapFusion §1](../../HighRank/lifting/SwapFusion.md).
Use membership of this class in $\mathcal Z$ to distinguish
the following two cases.

When they belong to $\mathcal Z$, SwapFusion gives
$\operatorname{SL}_2(q)$ on both sides with $q-\epsilon=4d$
and $d$ odd, and one ambient involution class. By
[SwapBalance](../../HighRank/lifting/SwapBalance.md), using
[FixedCharacters](../../HighRank/lifting/FixedCharacters.md)
on the odd-order groups, $B_i$ is cyclic of order dividing
$d$. Here the proof completes corrected kernels. It does
not yet give order $d$. Both canonical lifts centralize
this cyclic group by perfectness, so are quasisimple.
The odd central kernel is trivial by III.8 since $q\ne9$.
The lifts commute by the component lemma, and are
interchanged in $H_i$. Their central involutions are
$i$ itself by centrality in $H_i$. Any involution
centralizing one lift commutes with $i$, and is in
$\mathcal Z$, hence is $i$ by CommonCentre §2 item 3.
Thus any conjugate commuting with one of the two
lifts has its central involution $i$ and belongs to
the displayed pair. These are the actual attachment and
block inputs of [17](../../HighRank/quaternion/17-pair.md).
Now [19](../../HighRank/quaternion/19-fusion.md) and
[20](../../HighRank/quaternion/20-tori.md) give the six
coordinate factors, $|B_i|=d$ and cyclic centralizer of
order $2d$ for the product of the two lifts.

For $q>5$ apply the plane and triangle construction of
[21](../../HighRank/quaternion/21-triangles.md),
[22](../../HighRank/quaternion/22-gluing.md) and
[23](../../HighRank/quaternion/23-unitary.md).
At five $d=1$ and the two-factor product has order
$120^2/2=7200$. Its index in $H_i$ is four. Use
[29 §§1–6](../../HighRank/quaternion/29-five.md) for
the actual triangles and alignment at torus order four,
then 22. This avoids classification by a Sylow-order
bound. The sign gives respectively the third and fourth
rows of §1.

When the internal class is outside $\mathcal Z$, use
[25](../../HighRank/quaternion/25-second.md).
It gives $C_{X_i}(D_i)=\langle iB_i\rangle$ and
every commuting pair of distinct centres interchanges
the factors. Their product is outside $\mathcal Z$.
The alternating cover is excluded by
[PairedAlternating](../../HighRank/outer/PairedAlternating.md).
Apply [Ovoid §§1–4](../../HighRank/lifting/Ovoid.md)
before [26 §§1–5](../../HighRank/quaternion/26-orbits.md).
The latter gives the odd field image and connectivity of
the commuting graph on the centres. Hence Ovoid §§5–7
applies and $B_i=1$ at all these centres. No vanishing
assertion at a noncentre was used. Now
[PairedTorus](../../HighRank/outer/PairedTorus.md) gives
a translation group $U$ of order $q^3$ with $C_G(U)=U$,
and [27](../../HighRank/quaternion/27-shear.md) gives
the symmetric shear law. Use [28](../../HighRank/quaternion/28-symplectic.md)
which permits simultaneous odd field powers. Thus the
fifth row of §1 holds, covering both five and nine.

## 6. Constructing the actual witness

For the first two rows pair the rank-one generators with
those of the indexed integral matrices as in 10 §§1–4,
11 §5 and 13 §4. This uses
[RootMatrices](../../HighRank/outer/RootMatrices.md),
[IntegralSaturation](../../HighRank/outer/IntegralSaturation.md)
and [FixedCells](../../HighRank/outer/FixedCells.md)
for the native group on field points. In the subgroup of
the direct product generated by the marked pairs the
positive subgroup with torus maps isomorphically to either
one. The six positive positions and the two rank-one
eliminations of 10 §4 give the union over the twelve
paired Weyl words. A word mapping to one in the native
group has trivial Weyl position by disjointness. In $G$
a nonidentity Weyl position in the positive half would
send a positive root group to its opposite side within
that half, impossible by the opposed rank-one groups,
with the correction at three in §4. Thus the paired
subgroup is the graph of the isomorphism. Perfectness and
trivial centre give the required $H'/Z(H')$ there.

In the next two rows use the paired coordinate-plane
maps of 22–23, including 29 §6 when $q=5$. In the last
row pair $U$ with the additive symmetric $2$ by $2$
matrices, the interchange with the coordinate interchange,
and the two factors with the two symplectic planes of
28 §2. The eight cells of 28 §§3–4 and simplicity of the
model give the graph on the projective quotient. Use
[24 §§1–4](../../HighRank/quaternion/24-catalogue.md)
for the determinant-one, fixed unitary and signed spin
bases respectively. Its two inclusions use specialization
of integral word identities in one direction, preservation
of the defining forms in the other. In the symplectic
case the native basis correspondence is the $B_2$
subset basis of 24 §3. The $C$ list starts at rank three.
All three fixed groups are perfect by plane generation,
with just their respective scalar centres. Thus the maps
descend to the specified quotient in each case.

For $n=|G|$, simple section orders, both maxima and derived
series are bounded by $n$ on tables of size at most $n$.
A list of masks of length at most $n$ suffices for a
subnormal chain, and at most $2^n$ subgroup masks occur
in a table. Odd cores and restrictions are formed there
before comparing orders. The induction in FixedAction
decreases the acted-on table size with the permutation
bound in its §6, independently of the actor. All field
sizes in §1 are bounded by $n$ by the actual plane groups
or their quotient sections. The paired multiplication
closures have at most $nq^{196}$ entries for the equal
case and $n(r^3)^{576}$ for triality, and at most
$n(q^2)^{16}$ in dimension four. Strict growth takes at
most this many steps. Induct on a prefix of length at
most the closure bound for the cell proof. Native equation
tests use the finite bounds in the cited integral papers.
For the resulting graph use the unique output on each
input element in the prescribed identity-zero table,
matching finite-field presentations by the Part I
isomorphism and numbering quotient cosets lexicographically
with the identity first. Equivalently take the first
passing label list among $n^n$ lists for that index, now
that the graph proves existence. This provides $C(G)$ on
the original table with bounded searches in $I\Sigma_1$.
