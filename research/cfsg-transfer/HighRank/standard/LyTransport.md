# Extending local isomorphisms in the commuting graph

## 1. Aim

Use [LyGeometry](LyGeometry.md), abbreviated LG,
and compare two groups under its hypotheses. Primes
on the right-hand side of an isomorphism designate
the second group. A local isomorphism at a point
$A$ is an isomorphism
$$
                     \phi:N_A\longrightarrow N'_{A'} .
$$
It carries $A$ onto $A'$ since these are the normal
three-cores. By (2)–(3) of LG every two isomorphisms
with the same source and target differ by an inner
automorphism. The set of neighbors is intrinsic, since
in $C_A/A$ the two types at three have different
centralizer orders, and we will specify the line in
each fiber explicitly.

We prove the following.

* A local isomorphism exists between any two prescribed
  points of the two groups.
* For adjacent $A,B$, put $B'=\phi(B)$. There is a
  unique local isomorphism $\phi_B:N_B\to N'_{B'}$
  agreeing with $\phi$ on $N_{A,B}$. The passage is
  reversible. On a triangle the two paths from one
  vertex to another give the same result.
* Each $\phi$ defines a bijection $F_\phi$ on the full
  point sets by using paths of length at most two.
  On transport across $AB$ we have
  $F_\phi(X)=F_{\phi_B}(X)$ whenever $X$ is an end of
  $AB$ or adjacent to either end.

The last assertion for **all** $X$ is proved in
[LyTriangles](LyTriangles.md). It suffices there to
propagate equality around triangles. We will use
element coordinates upstairs even though the finite
triangle calculation works just on $\widehat M_A$.

## 2. The two alternating forms

Fix $A,B$ and keep $P=AB$, $Q$, $T=Q/P$ and $L=2.A_5$
of LG (4). On the four-space $T$ over $\mathbf F_3$
the group $L$ is irreducible. Indeed $t$ acts as minus
one, so the action of the perfect double cover is
faithful, and a five has irreducible minimal polynomial
of degree four. Its commuting ring is therefore a
subfield of $\mathbf F_{81}$, the centralizer algebra
of this five. If the whole field centralized $L$ then
$L$ itself would act by field scalars, which is impossible.
There are at least two independent elements in the
commuting ring, since the two independent commutator
forms give two isomorphisms with the dual.
Consequently
$$
                      \operatorname{End}_L(T)=\mathbf F_9 .
                                                                  \tag{1}
$$
The space of invariant bilinear forms has dimension
two over $\mathbf F_3$, and all are alternating.

For a chosen invariant nondegenerate form $\beta$,
every element $u$ of (1) is self-adjoint, since
$\beta(ux,y)$ is alternating. Hence an invertible
element of (1) preserving $\beta$ satisfies $u^2=1$,
so it is $1$ or $-1$.

Choose coordinates on $P$ by the two generators.
A permutation inverting $b$ while fixing $a$,
corrected for parity on the five spare letters,
has a lift normalizing $Q$ and $L$. Its action on
the two forms is positive on the $A$-coordinate
and negative on the $B$-coordinate. Thus these two
lines of forms are separately determined by this
action. This observation removes the possibility
of altering one form by a multiple of the other
when identifying triple covers.

We recall a useful coordinate detail. For a group
such as $Q$ of exponent three with $Q'\le Z(Q)$,
there is an elementary abelian addition
$$
               x+y=xy[x,y]^{-1/2},\qquad [x,y]=x^{-1}y^{-1}xy .
$$
Half denotes division by two in the central elementary
group. The class-two commutator rules give associativity
and commutativity directly by expanding, and scalar
multiplication is powering. The product is recovered
by adding half the commutator. Thus $Q=P\oplus T$
as a vector space, with the second summand the
$t$-negative space. This is a canonical choice once
$t$ is fixed. Every automorphism fixing the action of
$t$ preserves the choice. The same holds modulo $A$.

## 3. Lifting the identification of the smaller group

Choose an isomorphism $M_A\to M'_{A'}$ by McLShort.
Choose $t\in C_A$ and $t'$ the unique involution
over the image of $tA$. The induced isomorphism of
the smaller involution centralizers is the lift of
a bijection of their eight letters. Indeed all
automorphisms downstairs come from permutations,
and a central displacement on the perfect preimage
is trivial. The lift of any relabeling exists by the
common-triple presentation of [Covers §2](Covers.md).
Choose the spare single triples $b,c$ on disjoint
three-sets of these eight letters, and their counterparts
by this bijection. Within $C_A$ these lie in the
perfect factor of
$$
                    C_{C_A}(t)=A\times 2.A_8 .
$$

