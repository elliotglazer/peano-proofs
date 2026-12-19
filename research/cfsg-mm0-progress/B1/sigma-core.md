# B1. Normal Hall subgroups in a maximal subgroup

Throughout, \(G\) is finite nonabelian simple of odd order
and all its proper subgroups are solvable. No classification of
its maximal subgroups is assumed. For a maximal subgroup \(M\)
let \(\pi(M)\) denote the primes dividing its order, and put
\[
\begin{aligned}
 \alpha(M)&=\{p:\operatorname{rank}_p M\ge3\},\\
 \sigma(M)&=\{p\in\pi(M):N_G(P)\le M\text{ for some }
                                   P\in\operatorname{Syl}_p(M)\},\\
 I(M)&=\pi(M)\setminus\pi(M/M').
\end{aligned}
\]
Rank is elementary abelian rank. In the definition of \(\sigma\),
the condition holds for all choices of \(P\) by conjugacy, and
normalizer growth gives \(P\in\operatorname{Syl}_p(G)\).
The maximal subgroups are nontrivial and self-normalizing by
simplicity.

**Theorem.** The following assertions hold.

* \(\alpha(M)\subseteq\sigma(M)\subseteq I(M)\) and
  \(\sigma(M)\ne\varnothing\).
* For every \(\alpha(M)\subseteq\pi\subseteq I(M)\), the
  subgroup \(O_\pi(M)\) is a normal Hall subgroup of \(M\)
  contained in \(M'\), and \(M/O_\pi(M)\) has nilpotent derived
  subgroup.
* For each \(q\in\pi(M)\setminus\sigma(M)\), a Sylow
  \(q\)-subgroup of \(M\) has a central element \(x\) of order
  \(q\) with all Sylow subgroups of \(C_{O_\alpha(M)}(x)\)
  cyclic.

We give also a uniqueness criterion for elementary abelian
subgroups of order \(p^2\).

## 1. Transfer and the first inclusions

For \(p\in\alpha(M)\) the conclusions
\(N_G(P)\le M,\ P\le M'\) hold by
[rank-three uniqueness, §5](rank-three.md).

Now let \(p\in\sigma(M)\setminus\alpha(M)\), take
\(P\in\operatorname{Syl}_p(M)\), and write
\[
 H=N_G(D(P)),\qquad
 D(P)=\bigcap\{A\le P:A\text{ abelian of maximum order}\}.
\]
We have \(P\in\operatorname{Syl}_p(G)\), so \(H\) has
\(p\)-rank at most two. Also \(1\ne Z(P)\le D(P)\) makes
\(H\) proper. By the
[small rank argument, §1](rank-three.md), the image of \(P\)
is normal in \(H/O_{p'}(H)\). Conjugacy of Sylows in the
preimage gives
\[
                H=O_{p'}(H)N_G(P).
\]
By [local fusion](../B4/LocalFusion.md), \(P\le H'\) and
\(H\) controls all fusion on \(P\). Hence \(N_G(P)\) also
controls all fusion there by the quotient adjustment in §1
of that proof. Furthermore the image of \(P\) in
\(N_G(P)/N_G(P)'\) lies in the image of
\(O_{p'}(H)\cap N_G(P)\), by projecting \(P\le H'\)
modulo \(O_{p'}(H)\). It is therefore trivial. Thus
\(P\le N_G(P)'\le M'\). This proves both inclusions.

## 2. A small solvable quotient

**Lemma.** If \(L\) is a finite solvable group of odd order
and every Sylow subgroup of its Fitting subgroup \(F\)
has rank at most two, then \(L'\le F\), and the Sylow
subgroup of \(L\) at its largest prime is normal when \(L\ne1\).

First, an odd solvable subgroup \(J\) of
\(\operatorname{GL}_2(r)\), for an odd prime \(r\), has
\(r\)-group derived subgroup. If \(r\mid |J|\), a Sylow
\(r\)-subgroup is normal by the two-unipotent argument in
[rank-three uniqueness, §1](rank-three.md). Its fixed line is
invariant, so \(J\) is triangular and the result follows.
Otherwise, over a finite splitting field any nonscalar abelian
normal subgroup gives two common eigenlines, invariant
individually by oddness. This makes \(J\) abelian. If every
abelian normal subgroup is scalar, let \(Z\) be the subgroup
of scalars in \(J\). Were \(J/Z\ne1\), a minimal normal
subgroup there would be abelian by solvability. In the
preimage all commutators are scalar of determinant one, hence
trivial by oddness. This would give a nonscalar abelian normal
subgroup, proving the assertion in this last case too. In
dimensions zero and one the assertion is immediate.

For \(R=O_r(L)\ne1\), the action of \(L\) on \(R\) induces
an action on the two characteristic sections \(Z_0,V/Z_0\)
of [the small rank proof, §1](rank-three.md). Both have
dimension at most two over \(\mathbb F_r\), and the kernel
in \(\operatorname{Aut}(R)\) of these actions is an \(r\)-group
by that proof. Consequently the image of \(L'\) on \(R\)
is an \(r\)-group.

Here are details of the passage from these actions to normal
subgroups. For a given prime \(r\), let \(B\) be the subgroup
of \(L'\) centralizing every \(O_s(L)\) with \(s\ne r\).
Then \(B\triangleleft L\) and \(B/C_B(O_r(L))\) is an
\(r\)-group. But
\[
                    C_B(O_r(L))=B\cap Z(F)
\]
by self-centralization of \(F\) in the solvable group \(L\).
The part of this kernel prime to \(r\) is central in \(B\)
since \(B\) centralizes all other factors of \(F\).
Thus \(B\) is the product of this central subgroup and a Sylow
\(r\)-subgroup, the latter characteristic in \(B\), hence
normal in \(L\). Every \(r\)-element of \(L'\) belongs to
\(B\) by the preceding action bounds, and therefore belongs to
\(O_r(L)\). This proves \(L'\le F\).

Let \(t\) be the largest prime dividing \(|L|\). For each
smaller \(s\), the orders of the two linear groups at \(s\)
have no prime divisor as large as \(t\), since odd primes of
\(s^2-1\) are smaller than \(s\). Every \(t\)-element of
\(L\) therefore centralizes \(O_s(L)\). Moreover the image
of \(L\) on \(O_t(L)\) has a normal Sylow \(t\)-subgroup,
using the two linear groups at \(t\) and the kernel bound.
Take for \(B\) this time the subgroup of \(L\) centralizing
all the other factors and inducing a member of this normal
Sylow subgroup on \(O_t(L)\). It contains all \(t\)-elements
and is normal in \(L\). The kernel argument just given proves
the last assertion of the lemma. \(\square\)

## 3. Hall subgroups

Fix \(\alpha(M)\subseteq\pi\subseteq I(M)\) and put
\(K=O_\pi(M)\), \(L=M/K\). All primes of \(F(L)\) are
outside \(\pi\) by taking preimages. Their Sylow subgroups
in \(L\) are isomorphic to Sylow subgroups in \(M\), so have
rank at most two. The lemma gives \(L'\le F(L)\), a
\(\pi'\)-group. Each \(\pi\)-prime Sylow subgroup of \(M\)
lies in \(M'\), hence in \(K\), as required. The generators
of this Hall subgroup are in \(M'\).

If \(\alpha(M)\) is empty, apply Section 2 to \(M\) itself.
Its Sylow subgroup at the largest prime is normal. For every
nontrivial Sylow subgroup \(P\) normal in \(M\), maximality
gives \(N_G(P)=M\) by simplicity. Thus \(\sigma(M)\) is
nonempty also in this case, and in fact \(I(M)=\sigma(M)\)
since \(M'\) is nilpotent. Then \(O_\sigma(M)\) is exactly
the product of the normal Sylow subgroups of \(M\).

For later use, let \(J\) be a complement to \(K\) in \(M\).
Then
\[
                               K=[K,J].                              \tag{1}
\]
Indeed the subgroup generated by \(y^{-1}y^j\) for
\(y\in K,j\in J\) is normal in \(K\), by the product rule
for these differences, and invariant under \(J\). Factoring
it out gives a direct product. As \(K\le M'\), the remaining
image of \(K\) must equal its own derived subgroup. It is
solvable, so trivial.

## 4. Two-dimensional subgroups

Call an elementary abelian group of order \(r^2\) a plane.
If a plane \(L\) is contained in an elementary abelian
subgroup \(E\) of order \(r^3\), it has a **unique maximal
overgroup**, namely that of \(E\).

Indeed put \(E\le P\in\operatorname{Syl}_r(G)\) and let \(M\)
be that maximal overgroup. It contains \(P\) and controls
fusion on \(P\), by [rank-three uniqueness, §5](rank-three.md)
and [local fusion](../B4/LocalFusion.md). For each \(x\in L^\#\)
we have \(C_G(x)\le M\), since this proper subgroup contains
\(E\). Any \(r\)-subgroup \(S\ge L\) lies in \(M\) too.
Take \(z\in Z(S)\) of order \(r\). If \(z\in L\) this follows
at once. Otherwise \(z\in C_G(L)\le M\), and
\(L\langle z\rangle\) has order \(r^3\) elementary abelian
inside \(M\). Thus \(S\le C_G(z)\le M\) by uniqueness.

For any proper subgroup \(H\ge L\) choose a Sylow subgroup
\(S\) at \(r\) in \(H\) containing \(L\), and conjugate by
\(M\) so that \(S\le P\). The group \(O_{r'}(H)\) is generated
by its centralizers of nonidentity members of \(L\) by
[coprime generation](../B4/OddPrimeSignalizer.md), hence lies
in \(M\). Each member of \(N_H(D(S))\) sends the chosen
\(z\in Z(S)\) of order \(r\) into \(P\), so lies in \(M\)
by fusion and \(C_G(z)\le M\). The formula
\(H=O_{r'}(H)N_H(D(S))\) from the local fusion proof gives
\(H\le M\), as claimed.

**Further consequence.** Let \(A=O_\alpha(M)\), and
\(x\in M\) have prime order \(q\notin\alpha(M)\). If some
Sylow subgroup of \(C_A(x)\) is noncyclic, then \(M\) is the
unique maximal subgroup over \(C_G(x)\).

Choose a plane \(L\le C_A(x)\) at such a prime \(r\), using
the plane lemma of [rank-three uniqueness, §1](rank-three.md).
There exists an \(x\)-invariant Sylow \(r\)-subgroup \(R\)
of \(A\) containing \(L\). Indeed take a largest
\(x\)-invariant \(r\)-subgroup containing \(L\). If it is not
Sylow, its normalizer in \(A\) has a larger Sylow subgroup
by normalizer growth. Some such Sylow subgroup is
\(x\)-invariant by orbit counting since \(q\nmid|A|\),
and all of them contain the original subgroup, a contradiction.
Here \(R\) has rank at least three by Section 3.

If \(L\) extends inside \(R\) to an elementary abelian
subgroup of rank three, the preceding uniqueness assertion
applies to \(L\le C_G(x)\). Otherwise every element of order
\(r\) in \(C_R(L)\) lies in \(L\). Then \(x\) centralizes
\(C_R(L)\) by the automorphism test in
[rank-three uniqueness, §1](rank-three.md). It acts trivially
on \(N_R(L)/C_R(L)\) by fixing \(L\) pointwise, hence
centralizes \(N_R(L)\) as well. Here and below, differences
lying in a subgroup fixed by \(x\) are trivial by coprimality.
If \(N_R(L)\le Y<R\) is centralized by \(x\), the differences
on \(N_R(Y)\) lie in \(C_R(Y)\le C_R(L)\), so \(x\)
centralizes \(N_R(Y)\). Normalizer growth now gives
\(R\le C_G(x)\), again proving uniqueness by rank three.

Finally take \(q\in\pi(M)\setminus\sigma(M)\) and a Sylow
\(q\)-subgroup \(Q\) of \(M\). Some element \(x\in Z(Q)\) of
order \(q\) fails the condition that \(M\) be the unique maximal
over \(C_G(x)\). Otherwise every member of \(N_G(Q)\) would
permute such elements and so normalize \(M\), forcing
\(N_G(Q)\le M\). The further consequence just proved gives the
last assertion of the theorem. \(\square\)

## 5. Bounds and comparison

The new constructions beyond the linked proofs are quotients
and subgroups of the original finite tables, the two linear
groups of dimension at most two, and the two strictly increasing
chains of \(r\)-subgroups in Section 4. The latter each have
length at most \(|G|\). The splitting in Section 2 needs only
roots of the quadratic characteristic polynomial of one
nonscalar element. All subgroup, prime set and matrix tests are
therefore bounded searches with finite computation traces.
Solvable Hall conjugacy has its usual finite proof by descent
through minimal normal elementary abelian sections and coprime
averaging. Recording partial traces of these descents gives
existential induction in \(I\Sigma_1\).

Compare [SigmaCoreNormalHallDerived](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Local/SigmaCoreNormalHallDerived.lean)
and [MinimalSimpleProperSubgroupPLengthOne](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Local/MinimalSimpleProperSubgroupPLengthOne.lean).
Here the Hall assertion works for every intermediate prime
set up to \(I(M)\). The final cyclic-centralizer assertion,
together with (1), is used in the
[length-one theorem](length-one.md).
