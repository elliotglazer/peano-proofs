# A single selected component in a larger simple host

## 1. Precise test

Let $S$ be simple in the ranges of
[MarkedClassical §1](../lifting/MarkedClassical.md).
Use $m=|S|$, and write $p$ for its odd defining prime.
Let $J$ be a larger simple group from the proper-section
catalogue. Let $V=\langle v,z\rangle$ be a four of
automorphisms of $J$. Suppose $C_J(v)/O(C_J(v))$ has
a component over $S$ centralized there by $z$.

Then at some $u\in V^\#$ the quotient
$C_J(u)/O(C_J(u))$ has a component of simple order
greater than $m$ or at least two components over $S$.
This is the slightly weakened larger host test of
[SingleSign §1](SingleSign.md). We prove it for all
alternating and Lie rows. Section 5 records the numerical
premises sufficient on the literal presentation rows.

## 2. A marked section in a fixed group

Suppose $C_J(u)/O(C_J(u))$ has a component over $S$,
where $u$ has order dividing two. Take a marked triple
of $S$ there. The quaternion construction of
[MarkedPairs §2](../lifting/MarkedPairs.md) lifts the
signs to an elementary triple in the component.
Lift it simultaneously to a triple $A$ in $C_J(u)$
through its odd core. Thus every chosen sign $e$ belongs
to a canonical lift in $C_{C_J(u)}(A)$. Indeed in the
quotient the witnesses are subnormal in the fixed group
by intersection of subnormal chains. Their preimages
through the odd kernel give the same components modulo
the odd core by fixed lifting and the terminal derived
groups contain the signs by odd index. This argument
does not require $C_J(u)$ already to have quasisimple
canonical lifts.

Take $T=\langle A,u\rangle\le\operatorname{Aut}(J)$,
using inner actions on $J$ for $A$. Thus the hypothesis
(2) of [MarkedAction](MarkedAction.md) holds for $J,T$.
As $5\mid |S|$, that note gives two consequences.

* The alternating and even-characteristic hosts are
  impossible.
* In every odd Lie host the canonical lift over $S$ in
  $C_J(u)$ is quasisimple.

These conclusions apply for **every** occurrence over $S$
at a member of $V$. No comparison of the field or natural
dimension with an unidentified fixed subgroup has been
made.

## 3. A common actual component

Assume that the conclusion of §1 fails. In an odd Lie
host let $M$ be the actual component from §2 at $v$.
The action of $z$ preserves $M$ by canonicity and is
trivial on it. Indeed it is trivial modulo the central
odd kernel $O(M)$, so displacement vanishes by perfectness.
Thus $M\le C_J(V)$ and $M$ is a component of $C_J(V)$
by subnormality. Its image modulo the odd core is still
quasisimple over $S$.

Take $u\in V^\#$ and write $H=C_J(u)$, $X=H/O(H)$.
The image of $M$ in $X$ is the canonical lift of a
component modulo the odd core of $C_X(V)$, since
$C_J(V)$ surjects onto this fixed group with odd kernel.
Apply [LocalTransfer §§1–3](LocalTransfer.md) in $X$.
The supporting components all have simple order at
least $m$, hence equal to $m$ by assumption. Equality
in the order comparison gives the full diagonal on the
support, all the supporting components over $S$. By
assumption there is only one. Thus $M$ maps onto this
unique component of $X$. We check normality before
identifying the lifts.