The given isomorphism identifies $Q/A$ with $Q'/A'$,
where in this paragraph $Q'$ denotes the corresponding
group in the second ambient group, not a derived group.
In fact these quotients are the odd cores at the
smaller single lines by D11 §4. Their centers are the
$B$-lines. We have also identified the spare $2.A_5$
acting on them, and the inverter of $b$ fixing $a$
used in §2. It can be chosen in the smaller $2.A_8$
by using a spare transposition. Therefore the isomorphism
on $T$ identifies the $B$-coordinates of the commutator
forms, with the generator of $B$ mapped as specified.
By the two eigenlines of §2 it identifies the
$A$-coordinates up to a nonzero scalar. Choose the map
$A\to A'$ accordingly. The additive description then
lifts the given map to an isomorphism between the two
groups $Q$ upstairs, preserving both marked lines
and their $t$-negative spaces.

By D11 §5 a Sylow three-group of $C_A$ is
$Q\rtimes\langle c\rangle$. The action of $c$ on
$Q$ commutes with $t$, is trivial on $P$ and is
already specified on $T$ in the smaller quotient.
Consequently the lift extends to the Sylow group,
still over the originally chosen smaller isomorphism.

For completeness, here is the central-kernel transfer
used to pass to $C_A$. Form the fiber product of
the two $C$-groups over their identified quotient
$M_A$ and divide by the diagonal graph of the
chosen map of three-lines. The resulting group
is a central extension of $M_A$ by a line $J$
of order three. The isomorphism on the Sylow
preimages just obtained splits this extension on
a Sylow three-group. Compose transfer to that
preimage with the projection onto $J$ given by
the splitting. On $J$ this homomorphism is powering
by the index, prime to three, since $J$ is central.
Thus its kernel splits the whole extension. Taking
the inverse image of the complement in the original
fiber product gives the graph of an isomorphism
$C_A\to C'_{A'}$ over the given map. Indeed it
meets the product of the two central lines exactly
in the specified diagonal and projects onto both
factors. Such a lift is unique by perfectness.

The original isomorphism on $M_A$ identifies the
two full automorphism groups by (2) of LG. Choose
an inverting involution $d$ of $A$ in $N_A$ and
lift its image in $\widehat M'_{A'}$ to an involution
$d'$ by the odd kernel. Its action on $C'_{A'}$
agrees with the transported action of $d$. They
already agree modulo the center and the displacement
is a homomorphism from the perfect group to that
center. We obtain the desired isomorphism of the
normalizers by adjoining $d\mapsto d'$.

This construction also explains the assertion about
the line over a smaller single. For a neighbor $B$ of
$A$, in suitable letters $B$ is contained in the
terminal derived group of $C_{C_A}(t)$ for some $t$
as above. Conversely the smaller single in this
factor lifts to the point on the corresponding
triple of the eleven letters. Thus every local
isomorphism carries neighbors to neighbors. The
same argument applies to the five-cycles in this
factor. All single five-lines centralizing $A$
are conjugate to these by LG §5.

## 4. A local isomorphism on an edge

It is useful first to identify precisely the letter
information at $t$ under any local isomorphism $\phi$
with $t'=\phi(t)$ for $t\in C_A$ an involution.
In
$$
 C_{N_A}(t)/\langle t\rangle=(S_3\times S_8)\cap A_{11}
$$
it acts by one letter bijection between the two sets
of eleven letters. Indeed the $S_3$ projection is
the quotient by the perfect factor $2.A_8$ of
$C_{C_A}(t)$. The $S_8$ projection is the quotient
by $A\langle t\rangle$. Both bijections on the
coordinates come from ordinary permutations, by
the alternating automorphism calculation for $A_8$
and its trivial centralizer in $S_8$, and by the
action on transpositions in $S_3$. The two projections
determine the permutation. This assertion concerns
the letter action. No choice of sign on an individual
lift is needed.

For $B\in\Lambda(A)$ with $B'=\phi(B)$,
the isomorphism identifies $D=N_{A,B}$ and
$D'=N'_{A',B'}$. In fact $D$ is the stabilizer of
the subgroup $B$ inside $N_A$. Take $t\in C_{A,B}$
as in LG (4), and take in $H_t=C_G(t)$ an element
$q$ interchanging $A,B$. Use a lift $q'$ of its
corresponding permutation at $t'$. We claim that
one of the two choices of $q'$ satisfies
$$
       \phi(qv q^{-1})=q'\phi(v)(q')^{-1}\qquad(v\in D).       \tag{2}
$$

Both actions on $D'$ normalize the corresponding
$Q$ by (4) of LG and fix $t'$. Their actions on the
two central lines, and on the letter permutations
from $C_{D'}(t')$, agree. They agree on the spare
$L$ as well, since it is perfect and the possible
difference there is central. Thus the discrepancy
on $T$ centralizes $L$ and preserves both alternating
forms. By (1) it is a sign. Changing the lift $q'$
by $t'$ switches that sign, so make it positive.
The actions now coincide on the corresponding $Q$,
including its negative summand, by the coordinates
in §2. On $C_{D'}(t')$ each remaining discrepancy
is at most multiplication by $t'$, and this too
vanishes since the two images of each element act
identically on $Q$, whereas $t'$ acts negatively on
$T$. Finally use (5) of LG to obtain (2).

