# B4 supporting B1. Plane centralizers and nonabelian prime-power subgroups

Throughout let \(G\) be finite nonabelian simple of odd order,
with all proper subgroups solvable. A **plane** is an elementary
abelian subgroup of order \(p^2\), and a **line** in it has order
\(p\). For a maximal subgroup \(M\) write
\[
 \begin{split}
 \alpha_M&=\{r:\operatorname{rank}_r M\ge3\},\\
 \sigma_M&=\{r\mid |M|:N_G(S)\le M\text{ for }
                       S\in\operatorname{Syl}_r(M)\},\\
 B_M&=O_{\alpha_M}(M),\qquad D_M=O_{\sigma_M}(M).
 \end{split}
\]
The set \(\sigma_M\) ranges over prime divisors of \(|M|\).
Rank is elementary abelian rank. Call \(p\) *external* in \(M\)
if \(p\mid |M|\) and \(p\notin\sigma_M\).

**Theorem.** For \(A\le P\in\operatorname{Syl}_p(M)\) with
\(A\) a plane we have \(C_G(A)\le M\). Furthermore the
following statements hold.

1. If \(p\) is external, then \(P\) is abelian,
   \(A=\Omega_1(P)\), and \(D_M A\triangleleft M\).
   Some line \(Y\le A\) has \(M\) as the unique maximal
   subgroup containing \(N_G(Y)\). At least two other lines
   act fixed-point-freely on \(D_M\), which is nilpotent.
2. If \(p\in\sigma_M\), then \(N_G(U)\le M\) for every
   noncyclic \(p\)-subgroup \(U\le M\).
3. Every nonabelian \(p\)-subgroup of \(G\) lies in exactly
   one maximal subgroup.

In particular, all external Sylow subgroups of a maximal
subgroup are abelian. We also obtain the rank and centralizer
bounds in §§3–5 below.

## 1. Inputs and elementary geometry

We use the following results about the minimal counterexample.

