# Local arguments, §§1–7

Line references use the [reviewed text](PROJECT.md).
The reductions below are independent of the late recognition
of simple tables. I used the earlier local results at their
stated strength.

## 1. Statement, domains and consumers

At [lines 60–145](../Empty/empty.tex#L60-L145) the quantifier
over 2-locals is over whole normalizers of nontrivial
2-subgroups. The family $\mathcal H$ additionally contains
intermediate groups with nontrivial 2-core through $T$.
The manuscript keeps the all-local assumption for applications
where a smaller normalizer need not contain $T$. It makes
no claim that a maximal local is maximal among proper subgroups.
The [inductive source](../../FinalRank/22-catalogue.tex#L426-L460)
and [B6 domain](../../B6/B6.md#L18-L24) have the needed
proper-section data and rank conditions. Connectivity and
absence of strong embedding are retained. They do not supply
any catalogue answer for the ambient group.

A maximal $N$ has $N=N_G(V_N)$, so $C_G(V_N)=C_N(V_N)$.
Thus the order in the article agrees with that in the
[T19 statement](../T19/PROJECT.md#L3-L5) on exactly its
intended domain. The theorem gives the assertions of
[T17](../T17/README.md), including the order and passive
qualifications. For the image of $J$ in the active rows,
also use [lines 494–498](../Empty/empty.tex#L494-L498).
The image of $T$ has the orders in the working table by the
one-line stabilizer calculation below. The theorem matches the
[T18 hypothesis](../T18/PROJECT.md#L3-L5) of a greatest local
distinct from the unique maximal one over $C$. It gives
the full group of isometries on the sixteen, with a
nonsingular form of plus type.

It is essential to retain the empty witness hypothesis when
passing to T19. The implication in this manuscript runs
from emptiness to (S). It does not derive emptiness from
(S) in the final two-local configuration. For example,
[T19, the second observation](../T19/01-four.md#L39-L44)
uses the witness test on a perfect subnormal group,
not only the action of the ambient local on the orbit of
$Z$. In the original empty branch, the corollary gives
the theorem while retaining the original hypotheses.
That combination suffices. A different application starting
only with (S) cannot cite T19 on this basis. The same
qualification applies to the stated T18 input.

## 2. Solvable images and prior local results

In [lines 181–239](../Empty/empty.tex#L181-L239) the inclusion
$O_2(N_G(Q))\le T$ holds because $T\le X\le N_G(Q)$ and
$T$ is Sylow in $G$. The subgroup on the left is normal
in $X$ and contains $Q$, proving equality. As $Z$
centralizes $Q$ it belongs to $\Omega_1 Z(Q)$ by
characteristic two. The orbit stays inside this characteristic
subgroup. Taking $N_G(V_X)$ then proves the maximality
assertion. For $D\triangleleft X$, $O_2(D)=D\cap Q$ by
characteristicity and normality. The displacement lists
on $Q$ for actions fixing $D\cap Q$ and the quotient
pointwise compose by pointwise multiplication up to opposite
order, which can be reversed by inversion. This gives a
2-group even for nonabelian $D\cap Q$. The kernel centralizes
$Q$ and lies there, and $C_D(D\cap Q)$ is normal in $D$.

For $U\triangleleft X$ elementary with action of trivial
2-core, $P=C_T(U)$ is Sylow in $C_X(U)$ by normality, normal
in $T$, and contains $U$. Its normalizer $Y$ realizes the
full image by Sylow adjustment. The kernel has normal
Sylow $P$ and odd quotient. This gives $P=O_2(Y)$
and solvability of the kernel by [I.11.1](../../OddOrder/11-conclusion.tex#L9-L42).
If $Y$ were nonsolvable its terminal group is a nontrivial
perfect normal subgroup, so one can minimize among **all**
nontrivial perfect subnormal subgroups. Any choice acts
nontrivially since the kernel is solvable. The equality
$[U,L,L]=[U,L]$ follows from the abelian action on the two
trivial factors of $U/[U,L,L]$. Down a subnormal chain
each additional commutator lands one step deeper, giving
$[U,L]\le L$. It is normal elementary in $L$ and centralizes
$O_2(L)\le P$. Intersecting the original chain with
$\langle T,L\rangle$ gives subnormality, and any smaller
candidate inside $L$ would be subnormal in $L$ by
intersection and hence in $Y$. The new ambient group
contains $U$ normally. This verifies the precise
[faithful witness test](../../HighRank/quasithin/Empty-soluble.md#L15-L35).

For $U=V_X$ a normal 2-subgroup in the image lies in
the image of $T$ and fixes each conjugate of $Z$ by
normality. Thus the preceding test gives (S). Conversely
(S) suffices for solvability of the normalizer $Y$
corresponding to $V_X$. For (440), $X^\infty$ lies in
$C_X(V_X)$ and thus in $X\cap C$. Its perfectness gives
the reverse containments of the terminal groups. Two
maximal overgroups of $C$ share residual $C^\infty$.
If nontrivial it has nontrivial 2-core by inheritance,
which is characteristic in the residual and normalized
by both locals, impossible. Only **here** does (S) recover
emptiness, via solvability of $C$ and then every $X$.

In [the binary action bounds](../Empty/empty.tex#L243-L320)
the Fitting subgroup is odd and self-centralizing.
The kernel on the odd Frattini sections has odd order
on the 2-subgroup in question by the basis-lift action.
Independent signs therefore give dual basis elements.
An odd fiber gives the fixed lift for all other generators,
and taking the displacement for the chosen one preserves
a nonzero image by odd characteristic. On its moving
space the earlier generators, a commuting 2-group,
have a nonzero fixed space still preserved by the odd
operator and its inverter. The operator has no nonzero
fixed vector there by averaging. Thus the inverter costs
at least one even after imposing the previous fixed
conditions. Starting in every order proves (441).

Two distinct transvections in a Fitting orbit have product
of nontrivial odd order, as their product is in the odd
Fitting group. The mutual evaluations must both equal
one. The conjugate by either is in that orbit since it
normalizes the orbit and fixes itself. The sum functional
then precludes a fourth member. The rotation of the triple
is central in the odd Fitting group by normality of the
cyclic subgroup. For two commuting rotations each preserves
the moving space and fixed complement of the other.
Nontrivial action on the other's plane exhausts its
moving rank and forces the same rotation group. The
projection to this plane is determined by the rotation.
Otherwise the planes lie in one another's fixed complements.
The common fixed space and the direct sum of the planes
therefore give (442). Distinct transvections on one
plane cannot occur in an elementary group.

For the odd rank test I used
[(444)](../../HighRank/quasithin/Empty-planes.md#L7-L21)
and the stronger [(449)](../../HighRank/quasithin/Empty-planes.md#L86-L102)
separately. The latter gives one characteristic section,
so a Sylow two in the automorphism group embeds into
$\mathrm{GL}_2(3)$ at three. The displayed semilinear
group on $\mathbf F_9$ has order sixteen, the full 2-part.
Each subgroup has a cyclic subgroup of index at most two,
precluding an elementary quotient of rank three. For a
section with three independent inversions the Sylow
three of the preimage of the rotations is a subgroup of
the original local. Its normalizer surjects onto the
acting quotient by Sylow matching. This uses the elementary
rank bound in the right group. No elementary rank bound
on an arbitrary section is inferred.

For [the two local inputs](../Empty/empty.tex#L322-L362)
the first uses [(454)](../../HighRank/quasithin/Empty-centralizer.md)
and [(461)–(462)](../../HighRank/quasithin/Empty-baumann.md#L38-L52)
after the multiple-overgroup argument at (440). The second
is a reuse of the [production proof](../../HighRank/quasithin/Empty-centralizer.md#L33-L70)
from (457) onward. In particular the core of the unique
maximal subgroup has intersection with $T$ exactly the
2-core by the Frattini argument. A lift of the nonzero
Frattini coordinate lies outside the unique maximal
subgroup over $T$, so with $T$ generates the whole group.
A characteristic subgroup of $B$ normal in that coordinate
group would then be normal in the whole group. This checks
the normalizer restriction even though the coordinate
Sylow group is $B$. The two $A_4$ groups when present
have distinct distinguished lines in their respective
direct planes. Their $N_G(B)$-translates meet the hypotheses
of [(459)](../../HighRank/quasithin/Empty-baumann.md#L7-L36).
These are prior local proof inputs, not an application of
a general classification of parabolics.

## 3. Greatest local and coordinate comparison

In [the order argument](../Empty/empty.tex#L406-L439)
$N\le_T M$ implies $V_N\le V_M$, with equality forcing
the same normalizer. For transitivity the correction
factor $D_M\le D_N$ lies in $N$, leaving the other
factor in the required intersection. A passive $N$
has $V_N\le E$ by adjoining each involution to every
largest elementary subgroup. Thus $J(P_N)=J$, $B$ is
characteristic in $P_N$, and $N_N(P_N)$ realizes the
action inside $N_G(B)$. This gives (G2) without assuming
$P_N=O_2(N)$.

At [lines 443–490](../Empty/empty.tex#L443-L490)
comparison with $C_F(V_M)V_M$ gives equality in (441)
for each largest elementary $F$. Activity gives
transvections on the entire space. At most two planes
occur by the independent inversion test even with a
mixed-order kernel. For $M$ outside $M_c$, fixing a
nonzero point of $Z$ puts an element in $M_c$ by the
whole centralizer of the point. If $|Z|\ge4$, every
transvection qualifies. The normalizer of the Sylow
signs permutes at most two fixed lines and contains
the Sylow group. Its odd elements fix their sum in
$Z^\#$. Hence $M\cap M_c$ realizes the full action by
Sylow conjugacy in the normal product, impossible since
$D_M\le C$.

For $|Z|=2$ each orbit of planes gives a fixed sum,
and any nonzero complement gives another fixed vector.
Thus one orbit and no complement remain. In the paired
case the six nonsingular vectors break up under the
polar pairing graph into the two triples. Isometries
preserve that unordered pair. The plane automorphisms
and interchange all preserve the form, of plus type
by the totally singular graph of an isomorphism. The
diagonal point has Sylow stabilizer, maximal by
irreducibility of the rotation group under inversions
and interchange.

In [the active case](../Empty/empty.tex#L494-L547)
the kernel modulo $P\triangleleft H$ is odd. A Sylow
three of the odd rotation preimage in $H/P$ can be
chosen $T/P$-invariant. It supplies every rotation so
minimality gives (G3). Equality for $(F\cap P)V$
gives $V\le J(P)\le J$ and the largest elementary
groups in $P$ are largest in $T$. Thus $E,V\le Y$,
$[Y,J]\le V$ and $[Y,L]\le V$ by normality of $Y,V$.
The signs normally generate the rotations in the
image, so $LT=H$. The actions of $P,L$ commute on
$EV$ by first checking $P,J$ on $E$ and $V$. Hence
the $P$-conjugate Sylow threes in the rotation preimage
have the same image. Their fixed complement is
$T$-invariant, hence zero as $Z\le V$. This gives
(G4). The displacement giving $d$ keeps its nonzero
rotation coordinate, inverted by the chosen sign and
fixed by the others. Thus the quotient in (G5) has
trivial 2-core, and centralizing $Q_i$ centralizes
$P=O_2(H)$.

In [comparison over $B$](../Empty/empty.tex#L551-L633)
a largest elementary $F$ outside $Q_i$ has $FQ_i=B$,
so its fixed space on $X_i=\Omega_1 Z(Q_i)$ is $E$.
Replacement bounds the index by two, attained by
$EU_i$. For commuting fours the hypothetical lines of
$w,w^a$ are distinct and central in $Q_i$, forcing
mutual commutation. Their two maps on the largest
replacement $(F\cap Q_i)U_i$ have the same kernel
since $a$ commutates the replacement into the center
of $Q_i$. A trivial map puts $w$ in the replacement
and gives equal full images. Otherwise adjoining the
disjoint four to the common kernel is impossible.
This comparison also excludes a third line.

In the noncommuting case a reflection normally generates
the odd dihedral quotient. Thus $c_i$ centralizes $Q_i/U_i$.
Its cube fixes $U_i$ too, so the automorphism kernel test
and characteristic two give $c_i^3=1$. The normal $A_4$
follows from the displacements into $U_i$. In the single
case the complementary centralizer is normal in $B$ and
cannot meet its central involution, forcing nonabelian $T$
of order eight. In the paired case use $C_G(z')$ even if
it does not contain $T$. Its 2-core meets $B$ in index
at most two. A nontrivial intersection with one of the
contained $A_4$ groups gives its four, contrary to inversion
on the other rotation quotient. Thus the odd generator
centralizes the intersection with $B$ and the quotient
of size at most two, hence the entire 2-core, impossible.

[The conclusion of G](../Empty/empty.tex#L635-L666)
uses the uniqueness of $V$ among active locals, including
$N_G(B)$ transports. If all locals outside $M_c$ are
passive, a maximal local containing $N_G(B)$ is outside
$M_c$ by (G2) and the order obstruction. With $|Z|=2$
an active $M_c$ would give the same obstruction.
Once the distinguished action is full, each dominated
different local has image through its intersection with
$M$ just the Sylow image, so its orbit space equals $Z$.
Now $N_G(Z)=C$. No transvection on a proper invariant
subspace is presumed to extend to one on a larger space.

## 4. Lemma P

In [the shared-group hypotheses](../Empty/empty.tex#L679-L733)
a largest elementary group outside $Q_i$ intersects $U_i$
in its fixed line. Replacing gives another largest subgroup.
Comparison with $\Omega_1 Z(Q_i)$ gives (K2). For the
counting observation, centralizing the product forces
the two commutators to agree upon cancellation. Their
distinct images thus preclude centralizing the product
outside their common kernel. In the noncommuting case
normal generation by a reflection gives $[Q_i,c_i]\le U_i$
as above. Here $|c_i|=3$ is given. For commuting fours
the comparison at [lines 735–752](../Empty/empty.tex#L735-L752)
uses the common-kernel contradiction. If $c_i$ moves $z_j$,
then $B$ cannot fix $z_j^{c_i}$ since the two different
Sylow preimages generate $H_i$. This gives the distinct
lines without a prescribed second coordinate.

For [the three conjugates](../Empty/empty.tex#L756-L796)
we have $X_j\le Q_i$, and $[X_j,Q_i]$ is contained
in the line of $z_j$ fixed by $H_i$. This gives (K3).
The conjugates of $E$ lie in $X_i$. The other generator
has three translates up to the $B$-action. Noncommutation
would give the same nontrivial value for each pair by
rotation. Then $d^2=z_j$ and $[d,u_0]=1$ by two
cancellations, so $d\in Q_j$. Its conjugates under
$B$ differ from it only by the same line even after
reordering. Thus $e=d^{c_j}$ commutates with $Q_j$
into the line of $z_j^{c_j}$. Comparing with $z_i$
on $U_i$ puts $e$ in $Q_i$. Hence $[u_1,e]$ is central
of order at most two by (K3), yet $u_1$ outside $Q_j$
must move $e^2$. This proves elementarity, and centralizing
both fours gives the inclusions of (K4). Applying (K3)
both ways gives commutation.

In [the reflection argument](../Empty/empty.tex#L800-L875)
I checked the domains of the two transports.

1. The selected reflections exist by conjugating an
   involution in a largest elementary subgroup outside
   each core. Replacement works in either order because
   each four is in the other kernel. Thus $A_0$ is
   largest. The pairing between $A_0,L$ is central
   by (K3), so equality of the two ranks gives a largest
   $F$. For $l\in L$, $[l,a]$ belongs to the elementary
   $N_{ij}$ and is fixed by $a$. Commutators with
   $A\cap Q_i$ cancel since $a$ fixes their central line.
   Thus $[l,a]\in A$ by maximality and (K4) puts it
   in $A_0$. It centralizes $L$, giving the desired
   containment $[F,a]\le N_{ij}\cap F$.
2. Since $N_{ji}\le Q_i$, conjugation by $t\in H_i$
   is defined and stays there. Its image still centralizes
   $N_{ij}$ by normality, giving containment in $Q_j$
   too. Comparing (K3) for $t,t^{-1}$ with $t=gag$
   yields $[D,D^a]=1$. Also $F^g$ contains $X_j$ and
   centralizes it, so $F^g\le Q_j$ and $F^{gh}\le B$.
   Transport of $[X_i,B]$ back gives $[D,F]$ inside
   the line of $z_i^g$. The two maps have the same
   kernel since $D$ centralizes $N_{ij}$ and $a$
   displaces $F$ there. Their images lie in $X_i\le F$
   and are distinct if nontrivial. The counting
   observation proves $D\le F$.
3. If $A_0^g$ escapes $Q_j$, the conjugated element
   together with $B$ generates $H_j$. Here $A_0^g\le Q_i$
   permits use of $h$ on that element. Otherwise $A_0^g$
   contains $X_j$ as a largest subgroup inside $Q_j$.
   Thus $L,D\le A_0$. Then $A^g$ preserves the products
   and their indicated centralizer in $Q_i$ because the
   adjusted commutators are in $X_i$ and $Q_i$ is normal.
   The resulting commutator in the line of $z_i$ is
   invariant under $A^g$ moving $z_i$, hence trivial.
   Replacing from a largest group outside $Q_j$ finishes
   by the same generation argument. All transfers of
   elements between the actions use only $B$.

## 5. Uniqueness over the centralizer

At [lines 902–949](../Empty/empty.tex#L902-L949) we are
in the multiple-overgroup assumption, so (M1) applies.
Here the kernel on $V_M$ is a 2-group, which permits
the simpler count by lifting elementary rotation groups
isomorphically at three. A chosen $T$-orbit of the planes
with a sign from $J$ has all its signs in the image by
conjugacy. The image of $T$ on $W$ acts irreducibly on
the rotations over $\mathbf F_3$ by the sign projections
and transitivity. The action kernel on $W$ in $H$ is
exactly $C_T(W)$ because the complement to the rotations
is the Sylow image and the original kernel $D_M$ lies
in $T$. The odd-generated subgroup $Y$ maps onto the
rotations with kernel a 2-group. The commutators of
$Y$ with $J$ generate it, since the quotient would be
a 2-group generated by odd-order elements.

For [the overgroup claim](../Empty/empty.tex#L953-L982)
the image of $Y$ lies in the transvection product in
any $M'$ containing $H$ by (M3) and the image of $J$
there. It is generated by rotations and is isomorphic
to $Y/O_2(Y)$ because $Q'$ is a 2-group. A subspace
invariant by the separate signs is a coordinate subspace.
The permutation image on at most two coordinates is
already supplied by $T$, hence the projected subgroup
is normal. Then $Y=O^2(YQ')$ is normal and its nonzero
2-core contains $W$. The whole normalizer lies in a
2-local, yielding uniqueness. For two different choices
of maximal local no nontrivial 2-group can be normalized
by both selected $H,H'$. In particular the two fixed
subgroups in $Z$ intersect trivially. Each has index
two using the unique fixed line on the selected orbit
and the pointwise fixed remainder for $Y$. This gives
(M4).

In [the common coordinates](../Empty/empty.tex#L990-L1035)
only the signs acting on $W$ contribute to the comparison
of dimensions. Equality again gives $W\le J(P)\le J$
and $E,W\le Y_0$. The normal closure of $E$ contains
$W$ by the sign-fixed vectors and rotations. Commuting
the actions of $P,J$ on $EW$ gives (M5), now with
$Q=B\cap P$ possibly smaller than $P$. This makes
the Sylow three normal in the rotation preimage modulo
$Q$ and therefore characteristic there. Thus $R_*B/Q$
has the indicated semidirect action. The lifted generators
here have order three, and the hypotheses on the fours
and largest subgroups in Lemma P follow from the action
of $J=J(B)$. If $[Q_i,c_i]\le U_i$, displacements in
$Q/U_i$ from $P$ are fixed by $c_i$, hence killed by
cubing, proving (M6). The stabilizer of the plane in $T$
preserves the rotation direction modulo $P$, hence its
full preimage and the odd-generated subgroup.

At [lines 1039–1123](../Empty/empty.tex#L1039-L1123)
the two lists are complete $T$-orbits. If all cross
pairs commute, (K1) or equality of $EU_i$ for identical
lines gives normalization of $EWW'$ by every coordinate
generator, hence by both selected locals. Otherwise the
orbits coincide and (M6) holds for the noncommuting
pair. For two coordinates use $T_0=C_T(z')$ of index
two for the core intersection bound. It preserves the
two chosen planes and hence the two normal $A_4$ groups
for the first label. Both centralize $z'$. As in §3
the inversion test forces an odd generator centralizing
the entire 2-core, impossible. For one coordinate,
$UU'$ is dihedral of order eight. The splitting of
$C_T(U)$ follows by adjusting the rotation by its
unique correcting member of $U$. The complementary
normal group misses $U'$ by the sign action and so
centralizes it. In the two resulting direct products
the complements are graphs differing by a homomorphism
to the central line. Squares and commutators agree,
so the common Frattini subgroup is normalized by
both $H,H'$ and is trivial. The bound on $|Z|$ and the
lower rank bound give the second factor of order two.
Fusion on the three central involutions is controlled
by $N_G(T)$ by matching Sylow groups in the target
centralizer. Its odd image fixes the unique nonidentity
square and is trivial. There are at most two classes in
the dihedral factor. Choose a third central representative
and apply the coset product to $T/R_0$. Pairs of cosets
cancel and every fixed coset contributes the nonidentity
element. This gives a nontrivial homomorphism to $C_2$
against simplicity.

## 6. The passive case

In [lines 1135–1179](../Empty/empty.tex#L1135-L1179),
$M=M_0D$ and $M_0\ge T$ mean every maximal local
containing $M_0$ dominates $M$. This gives the full
normalizer test, in particular for every characteristic
subgroup of $B$. If the solvable escaping $H$ in (P1)
existed, $J\le O_2(H)$ would force $J=J(O_2(H))$ and
hence containment in $M$. Any nontrivial characteristic
subgroup of $B$ normal in $H$ gives the same contradiction.
Thus (457) holds along with solvability and uniqueness of
a maximal subgroup over $T$. The cited (458)–(459) give
a common nontrivial elementary group normalized by $H$
and $N_G(B)$, contrary to uniqueness over $M_0$. If $M_c$
were active, the selected orbit has an irreducible rotation
group under $T$. Minimal choice inside the solvable
normalizer gives the stipulated unique maximal subgroup,
and the fixed sum in $Z$ generates all selected planes.
This yields a group forbidden by (P1), since $J$ acts
nontrivially there while $V\le E$. Thus every maximal
local is passive.

At [lines 1183–1206](../Empty/empty.tex#L1183-L1206)
every subgroup between $T$ and $H$ contains $O_2(H)$
normally. Thus minimality gives the unique maximal
subgroup $H_1$. Its core $H_0$ has $T$-intersection
Sylow in $H_0$, so the normalizer thereof supplements
$H_0$ and contains $T$. If proper this would put both
factors in $H_1$. Hence $H_0\cap T=Q$ and $H_0/Q$ is
odd. If $[Z,H]\ne1$, the normal action kernel on $V_H$
must lie in $H_0$, since otherwise it and $T$ generate
$H$ yet fix $Z$. Then (S) and odd solvability give (P1).
Thus $H\le C$. When $V\le Q$ each conjugate normalizes
each other inside $Q$. For two that do not commute,
the strict version of (441) gives opposite strict
inequalities on applying it to $V$ and its conjugate.
This proves (P3) **after** the containment is known.

## 7. Displacement estimates

For [the sign argument](../Empty/empty.tex#L1210-L1254)
the three-core of $A$ is handled via a Sylow three lift
in $M$, whose normalizer realizes the action by Sylow
conjugacy. This allows (449) to apply to the lift even
if the quotient has larger elementary rank. Thus after
maximizing signs away from three only two further directions
are possible. On the earlier fixed space in the moving
summand of $x_i$ the two opposite fixed subspaces of
the inverter have zero intersection because their product
acts by the square of $x_i$ or its inverse. A nonzero
action away from three cannot fit in binary dimension
two. Hence there is cost at least two except possibly
for the second sign at three. Ordering those two first
in either order gives exactly (D2) if a loss occurs.

The [small rotations](../Empty/empty.tex#L1258-L1289)
use a splitting field for an odd 3-group. A central
element of order three in a nontrivial irreducible
image acts by a primitive cube root, so its coefficient
square gives a distinct irreducible represented inside
the same extended module by coefficientwise Frobenius.
Any element of rank two therefore has rank at most one
on each irreducible. The monomial basis argument works
in the faithful image, restricting a weight space to
its proper stabilizer and translating the resulting
basis. A nontrivial permutation cycle costs at least
two by the dimension of its fixed vectors. Hence all
rank-two operators are diagonal in these bases and
commute. Their distinct moving planes are disjoint
summands as in (442). Sectional rank at three gives
at most three planes.

For [the quadratic case](../Empty/empty.tex#L1293-L1316)
$b$ centralizes $x$ and fixes the displacements of $a$.
Their $x$-translates span $[V,x]$ by the displacements
of $x^2$. Hence $b$ fixes that space and $a$ has rank
at most one on it by the extra cost in (D2). The
inversion estimate forces dimension two. The other
generator gives a distinct plane. For two planes a
nonzero complement is needed by the common codimension
three. For three planes the Sylow group cannot act
transitively. Either way each separate rotation fixes
a nonzero point of $Z$ from outside its plane. The
stabilizer of a choice of Sylow-equivariant plane
vectors fixes their total sum in $Z^\#$, and independent
rotations supply every choice. Thus the entire local
would lie in $M_c$, impossible.

For [the nonquadratic case](../Empty/empty.tex#L1320-L1368)
a nonlinear irreducible of $\langle x,y\rangle$ has
dimension at least three by the weight orbit in the
monomial proof. An involution interchanging its isotypic
space with another would already have rank at least
three. Each inverter acts nontrivially on a nonlinear
component, since otherwise one generator acts trivially
there and the image is cyclic. Thus that component and
its distinct Frobenius mate exhaust both ranks, leaving
even common codimension in contradiction to (D2).
In the abelian case with no common moving weight the
other inverter is trivial on the opposite moving space,
since any nonzero displacement there is invariant under
a fixed-point-free odd action and costs at least two.
If one inverter already used both ranks on its own
space, the ranks on the two spaces and on the common
fixed summand would total at least four. Thus both
are of rank one on their respective moving spaces,
giving the preceding contradiction. A common moving
weight gives four different independent inversions
of the two eigenvalues. They exhaust the moving spaces,
so Frobenius squares each eigenvalue to its inverse.
Then $xy,xy^{-1}$ are independent rank-two rotations.
Only their two planes with zero complement can remain.
The Sylow group is a four, as order eight in the wreath
product would give a transvection. It contains an
interchange and a simultaneous sign. Transport the
basis permuted by the latter across the former to see
the regular permutation module (D3).

For [the equality conclusion](../Empty/empty.tex#L1372-L1398)
quadraticity passes to the dual. The only global exclusion
needed on the dual uses the corresponding rotation
planes and complement back on $V$, so no equality of
$T$-fixed dimensions in the primal and dual is assumed.
The dual lower bound on $\dim[V,D]$ gives dimension at
least $4r(D)$ on $V$ by quadraticity. For $r(D)>1$
this leaves a nonzero complement to any possible
rank-two rotation product of at most three planes,
again impossible. The inverted odd elements now move
at least four dimensions. Indeed the rank of a binary
involution is at most half and the earlier disjointness
gives the opposite inequality on each moving space.
Every other basis involution fixes that space by
quadraticity, so the cost is at least two in every
order. Starting with each one gives rank two. Their
displacement spaces span all displacements by expansion
of products, and the dual bound gives the direct sum (D4).
