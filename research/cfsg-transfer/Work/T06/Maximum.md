# T. A maximum and its ties

## T1. Statement

Work on the B5 domain of [PLAN-30](../../PLAN-30.md). In fact we need
the nonabelian simplicity, connected commuting graph on the involutions,
and the proper-section witnesses there. Keep C1 notation and write

$$m=\max_{t,M}|M/Z(M)|,\qquad M\text{ a component of }X_t.$$

Fix a single isomorphism type $S$ of order $m$ occurring this way and
one odd classical witness in the following ranges.

| parameter | linear or unitary | symplectic | orthogonal |
| --- | ---: | ---: | ---: |
| $q\ge5$ odd | $d\ge9$ | $d\ge10$ | $d\ge17$ |
| $q=3$ | $d\ge17$ | $d\ge18$ | $d\ge33$ |

Call every component over $S$ selected, including every cover, and
denote their number in $X_t$ by $n(t)$. Use the numerical tests of
[N1](Numerical.md) for rows M, M5 with their stated scopes. In
particular use the maximum exclusion at dimension ten in C over five.
The internal source dependencies are itemized in [the ledger](README.md).

**Theorem.** For each selected $M$ in $X_t$, let
$K=(\pi_t^{-1}M)^{(\infty)}$ where $\pi_t:H_t\to X_t$. Then

$$
 n(t)\ge2\quad\text{or}\quad r_2(C_{X_t}(M))\ge2
 \quad\Longrightarrow\quad [K,U_t]=1.
 \tag{T1}
$$

In particular under either hypothesis $K$ is an actual component of
$H_t$, with $K/Z(K)\cong S$. There is no premise excluding other simple
types of the same order.

The actual complement of these hypotheses is: $M$ is the unique
component over $S$, is normal in $X_t$, and *every* involution of
$C_{X_t}(M)$ is $tU_t$. Indeed the latter element is central there.
Another component with a four would give the second hypothesis of
(T1). Any other component has 2-rank one and a unique involution
$tU_t$, so is a central cover with generalized quaternion Sylow
2-subgroups. Even two such other components cannot occur. In each
take an element of order four squaring to $tU_t$. Their product is
an involution independent of $tU_t$ by the two simple coordinates.
This argument uses perfectness to exclude cyclic Sylow groups by
transfer, and the elementary 2-group classification from II.1. In
particular the remaining singleton assertion concerns the chosen
isomorphism type. A small quaternion component may remain. For
example the block subgroups in the split centralizer of a two-space
sign of $\operatorname{PSp}_{d+2}(q)$, $q\ge5$, include commuting
$\mathrm{Sp}_d(q)$ and $\mathrm{SL}_2(q)$ with common central
involution. An argument counting only components cannot exclude
the rank-one possibility.

## T2. A common value and transport

Use row M or M5, according to the specified witness, throughout this
argument. Write $l$ for its number of signs, $k=l-1$. By
[F1–F5](Frames.md), each $a$ with $n(a)>0$ has an odd group $W(a)$
determined by any pure $l$-space of signs of any selected factor.
It is normalized by $H_a$ and compatible with conjugation. Choose all
identifications with the *same supplied model* for $S$; their differences
are automorphisms, as required in F5.

If $b$ commutes with $a$ and its image centralizes a selected component
of $X_a$, then

$$ n(b)>0,\qquad W(b)=W(a). \tag{T2} $$

For $b\ne a$ pass through $H_a\cap H_b$. The indicated component of
$X_a$ is an actual component of $C_{X_a}(b)$ by intersection and has
trivial odd core. Its image modulo the local odd core is isomorphic
to it. In $C_{X_b}(a)$ the corresponding canonical lift lies on one
orbit of components by [LocalTransfer §§1–3](../../HighRank/outer/LocalTransfer.md).
The inequality $m\le |J|$ on a supporting simple coordinate is equality
by maximality. Thus the full simple coordinate occurs, proving its
isomorphism to $S$. In a singleton the entire component is fixed.
In a pair one gets the full diagonal image of a central surjection from
either member. Its kernel may be nontrivial. These are also the
conclusions of [Universal §§1–2](../../HighRank/lifting/Universal.md).
Every group just used in either fixed group has 2-power center and
trivial odd kernel on passing to the common odd-core quotient.

