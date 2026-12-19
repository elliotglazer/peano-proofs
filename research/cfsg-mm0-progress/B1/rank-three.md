# B1. Rank-three uniqueness from local fusion and solvable completion

**Theorem.** Let \(G\) be finite nonabelian simple of odd order
with all proper subgroups solvable. For any prime \(p\), an
elementary abelian subgroup \(E\) of order \(p^3\) lies in exactly
one maximal subgroup. In fact all such subgroups of any fixed
Sylow \(P\) lie in the same unique maximal subgroup.

The argument uses the [odd-prime solvable completion](../B4/OddPrimeSignalizer.md)
and [local fusion](../B4/LocalFusion.md). Both results here are
used only for a hypothetical minimal counterexample, with no
appeal to the odd-order theorem. In this paper the rank at
\(p\) is the largest dimension of an elementary abelian
\(p\)-subgroup.

## 1. A rank bound in solvable groups

For any finite solvable odd-order group \(H\), put
\[
       U=O_{p'}(H),\quad \overline H=H/U,\quad
                          Q=O_p(\overline H).
\]
If \(Q\) has rank at most two, it is Sylow in \(\overline H\).
In particular, if \(H\) has rank at least three at \(p\), so
does \(Q\).

We give the finite proof. An automorphism of prime order \(s\ne p\)
of a finite \(p\)-group fixing all elements of order \(p\) is
trivial. If not, take a minimal invariant subgroup \(D\) with
nontrivial action by this automorphism \(d\). Then
\(D=[D,d]\), since otherwise \(d\) would fix each difference
\(y^{-1}y^d\), forcing its \(s\)-th power to be 1. The action
fixes \(D'\) and \(D^p\) pointwise. On either of these subgroups
conjugation by \(y\) and by \(y^d\) agrees, so both are central
in \(D\). Hence commutators are killed by \(p\), and the class-two
power formula shows the \(p\)-power map is a homomorphism since
\(p\) is odd. Each difference has \(p\)-th power 1, a contradiction
since these differences generate \(D\).

Now \(C_{\overline H}(Q)\le Q\), since \(Q\) is the Fitting
subgroup by solvability and the absence of a normal \(p'\)-subgroup
in the quotient. For the self-centralization proof see
[the core reduction, §3](core-reduction.md).
The case \(Q=1\) follows at once. In a nontrivial \(Q\) put
\[
      Z=Z(Q),\quad Z_2/Z=Z(Q/Z),\quad
      Z_0=\{z\in Z:z^p=1\},\quad V=\{v\in Z_2:v^p=1\}.
\]
Here \(V\) is a characteristic subgroup, by the class-two
formula on pairs of elements of order \(p\), whose commutator
is central of order dividing \(p\). Moreover
\([V,Q]\le Z_0\), so both \(Z_0\) and \(V/Z_0\) are elementary
abelian sections on which \(Q\) acts trivially.

Both dimensions are at most two. If \(\dim Z_0=2\), then
\(V=Z_0\), since any additional element would give rank three
with the center. If \(\dim Z_0=1\), the commutator on
\(V/Z_0\) is alternating with values in \(Z_0\). In dimension
at least three any nonzero vector has an independent vector
in the kernel of commutation with it. Their lifts together
with \(Z_0\) would give rank three.

A prime-to-\(p\) automorphism acting trivially on both sections
fixes \(V\) pointwise, since its differences on \(V\) are then
fixed elements of \(Z_0\). In the case \(\dim Z_0=2\) this
already fixes every element of order \(p\) in \(Q\). The cyclic
case is also immediate. In the remaining case choose a normal
elementary abelian plane \(L\) in \(Q\). Such a plane exists in
any noncyclic \(p\)-group at odd \(p\). Indeed choose a largest
cyclic normal subgroup \(D\), and take the inverse image \(J\)
of a central order-\(p\) subgroup of \(Q/D\). Write \(J=D\langle x\rangle\).
The conjugation by \(x\) on \(D\) has order dividing \(p\),
so fixes the subgroup of \(p\)-th powers in \(D\). For
\(|D|=p^m\) a unit of order dividing \(p\) is \(1\bmod p\),
and the binomial formula forces it to be \(1\bmod p^{m-1}\)
when \(m>1\). Thus \(J\) has class at most two with commutators
killed by \(p\). Also \(x^p\in D^p\), since otherwise \(J\)
is cyclic. The power map therefore has kernel of order \(p^2\)
characteristic in \(J\), giving the plane.

The conjugation action of \(Q\) on \(L\) is triangular with
diagonal entries 1, by choosing a fixed line. Thus
\([L,Q]\le L\cap Z\), and \(L\le V\). An automorphism fixing
\(V\) pointwise fixes all elements of order \(p\) in \(C_Q(L)\),
since they lie in \(L\) by the rank bound. For a prime-order
automorphism of order different from \(p\), the first paragraph
therefore yields trivial action on \(C_Q(L)\). The action on
\(Q/C_Q(L)\) is also trivial because \(L\) is fixed pointwise.
Each difference on \(Q\) now belongs to the fixed subgroup,
so is trivial by coprimality. We have shown that the kernel in
\(\overline H\) of the actions on the two elementary sections
is a \(p\)-group, using \(C_{\overline H}(Q)\le Q\) and Cauchy's
theorem in that kernel. It is consequently \(Q\).

Hence \(\overline H/Q\) embeds in a product of two general linear
groups in dimensions at most two over \(\mathbb F_p\). In each
projection the Sylow \(p\)-subgroup is normal. In dimension two,
two distinct order-\(p\) subgroups would have different fixed
lines. In the basis of the two lines these are the full upper
and lower unitriangular groups. Their products generate
\(\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)\)
by multiplying the upper, lower, upper elementary matrices with
entries \(1,-1,1\), respectively, impossible at odd order.
In dimensions zero and one the claim is immediate. Intersecting
the product of the two normal Sylow subgroups with
\(\overline H/Q\) therefore gives a normal Sylow there. It must
be trivial by the definition of \(Q\). This proves the rank bound.

## 2. Balance and a common subgroup in a Sylow group

For a nonidentity \(p\)-element \(a\in G\) put
\[
                              Y_a=O_{p'}(C_G(a)).
\]
If \(a,b\) commute then \(C_{Y_a}(b)\le Y_b\).
Here are details of the solvable calculation. For a solvable
group \(H\) and a \(p\)-element \(a\) of \(H\),
\[
          O_{p'}(C_H(a))=C_{O_{p'}(H)}(a).                          \tag{1}
\]
One inclusion is immediate. With \(U,\overline H,Q\) as in
Section 1, let \(J\) be the image of \(O_{p'}(C_H(a))\) in
\(\overline H\). The map \(C_H(a)\to C_{\overline H}(\bar a)\)
is onto by fixed-point lifting on the cosets of \(U\), of size
prime to \(p\). Thus \(J\) is normal in this last centralizer
and centralizes its normal \(p\)-subgroup \(C_Q(\bar a)\).

For a \(p\)-group \(R\), commuting actions of a \(p\)-group
\(A\) and a \(p'\)-group \(J\) satisfy the following implication.
If \(J\) fixes \(C_R(A)\) pointwise then it fixes \(R\)
pointwise. In the abelian case the commutator summand \([R,J]\)
has no \(J\)-fixed points by averaging, whereas any nontrivial
such summand has nonidentity \(A\)-fixed points. In the general
case apply this first to \(Z(R)\), on which \(J\) thus acts
trivially. If \(xZ(R)\) is \(A\)-fixed, then for each \(j\in J\)
the difference \(x^{-1}x^j\) is \(A\)-fixed, since \(x^a\)
differs from \(x\) by a central member fixed by \(J\) for
\(a\in A\). So that difference is fixed by \(j\) and is trivial
by coprimality. Now apply induction in \(R/Z(R)\) and use the
same fixed-difference argument. This proves the implication.
Applied to \(R=Q,\ A=\langle\bar a\rangle\), it gives
\(J\le C_{\overline H}(Q)\le Q\), so \(J=1\), proving (1).

Use (1) with \(H=C_G(b)\). The subgroup \(C_{Y_a}(b)\)
is normal of order prime to \(p\) in \(C_H(a)\), proving balance.

For an elementary abelian \(E\) of order \(p^3\), the
[odd-prime completion theorem, §1](../B4/OddPrimeSignalizer.md)
therefore gives a solvable \(p'\)-group
\[
                         W(E)=\langle Y_a:a\in E^\#\rangle .
\]
For every plane \(L\le E\) this same subgroup is generated by
the \(Y_a\) for \(a\in L^\#\), by coprime generation on
\(W(E)\), since \(C_{W(E)}(a)=Y_a\). Any two elementary
abelian subgroups of rank three in a fixed Sylow \(P\) give
the same subgroup \(W(P)\). To see it, take a normal plane
\(L\) in \(P\) by Section 1. For any such \(E\le P\),
\(C_E(L)\) has rank at least two since the \(p\)-part of
\(|\operatorname{GL}_2(p)|\) is \(p\). The elementary abelian
group \(L C_E(L)\) has rank at least three. If its rank were
two, \(C_E(L)=L\le E\), forcing \(C_E(L)=E\). All rank-three
subgroups in a larger elementary abelian group are connected
by passing between subgroups sharing a plane, by exchanging
one basis vector at a time. Thus the plane \(L\) gives the
same generated group as \(E\) in every case. Conjugation by
\(G\) respects all these constructions.

## 3. The case \(W(P)\ne1\)

Put \(M=N_G(W(P))\). It is proper by simplicity and contains
\(P\). Let \(H\) be any proper subgroup of \(G\) containing
\(E\le P\) of order \(p^3\) elementary abelian. Choose a Sylow
\(S\) of \(H\) containing \(E\), and a global Sylow \(P_1\)
containing \(S\). Then \(W(P_1)=W(P)\) by \(E\).

We have \(O_{p'}(H)\le M\). In fact this solvable \(p'\)-group
is generated by its centralizers of planes in \(E\), by the
coprime-generation argument in
[the completion proof, §1](../B4/OddPrimeSignalizer.md).
An element centralizing such a plane normalizes \(W(P)\)
since its \(Y_a\) already generate \(W(P)\).

Let \(J\) be the preimage of the \(p\)-core of \(H/O_{p'}(H)\)
and \(R=S\cap J\). Then \(J=O_{p'}(H)R\) and \(R\) has rank
at least three by Section 1. Every element normalizing \(R\)
takes an elementary abelian subgroup of rank three in \(R\)
to another in \(R\), so normalizes \(W(P_1)=W(P)\). Sylow
conjugacy in \(J\) now gives
\[
                     H=O_{p'}(H)N_H(R)\le M .
\]
This proves the theorem in this case.

## 4. The case \(W(P)=1\)

For any nontrivial \(p\)-group \(R\), let \(D(R)\) be the
intersection of its abelian subgroups of maximum order, which
contains \(Z(R)\). Put \(M=N_G(D(P))\), proper by simplicity.
The [local fusion theorem](../B4/LocalFusion.md) states that
\(M\) controls all fusion of subgroups of \(P\), and uses
the local formula
\[
               H=O_{p'}(H)N_H(D(S))                                  \tag{2}
\]
for \(H<G\) with nontrivial Sylow \(p\)-subgroup \(S\).

**Claim.** If \(a\in P^\#\) belongs to an elementary abelian
subgroup of order \(p^3\) in \(P\), then \(C_G(a)\le M\).

First, this holds for any \(z\in Z(P)\) of order \(p\).
Such a \(z\) belongs to an elementary group of rank three,
by adjoining \(z\) to \(E\) and choosing a subspace.
Thus \(O_{p'}(C_G(z))=Y_z=1\), and (2) with \(S=P\) proves
this case.

For general \(a\) in the claim, conjugate a Sylow subgroup of
\(C_G(a)\) containing \(a\) into \(P\). Its new position is
\(C_P(a_1)\) for the new element \(a_1\). Fusion control gives
an element of \(M\) taking \(a\) to \(a_1\), so it suffices
to prove the claim at \(a_1\). The \(p'\)-core of \(C_G(a_1)\)
is trivial by conjugacy from \(Y_a=1\). Consequently (2)
gives normality of \(D(C_P(a_1))\) in \(C_G(a_1)\). This
normal subgroup contains \(Z(P)\). Fix the \(z\) above.
Every \(h\in C_G(a_1)\) sends \(z\) into \(P\). Fusion control
on \(\langle z\rangle\) and \(C_G(z)\le M\) give \(h\in M\),
proving the claim.

Let \(H,S,P_1\) be as in Section 3. First \(P_1\le M\).
Indeed for an element \(w\in Z(P_1)\) of order \(p\),
\(w\in C_G(E)\le M\) by the claim. Conjugate \(E\langle w\rangle\)
into \(P\) within \(M\). Applying the claim there and conjugating
back gives \(C_G(w)\le M\), hence \(P_1\le M\). Conjugate all of
\(H,S,P_1,E\) inside \(M\) so that \(P_1=P\).

The group \(O_{p'}(H)\) lies in \(M\) by generation by
centralizers of nonidentity members of \(E\) and the claim.
Finally take \(w\in Z(S)\) of order \(p\). It belongs to an
elementary abelian subgroup of rank three in \(E\langle w\rangle\),
so \(C_G(w)\le M\) by the claim. Every member of
\(N_H(D(S))\) sends \(w\) into \(P\), hence belongs to \(M\)
by fusion and this centralizer containment. Formula (2)
now gives \(H\le M\). In both cases every proper overgroup
of \(E\) is contained in one specified proper subgroup \(M\).
It follows that \(M\) itself is maximal and unique. \(\square\)

## 5. Consequences

If a maximal subgroup \(M\) has rank at least three at \(p\),
a Sylow \(p\)-subgroup \(P\) of \(M\) is Sylow in \(G\).
Indeed its normalizer is proper and contains a rank-three
subgroup of \(M\), so is contained in \(M\). Normalizer growth
gives the conclusion. Also \(N_G(D(P))\le M\), since that
normalizer contains \(P\). By
[local fusion, §3](../B4/LocalFusion.md) we have \(P\le M'\).
Any proper subgroup of \(G\) containing an elementary abelian
subgroup of rank three at this prime is contained in a conjugate
of \(M\) by Sylow conjugacy and the common maximal of the theorem.
In particular for any other conjugacy class of maximals the
rank at \(p\) is at most two.

## 6. Arithmetic cost and source comparison

Every induction in Sections 1–4 uses either the order of a
\(p\)-subgroup, or the coprime action and completion inductions
of the linked proofs. The elementary sections use masks in a
group table or quotient table with at most \(|G|\) elements.
All maps on \(V/Z_0\) and \(Z_0\) used for the rank test are
finite conjugation matrices. In Section 2 a path of exchanges
between rank-three subspaces inside an elementary abelian
group has length at most three by increasing the dimension of
intersection. The ordinary finite-table checks therefore give
existential trace inductions in \(I\Sigma_1\).

Compare [RankThreeUniquenessMaximalOvergroup](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/OddOrder/RankThreeUniquenessMaximalOvergroup.lean)
and [AlphaPrimesInSigmaPrimes](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Local/AlphaPrimesInSigmaPrimes.lean).
The proof here uses solvable completion directly at elementary
rank three, with a separate argument when the completed subgroup
is trivial. It does not require the source's intermediate analysis
of self-centralizing abelian subgroups of Sylows.
