# B4 supporting B1. Cyclic primes and transport between maximal subgroups

Use the ambient hypotheses and notation of [Planes](Planes.md).
Thus \(D_M=O_{\sigma_M}(M)\), \(B_M=O_{\alpha_M}(M)\), and
a complement \(E\) to \(D_M\) has abelian Sylow subgroups of
rank at most two. Divide the primes of \(E\) into
\[
 \begin{array}{ll}
 \tau_1(M)&\text{cyclic Sylow, prime absent from }E',\\
 \tau_2(M)&\text{noncyclic Sylow},\\
 \tau_3(M)&\text{cyclic Sylow, prime present in }E'.
 \end{array}
\]
These sets are independent of the choice of \(E\), since
\(M'=D_M E'\). A subgroup at a prime means a subgroup of
order a power of that prime.

**Theorem.** The following hold.

1. At a prime of \(\tau_1(M)\cup\tau_3(M)\), every nonidentity
   subgroup of a Sylow \(P\) of \(E\) has fixed subgroup
   \(C_{D_M}(P)\) on \(D_M\).
2. Take \(p\in\tau_1(M)\) and a subgroup \(X\le E\) of order
   \(p\). Every prime-order subgroup \(R\le C_E(X)\) satisfies
   \[
                       C_{D_M}(X)\le C_{D_M}(R).            \tag{1}
   \]