In detail, let $D$ be the canonical lift in $H$ of
this component of $X$. By §2, $D$ is an actual component
of $H$. Consequently it centralizes $O(H)$, and
$D O(H)$ is the full preimage of that component.
This puts the perfect $M$ in $D$ by odd solvability.
Now $D=M O(D)$ and $O(D)$ is central, so $M=D$ by
perfectness of $D$. This proves
$$
                         C_J(u)\le N_J(M)
                              \qquad(u\in V^\#),               \tag{1}
$$
because the unique component over $S$ in the quotient
is normal and its canonical lift is characteristic
under its stabilizer. Also $M$ is proper, since otherwise
its simple quotient would have order $|J|>m$.

In a classical host [FixedGeneration](FixedGeneration.md)
contradicts (1). To check its small exceptions, a projective
line has soluble centralizer at an inner involution and is
already excluded by the marks. The group
$\operatorname{PSp}_4(3)$ has sectional 2-rank at most
six by its degree-four action up to center and
[MarkedHosts §2](../lifting/MarkedHosts.md), whereas
$\rho_2(S)\ge8$. Here the matrix estimate applies to
sections and so is valid through the scalar kernel.
This leaves exceptional hosts.

## 4. A common defining-prime element suffices

A section $S$ forces the characteristic of the exceptional
host to be $p$, since $\rho_p(S)\ge15$ by MarkedHosts §2
and $\rho_p(J)\le13$ otherwise by
[SmallFields §2](SmallFields.md). The odd half row has
no factor five. A diagram reversal in $F_4$ or $G_2$ is
impossible by [AlternatingTest §3](AlternatingTest.md)
since the only remaining case would have no factor five.
Thus we have an ordinary row in characteristic $p$ and
a four whose opposed-pair stabilizing parts preserve
absolute root directions up to a diagram permutation.

We show more generally in these circumstances that if
$V$ normalizes any nontrivial $p$-subgroup of $J$ then
$$
               J=\left\langle x\in C_J(u):
                       u\in V^\#,\ |x|\text{ a power of }p
                                               \right\rangle . \tag{2}
$$
Apply this to a subgroup of order $p$ in $M\le C_J(V)$,
contradicting (1).

Here are details of the parabolic argument for (2), to
account also for field and diagram actions of $V$. Use
the rational root coordinates and the ordinary fixed
cells of [FixedCells](FixedCells.md). Let $\gamma$ be
the original diagram permutation of the defining map.
Use $U$ for the full positive fixed unipotent group and
$B$ for its product with the finite torus in $J$. Choose
a conjugate $P$ of the given $p$-subgroup inside $U$,
conjugating the four as well. Among all such choices take
a dominant vector $\lambda$ of least norm satisfying
$$
     \gamma\lambda=\lambda,\qquad
     (\beta,\lambda)\ge1
     \quad\text{on the positive support of }P .               \tag{3}
$$
Here every coordinate occurring in any member is used.
Existence and the rational bound are exactly the active
equalities argument of [Radical §1](Radical.md). The
argument is unchanged at the prime $p$, since only the
triangular degree rules and the fact that the scalar
kernel is prime to $p$ enter it.

For an element of the four write the action on $J$
as an opposed-pair preserving operation $\alpha$ followed
by conjugation $x\mapsto b n_w b' x (b n_w b')^{-1}$,
with $b,b'\in B$, $w\in W^\gamma$. By
[OddCoordinates §2](OddCoordinates.md), $\alpha$ preserves
each signed simple orbit block up to a diagram permutation
$\delta$ commuting with $\gamma$. In a folded row take
$\delta=1$ on the invariant real space, since a cyclic
permutation of a folded orbit does not change the pairings.
In a split row take the displayed diagram action. In
either case $\alpha(P)$ has support of pairing at least
one with $\delta\lambda$. Indeed torus and parameter
field operations preserve which orbit parameters vanish,
and the diagram permutation acts on the root list.
The same inequality holds after conjugation by $b'$.

For every root $\beta$ in this last support, $w\beta$ is
positive and $(w\beta,\lambda)\ge1$. This follows by
transport through $n_w$ and the normalization of $P$,
exactly as in Radical §1. More explicitly the transported
group is in $b^{-1}P b$, so the inversion-root coordinates
are zero by triangular uniqueness. The degree inequalities
do not depend on collection order. Hence the mean
$$
                       \mu=(\delta\lambda+w^{-1}\lambda)/2
$$
has the required inequalities on this support and is
$\gamma$-fixed. To compare with the minimum over **inner**
conjugates, apply $\alpha^{-1}$ first. The subgroup becomes
an inner conjugate of $P$, still in $U$, with inequalities
for $\delta^{-1}\mu$. As in Radical §1 one can now move
this mean by a fixed Weyl element to the dominant chamber.
All supported directions stay positive by their strict
pairings. By strict norm decrease unless the summands agree,
$w\delta\lambda=\lambda$. Since $\delta\lambda$ and
$\lambda$ are dominant, $\delta\lambda=\lambda=w\lambda$
by the chamber calculation of
[ToralGeneration §4](ToralGeneration.md).

Let $I$ be the proper set of simples with zero pairing
in (3). Write $U_\pm$ for the fixed groups of roots of
strictly positive and strictly negative pairing and $L$
for the fixed Levi on the zero roots and the torus. Each
of the opposed-pair parts $\alpha$ preserves all three
groups. The inner correcting elements just found lie
in $U_+ L$ by the zero-node descent and triangular
decomposition of Radical §2. Thus the four preserves $U_+$
and permutes the conjugates of $U_-$ under $U_+$. Their
number is odd, so one is fixed. Replacing the four by
a conjugate under $U_+$ we may assume it preserves both.
Each $U_\pm$ is generated by the fixed groups of the
three involutions by coprime generation. The two groups
generate $J$ by ToralGeneration §4, using the triangular
splitting and simplicity, proving (2).

## 5. Presentation rows and bounds

The necessary divisibility $m\mid |J|$ already excludes
the rows in the unconditional part of
[MarkedHosts §5](../lifting/MarkedHosts.md). In detail,
a single section $S$ has defining-prime valuation at
least $25$ by the displayed orders there, exceeding all
proved relevant odd valuations on rows $0$–$14$, $18$,
$21$, $22$. The binary matrices of degrees at most $248$
at $15,16,17,23$ are excluded by the single projective
line section there of required degree at least $312$.
At $19,20,24,25$ it suffices to have the order multiples
of [Orders §2](../projective/45-orders.md), since even
the largest odd valuation in those multiples is $20$.
The assertion about the Lie and alternating rows uses
none of these order premises.

The fixed table bounds of MarkedAction and the rank
estimates are unchanged. The minimization uses at most
eight rational coordinates, the absolute positive root
list of at most 120 directions and at most $|J|$ inner
conjugating elements. The choices of opposed pairs and
of a stable opposite subgroup are made in finite orbits.
The correction by $\alpha^{-1}$ in §4 avoids enlarging
the minimization to unspecified automorphism extensions.