Choose a pure sign system in the component at $a$. The quaternion
commutator is respected by all central surjections, so in the other
quotient the same system is either pure or the product of two matched
systems. Lift the common system in $H_a\cap H_b$ through its odd
kernel. In a pair one can extend the lifted system to the pure pair
by Sylow extension in the preimage of the two pure groups in $H_b$.
The subgroup of rank $l$ now belongs to both frames. By C1 and F4
they give the same value, proving (T2).

## T3. The proper normalizer

Assume $W=W(t)\ne1$ and put

$$ N=N_G(W)<G,\qquad Q=O(N),\qquad Y=N/Q. $$

The inequality uses simplicity since $W$ is odd. An involution $u$
is good if $n(u)>0$ and $W(u)=W$. Then $H_u\le N$ and

$$ X_u\cong C_Y(\bar u)/O(C_Y(\bar u)). \tag{T3} $$

Bars denote images in $Y$. This follows by odd lifting through $Q$.
Goodness is invariant under $N$ and independent of the involution lift
through $Q$ by Sylow conjugacy. In particular the simple coordinates
of $Y$ have proper-section witnesses from the full preimages inside $N$.

We use two consequences of the earlier normalizer arguments, with
their hypotheses checked here. Write $\mathcal L$ for all components of
$Y$ over $S$, and $D_0$ for the product of all its other components.

**First consequence.** If $n(t)\ge2$, then $|\mathcal L|\ge2$ and

$$
 \bar u\in D_0\ \text{or}\ \bar u\in L\text{ for some }L\in\mathcal L
       \quad\Longrightarrow\quad u\text{ is good}
       \qquad(u\in N,\ |u|=2).
 \tag{T4}
$$