Writing $c_q$ for conjugation on the left, define
$$
               \phi_B=c_{q'}\,\phi\, c_{q}^{-1}
                         : N_B\longrightarrow N'_{B'} .
$$
By (2) it agrees with $\phi$ on $D$. For uniqueness
it suffices by (3) of LG to show $C_{N_B}(D)=1$.
An element there centralizes $A,B$ so belongs to
$Q\rtimes L$. To centralize $Q$ it must belong
to $P$, since $L$ acts faithfully on $T$ and
$Z(Q)=P$. The independent inversions in $D$ then
force the identity. This proves existence and
uniqueness of transport across one edge, and its
reversibility. It also gives equivariance under
conjugation in either group, since agreement on the
intersection of the stabilizers is intrinsic.

## 5. Triangles

If $A,B,C$ form a triangle, each of its three points
belongs as a subgroup to $N_A\cap N_B\cap N_C$.
All transports around the triangle agree on this
intersection, and all point images in the triangle
are therefore fixed at the first step.
The resulting automorphism of $N_A$ is inner by
LG (3), and the triple stabilizer has trivial
centralizer in $N_A$. To check the latter statement
use the representatives on disjoint triples from
LG §3. An element centralizing the triple stabilizer
centralizes $t$ and all three triples. On the letters
this leaves just their three cyclic groups, since
a transposition on the two spare letters alone is
odd. Upstairs the possible group is
$\langle a,b,c,t\rangle$. Independent inversions,
each corrected on the two spare letters, remove
the three odd coordinates. Finally $t$ does not
centralize $C_Q(c)$, which contains elements over
a nonzero plane of $Q/P$ by D11 §6. This subgroup
centralizes all three points. Hence no nonidentity
element remains. Transport around a triangle is
the identity.

## 6. Mapping all the points

Fix a local isomorphism $\phi$ at $A$. Set
$F_\phi(A)=A'$ and $F_\phi(X)=\phi(X)$ on the
neighbors of $A$. For every remaining $X$ choose
$B\in\Lambda(A)\cap\Lambda(X)$ and put
$$
                        F_\phi(X)=\phi_B(X).                   \tag{3}
$$
Such $B$ exist by LG (1). We must prove that (3)
is independent of $B$. The proof is different for
the two kinds of centers occurring in LG.

Suppose first that $\langle A,X\rangle$ is a double
cover on four or five letters, with central involution
$t$. Every $B$ centralizes $t$. The letter bijections
at $t$ induced by $\phi$ and by $\phi_B$ in §4 must
agree on all eleven letters. In fact the two maps
agree on $C_{N_{A,B}}(t)$ and its letter image has
trivial centralizer in $S_{11}$. It includes the two
triples, the alternating group on the spare five letters
and the two independent inversions with parity corrections
there. The first three groups leave at most powers of the
triples in the centralizer, and the inversions remove
these. Thus $\phi_B(X)$ is the unique lifted triple
with the support prescribed by the letter bijection
of $\phi$. This proves independence in both cases.

For the remaining orbit write $F=Z(\langle A,X\rangle)$,
a single five-line. Its common neighbors $B$ centralize
$F$. By LG §5 they form one orbit of
$U_A=C_{P_f}(A)$, which centralizes $A$ and $X$.
The group $U_A$ is intrinsic as $O_5(C_G(A,F))$,
where this centralizer is taken elementwise.
In particular $\phi$ carries it to the corresponding
group for $A',F'=\phi(F)$. Now $\phi_B(A)=A'$,
$\phi_B(F)=F'$ and the group generated by $A'$ and
$\phi_B(X)$ has order $375$ with center $F'$.
By LG it is precisely a pair of the last type in
(1). Hence $\phi(U_A)$ centralizes $\phi_B(X)$.
For $v\in U_A$ and $\widetilde B=vBv^{-1}$,
equivariance and uniqueness across the edge give
$$
                    \phi_{\widetilde B}
                         =c_{\phi(v)}\phi_B c_v^{-1}.
$$
It follows that $\phi_{\widetilde B}(X)=\phi_B(X)$,
which proves independence also in this case.

The resulting map is a bijection, with inverse given
by the same construction from $\phi^{-1}$. Indeed a
path of length at most two maps to such a path and
transport of the inverse is the inverse transport.
Finally on passing from $\phi$ to $\phi_B$ across
an edge, both point maps agree at the ends and on
their neighborhoods. If the point $X$ is adjacent
to both, use agreement on $N_{A,B}$. If it is
adjacent only to one, use that endpoint as the
intermediate vertex in (3) and use reversibility.
This proves all the assertions of §1.