* [Rank-three uniqueness](../B1/rank-three.md) and the
  [normal Hall theorem](../B1/sigma-core.md) give
  \(\alpha_M\subseteq\sigma_M\ne\varnothing\). The two cores
  are normal Hall subgroups of \(M\) and of full corresponding
  prime parts in \(G\). Both lie in \(M'\). The quotients by
  either have nilpotent derived subgroup. If \(p\in\sigma_M\)
  then \(B_M P\triangleleft M\), by the Hall theorem on
  \(\alpha_M\cup\{p\}\). A plane contained in a rank-three
  elementary abelian subgroup has a unique maximal overgroup.
  Consequently every plane at an external prime is maximal
  elementary abelian in \(G\). If \(T\) is a maximal subgroup
  not conjugate to \(M\), then
  \[
                      \alpha_M\cap\sigma_T=\varnothing.       \tag{1}
  \]
  Otherwise after conjugacy they share a global Sylow of rank
  at least three, forcing equality.
* [Length one](../B1/length-one.md) gives
  \(H=O_{p'}(H)N_H(S)\) for every proper subgroup \(H\) and
  \(S\in\operatorname{Syl}_p(H)\). For global Sylows the
  normalizer controls fusion. If \(p\in\sigma_M\) and
  \(U,U^g\le M\) are \(p\)-subgroups, then
  \[
                            g\in C_G(U)M.                    \tag{2}
  \]
  Indeed conjugate both subgroups into the same Sylow by
  members of \(M\) and apply fusion to the resulting map.
  We use right conjugation \(U^g=g^{-1}Ug\).
* We use [plane action, §§2–4](../B1/plane-action.md) for a
  maximal elementary abelian plane \(A\) and \(q\ne p\).
  Two maximal \(A\)-invariant \(q\)-subgroups of \(G\)
  meeting a common proper subgroup \(H\ge A\) nontrivially
  are conjugate by \(C_G(A)\). If \(q\mid |C_G(A)|\), then
  for each such maximal \(A\)-invariant \(q\)-group \(Q\)
  there is a global Sylow \(p\)-subgroup \(R\ge A\) with
  \(R\le N_G(Q)'\). If \(Q\) contains a maximal elementary
  abelian \(q\)-plane of \(Q\), then \([R,Q]=1\).
  Here *maximal* for an invariant group always refers to
  inclusion among invariant subgroups of that prime power
  order type.

We record a consequence of [the Sylow structure theorem](RankTwoSylow.md).
For a maximal elementary abelian plane \(A\) in a global
Sylow \(R\), the group \(C_R(A)\) is abelian. This follows
from that theorem in rank two, since in its nonabelian case
\(C_R(A)=A Z(R)\). In higher rank take a normal plane \(L\)
in \(R\), using [rank-three uniqueness, §1](../B1/rank-three.md).
We cannot have \(L=A\). Otherwise a rank-three elementary
abelian subgroup of \(R\) has a subgroup of rank at least two
centralizing \(A\), since a \(p\)-subgroup of
\(\mathrm{GL}_2(p)\) has order at most \(p\). This would
extend \(A\), either directly or by putting it in that
rank-three subgroup. For \(L\ne A\), also \([A,L]\ne1\) by
maximality of \(A\). Thus \(A\) already induces the full
image of \(R\) on \(L\), of order \(p\), and
\[
                    C_R(A)=A\,C_{C_R(A)}(L).
\]
The rightmost group has at most one line, since all its
elements of order \(p\) lie in \(C_A(L)\), a line. It is
cyclic by the normal-plane lemma. This proves abelianness.

One more elementary observation will be useful. For any
\(p\)-group \(P\) containing such an \(A\) noncentrally,
\(Z=\Omega_1 Z(P)\) is a line in \(A\), and \(N_P(A)\)
is transitive on the other \(p\) lines. Indeed a normal
plane \(L\) in \(P\) either is \(A\), when the action on
\(A\) is already nontrivial, or has
\([A,L]=\Omega_1 Z(P)\) by the nontrivial triangular action
on \(L\). Here every central line lies in \(A\) by
maximality and two central lines would make \(A\) central.
Thus in the second case \(L\) normalizes \(A\) and acts on
it nontrivially. A nontrivial group of order \(p\) acting
on the plane by unipotents fixes just \(Z\) among the lines
and is transitive on the rest.

## 2. An external plane with one line normalizer inside

Assume \(p\notin\sigma_M\) and \(N_G(Y)\le M\) for some
line \(Y\le A\le P\). We call this the exceptional case.
In particular \(C_G(A)\le M\). Write \(D=D_M\).

For \(q\mid |D|\) choose \(Q\in\operatorname{Syl}_q(D)\)
invariant under \(P\), by counting the orbits on Sylows.
Choose \(g\in N_G(P)\setminus M\). The groups \(Q,Q^g\)
are global Sylows invariant under \(A\). They are not
\(C_G(A)\)-conjugate, since \(Q^g\le M\) would give
\(g\in N_G(Q)M=M\). Thus by relative transitivity no
line \(X\le A\) has nontrivial fixed points on both \(Q\)
and \(Q^g\), using \(H=C_G(X)\).

If \(A\) were noncentral in \(P\), its central line \(Z\)
from §1 would be invariant under \(g\), so
\(C_Q(Z)=C_{Q^g}(Z)=1\). Each of \(Q,Q^g\) has fixed points
for some line of \(A\), by coprime generation (or the action
on the subgroup killed by \(q\) in its center). Transitivity
on the other lines forces these lines to have fixed points
on both groups, a contradiction. Hence \(P\le C_R(A)\)
for a global Sylow \(R\ge P\). Section 1 proves \(P\)
abelian and \(A=\Omega_1(P)\), so \(N_G(P)\) normalizes
\(A\).

In fact for every \(g\in N_G(P)\setminus M\),
\[
                         D\cap M^g=1.                       \tag{3}
\]
The intersection lies in \(D^g\) by the Hall property.
Otherwise take a prime \(q\) in its order and an
\(A\)-invariant Sylow there. Extend it to \(A\)-invariant
Sylows in \(D,D^g\). Such extensions follow by taking an
invariant group of maximal size and using normalizer growth
and orbit counting in its normalizer. The two global Sylows
are \(C_G(A)\)-conjugate by their nontrivial intersection,
putting a global Sylow of \(M^g\) inside \(M\), again
impossible since \(N_G(Q)\le M\) for a Sylow of \(M\) at
that prime.

As \(N_G(Y^g)\le M^g\), (3) gives \(C_D(Y^g)=1\).
The orbit of \(Y\) under \(N_G(P)\) has odd size greater
than one, with stabilizer contained in \(M\). More precisely
the proper subgroup \(M\cap N_G(P)\) has index at least
three. Taking representatives of two distinct nonidentity
cosets \((M\cap N_G(P))g\) gives two distinct lines
\(Y_1,Y_2\) different from \(Y\) and acting freely on \(D\).
Hence \(D\) is nilpotent by the
[solvable fixed-point-free theorem](../B2/thompson.md#3-the-solvable-fixed-point-free-case-without-an-odd-order-restriction).
Only the solvable case of that proof is needed.

## 3. The centralizer of the normal Hall subgroup

For any maximal \(M\) and external \(p\),
\[
                   \operatorname{rank}_p C_M(D_M)\le1.       \tag{4}
\]
Suppose a plane \(A\) there centralizes \(D_M\). If
\(\alpha_M\ne\varnothing\), then for any line \(Y\le A\)
the proper subgroup \(C_G(Y)\) contains a rank-three
elementary abelian subgroup of \(D_M\). Hence \(M\) is the
unique maximal over \(C_G(Y)\), so \(N_G(Y)\le M\) by
self-normalization of \(M\). Section 2 gives a line in
\(A\) acting freely on the nontrivial group \(D_M\), a
contradiction.

Thus \(\alpha_M=\varnothing\) and \(M'\) is nilpotent.
Choose \(q\in\sigma_M\) and \(Q\in\operatorname{Syl}_q(D_M)\).
Then \(Q\le C_G(A)\) is a global Sylow, so is maximal
\(A\)-invariant. The plane-action theorem gives a global
Sylow \(R\ge A\) at \(p\) with \(R\le N_G(Q)'\le M'\).
This makes \(R\) the characteristic Sylow in a nilpotent
normal subgroup of \(M\), hence normal in \(M\). By simplicity
and maximality, \(N_G(R)=M\), contradicting that \(p\) is
external. This proves (4).

In particular every subgroup of \(C_{M'}(D_M)\) at an
external prime is cyclic and normal in \(M\). Indeed
\(K=C_{M'}(D_M)\) has central subgroup \(K\cap D_M\) and
nilpotent quotient by it, since \(M'/D_M\) is nilpotent.
Thus \(K\) is nilpotent. Its Sylow at the prime in question
is cyclic by (4) and the normal-plane lemma, and every
subgroup of this Sylow is characteristic in \(K\).

## 4. Normality of the plane modulo the core in the exceptional case

Return to §2. We first claim that if \(q\) is another
external prime and \(Q\) a Sylow \(q\)-subgroup of \(M\)
normalized by \(A\), then
\[
                                [Q,A]=1.                    \tag{5}
\]
Suppose otherwise. Then \(C_Q(A)=1\). Indeed, for cyclic
\(Q\) a nontrivial fixed subgroup would force each element
of \(A\) to act trivially, by the prime-order automorphism
test. For noncyclic \(Q\), take a plane in \(Q\), necessarily
maximal elementary abelian in \(G\) by externality. Extend
\(Q\) to a maximal \(A\)-invariant \(q\)-group in \(G\).
If \(C_Q(A)\ne1\), then \(q\mid |C_G(A)|\), so the
plane-action theorem makes this extension centralized by a
Sylow containing \(A\), again a contradiction.

Put \(V=Z(Q)\). This is a nontrivial abelian group invariant
under \(A\), with \(C_V(A)=1\). The free lines from §2 give
\[
                         V=[V,Y_1][V,Y_2].
\]
For example, the averaging projections for the two cyclic
groups on \(V\) commute and their product is the projection
onto \(C_V(A)=0\) in additive notation. The two kernels are
the corresponding commutator subgroups and sum to \(V\).
Each \(Y_i\) acts freely on \([V,Y_i]\) by the same
projection. Hence \(Y_i\) acts freely on \(D[V,Y_i]\),
by considering the quotient by \(D\) and then \(D\) itself.
The solvable fixed-point-free theorem makes this product
nilpotent. Since \(q\notin\sigma_M\), the subgroup
\([V,Y_i]\) centralizes \(D\). Thus
\(V\le C_{M'}(D)\), and §3 gives \(V\triangleleft M\).
It follows that \(N_G(Q)\le N_G(V)=M\), contrary to
externality. This proves (5).

Choose a Hall complement \(L\) of \(D\) in \(M\) containing
\(P\). Every Sylow in \(L\) has rank at most two. By
[the largest-prime lemma](../B1/sigma-core.md#2-a-small-solvable-quotient),
\(L\) has a normal Sylow at its largest prime. Passing to
the quotient by that Sylow preserves Sylows at all remaining
primes. Repeating shows that the Hall subgroup \(K\) for
primes strictly greater than \(p\) is normal in \(L\), as
is \(KP\). For each \(q\mid |K|\) choose an \(A\)-invariant
Sylow in \(K\) by orbit counting. These are Sylows of \(M\),
so (5) makes them centralized by \(A\). They generate \(K\)
by orders. Consequently \(A\triangleleft KP\), since \(P\)
is abelian. In fact \(A\) consists of all elements of \(KP\)
killed by \(p\), since each belongs to a Sylow conjugate to
\(P\) there. Thus \(A\) is characteristic in \(KP\), normal
in \(L\), and
\[
                              D_M A\triangleleft M.         \tag{6}
\]

We need a disjointness consequence of the exceptional case.
For every maximal \(T\ne M\) containing \(A\),
\[
                              D_M\cap D_T=1.                \tag{7}
\]
Indeed if \(\sigma_M\cap\sigma_T\ne\varnothing\), take a
common prime \(q\) and conjugate \(T\) so they share a
global Sylow \(Q\) at \(q\). Then \(Q\triangleleft M\)
since \(D_M\) is nilpotent, hence \(M=N_G(Q)\) lies in
that conjugate of \(T\). This makes \(T\) conjugate to \(M\).
Return to the original \(T\). If \(D_M\cap D_T\ne1\),
the preceding observation gives conjugacy and hence
\(p\notin\sigma_T\). Take a prime \(q\) in the order of
the intersection and an \(A\)-invariant Sylow at \(q\)
there. Extend to invariant Sylows \(Q_M,Q_T\) in the two
cores, as in (3). Relative transitivity conjugates \(Q_T\)
to \(Q_M\) by an element of \(C_G(A)\le M\). Since \(D_M\)
is nilpotent, \(Q_M\) is normal in \(M\), giving \(Q_T=Q_M\).
Therefore \(M=N_G(Q_M)\le T\), impossible.

## 5. When every line normalizer has a different maximal overgroup

We return to any \(M,A,P\) in the theorem. Suppose that for
every line \(Y\le A\) there is a maximal subgroup \(T=T_Y\)
different from \(M\) containing \(N_G(Y)\). In particular
\(T\ge A\), and every elementary rank of \(C_M(Y)\) is at
most two, by rank-three uniqueness. We prove
\[
     p\in\sigma_M,\qquad \alpha_M=\varnothing,\qquad
     P\triangleleft M,\qquad C_G(A)\le M .                 \tag{8}
\]

First \(p\notin\alpha_M\). If \(A\) extends to rank three
inside \(P\), then \(C_G(Y)\) contains that rank-three
group for every \(Y\), contrary to \(T\ne M\). Otherwise a
central line of \(P\) lies in \(A\) and its centralizer
contains \(P\), so \(P\) must have rank at most two.

We use the following observation for any \(T=T_Y\).
If \(X\le T\) is an \(A\)-invariant \(p'\)-subgroup then
\[
                              [X,A]\le D_T.                 \tag{9}
\]
For \(p\in\sigma_T\) this is immediate since \(A\le D_T\).
Otherwise \(T\) is in the exceptional case with line \(Y\),
so (6) gives \(D_T A\triangleleft T\). The commutator lies
in both \(X\) and \(D_T A\), whose quotient by \(D_T\) has
\(p\)-power order. This gives (9). When \(p\in\sigma_T\)
the stronger bound \([X,A]\le B_T P_T\) holds for a Sylow
\(P_T\) containing \(A\), by normality of \(B_T P_T\).

If \(p\notin\sigma_M\), take \(X=D_M\cap T\), normalized
by \(A\). For \(p\notin\sigma_T\), (7) applied with
exceptional subgroup \(T\) and (9) give \([X,A]=1\).
For \(p\in\sigma_T\), \(T\) cannot be conjugate to \(M\).
By (1) the primes of \(B_T P_T\) are disjoint from
\(\sigma_M\), so again \([X,A]=1\). Thus
\(C_{D_M}(Y)\le C_{D_M}(A)\) for every line \(Y\).
Coprime generation gives \([D_M,A]=1\), contrary to (4).
This proves \(p\in\sigma_M\).

Now \(T\) is never conjugate to \(M\). In fact if \(T=M^g\)
then \(Y,Y^{g^{-1}}\le M\), so \(g^{-1}\in C_G(Y)M\)
by (2). Write \(g^{-1}=cm\) accordingly. Then
\(T=M^{c^{-1}}\) and \(c\in C_G(Y)\le T\), forcing \(T=M\).
Take \(X=B_M\cap T\), a \(p'\)-group since
\(p\notin\alpha_M\). By (1) and (9) it centralizes \(A\).
Again coprime generation yields \([B_M,A]=1\). Since
\(B_M\le C_M(Y)\) and the latter has every rank at most
two, it follows that \(\alpha_M=\varnothing\).
As \(P\le M'\) and \(M'\) is nilpotent, \(P\triangleleft M\).
In particular \(M=N_G(P)\).

Finally \(Z=\Omega_1 Z(P)\) is nontrivial and contained in
\(A\) since \(A\) does not extend in \(P\). It is normal in
\(M\), so \(C_G(A)\le N_G(Z)=M\). This proves (8).

If the assumption of §5 fails, some line \(Y\) has \(M\)
as the unique maximal subgroup over \(N_G(Y)\), because
this normalizer is proper. Then \(C_G(A)\le N_G(Y)\le M\)
directly. In particular this alternative always holds at
an external prime by (8). Sections 2 and 4 now prove
assertion 1 of the theorem. For later use, (6) now holds
for every \(M,A\), including \(p\in\sigma_M\) where it is
automatic. If \(p\) is external and \(T\ne M\) contains
\(A\), apply (9) with \(X=D_M\cap T\) using \(D_T A\)
normal, without needing \(T=T_Y\). By (7),
\([X,A]\le D_M\cap D_T=1\), so the free line on \(D_M\)
gives the stronger conclusion
\[
                    D_M\cap T=1\quad
                 (p\notin\sigma_M,\ A\le T\ne M).            \tag{10}
\]
Here and in (7), \(T\) is maximal in \(G\). For every
complement \(L\) to \(D_M\) containing \(A\), we also
have \(A=L\cap D_M A\triangleleft L\).

## 6. Nonabelian prime-power subgroups

For \(p\in\sigma_M\), any noncyclic \(U\le M\) of
\(p\)-power order contains a plane \(A\). Consequently
\(C_G(U)\le C_G(A)\le M\), and (2) gives \(N_G(U)\le M\).
This proves assertion 2.

Suppose distinct maximal subgroups \(M,T\) contain a common
nonabelian \(p\)-subgroup. Then \(p\in\sigma_M\cap\sigma_T\)
by assertion 1. Choose \(P\) Sylow at \(p\) in \(M\cap T\)
containing the given group. The preceding paragraph gives
\(N_G(P)\le M\cap T\), so \(P\) is a global Sylow by
normalizer growth. Rank-three uniqueness bounds its rank
by two. Thus [the Sylow structure theorem](RankTwoSylow.md)
writes \(P=E Z(P)\), with \(E\) extraspecial of order
\(p^3\) and exponent \(p\) and \(Z=Z(E)=\Omega_1 Z(P)\)
a line.

Fix a plane \(A\le E\). Then \(Z\le A\). The hypothesis of
§5 cannot hold in \(M\), since (8) would give
\(M=N_G(P)\le T\). Thus some line of \(A\) has \(M\) as
unique maximal over its normalizer. We show that line cannot
be \(Z\).

Put \(U=O_{p'}(M)\). The elementary group \(E/Z\) of
order \(p^2\) acts on \(C_U(Z)\), which is therefore
generated by the subgroups \(C_U(A_1)\) for planes
\(Z<A_1\le E\), by coprime generation. Every such
subgroup lies in \(T\) by the plane centralizer assertion.
Thus \(C_U(Z)\le T\). By length one
\(M=U N_G(P)\), and \(N_G(P)\le T\) normalizes \(Z\).
It follows that
\[
                     N_M(Z)=C_U(Z)N_G(P)\le T ,
\]
since a member of \(U\) normalizing \(Z\) centralizes it
by normality and coprimality. If \(N_G(Z)\le M\), then
\(N_G(Z)\le T\) too, so \(M\) cannot be its unique maximal
overgroup.

Interchanging \(M,T\) gives a noncentral line of \(A\) with
\(T\) unique over its normalizer as well. These two lines
are conjugate by \(N_P(A)\) by §1. Such a conjugation
preserves both maximal subgroups, forcing equality. This
contradiction proves assertion 3. \(\square\)

## 7. Finitary cost and references

All Sylow extensions and the Hall tower in §4 are bounded
by the length of subgroup or quotient chains in the input
group. The commutator decomposition uses inversion modulo
the exponent of the finite abelian group \(V\) and finite
averages over the two lines. Coprime generation here is the
elementary solvable case from
[odd-prime completion](OddPrimeSignalizer.md), applied
also to the quotient action \(E/Z\). Every maximality or
transporter test uses subgroups or elements of one finite
table. With the bounds of the linked inputs these searches
and finite subgroup inductions admit existential
computation traces in \(I\Sigma_1\).

Compare [ExceptionalSylowAbelian](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Local/ExceptionalSylowAbelian.lean),
[NonuniquePlaneLineCentralizerBounds](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Local/NonuniquePlaneLineCentralizerBounds.lean)
and [NonabelianPrimeSubgroupUniqueMaximum](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Local/NonabelianPrimeSubgroupUniqueMaximum.lean).
The argument here uses the direct Sylow structure proof and
combines the two normalizer alternatives in §5. In §6 the
extra plane \(E/Z\) acts on the centralizer of the central
line, which avoids a further choice of a prime in \(B_M\).