Here is the support argument of
[MarkedPairs §4](../../HighRank/lifting/MarkedPairs.md#4-components-in-the-normalizer).
At (T3) over $t$ each selected lift in $C_Y(\bar t)$ occupies a
single component or an interchanged pair. A pair receives at most
one. If the entire list occupied a singleton $L$ then the fixed group
of $\bar t$ on $J=L/Z(L)$ modulo its odd core would have at least
two components over $S$. Apply [MarkedHosts §§2–5](../../HighRank/lifting/MarkedHosts.md).
The source dimensions are precisely its table. Alternating and
exceptional hosts are excluded there by sectional ranks, with the
equality in the rank-16 estimate treated by quaternion commutators.
The even classical fixed groups do not supply two factors. In a split
odd classical host the two large eigenspace groups supply them and
a quaternion sign in one leaves a nonzero fixed space on that block.
The special group on that space plus the other full block has simple
order greater than $m$ by proper containment. A literal host is
excluded by $v_p(|S|)\ge25$ and N1.1. Only this large-host test uses
a sign of [MarkedClassical §2](../../HighRank/lifting/MarkedClassical.md)
in place of one from our frame. This is permissible: lift it through
the central cover by its commutator, through the odd kernel by Sylow
lifting, and through $Q$ inside $H_t$. The lifted involution $u$
centralizes a *different* selected component in $X_t$, so (T2) makes
it good. Its action on $J$ is the indicated one up to odd conjugacy.
LocalTransfer and (T3) now contradict the maximum.

Thus each occupied $L$ admits a different selected lift with trivial
projection there. A sign from that other lift gives a good involution
centralizing $L$ in $Y$, by (T2). Equation (T3) gives $|L/Z(L)|\le m$;
the opposite inequality follows from the received lift. Equality
forces full supports, pairwise disjoint, over $S$. In particular
$|\mathcal L|\ge2$. To obtain (T4) in $D_0$ or in an unused member
of $\mathcal L$, take a good sign $v$ on one original support and
use another original support surviving intact in $X_v$. A lift of
$\bar u$ commuting with $v$ centralizes this survivor there, so use
(T2). For a singleton original support the same proof starts at $t$.
For a member of an interchanged pair start with $v$ from a different
support, then use the other member of the pair in $X_v$. The commuting
lifts exist by odd lifting in $N$, and goodness is unchanged when
adjusting them.

**Second consequence.** If $|\mathcal L|\ge2$ and (T4) holds, then
$H_b\le N$ for every involution $b$ of $N$. We give the details,
in particular the change to the paired-sign comparison.

## T4. Recovery and a pair of exchanged components

Set $K_b=C_N(b)$ and $Z=X_b$. If $\bar b$ preserves the members of
$\mathcal L$ individually, choose two of them. On each use the fixed
block in [MarkedClassical §3](../../HighRank/lifting/MarkedClassical.md).
Its dimension and parameter meet the corresponding row of
[TwinSections §1](../../HighRank/lifting/TwinSections.md). This follows
from the split block of dimension at least half, a form on the entire
space, the quadratic parameter change with half dimension, or field
descent on the entire space. At the smallest parameter three the lower
bounds are $9,10,17$, including a descent from nine or a graph-fixed
form. Each fixed block has the two-sign mark of MarkedClassical.
LocalTransfer and the odd map onto $C_Y(\bar b)$ give distinct
canonical lifts $T_i$ in $K_b$ over these labels. Their images lie
in individual members of $\mathcal L$, so all their involutions are
good.

We recall the recovery check of
[MarkedPairs §5](../../HighRank/lifting/MarkedPairs.md#5-recovering-the-layer-at-a-new-involution)
and [MarkedRecovery §§2–4](../../HighRank/lifting/MarkedRecovery.md).
For a marked four $F$ in one $T_i$, all $H_f$ for $f\in F^\#$
lie in $N$. Thus $U_b\le K_b$ by four generation, and in $Z$ all three
$C_Z(f)$ are contained in $Z_1=K_b/U_b$ by odd lifting. The mark
witnesses in $C_{K_b}(F)=C_{H_b}(F)$ put $F$ in $E(Z)$ by LocalTransfer.
This gives $O_2(Z)\le Z_1$. If a component of $Z$ is missing from
$Z_1$, this four acts faithfully on its simple quotient $J$, with
both generator witnesses projecting into canonical lifts in $C_J(F)$.
For alternating and indexed Lie hosts the generation or exclusion
in [MarkedPairs §7](../../HighRank/lifting/MarkedPairs.md#7-scope-of-the-centralizer-generation-test)
applies to precisely these inner actions. In particular the
$\operatorname{PSp}_4(3)$ exception has soluble inner involution
centralizers. For a presentation host each $T_i$ projects into $E(Z)$,
since it is normally generated by a mark sign and each such sign is
there. Each projection to $J$ is nontrivial, as otherwise a fixed
centralizer would contain the missing component. The kernel argument
of MarkedRecovery §2 gives a section in $J$ equal to the product
of the two simple quotients: a kernel projecting onto one quotient
would contain that entire $T_i$ by commutation, normality of $T_i$ in
the generated product and odd solvability. The product valuations are
at least 36 at three and 18 at $p\ge5$, contradicting N1.
Thus $O_2(Z)E(Z)\le Z_1$ and
[FourGeneration §2](../../HighRank/outer/FourGeneration.md)
gives identical odd cores and identical actual canonical lifts in
$K_b,H_b$.

For $h\in H_b$, the transported lift $T_i^h$ is therefore a canonical
lift of $K_b$. Its image in $Y$ lies in a singleton or a pair swapped
by $\bar b$, hence in a member of $\mathcal L$ or in $D_0$. By (T4)
for any involution $f\in T_i$ we have $W^h=W(f^h)=W$.
This proves $H_b\le N$ for this case.

Suppose instead that $\bar b$ interchanges two members $L_1,L_2$.
Their full diagonal has a canonical lift $T$ in $K_b$. Its involutions
preserve every member of $\mathcal L$, so the case just proved gives
$H_f\le N$ for each of them. The recovery argument applies with the
two-sign mark in $S$ itself and the single $S$ in the presentation
test ($v_p(|S|)\ge25$). Consequently $T$ is selected in $H_b$
and $W(b)$ is defined.

Choose a pure rank-$l$ system in $L_1$ with its mates in $L_2$ under
$\bar b$. Lift the diagonal products in $T$ and then the entire pair
of systems simultaneously through $Q$ by Sylow extension, preserving
that diagonal subgroup. Write $\Gamma_i$ for the two pure subgroups
and $\Delta$ for the diagonal. The rank-$l$ group $\Delta$ determines
$W(b)$ by (F2) and commutator compatibility. Every pure involution
$p\in\Gamma_i$ is good by (T4). For each such $p$ the other pure group
gives its frame in $X_p$ by (T3). Therefore each $c=x_1x_2\in\Delta^\#$
belongs to the frame at $x_1$ on $\Gamma_2$, so $C_W(c)\le U_c$.
Applying C2 on $\Delta$ gives $W\le W(b)$.

Conversely $\Gamma_1$ normalizes $W(b)$ since it centralizes $\Delta$,
which determines that group by C1. Fix $p\in\Gamma_1^\#$. In (T3)
at $p$ the pure system in $L_2$ occurs on an actual selected component.
The system in $L_1$ occurs on the special groups of the two eigenspaces
of its sign $p$. All needed sign blocks here have perfect witnesses:
this is M or M5, using a four-space in A,C and an eight-space in O
at three. The same subnormality as F2 applies before the quotient.
Thus $\Delta$ lies in the layer of $X_p$, and its nontrivial simple
coordinates are all odd classical of those explicitly known blocks.
On a projective-line coordinate the signs of a single plane or split
four-space on its own block are scalar, so no faithful rank-$k$ action
there can occur. All other coordinates satisfy the four-intersection
test. Apply C3 to every hyperplane of $\Delta$ and then C2 to obtain
$C_{W(b)}(p)\le U_p$. Applying C2 on $\Gamma_1$ in the frame of any
good involution of $\Gamma_2$ gives $W(b)\le W$. This proves $b$ good
and $H_b\le N$ also for this case.

Now (T4) is impossible: connectedness puts every involution in $N$
starting from $t$, contradicting simplicity by normal generation.
This proves T1 at multiplicity at least two, using (F1) at the end.

## T5. Enlarged projected centralizer

Still assuming $W\ne1$, each good involution has exactly one occurrence
over $S$ by T3–T4. Suppose $r_2(C_{X_t}(M))\ge2$. Choose a four
$B=\langle t,b\rangle$ in $H_t$ centralizing $M$ modulo $U_t$,
possible by centrality of $tU_t$ and Sylow lifting. Its three involutions
are good by (T2).

We apply the support arguments of
[SingleSign §§2–3](../../HighRank/outer/SingleSign.md) with (T2)–(T4).
An interchanged pair under $\bar t$ is impossible: $B$ centralizes
its full diagonal since it centralizes the component and that diagonal
has no odd core. One of $b,tb$ fixes both factors individually, then
centralizes both by full projection and perfectness, giving two
selected components at a good involution.

In a singleton host $L$, on $J=L/Z(L)$ of order greater than $m$,
$B$ would have to act faithfully by (T3). Its second involution
centralizes the component over $S$ in the first involution's fixed
group modulo odd core by equivariance of LocalTransfer. The test
[SingleHosts §§1–5](../../HighRank/outer/SingleHosts.md) rules this
out. Its mark condition concerns a triple *inside $S$*, available in
the T1 dimensions without an ambient balance test. The fixed lift
is quasisimple on every alternating or Lie host by MarkedAction,
and the four would force this same actual component to be normal in
each of its three fixed groups by the order comparisons. For classical
hosts this contradicts fixed-group generation. For an exceptional
host the sectional defining-prime rank forces the same characteristic,
and the common component supplies the nonidentity invariant
$p$-subgroup for the parabolic generation of SingleHosts §4.
A literal host is excluded by the full $S$ valuation, without a bound
on the size of a proper subgroup of $G$ beyond its catalogue witness.
This checks all inputs of that test and yields $|J|=m$.

Hence $L$ is an actual component over $S$ in $Y$, centralized by
$\bar B$. All involutions of $R=\pi^{-1}(C_Y(L))$ in $N$ are good:
use (T2) starting at $t$, pass to a central involution of a Sylow
subgroup through it, then to all its involutions and use conjugation
in $R$. If $L$ has two distinct $Y$-conjugates this gives (T4) using
a conjugate unaffected by the indicated involution. T4 then contradicts
connectedness as before. Thus $L$ is normal in $Y$.

## T6. A projected crossing without strong closure

Take the points to be the conjugates $W_i$ of $W$ with stabilizers
$N_i$ and carry $Y,L,R$ equivariantly to $Y_i,L_i,R_i$.
They are well defined by normality of $L$ in $Y$. Every involution of
$R_i$ has value $W_i$, so $R_i\cap R_j$ has odd order at distinct
points. The ranks of the $R_i$ are at least two. Each $L_i$ has
a noncentral involution by F2.

Now [ProjectedFour §§1–3](../../HighRank/outer/ProjectedFour.md)
supplies a four $F\le R_i\cap N_j$ with $i\ne j$. Here we give
a shorter ending for the only place where a strong-closure theorem
might be used. In the absence of a crossing, §§1–2 there exclude
commuting involutions attached to distinct points, using isolation
on the indicated central quotients. Then §3 gives odd products
across points and fusion control by $N_i$ on a Sylow subgroup
$P\le N_i$ of $G$. Its proof for $V_i=\Omega_1 Z(L_i)=1$ is direct.

If $V_i\ne1$, the inverse image of $V_i$ intersects $P$ in a subgroup
mapping isomorphically onto $V_i$ by normality and the odd kernel.
All its involutions are attached to $i$. They are conjugate in $G$:
each is conjugate to an involution attached to any fixed other point
by the odd product. Thus fusion control makes $N_i$ transitive on
$V_i^\#$. Every odd-order automorphism of $L_i$ fixes $V_i$
pointwise by [Separation §2](../../HighRank/outer/Separation.md#2-central-involutions-and-the-field-action).
The dimensions exclude the split eight-space. This cited calculation
uses central 2-transfer on the cover, an odd field change fixing
a full Sylow subgroup and the odd part of the determinant quotient.
It needs no classification of strongly closed subgroups.
Hence the transitive permutation group is a 2-group, forcing
$|V_i|=2$. Its unique lift $z$ in $P$ now has no distinct conjugate
in $P$ by fusion control. In particular $z\in Z(P)$, and any commuting
conjugate can be moved into $P$ inside $C_G(z)$ by Sylow conjugacy.
This violates [III.1, isolated-involution theorem](../../RankTwo/01-isolation.tex#L795).
The claimed four follows.

Write $K_j$ for the canonical lift of $L_j$ in $N_j$.
It is normal in $N_j$. For $f\in F^\#$, $C_{K_j}(f)\le N_i$ since
$H_f\le N_i$. These fixed groups generate $K_j$: modulo the odd
kernel apply [FixedGeneration §1](../../HighRank/outer/FixedGeneration.md)
on $L_j$ and lift fixed elements by odd fibers, then use coprime
four generation on the kernel. Consequently $K_j\le N_i$ and
$[K_j,F]\le K_j\cap R_i\triangleleft K_j$. The action on $L_j$ is
faithful by odd intersection. This normal subgroup has full projection
onto $L_j$, since central displacements on a perfect group vanish.
Hence $K_j\le R_i$ by odd solvability and perfectness. All its
involutions have value $W_i$, so $N_j\le N_i$ and equality follows
by conjugacy. In the common quotient $Y$ the two components $L_i,L_j$
are distinct and commute. Thus also $K_i\le R_j$.

Lift two pure sign systems $\Gamma_i,\Gamma_j$ on these components
simultaneously through the common odd kernel. The pure signs belong
to $K_i,K_j$ respectively by odd index. For each $p\in\Gamma_i^\#$
we have $W(p)=W_j$, and $\Gamma_j$ gives its frame by (T3) applied
at that point. The same holds with the two subscripts exchanged.
In particular $W_j$ is generated by the values on the hyperplanes
of $\Gamma_j$. For $c\in\Gamma_j^\#$ it follows already that
$C_{W_j}(c)\le U_c$ from the frame of $p$. To compare across the
points fix $c\in\Gamma_i^\#$ instead. The frame of **this** $c$
also gives $W_j$, so $C_{W_j}(c)\le U_c$ and $c$ normalizes $W_j$.
By C2 with $\Gamma_i$ determining $W_i$, we have $W_j\le W_i$.
Reversing gives equality, impossible. This proves $W(t)=1$, hence
(T1) by F6.

## T7. Output and arithmetic

The terminal derived group $K$ maps onto $M$ and has kernel
$K\cap U_t=O(K)$, central by (T1). Its preimage of $Z(M)$ is
central since its displacement on the perfect $K$ is central and
homomorphic. Thus the composite $K\to M\to M/Z(M)$ induces an
isomorphism $K/Z(K)\to M/Z(M)$. Composing with the supplied indexed
model map transports the witness, including the field and form
data of the chosen classical index. Subnormality follows by the full
preimage chain and the characteristic terminal derived subgroup.
No ambient identification has been claimed.

All loop bounds of C4 and F7 apply. In a table of order $g$ all
the point sets used are orbits of size at most $g$, and the paths
of commuting involutions need no repeated vertex. Maxima and
multiplicities use all involutions and all subgroup masks in their
odd-core quotients, comparing actual orders and isomorphism via
finite bijection tables. Proper-section tests on $J$ use upper terms
inside $H_c$ or $N$ as specified, pulling back through the odd
kernel and any central projection. The occurrence of
$J^*\le\operatorname{Aut}(J)$ in C3 invokes the internal balance
test **on the witness for $J$**. It does not use $K_C(G)$ on
$J^*$, nor any soundness assertion about classification.