3. A Hall \(\tau_1(M)\)-subgroup \(K\) of \(E\) is cyclic,
   and \(C_{D_M}(x)=C_{D_M}(K)\) for every \(x\in K^\#\).

Sections 1–3 give more general statements about normalizers and
intersections, used below. We use the
[solvable fixed-point-free theorem](../B2/thompson.md#3-the-solvable-fixed-point-free-case-without-an-odd-order-restriction)
and the [length-one theorem](../B1/length-one.md).

## 1. The primes where elementary planes need not extend

Call a \(p\)-group *narrow* if it has rank at most two or
contains a maximal elementary abelian plane. Write \(\beta_M\)
for the set of primes where a Sylow of \(M\) is not narrow,
and \(F_M=O_{\beta_M}(M)\). We have
\(\beta_M\subseteq\alpha_M\subseteq\sigma_M\).
Whenever \(p\in\sigma_M\), narrowness agrees in \(M\) and in
\(G\), since the Sylow has full order. A prime in \(\tau_2(M)\)
is narrow in \(G\) by [Planes, §1](Planes.md).

We first prove that \(F_M\) is a normal Hall subgroup, with
\(M'/F_M\) nilpotent. At a prime \(s\notin\beta_M\), the quotient
\(H=M/O_{s'}(M)\) has a normal Sylow \(S\) at \(s\) isomorphic
to the one in \(M\). It is self-centralizing in \(H\) by
solvability. The image of \(H'\) on \(S\) is an \(s\)-group
by [plane action, §4](../B1/plane-action.md), so \(H'\le S\).
Thus \(M'\cap O_{s'}(M)\) is a normal \(s\)-complement in \(M'\).
Intersect these subgroups over the primes of \(M\) outside
\(\beta_M\). The intersection has only \(\beta_M\)-primes, and
the quotient embeds in a product of groups of those respective
prime-power orders, so is nilpotent of order prime to
\(\beta_M\). Since \(M'\) contains every Sylow at the primes
in \(\beta_M\), the intersection is \(F_M\) and has the asserted
Hall property.

For a cyclic Sylow \(P\) of \(E\) at \(p\), its intersection
with \(E'\) is either trivial or all of \(P\). Indeed
\(E/O_{p'}(E)\) has self-centralizing normal cyclic Sylow,
identified with \(P\), and a complement acting faithfully.
Each nonidentity element of the complement acts freely on
\(P^\#\), by the cyclic unit calculation or the coprime
automorphism test. Thus the derived subgroup of this quotient
is either trivial or \(P\). In particular for
\(p\in\sigma_M\cup\tau_3(M)\), the Sylow \(P\) of \(M\) is
contained in \(M'\), and
\[
               F_M P\triangleleft M,\qquad
               B_M P\triangleleft M.                     \tag{2}
\]
Both follow by nilpotence of the respective derived quotients,
using also [the Hall theorem](../B1/sigma-core.md).

One elementary order comparison will be used repeatedly. A
prime \(t\ne s\) acting nontrivially as a group of odd order
\(t\) on a narrow \(s\)-group must satisfy \(t<s\). In rank at
most two this follows by the two characteristic sections of
[rank-three uniqueness, §1](../B1/rank-three.md), since the
odd prime divisors of \(s^2-1\) are less than \(s\). In higher
rank [plane action, §4](../B1/plane-action.md) gives the
stronger divisibility \(t\mid s-1\).

## 2. A normalizer at a prime of the core

Take \(q\in\sigma_M\), \(1\ne Y\le M\) a \(q\)-group,
\(H=N_G(Y)\), and \(T\) maximal over \(H\). Put \(J=M\cap T\).
If \(T\ne M\) then \(T\) is not conjugate to \(M\). Indeed
if \(T=M^g\), then \(Y^{g^{-1}}\le M\), so (2) of
[Planes](Planes.md) gives \(g^{-1}=cm\) for \(m\in M\) and
\(c\in C_G(Y)\le T\), forcing \(T=M\).

Let \(T\ne M\) and choose \(Q\) Sylow at \(q\) in \(J\)
containing \(Y\). We claim that \(Q\) is Sylow in \(T\).
If it is cyclic then \(N_G(Q)\le H\le T\), since \(Y\)
is characteristic in \(Q\). If it is noncyclic then
\(N_G(Q)\le M\) by [Planes, assertion 2](Planes.md).
We detail both cases as the required direction of containment
depends on \(q\).

* Suppose \(q\in\sigma_T\). In the noncyclic case the same
  plane result in \(T\) gives \(N_G(Q)\le J\). In the cyclic
  case take a global Sylow in \(M\) containing \(Q\). Its
  normalizer of \(Q\) lies in \(J\), so normalizer growth
  gives equality of \(Q\) with that global Sylow. Then
  \(N_G(Q)\le J\) again. In both cases \(Q\) is global,
  by normalizer growth. Since \(N_G(Q)\le J\), (2) and
  Sylow conjugacy in the normal products give
  \[
                       M=F_M J,\qquad T=F_T J.             \tag{3}
  \]
  In this case \(q\notin\alpha_M\cup\alpha_T\) by
  nonconjugacy.
* Suppose \(q\notin\sigma_T\). Any Sylow in \(T\) containing
  \(Y\) is abelian by [Planes](Planes.md), hence lies in
  \(H\). In \(M\) take a global Sylow \(S\) at \(q\)
  containing \(Y\). By [length one, §4](../B1/length-one.md)
  \(N_S(Y)\) is Sylow in \(H\), and this subgroup lies in
  \(J\). This gives the claim also in this case. Furthermore
  \(Q\) is noncyclic, since otherwise \(N_G(Q)\le H\le T\)
  would give \(q\in\sigma_T\). Put \(A=\Omega_1(Q)\).
  Then (10) of [Planes](Planes.md) gives \(D_T\cap M=1\).
  Also \(N_G(A)\le M\) by assertion 2 there. Thus a
  complement in \(T\) to \(D_T\) containing \(A\) lies
  in \(M\), by normality of \(A\) in the complement. Hence
  \[
                       T=D_T\rtimes J.                    \tag{4}
  \]
  Here \(D_T\) is nilpotent.

Let \(p\) be external in \(M\) with global Sylow narrow at
\(p\). In (4) we must have \(p\notin\sigma_T\). Otherwise
\(D_T\) has a characteristic global Sylow at \(p\), on
which \(A\) has a free line. The comparison in §1 gives
\(q<p\). Conversely, a Sylow at \(p\) in \(M\) normalizes
some Sylow at \(q\) in \(D_M\) by orbit counting. This is
a global Sylow at \(q\), narrow because it is conjugate
to one containing the nonextendable plane \(A\). By \(p>q\)
the action must be trivial. Conjugating in \(M\) to a Sylow
containing \(A\) now gives \(p\mid |C_G(A)|\). But
\(C_G(A)\le J\) by the plane theorem, contrary to (4).
In (3) we have \(p\notin\beta_T\), since a non-narrow Sylow
in \(T\) has rank at least three and is therefore global.

Combining the cases, including \(T=M\), we have proved
\[
 H=U(H\cap M),\qquad
       U\triangleleft H,\quad p\nmid |U|.                   \tag{5}
\]
Indeed intersect \(H\) with the normal factor in (3) or (4),
or take \(U=1\). Consequently the \(p\)-rank of \(H\) is at
most that of \(M\), and \(p\nmid |H'|\) when
\(p\in\tau_1(M)\). The same conclusions apply to \(N_G(Y)\)
for any nontrivial \(q\)-subgroup in \(G\), by first conjugating
it into \(M\).

## 3. Following an external cyclic subgroup

Let \(p\in\tau_1(M)\cup\tau_3(M)\), \(P\) Sylow in \(E\)
at \(p\), and \(X\) its subgroup of order \(p\). Choose a
maximal subgroup \(T\) containing \(N_G(X)\), and write
\[
                        J=M\cap T,\qquad H=D_M\cap T.
\]
Then \(P\le J\) and \(T\ne M\) since
\(N_G(P)\le N_G(X)\) and \(p\notin\sigma_M\). Also \(T\)
is not conjugate to \(M\). Indeed all order-\(p\) subgroups
of \(M\) are conjugate in \(M\). If \(T=M^g\), the inclusion
\(X^{g^{-1}}\le M\) gives \(g^{-1}\in N_G(X)M\le TM\)
(where \(TM\) denotes a product of sets), forcing \(T=M\).
Since a cyclic Sylow of \(T\) containing \(X\) would have
normalizer in \(T\), we have either \(p\in\sigma_T\) or
\(p\in\tau_2(T)\).

We claim
\[
 [H,J]\ne1\quad\Longrightarrow\quad
 p\in\sigma_T,\quad
 \text{and if }p\in\tau_1(M)\text{ then }p\in\beta_T.        \tag{6}
\]
Suppose \([H,J]\ne1\). It lies in \(D_M\cap T'\), so pick
a prime \(q\in\sigma_M\) dividing \(|T'|\). If
\(p\notin\beta_T\), then \(T'\cap O_{p'}(T)\) is a normal
\(p\)-complement in \(T'\) by §1, normal in \(T\). Take a
Sylow \(Y\) there at \(q\ne p\). Conjugacy gives
\[
         T=(T'\cap O_{p'}(T))N_T(Y).
\]
Thus \(N_G(Y)\) has \(p\)-rank at least that of \(T\).
If \(p\in\tau_2(T)\), a global Sylow is narrow by §1, so
(5) would bound that rank by one. This proves \(p\in\sigma_T\).
In this case \(p\mid |T'|\), whence \(p\mid |N_T(Y)'|\)
by the same product with a normal \(p'\)-factor. Therefore
if \(p\in\tau_1(M)\) and \(p\notin\beta_T\), narrowness
of the global Sylow, now a Sylow of \(T\), contradicts
(5) again. This proves (6).

A useful observation holds in any two nonconjugate maximal
subgroups \(M,T\). Suppose \(r\) is external in \(M\),
and \(R\le M\cap T\) has order \(r\). Then
\[
             [D_M\cap T,R]\ne1\ \Longrightarrow\
                           r\in\tau_1(T).                  \tag{7}
\]
Indeed for \(r\in\sigma_T\cup\tau_3(T)\) choose a Sylow
\(S\ge R\) at \(r\) in \(T\). The normal product \(B_T S\)
in (2) has primes disjoint from \(\sigma_M\) by
nonconjugacy and externality. The commutator lies in both
\(D_M\) and this product, hence vanishes. This case works for
arbitrary \(r\)-subgroups \(R\). If \(r\in\tau_2(T)\)
take a plane in \(T\) containing \(R\). It is normal modulo
\(D_T\) by [Planes](Planes.md), so the commutator lies in
\(D_M\cap D_T\), by coprimality with \(r\). This intersection
is trivial since \(D_T\) is nilpotent and the maximal
subgroups are not conjugate, as in the proof of (7) of
[Planes](Planes.md). These are all the alternatives.

Returning to \(P,X,H,J\), if \([H,J]=1\) we have
\([H,P]=1\). Otherwise (6) and the first case of (7) give
the same conclusion. Since \(C_{D_M}(X)\le H\), this proves
the first assertion of the theorem.

## 4. A fixed line and a moving abelian subgroup

Here is an auxiliary observation. Let \(T\) be maximal,
\(R\le T\) of prime order \(r\in\tau_1(T)\), and \(W\le T\)
a nontrivial abelian \(q\)-group with \(q\notin\alpha_T\),
\(q\ne r\). Suppose \(R\) normalizes \(W\) with \(C_W(R)=1\).
Then
\[
     C_{B_T}(WR)\ne1\quad\Longrightarrow\quad
     T\text{ is the unique maximal over }N_G(W).            \tag{8}
\]

Take a subgroup \(X\) of prime order \(s\) in \(C_{B_T}(WR)\).
Choose a \(WR\)-invariant Sylow \(S\) at \(s\) in \(B_T\)
containing \(X\), by coprime action. For detail, \(WR\)
has order prime to \(|B_T|\). Take its invariant Sylow
in \(N_{B_T}(X)\) at \(s\), and enlarge by the same
normalizer argument until Sylow in \(B_T\). For a solvable
coprime action such an invariant Sylow exists by applying
Hall containment to the acting group in the semidirect
product, adjoining the target prime to its set of primes.
The intersection with the acted-on normal subgroup is the
required invariant Sylow.

The group \(C_S(R)\) is cyclic. Otherwise the
[cyclic-centralizer test](../B1/sigma-core.md#4-two-dimensional-subgroups)
would make \(T\) unique over \(C_G(R)\), hence
\(N_G(R)\le T\), impossible since \(R\) is the subgroup
of order \(r\) of a cyclic Sylow in \(T\) at an external
prime. In particular the unique subgroup of order \(s\)
in \(C_S(R)\) is \(X\).

We prove that \(W\) centralizes \(S\). Use the characteristic
subgroup \(D\le S\) of largest order with \([D,S]\le Z(D)\)
and \(U=\{u\in D:u^s=1\}\) from
[plane action, §4](../B1/plane-action.md). That construction
uses only that \(s\) is odd. It gives \(C_S(D)\le D\),
\(U\) characteristic of exponent dividing \(s\) and class
at most two, and the pointwise stabilizer of \(U\) in
\(\operatorname{Aut}(S)\) is an \(s\)-group.

If \(W\) acts nontrivially it must act nontrivially on \(U\)
and hence on one of \(Z(U)\) and \(U/Z(U)\). Indeed differences
in a fixed central subgroup are trivial by coprimality. On
such an elementary abelian layer, split the action of \(W\)
over a finite splitting field. Each nontrivial weight has an
orbit of size \(r\) under \(R\), since \([W,R]=W\) by the
fixed-point-free difference map on \(W\). Summing a nonzero
weight vector over this orbit gives a nonzero \(R\)-fixed
vector outside the \(W\)-fixed space. The existence of such
a vector descends to the ground field by comparing dimensions
of the \(R\)-fixed and \(WR\)-fixed spaces. It lifts to an
element of \(C_U(R)\) by orbit counting on a fixed coset.
But this element would have order \(s\) and be moved by
\(W\), whereas \(C_U(R)\le X\) and \(W\) fixes \(X\).
Thus \(W\) centralizes \(S\). Now \(S\le N_G(W)\) has rank
at least three by \(s\in\alpha_T\), proving (8) by rank-three
uniqueness.

## 5. Proof of the fixed subgroup assertions

Take \(p\in\tau_1(M)\), \(X\le E\) of order \(p\), and
\(R\le C_E(X)\) of prime order \(r\). For \(r=p\) the two
subgroups coincide by cyclicity, so assume \(r\ne p\).
Suppose \(R\) moves \(C_{D_M}(X)\). Then it moves some
\(R\)-invariant Sylow \(V\) there at a prime \(q\), since
we can choose such a Sylow for each prime by coprimality,
and they generate the group by orders.

Write \(T,J,H\) as in §3. Now \(V\le H\), \(R\le J\), and
\(W=[V,R]\ne1\), so (6) gives \(p\in\beta_T\) and (7)
gives \(r\in\tau_1(T)\). Since \(V\le M\cap T\),
[Planes, assertion 3](Planes.md) makes \(V\) abelian.
Thus \(C_W(R)=1\) by coprime decomposition. Also
\(q\in\sigma_M\) gives \(q\notin\alpha_T\).
Since \(X\le C_{B_T}(WR)\), (8) forces
\[
                T\text{ unique maximal over }N_G(W).       \tag{9}
\]
Apply §2 to \(Y=W\). Case (4) is impossible since
\(1\ne X\le D_T\cap M\). Thus \(q\in\sigma_T\), so
\(q\notin\alpha_M\), and (3) gives \(M=F_M J\).
It also follows that \(r\in\tau_1(M)\). Indeed \(r\) is
external in \(M\), so a Sylow at \(r\) in \(J\) is Sylow
in \(M\), and is cyclic since \(r\in\tau_1(T)\).
Furthermore \(M'\le F_M J'\) has order prime to \(r\)
since \(r\notin\beta_M\) and \(r\nmid |T'|\).
Finally \(B_M\ne1\), since otherwise \(M=J\) by (3).

We have proved in particular that **any** instance of
movement as above has \(q\notin\alpha_M\). Therefore
\[
                         C_{B_M}(X)\le C_{B_M}(R).
\]
Indeed a failure would give such an instance at a prime
in \(\alpha_M\), using invariant Sylows of \(C_{B_M}(X)\).
Since \(r\in\tau_1(M)\) and \(X\) commutes with \(R\),
interchanging them gives equality. Call the common group
\(L\). The group \(V\) normalizes \(L=C_{B_M}(X)\), and
\(R\) centralizes \(L\). Hence \(W=[V,R]\) centralizes \(L\).
If \(L\ne1\), applying (8) in \(M\) contradicts (9).
Thus \(C_{B_M}(R)=1\).

The product \(B_M W\) now admits the fixed-point-free
action of \(R\), since \(q\notin\alpha_M\) and \(C_W(R)=1\).
It is nilpotent by the solvable fixed-point-free theorem.
Consequently \(W\) centralizes \(B_M\). But \(B_M\ne1\)
contains a rank-three elementary abelian subgroup, and
\(B_M\le N_G(W)\le T\) contradicts rank-three uniqueness.
This proves (1).

A Hall \(\tau_1(M)\)-subgroup \(K\) embeds in the abelian
quotient \(E/E'\) by its order, and its Sylow subgroups are
cyclic. Hence \(K\) is cyclic. By applying (1) in both
directions, every prime-order subgroup of \(K\) has the
same fixed subgroup on \(D_M\). Each full Sylow has this
same fixed subgroup by §3. They generate \(K\), proving
the third assertion for every nonidentity element.
\(\square\)

## 6. Finitary cost and references

The normal-factor and Sylow arguments range over subgroups
and quotients of one finite table. In (8) the critical
subgroup can be found by testing characteristic subgroups
via the permutations of \(S\). The abelian weight calculation
uses only a finite splitting field of \(X^{|W|}-1\) in
characteristic \(s\), obtained by adjoining roots of successive
irreducible factors by finite search. Orbit sums, comparison
of dimensions and fixed coset tests are bounded table
computations. Together with the bounds in the linked proofs
these constructions give finite searches or existential
trace inductions in \(I\Sigma_1\).

Compare [SigmaPrimeNormalizerNarrowRankBound](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Local/SigmaPrimeNormalizerNarrowRankBound.lean),
[TauOneThreePrimeNormalizerTransfer](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Local/TauOneThreePrimeNormalizerTransfer.lean),
[TauOnePrimeCentralizerInclusion](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Local/TauOnePrimeCentralizerInclusion.lean)
and [TauOneHallFixedCentralizer](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Local/TauOneHallFixedCentralizer.lean).
The argument uses the derived-group consequence of
length one to obtain both (3) and (6), and the same
critical-subgroup calculation on the two sides of (9).
