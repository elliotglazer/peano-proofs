# Claim ledger

The proof is [the TeX manuscript](strong-closure.tex).
[SOURCES](SOURCES.md) records upstream applications, with the same
Roman numerals and the short references used here. The scope of
author and separate checks is in [FINDINGS](FINDINGS.md).
The [check record](CHECKS.md) and [research guide](RESEARCH.md)
are part of this inventory. Entries are keyed by the manuscript's
theorem labels or by chapter and section.

## Main results and order of dependence

| Claim | Statement and proof | Use and status |
| --- | --- | --- |
| S, Theorem 1.1 | [Statement](01-statements.tex#L26), [induction](01-statements.tex#L72), [conclusion](10-conclusion.tex#L12) | In a nonabelian simple table, every nontrivial abelian strongly closed $A$ equals the full Sylow set of elements of square one. It is central. Either $P=A$ or $G$ is Suzuki or unitary as stated. Proved with I–III and VI-A. |
| N1, Theorem 2.1 | [Statement](02-closure.tex#L13), [proof](02-closure.tex#L65) | In $Y=H/O(H)$ for every $A\le H\le G$, $A$ normalizes all components. It is the product of $A\cap O_2(Y)$ and the intersections with the moving components. The former is normal. The moving product times $N_Y(A)$ is $Y$. Proved first from S for the moving simple quotients only, then unrestricted using S. |
| N1a | [Statement with N1](02-closure.tex#L13), [central kernels](02-closure.tex#L261) | For each moving $J$, $Q=T\cap J$ with $T$ Sylow in $Y$ through $A$, $A\cap J=\mathcal I(Q)$ and $Z(J)=[Q,A\cap J]\le A$. A nontrivial center can lie only over $\mathrm{Sz}(8)$ and has rank at most two and exponent two. This is an upper bound. |
| N2, Theorem 2.2 | [Statement](02-closure.tex#L43), [proof](02-closure.tex#L355) | For $K=\langle A^G\rangle$ and $X=K/O(K)$ the center equals $O_2(X)$ and $X$ is the central product of this center and its components. The image of $A$ is $Z(X)\mathcal I(S_2)$ with $S_2$ the image of $P\cap K$. The involution set with identity is elementary abelian. Proved from N1, including $A=1$. |
| Direct product, Corollary 2.3 | [Conclusion](02-closure.tex#L383) | If $O(G)=O_2(G)=1$ then both cores of $K$ vanish by characteristicity. Actual simple factors are permuted by $G$. |
| R, Proposition 3.1 | [Statement](03-reduction.tex#L23), [last step](05-four.tex#L387) | Under the simple induction for minimal elementary $A$, nonabelian Sylow and no strongly embedded subgroup, find $N\le M<G$ with $C_G(a)\le M$ for every $a\in A^\#$ and $AO(M)\triangleleft M$. The automizer has no quotient of order two and controls conjugacy of the actions induced by fused Sylow elements. Proved in Chapters 3–5. |
| Lines, Proposition 6.1 | [Statement and consequences](06-action.tex#L256), [proof](06-action.tex#L11) | Under R, $M=N$ and every involution fixing a point centralizes its unique attachment. Each outside involution gives one of three actual line groups and degrees. Excluded by Chapters 7–9. |
| Catalogue, Corollary 10.1 | [Map and table](10-conclusion.tex#L80) | Every simple table in S, including the moving simple quotients in N1, has an indexed answer with the additional recognition VI.1.1–2 for the nonsoluble eight. The extra application is checked at C-B in [SOURCES](SOURCES.md). The structural proof ends before this application. |

All applications just listed are derivations in $I\Sigma_1$ from
the linked internal proofs. The structural conclusion uses no
recognition of $J_1$ or the small Ree groups. No proof of the
general indexed exhaustiveness sentence is claimed.

## The local implication

**N-1.** [§2.2](02-closure.tex#L65) uses I-B, I-D, I-E and
III-A. A common Sylow subgroup contains at most one conjugate of
$A$. Sylow matching in a centralizer gives the required fusion on
$A$, and on $P$ when $A$ is central. Odd preimages admit simultaneous
Sylow adjustment. Distinct components commute by subnormal induction,
their centers are $2$-groups in the normal $2$-core, and
$C_Y(O_2(Y)E(Y))\le Z(O_2(Y))$. This last inequality is applied to
subgroups of odd order only after checking both centralizations.

**N-2.** [§§2.3–4](02-closure.tex#L135) use III-A first in the
simple coordinate of a moved pair, then in an extension by an
involution if the projection of $A\cap J$ were trivial. The latter
argument takes a power inducing order two and lifts a displacement.
It allows the element of $A$ to have larger order. S is applied
only after the projection is shown nonzero and strongly closed.
In the abelian Sylow action test the group inside the automorphism
group has trivial center and odd core, and the orbit product is
nontrivial in the cyclic Sylow quotient. In the two root groups use
the scalar weights in II-A to kill equivariant displacements. A
final conjugation test puts the inner action inside the indicated
subgroup. Correcting independently on the commuting components
reduces the residual action to a normal $2$-group.

**N-3.** [§2.5](02-closure.tex#L261) uses I-E, I-F and II-A.
Transfer kills a central Sylow kernel in the abelian case. In the
other cases average on $A\cap J$ and form the invariant commutator
pairing with values in $Z_0=[Q,V_0]$. The norm kernel excludes the
unitary case. Cyclic carrying leaves only the Suzuki field of order
eight. Triple commutators restrict the trace coefficient to a plane.
The residual central extension of the first-coordinate space has
trivial commutator by the separate two-digit test. Averaging and
transfer now kill $Z/Z_0$, including potential higher exponents.
The quotient of $K$ in [§2.6](02-closure.tex#L355) has all simple
coordinates supplied by the indicated intersections, so every
involution in its Sylow group lies in the image of $A$ even if the
centers intersect.

## Comparison and completion

**R-1.** [§3.2](03-reduction.tex#L64) uses N1, VI-A and III-B on
proper involution centralizers. In a simultaneous centralizer the
normal subgroups from $A\cap O_2$ and the fixed moving product
contain $A$ between them. A component outside the latter centralizes
both. The retained groups inject modulo the odd core. Terminal
derived preimages give the same identifications on triple
intersections by lifting fixed points in odd fibers. This step
does not identify the two original ambient centralizers.

**R-2.** [§3.3](03-reduction.tex#L150) compares kernels of largest
codimension. Pairwise zero products of projections give a direct
sum when intersections are nontrivial. For disjoint kernels, the
translation difference test gives either two summands or a partition.
In the partition case reversing the two odd ordered-pair orbits and
applying VI.7.1 leaves rank three. For a nonsimple factor the shear
of rank at most two either fixes part of its complement or produces
all binary transvections, each impossible. Smaller moving groups
are exactly the internal projective factors of a three-dimensional
summand. No assumption of trivial field image is needed.

**R-3.** [§§3.4–7](03-reduction.tex#L264) use I-D, I-E, I-G
and VI.9.2. First extend a possible quotient character across
$H_a$ when its specified intersection is killed. Move a centralizing
member of $A$ with the tested element to a conjugate with largest
Sylow centralizer. This proves fusion invariance before transfer,
eliminating the two-summand permutation. For at least three summands
extend odd actions separately on all coordinates. The proof that
$R$ centralizes the normal $2$-core at a target uses the fixed element
$d^s d^{-1}$ and odd order of $s$. Actions on internal factors are
detected by an additional fixed element of a kernel. Thus the common
kernels balance. Nontrivial completion gives a proper normalizer.
With trivial completion the jointly faithful maps centralize the odd
kernel under each terminal derived lift. These actual lifts commute,
and their product again gives a proper normalizer. Both contradict
the orbit test of Lemma 3.2. In the empty case rank at least three
gives R directly, and at rank two the automizer is odd.

**T.** [Chapter 4](04-planes.tex) treats the rank-three overlap.
Two unitary root groups would have too small a commutator intersection
for a nontrivial inner action. A torus lift normalizing their specified
product would both rotate and fix the derived plane. In the projective
case average the central retraction and use its complement. A
centralizer at an involution in that complement must supply seven
distinct planes. VI.1.3 then applies on an actual Sylow eight.
[§4.2](04-planes.tex#L80) verifies the odd automorphism assertion
directly. The mixed odd cores lie in $WN$ by commutators and four
generation. The dihedral argument in [§4.4](04-planes.tex#L183)
uses a Sylow subgroup through $a$ and the two-part of $av$, where
$a$ belongs to the transported central copy of $A$. It puts a whole
conjugacy class in a proper subgroup. The last step is used also
for a central four.

**F.** [§§5.1–3](05-four.tex#L10) use III-B and N1 with the
central four. With no outside involution the Sylow alternatives
contradict the running hypotheses. Otherwise a coset with no active
member completes on its eight. If every coset has an active member,
the normalizer of order $32$ and the three square possibilities
give a sixteen with an active member. On a common plane the
normal closure of $A$ has the same large simple quotient on both
sides. A nontrivial unitary reflection has fixed group of order
$60$ and cannot supply that quotient. There is either one plane
or a spread of four complementary planes.

[§§5.4–7](05-four.tex#L229) use VI.9.2 separately on each
plane. Agreement on an intersection and the lifting of a fixed
factorization in an odd fiber prove the product comparison.
Complete on each eight. The common subgroup generated by the
three kernels at $A$ is normalized by each $U_a$ by displacement
and separation of signs on distinct binary hyperplanes. If the
$U_a$ generated $G$, the actions would be faithful and their
individual rotation subgroups would give four commuting nontrivial
normal factors, impossible. The proper overgroup gives R unless
active, in which case the retraction and §4.4 apply. Only actual
eights or larger ranks entered I.11.3.

## Point action and the last exclusions

**P-1.** [§§6.1–3](06-action.tex#L11) use I-C, I-D, I-G and
III-A. Counting with all representatives is essential. Opposite
fixed-representative numbers multiply to the common multiplicity
by the two signs on each odd elementary factor. The involution
power of a dihedral product identifies the counted incidences
in both directions. A proper normal subgroup of $K_y$ misses
the generating class, giving isolation. The resulting simple
permutation image lies below $C_G(y)<G$. Its elementary input is
strongly closed by Sylow adjustment through the whole action
kernel, which may be even. By S and II-A this is a model action.
The normal copy in the quotient by the odd core kills the possible
central kernel by N-3. In the complement action the regular
$2$-group argument produces a fixed point for the odd group.
Two equal orbit sizes are $0$ and $1$ modulo the common outside
orbit length, forcing the odd kernel to vanish.

**P-2.** [§§6.4–5](06-action.tex#L203) eliminate movement by
an outside involution via divisibility, the double-coset argument
or the number of square roots of a nonzero norm. With no movement,
expanding $d=f(1+(q-1)(f-1))$ gives the three degrees. Every
external point has one projection pair for a fixed involution.
When attachments at two or more points generate a proper subgroup,
its odd core centralizes them by four generation and the simple
quotient acts on their orbit. This is the other strictly smaller
simple input to S in this chapter.

**L.** [§§7.1–2](07-projective.tex#L9) prove Lemma 7.1. The
involution test descends on a proper normalizer, and the even
stabilizer argument descends on binary dimension using a subfield.
The possible exceptional faithful linear projection has dimension
three. [§§7.3–5](07-projective.tex#L170) rule it out by correcting
a square with a displacement. The shear group and orbit counts
give the characteristic generalized dihedral subgroup and the
inversion action. Transfer uses determinant for odd dimension
and an elementary quotient for even dimension.

**U.** [Chapter 8](08-unitary.tex) uses II-A on the actual
unitary action, including the smaller scalar kernel. The torus
on the end plane has order $(q+1)/(3,q+1)$ and the external
orbit has size $q^3(q^3+1)(q-1)$. The comparison on its fixed set
is below a proper centralizer. Reflection lifts square to one by
the action on a second line. Without reflections the polar rank
test contradicts the fixed vector of a torus. With reflections
the second shear forces $q=4$. At four the three radical planes
give independent elements of order three, whereas the centralizer
of the two-end group has $3$-part at most nine by III.8.10. Counting
ordered pairs on and off a line now gives opposite congruences.

**Z.** [§§9.1–3](09-suzuki.tex#L12) give the pencil of
lines and the torus weights. A possible extra commutator occurs
only at eight. In the elementary case a parity count produces
the fixed singular coset needed to get centrality of $A$.
[§§9.4–5](09-suzuki.tex#L231) use respectively the invariant polar
hyperplane and the trace radicals. For the latter the sign count
with the orbit congruence forces positive odd radical dimension
when there is more than one centralizer. Fixation of one nonzero
singular vector suffices. At the exceptional commutator,
[§9.6](09-suzuki.tex#L379) proves the normalizer condition and
uses the eight signs from a perfect pairing. Both cases give
$C=P$. [§9.7](09-suzuki.tex#L455) contradicts the integral
multiplicity of the adjacency eigenvalue.

**End of the induction.** [§§10.2–3](10-conclusion.tex#L12)
first close the elementary case. The abelian-Sylow and strongly
embedded alternatives give transitive actions on the Sylow
involutions by VI-A, III-A and II-A. R and P-1, P-2 lead to the
three exclusions otherwise. For higher exponent use the elementary
subgroup and irreducibility on the quotient by the Sylow center.
N1 and N2 now apply also to $H=G$. [§§10.4–5](10-conclusion.tex#L80)
use C-A and, explicitly for the last two rows, C-B. Under a quotient
bijection apply the forward map to the indices of words and
transitions and the inverse to generator images. No derivation for a
varying presentation enters an induction.
