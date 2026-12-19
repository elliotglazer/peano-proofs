# Odd completion using several components of maximum order

## 1. The tests

Write $H_a=C_G(a)$, $U_a=O_{2'}(H_a)$, $X_a=H_a/U_a$ at each
involution of the finite group $G$. Let $S$ be a simple quotient
of a component of some $X_a$, of maximum possible order $m$.
Count **all** components with simple quotient $S$, with no
choice of cover or of active components. Let $n(a)$ be their
number.

A mark in $S$ is a nonidentity involution $v$ together with a
quaternion eight of center $\langle v\rangle$ in $S$. Require
that this eight lie in a canonical lift in $C_S(v)$ whose simple
quotient has order $\ell$ with
$$
                            \ell^3>m .                         \tag{1}
$$
Here the canonical lift is the terminal derived group above
a component modulo the odd core. We use all such marks and
assume there is at least one. It is enough to use any
automorphism-invariant collection satisfying these tests,
keeping a specified quaternion eight with each mark.

Each mark gives an involution in every perfect central
$2$-cover $M$ of $S$, including $S$ itself. Take the commutator
of any lifts of two noncommuting quaternion generators. This
has order two and projects to $v$, by the calculation of
[FixedInvolutions §1](FixedInvolutions.md), with rotation
order four. It is independent of the lifts and is preserved
by all central surjections over $S$. Refer to it as a sign
in $M$. It lies in the canonical lift of a component of
$C_M(v_M)$ of the same simple order $\ell$, where $v_M$
is the sign. Indeed the projection of the centralizer contains
$C_S(v)'$, since displacement of a lift on the sign is a
central homomorphism on the preimage of $C_S(v)$. Thus the
canonical lift in $S$ is covered, and the assertion follows
by the central projection argument of
[LocalTransfer §§2–3](LocalTransfer.md). More explicitly the
preimage of that perfect subgroup is subnormal in $C_M(v_M)$
and its terminal derived subgroup covers the given subgroup.
Its quotient by its odd core is quasisimple, since the
preimage of an odd normal subgroup across a central $2$-kernel
has a characteristic odd complement by transfer. In this
argument membership of the sign in the terminal derived
subgroup follows directly. The quaternion group in the
definition belongs to the indicated canonical lift in
$C_S(v)$. Each of its two generators can be lifted to the
terminal derived subgroup above that lift. Therefore the
required commutator is there.

We prove two statements.

* For $n(a)\ge4$ there is a canonically determined odd group
  $W(a)$ normalized by $H_a$. For every selected component
  $M$ at $a$ its canonical lift $K$ satisfies
  $[U_a,K]\le W(a)$. For any involution $b$ of $H_a$ whose
  image in $X_a$ centralizes at least four of the selected
  components pointwise, $n(b)\ge4$ and $W(b)=W(a)$.
* Suppose $G$ is nonabelian simple and $n(t)=n\ge7$. The two
  extra tests below imply $W(t)=1$, so **every** selected
  lift at $t$ is quasisimple. There is no prior assumption
  that even one of those lifts centralizes $U_t$.

The extra tests are as follows, with $k=\lceil n/2\rceil$.

1. No nonabelian simple section $J$ of a proper subgroup of
   $G$ has an automorphism of order dividing two whose fixed
   group modulo its odd core has at least $n$ components
   with simple quotient $S$.
2. For every automorphism of order dividing two of $S$, the
   fixed group modulo its odd core has a component with
   simple quotient of order $d$, where
   $d^{k-1}>m$.

They are tests just on simple sections. In the second test
the component may have generalized quaternion Sylow
$2$-subgroups or lose its entire center under projection.
Section 7 gives a refinement using the number of moved pairs.
No perfect central extension needs its Schur multiplier
computed.

## 2. Four-subgroup intersections

Use the following variation of [TripleBalance §§1–2](../lifting/TripleBalance.md).
For each four $F$ of an elementary $2$-group $E$ of rank at
least four put
$$
                    D(F)=\bigcap_{x\in F^\#} U_x .
$$
It suffices to have
$$
                  D(F)\cap H_y\le U_y\qquad (y\in E-F).        \tag{2}
$$
In fact at $x\in E^\#$ put $V=E/\langle x\rangle$. On
$\bar y\in V^\#$ assign $D(\langle x,y\rangle)$. These odd
subgroups in $U_x$ are normalized by $E$. For a second
independent coset $\bar z$, any member of the first subgroup
fixed by $z$ lies in $U_z$ and $U_{xz}$ by (2), hence in
$D(\langle x,z\rangle)$. This is exactly the input for the
first use of [OddSpan](../../B4/OddSpan.md) in TripleBalance.
The rest of that proof gives the odd group
$$
 W(E)=\langle D(F):F\text{ a four in }E\rangle,\qquad
 C_{W(E)}(x)\le U_x,\qquad C_{W(E)}(F)=D(F).                    \tag{3}
$$
For clarity, the first completion in $U_x$ has precisely
the indicated values on all nonzero cosets. The second,
on $E$, uses those completions as its values at $x$.
Fixed groups of any four generate the second completion.
For each of its three generators the first completion
is generated using a complementary four in any prescribed
eight through this four. Thus **any eight in $E$ suffices**
in (3). The odd kernel $U_a$ at any involution $a$ commuting
with $E$ normalizes $W(E)$, since $U_a$ is generated by
its fixed groups on hyperplanes, each containing an eight.

There is a convenient test for (2). Suppose at each $y\in E^\#$
the image of $E$ in $X_y$ belongs to the layer, and on
**each individual simple coordinate** of that layer its image
has order at most two. Then (2) holds. Indeed the image of
$D(F)\cap H_y$ lies in $O(C_{X_y}(x))$ for every $x\in F^\#$,
by odd lifting in $H_y$ and normality of $U_x$. For each
component $L$ some $x$ of $F^\#$ centralizes $L$ pointwise,
by the coordinate test and perfectness. That $L$ is subnormal
in $C_{X_y}(x)$ and so centralizes its normal odd subgroup.
All $x$ centralize $O_2(X_y)$, which is therefore centralized
by the same intersection. Now use
$C_{X_y}(O_2(X_y)E(X_y))\le O_2(X_y)E(X_y)$ and the fact
that the center of this last product is a $2$-group. This
proves (2), including possible permutations of components
by an odd element before the centralizer test.

## 3. One sign in each component

Fix $a$. In $X_a$ take a sign in each of any $r\ge4$ distinct
selected components. Their commuting product is elementary
of rank $r$, as seen in the simple coordinates. Lift the
group isomorphically into $H_a$ by a Sylow lift through the
odd kernel. Write $u_i$ for its generators and $E$ for this
elementary group. Its intersection with $\langle a\rangle$
is trivial, since $a$ projects centrally in $X_a$.

Let $y$ be any nonidentity product of these generators.
In $C_{X_a}(y)$ use the whole selected component $M_i$ on
an unused position and the canonical lift at the chosen
sign on a used position. These groups are subnormal in the
fixed group by intersection and transitivity of subnormality.
They give distinct components modulo its odd core, each with
simple quotient of order exceeding $m^{1/3}$. For a used
position the prescribed sign belongs to its group by §1.
For an unused one the same membership is immediate.
Distinctness follows by projection to the different simple
coordinates at $a$, since a normal odd subgroup meets any
one of these lifts just in its odd core.

Let $T_i$ be the corresponding canonical lifts in
$H_a\cap H_y$. Each $u_i$ belongs to $T_i$. Indeed it belongs
to the preimage of the relevant component modulo the odd
core, and the terminal derived subgroup has odd index
there since it covers the perfect quotient. Now apply
[LocalTransfer §§1–3](LocalTransfer.md) in $X_y$ with operator
$a$. Each $T_i$ projects inside the layer. On a fixed
simple coordinate $J$ the lifts meeting it give distinct
components modulo the odd core in $C_J(a)$, so the product
of their simple orders is at most $|J|\le m$. On a pair
interchanged by $a$ there is at most one lift. Thus at
most two of the $T_i$ can meet any coordinate, and if an
unused position meets it no other one does, since the
simple order for an unused position is already $m$.

This proves the test of §2. In detail, on a coordinate
meeting two positions both must be used. As $y$ is central
in $X_y$, the product of the two signs acts trivially there,
so their simple images agree. On any other coordinate
there is at most one sign. Central corrections in the layer
do not affect this argument. This proves (3) for $E$.

## 4. Independence and transport

All choices of a lift of the same system in $X_a$ are
conjugate by $U_a$. Since $U_a$ normalizes $W(E)$, they
give the same group. On any fixed set of at least four
positions one may change one sign at a time. There are
always three unchanged positions, and the new and old
lifts may be made to agree there by the same conjugacy.
Hence (3) gives equality. Adding positions also preserves
the group. This proves independence by passing to a sign
in every selected component and changing them successively.
Write $W(a)$ for the result. The definition commutes with
conjugation by $G$, so $H_a$ normalizes $W(a)$.

For a generator $u_i$ and any hyperplane $B$ of $E$,
choose a four $F\le B$ in the span of the generators other
than $u_i$, possible since $r\ge4$. For $y\in F^\#$ the
position $i$ was unused in §3. Its whole component therefore
passes to an actual quasisimple component in $C_{X_y}(a)$,
by the maximum order argument of
[Universal §2](../lifting/Universal.md). This also follows
from LocalTransfer, since its simple image on any supporting
coordinate must be onto, so the odd kernel of its image is
trivial. In particular that component contains the image of
$u_i$ and centralizes $O(C_{X_y}(a))$. The latter contains
the image of $C_{U_a}(y)$, giving
$$
             [C_{U_a}(B),u_i]\le D(F)\le W(a).
$$
The hyperplane centralizers generate $U_a$ and normalize
$W(a)$, so $[U_a,u_i]\le W(a)$. The same applies to every
conjugate under the canonical lift $K_i$. The sign lift
$u_i$ lies in $K_i$ by odd index. Its conjugates generate
$K_i$ since their image generates the quasisimple quotient
and any remaining quotient would be odd and perfect. Thus
$$
                    [U_a,K_i]\le W(a).                        \tag{4}
$$

Now suppose $b\ne a$ is an involution in $H_a$ acting
trivially on at least four selected components in $X_a$.
Choose the signs there and lift them inside $H_a\cap H_b$.
In $X_b$ the four components are carried to four disjoint
supports by Universal §2 and LocalTransfer. Each support
is a single component or a pair interchanged by $a$, and
all their simple quotients are $S$. In the first case
the sign maps to a sign. In a pair it maps to a product
of signs on the two positions. Indeed the central surjection
from one member to the diagonal sends $l$ to $ll^a$,
and on simple quotients is an isomorphism. The commutator
definition of a sign in §1 is preserved by this map. The
isomorphism from the original component onto the diagonal
is the one obtained by killing the odd kernel of the
common canonical lift, so takes the original sign to
exactly this element.

In particular $n(b)\ge4$. The sign system inside $X_b$
extends to one sign per supporting position, by separating
the paired signs. Take a simultaneous lift through $U_b$
and adjust it by $U_b$ to agree on the given elementary
group. The larger system gives $W(b)$ and the original
system gives $W(a)$, with a common eight. Hence
$$
  b\in H_a,\quad b^2=1,\quad b\ne 1,\quad
  \#\{M_i\text{ centralized by }b\}\ge4
                    \quad\Longrightarrow\quad W(b)=W(a).      \tag{5}
$$
This argument allows $b$ to act on the odd kernels and
does not suppose a preservation of individual simple
coordinates across a swap.

## 5. The components in a proper normalizer

Assume now the hypotheses of the second assertion of §1.
Suppose $W=W(t)\ne1$. Write
$$
                 N=N_G(W),\qquad Q=O(N),\qquad Y=N/Q .
$$
This is a proper subgroup $N$ since $W$ is odd, and
$H_t\le N$. Use bars in $Y$. At every $a$ with $W(a)=W$
we have $H_a\le N$ and
$$
                    X_a\simeq C_Y(\bar a)/O(C_Y(\bar a))      \tag{6}
$$
by odd lifting. We will show $H_b\le N$ at every involution
$b$ of $N$, including ones whose action has no large set of
fixed positions.

First apply LocalTransfer in $Y$ at $\bar t$. Each of the
$n$ chosen components gives a canonical lift in $C_Y(\bar t)$
inside $E(Y)$. A component $J$ of $Y$ meeting one such lift
cannot meet all $n$. Indeed an interchanged pair receives
just one and on a fixed $J$ use test 1 of §1 on $J/Z(J)$.
Choose one of the $n$ components with no projection on this
$J$. A sign $u$ in it, lifted to $H_t$, has $W(u)=W$ by
(5), using the other $n-1$ components. The image $\bar u$
is in its canonical lift in $C_Y(\bar t)$ by odd index,
and therefore centralizes $J$. Thus $J$ supplies a component
with the same simple quotient in $X_u$ by (6). We conclude
$$
                           |J/Z(J)|\le m .
$$
Since the chosen component meeting it has simple order $m$,
equality holds and that coordinate is filled. This proves
that $Y$ has at least $n$ distinct components with simple
quotient $S$, and each chosen component at $t$ occurs as an
actual component of $C_Y(\bar t)$, full on a singleton or
diagonal on a pair. Other components of $Y$ need not have
a known order.

Let $\mathcal L$ be **all** components of $Y$ over $S$.
For an involution $u\in N$ for which $\bar u$ centralizes
at least five members of $\mathcal L$ we claim $W(u)=W$.
Choose any of the original signs $v$ at $t$. We already
know $W(v)=W$. Its image is supported on at most two
members of $\mathcal L$ and consequently centralizes every
other one. Choose a member $L$ of the five outside this
support and choose a nonidentity involution $\bar w\in L$.
It commutes with $\bar v,\bar u$. Since $C_N(v)$ maps
onto $C_Y(\bar v)$, take an involution lift $w$ commuting
with $v$. All members of $\mathcal L$ outside the support
of $\bar v$ occur in $X_v$ by (6). At least $n-3\ge4$
of them are centralized by $w$. Thus $W(w)=W$ by (5).
Similarly take a lift $u_1$ of $\bar u$ commuting with $w$.
At least four of the five members occur in $X_w$ and are
centralized by $u_1$. Apply (5) and then conjugacy of $u_1$
and $u$ by $Q\le N$ to get the claim. In particular
$$
 \begin{split}
 &u\in N\text{ an involution},\quad
 \bar u\text{ centralizes at least five members of }\mathcal L\\
 &\hspace{30mm}\Longrightarrow \quad n(u)\ge4,\quad
                    W(u)=W,\qquad H_u\le N .                  \tag{7}
 \end{split}
$$


## 6. Recovering a centralizer with no restriction on its action

Let $b$ be any involution of $N$, and put
$$
                    K=C_N(b),\qquad B=C_Y(\bar b).
$$
Then $K$ projects onto $B$ with odd kernel, without any
knowledge yet that $H_b\le N$. The permutation of
$\mathcal L$ by $\bar b$ has at least $k=\lceil n/2\rceil$
orbits. Choose $k$ of them. By LocalTransfer in $Y$ and
test 2, each chosen orbit supplies a component of $B/O(B)$
with simple order $d_i$ satisfying
$$
                        d_i^{k-1}>m .                          \tag{8}
$$
For a pair the simple quotient is $S$ itself. Take $T_i$
to be the corresponding canonical lift in $K$, and put
$M_i=T_i/O(T_i)$. The image of $T_i$ in $Y$ lies in
the product of the one or two associated components only,
by LocalTransfer. Therefore **every involution of $T_i$**
satisfies (7).

We first prove $U_b\le N$. If some $M_i$ has a four,
lift it to a four in $T_i$ by a Sylow lift through its
odd kernel. All the required involution centralizers are
in $N$, and the odd group $U_b$ is generated by its fixed
groups on this four. If no $M_i$ has a four then all the
chosen orbits were singletons, since a central $2$-cover
of $S$ contains a noncentral sign and has rank at least
two. For the last assertion, if the center is even combine
the sign with a central involution, and otherwise use the
quaternion subgroup of $S$ together with the fact that a
simple group with involutions has a four by II.1. Now
each $M_i$ has generalized quaternion Sylow subgroups,
by perfectness, transfer for cyclic Sylow subgroups and
II.1. Take two such subgroups in different components of
$K/O(K)$. They commute. If their involutions are distinct
they give a four. If equal, multiply noncentral square
roots of that involution in the two quaternion groups.
The product is an involution different from the common
one, since otherwise the two roots would differ by a
central element and commute with both quaternion groups.
Again we have a four. Lift it into $T_iT_j$ through the
odd kernel, using normality of the two lifts in their
product. Now each involution acts on at most two positions
in $\mathcal L$, since the two orbits were singletons.
Thus (7) again gives $U_b\le N$.

Choose involutions $f_i\in T_i$ commuting pairwise. This
can be done by choosing involutions in the distinct
commuting $M_i$ and making one Sylow lift from their
elementary subgroup through $O(K)$. Each lifted involution
belongs to the indicated $T_i$, since the latter has odd
index in the preimage of $M_i$. Some of the chosen
involutions may agree, or equal $b$ itself. In the latter
case (7) concludes the proof already.

Fix $j$. Since $H_{f_j}\le N$, we have
$$
                   C_K(f_j)=H_b\cap H_{f_j}.
$$
For $i\ne j$ put $P_i=C_{T_i}(f_j)^{(\infty)}$. The image
of $f_j$ in $K/O(K)$ centralizes $M_i$, so $P_i$ surjects
onto $M_i$ and contains $f_i$ by odd index. By intersection
and fixed lifting as in [Universal §1](../lifting/Universal.md),
the $P_i$ are distinct canonical lifts in this common
centralizer. Their simple orders are $d_i$.

Now work in $X_b$, with operator the image of $f_j$. By
LocalTransfer all $P_i$ for $i\ne j$ map into $E(X_b)$.
**No one component of $X_b$ can receive all these lifts.**
A swapped coordinate receives at most one. On a fixed
coordinate the product of the simple orders of those
received is at most the simple order of that coordinate,
at most $m$. But there are $k-1$ lifts and their product
of orders exceeds $m$ by (8). Thus each component of $X_b$
is centralized by some $f_i$, $i\ne j$, and $O_2(X_b)$
is centralized by every such $f_i$. Centralizers lift
through $U_b$ and $H_{f_i}\le N$. We have proved
$$
               O_2(X_b)E(X_b)\ \le\ K/U_b \ \le\ X_b .       \tag{9}
$$

By [FourGeneration §2](FourGeneration.md), $K$ and $H_b$
now have the same odd core $U_b$ and exactly the same
canonical lifts. In particular, for any $h\in H_b$, $T_i^h$
is a canonical lift in $K$, even if $h$ is not known to
normalize $K$. Its image in $Y$ is a canonical lift in
$B$ and so belongs to the product of at most two components
of $Y$, by LocalTransfer. This remains true if the new
components have a different simple quotient. Thus
$f_i^h\in N$ centralizes at least $n-2$ of the members of
$\mathcal L$ modulo $Q$. By (7),
$$
                          W^h=W(f_i)^h=W(f_i^h)=W .
$$
This proves $H_b\le N$ for every involution of $N$.

It follows that the connected component of $t$ in the graph
of commuting involutions is contained in $N$. That graph
is disconnected by simplicity, and its component stabilizer
is strongly embedded. By Part II, Chapter 12 this stabilizer
is solvable. Yet it contains $H_t$, impossible. This proves
$W(t)=1$. Equation (4) now gives $[K_i,U_t]=1$ for every
selected canonical lift at $t$. Its kernel over the component
is central and its preimage of the component center is
central by perfectness. Thus it is quasisimple as claimed.

## 7. Exact thresholds and transfer

The extra numerical test in (8) can be replaced at each
$b\in N$ by any list of components on distinct orbits with
simple orders $d_i$ for which
$\prod_{i\ne j}d_i>m$ for some $j$, using at least three
orbits. If all these components have rank one then the
orbits used are singletons as in §6. For example, two
interchanged pairs and any third available orbit suffice
by omitting the third. The bound seven in §5 is used for
the two spare positions in (7), the choice of at least
four orbits in §6, and the three positions discarded in
reaching $w$. It does not occur in the odd completion.

The finite searches in this proof are on the input table
and its sections. A list of components has length at most
$|G|$, by projection onto distinct simple coordinates. One
can take all products of subgroups by bounded closure, and
all the choices of quaternion generators, centralizers,
normalizers, or commuting lifts use such lists. The two
odd completions use groups of order at most $|G|^2$ as in
TripleBalance. The largest integer powers in the stated
comparisons are bounded by $|G|^{|G|+3}$. No classification
of the automorphisms of $S$ or of other groups is used in
the implications. An application still needs the mark
and the two simple-section tests of §1, subject to the
weaker form of the second test above.
