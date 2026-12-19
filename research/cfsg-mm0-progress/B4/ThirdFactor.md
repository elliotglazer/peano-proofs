# B4 supporting B1. Fixed points in the cyclic part of the derived complement

Use the hypotheses and notation of [CyclicTransfer](CyclicTransfer.md).
Thus \(M=D_M\rtimes E\) with \(D_M=O_{\sigma_M}(M)\),
\(F_M=O_{\beta_M}(M)\), and \(F_M\) is the Hall subgroup
for the primes at which a Sylow fails narrowness. The sets
\(\tau_i(M)\) classify the primes of \(E\) as in that paper.
Take \(E_1\) Hall at \(\tau_1(M)\), and \(E_3\) Hall at
\(\tau_3(M)\). The former is cyclic, and the latter is a
cyclic characteristic subgroup of \(E'\). In fact \(E'\)
is nilpotent with abelian Sylows, hence abelian, and every
Sylow of \(E\) at a prime of \(\tau_3(M)\) lies in \(E'\).

**Theorem.** Suppose some nonidentity element of \(E_3\)
fixes a nonidentity element of \(D_M\). Then

* \(\tau_2(M)=\varnothing\), \(E=E_3\rtimes E_1\),
  \(E_3=E'\) and \(E_1\ne1\).
* Every prime-order subgroup of \(E\) is normal in \(E\).
* Every \(1\ne x\in E\) has the same nontrivial fixed subgroup
  \(C_{D_M}(x)=C_{D_M}(E)\), and \(D_M=F_M\).

Thus all primes of \(E\) belong to \(\kappa(M)\), the cyclic
external primes having a nonidentity element with nontrivial
fixed subgroup on \(D_M\). This theorem permits \(E\) itself
to be nonabelian. The conclusion about the normality of its
prime-order subgroups will be useful without requiring
cyclicity of the whole complement.

## 1. Fixed subgroups and commuting lines

For any subgroup \(R\le E_3\) of prime order \(r\), let
\(T\) be maximal over \(N_G(R)\). The calculation of
[CyclicTransfer, §3](CyclicTransfer.md) gives \(T\) not
conjugate to \(M\), and
\[
                  E\le T,\qquad D_M\cap T=C_{D_M}(R).        \tag{1}
\]
Indeed \(E\) normalizes \(R\), and the calculation shows
that \(D_M\cap T\) centralizes \(R\). Every prime-order
subgroup of \(E_3\) lies in \(T'\) since \(E\le T\).
Consequently by (7) there, all such subgroups centralize
\(D_M\cap T\). By the cyclic Sylow fixed-subgroup assertion
there, so do their full Sylow subgroups. Hence
\[
     W=C_{D_M}(E_3)=C_{D_M}(x)\quad(1\ne x\in E_3),\qquad
                      W=D_M\cap T .                        \tag{2}
\]
For the equality at a composite order, take any prime-order
power. The hypothesis yields \(W\ne1\).

If \(E\) has a plane at an external prime, then \(T\) contains
it by (1), contrary to \(W\ne1\) and (10) of [Planes](Planes.md).
Thus \(\tau_2(M)=\varnothing\), and by the cyclic Sylow
dichotomy \(E'=E_3,\ E=E_3\rtimes E_1\). Solvability and
\(E_3\ne1\) imply \(E_1\ne1\). We have
\[
                             [E_3,E_1]=E_3,                 \tag{3}
\]
since both factors are abelian.

For \(P\le E_1\) of prime order \(p\) commuting with such
an \(R\), put \(L=C_{D_M}(P)=C_{D_M}(E_1)\).
By (1) of [CyclicTransfer](CyclicTransfer.md), \(L\le W\).
If the inclusion is strict, every prime-order subgroup of
\(E_1\) moves \(W\), by the common fixed-subgroup theorem.
Thus by (6) and (7) there
\[
                      r\in\sigma_T,\qquad
                      \pi(E_1)\subseteq\tau_1(T).
\]
Place \(E_1\) in a Hall \(\tau_1(T)\)-subgroup of \(T\)
using solvable Hall containment. Since \(1\ne R\le D_T\)
and \(P\) centralizes \(R\), the common fixed-subgroup theorem
in \(T\) gives \([E_1,R]=1\). That contradicts (3) since
the Sylow at \(r\) of \(E_3\) is cyclic and a coprime
automorphism fixing its subgroup of order \(r\) is trivial.
We have proved
\[
      [P,R]=1\quad\Longrightarrow\quad
                       C_{D_M}(E_1)=C_{D_M}(E_3).           \tag{4}
\]

## 2. A prime-order subgroup moving a line

Suppose now that \(P\le E_1\) of prime order \(p\) acts
nontrivially on \(R\le E_3\) of prime order \(r\). We keep
\(T\) as in (1). We will prove
\[
 X=C_{F_M}(P)\ne1,\qquad X\cap T=1,\qquad
 C_{D_M}(P)=X,\qquad C_W(P)=1.                              \tag{5}
\]
Here \(C_R(P)=1\). First \(R\) acts nontrivially on
\(D_M\). Otherwise it would be normal in \(M\), since \(E\)
normalizes it. The Sylow at \(r\) in \(E\) is cyclic and
Sylow in \(M\), so its normalizer would then be contained
in \(N_G(R)=M\), contrary to externality.

For each \(s\in\sigma_M\setminus\beta_M\), choose an
\(E\)-invariant Sylow \(S\) at \(s\) in \(D_M\) by coprime
action. This is a narrow global Sylow. Thus \(E_3=E'\)
centralizes \(S\) by [plane action, §4](../B1/plane-action.md)
and coprimality with \(s\). In particular \(S\le W\).
Since \(W\le M\cap T\), the Sylow \(S\) is abelian of rank
at most two by [Planes](Planes.md) and
[rank-three uniqueness](../B1/rank-three.md).
These Sylows together with \(F_M\) generate \(D_M\).
It follows that \(R\) moves \(F_M\). If \(X=1\), \(P\)
acts freely on \(F_M R\). The
[solvable fixed-point-free theorem](../B2/thompson.md)
makes this product nilpotent, forcing \(R\) to centralize
\(F_M\), a contradiction. Thus \(X\ne1\).

Moreover \(X\cap T=C_{F_M}(PR)\) by (1). A nontrivial
intersection would imply that \(M\) is the unique maximal
over \(N_G(R)\), by (8) of [CyclicTransfer](CyclicTransfer.md)
with moving group \(R\) and acting subgroup \(P\).
Here \(r\notin\alpha_M\) since \(r\) is external, and
\(F_M\le B_M=O_{\alpha_M}(M)\).
This would contradict the choice of \(T\).

Lastly \(D_M/F_M\) is abelian, since it is nilpotent with
the abelian Sylows just identified. Its full commutator
with \(E_1\) equals \(D_M/F_M\), since \(D_M=[D_M,E]\)
by [the Hall theorem, §3](../B1/sigma-core.md) and \(E_3\)
centralizes the quotient. Hence it has no nonidentity fixed
point under \(E_1\) by coprime averaging. Since
\(C_{D_M}(P)=C_{D_M}(E_1)\), this proves \(C_{D_M}(P)=X\).
Together with \(W\le T\) we get (5).

## 3. Constructing the opposite action

By (5), \(P\) acts freely on \(W\ne1\). Thus
\(W=[W,P]\le T'\) by the difference bijection. Equations
(6) and (7) of [CyclicTransfer](CyclicTransfer.md) give
\[
                       r\in\sigma_T,\qquad p\in\tau_1(T).
\]
In particular \(1\ne R\le D_T\cap M\).
For a prime \(s\mid |W|\), we have \(s\in\sigma_M\), so
\(s\notin\sigma_T\) by
[separation of the core prime sets](../B1/sigma-separation.md).
If \(s\in\tau_2(T)\), then a global Sylow at \(s\) is narrow
by [Planes, §1](Planes.md). Section 2 places a whole global
Sylow at \(s\) inside \(W\), giving a plane in \(M\cap T\)
at an external prime of \(T\). This forces \(D_T\cap M=1\)
by (10) of [Planes](Planes.md), a contradiction.
Since \(W\le T'\), we have proved
\[
                             \pi(W)\subseteq\tau_3(T).       \tag{6}
\]
The group \(W\) is nilpotent by the free action of \(P\), so
(6) makes it cyclic.

Take \(U\le W\) of prime order \(s\). Then \(P\) normalizes
\(U\) and acts freely on \(U^\#\). We have
\[
                                  N_G(U)\le M.              \tag{7}
\]
For \(s\in\beta_M\), this is (4) of
[separation](../B1/sigma-separation.md). Otherwise Section 2
puts a global Sylow inside \(W\), so the global Sylow at \(s\)
is cyclic. A maximal \(M_0\ne M\) over \(N_G(U)\) would be
nonconjugate to \(M\) and have \(s\) external by separation.
But in that case its Sylow at \(s\) has rank two by §2 of
[CyclicTransfer](CyclicTransfer.md), impossible.

Place \(UP\) inside a complement \(E_T\) to \(D_T\) by Hall
containment, using (6) and \(p\in\tau_1(T)\). Then \(U\le
E_{3,T}\) and we can choose \(E_{1,T}\) containing \(P\).
The subgroup \(U\) centralizes \(1\ne R\le D_T\), so (2)
in \(T\) gives a nontrivial \(W_T\) and
\(E_T=E_{3,T}\rtimes E_{1,T}\). In particular \(E_T\)
normalizes \(U\), giving \(E_T\le M\). Since (7) allows
\(M\) as the opposite maximal, we can apply §2 with
\(M,T\) exchanged and \(R\) replaced by \(U\). This gives
\[
                       Y=C_{F_T}(P)\ne1,\qquad Y\cap M=1.   \tag{8}
\]

## 4. Contradiction by a two-prime Hall subgroup

We give the Hall comparison of
[separation, §2](../B1/sigma-separation.md) in this setting.
Choose primes \(a\mid |X|,\ b\mid |Y|\). Then \(a\in\beta_M\),
\(b\in\beta_T\), so \(a\ne b\). In the solvable group
\(C_G(P)\) take a Hall subgroup at \(a,b\). It has a nontrivial
normal subgroup of prime-power order by solvability. Exchange
the two sides if necessary so this is an \(a\)-group.
By Hall conjugacy choose such a Hall subgroup \(H\) containing
a subgroup \(X_0\le X\) of order \(a\).

A Sylow \(S\) of \(H\) at \(a\) containing \(X_0\) lies in
\(M\). Indeed take a central subgroup \(Z\le S\) of order
\(a\). Then \(Z\le C_G(X_0)\le M\), whence
\(S\le C_G(Z)\le M\), by (4) of
[separation](../B1/sigma-separation.md). The nontrivial
normal \(a\)-subgroup of \(H\) therefore lies in \(M\), so
its normalizer is in \(M\) by the same result. In particular
\(H\le M\).

Take a subgroup of order \(b\) in \(H\). Since it commutes
with \(P\) and both primes are external in \(M\), their
product can be conjugated into \(E\) by a member of \(D_M\).
This conjugation fixes \(P\) pointwise, by projecting to
\(M/D_M\) and using the injectivity on \(E\). Hence there is
a subgroup \(Z_b\) of order \(b\) in \(C_E(P)\). By (1) of
[CyclicTransfer](CyclicTransfer.md), \(X\le C_G(Z_b)\).
But \(E\le T\) and \(b\in\beta_T\), so
\(C_G(Z_b)\le T\), contradicting (5). The argument in the
other orientation uses \(E_T\le M\) and (8). This excludes
the moving pair of §2.

## 5. Conclusion and bounds

Every prime-order subgroup \(P\) of \(E_1\) now centralizes
each prime-order subgroup of \(E_3\), hence all of \(E_3\)
by cyclicity and coprimality. It is therefore central in
\(E\). Every prime-order subgroup of \(E\) either lies in
\(E_3\) or is conjugate to such a \(P\), proving normality.
By (4) the common fixed subgroup under either factor is
\(W=C_{D_M}(E)\). Taking powers and using the cyclic Sylow
assertion for each factor gives \(C_{D_M}(x)=W\) for every
\(1\ne x\in E\), including elements of composite order.

As at the start of §2, at every prime of
\(\sigma_M\setminus\beta_M\) an \(E\)-invariant full Sylow
of \(D_M\) lies in \(W\). It is thus centralized by \(E\).
This makes \(E\) act trivially on \(D_M/F_M\), so
\(D_M=[D_M,E]\) implies \(D_M=F_M\). \(\square\)

All conjugacy choices, fixed subgroups, two-prime Hall
subgroups, and normalizer tests are bounded searches over a
single group table. The only module calculation added is
averaging in a finite abelian quotient by the order of a
coprime cyclic group. These use the same finite traces in
\(I\Sigma_1\) as the linked inputs.

Compare [Tau13CommutingPrimeFixedEquality](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Local/Tau13CommutingPrimeFixedEquality.lean),
[TauOneThreeNoncentralThirdFactorFree](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Local/TauOneThreeNoncentralThirdFactorFree.lean)
and [SigmaComplementThirdFactorNotFree](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Local/SigmaComplementThirdFactorNotFree.lean).
The argument here uses the same Hall comparison that
separates the core prime sets, after showing that the second
acting line also has cyclic Sylow subgroup in the opposite
complement.
