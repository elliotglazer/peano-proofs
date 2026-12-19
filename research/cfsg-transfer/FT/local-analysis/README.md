# Local analysis for the noncoherence step

**Paper argument for review.** The target is the subgroup input to
[the induced-family assertion][goal], including the alignment of its
particular witnesses. The ambient hypothesis throughout is that \(G\)
is a finite nonabelian simple group of odd order and **every proper
subgroup of \(G\) is solvable**. The argument is internal to this
one hypothetical group. No odd-order solvability theorem or final
exclusion of a pair is used.

## 1. Statement supplied to the character argument

Use \(X^\#=X\setminus\{1\}\), \(x^g=g^{-1}xg\), and \(\pi(X)\) for
the prime divisors of \(|X|\). For a set \(V\), write \(V^X\) for
the union of its conjugates by members of \(X\). Let \(M\) be maximal
of [type III, IV or V][types] with the given
[witness][witness] \((M,U,W_1,W_2)\). Write
\[
        A=W_1,\quad B=W_2,\quad K=M',\quad e=|A|,\quad p=|B|.
\]
Subject to the local papers listed in §2, the following hold.

1. \(K\) is a normal subgroup of \(M\) and a Hall subgroup of
   \(G\). We have \(M=K\rtimes A\), \(A,B\) nontrivial cyclic of
   coprime orders, \(p\) prime, and
   \(C_K(a)=B\le K'\) for every \(a\in A^\#\).
2. There is a nonconjugate maximal \(N\) of type II with
   \[
          N=H\rtimes(E\rtimes B),\qquad N'=HE,\qquad
          H=\operatorname{hallCore}(N)=\operatorname{hallCore}(N').
   \]
   Here \(H\) is nilpotent, normal in \(N\), Hall in \(G\), and
   \(H\cap H^g=1\) for \(g\notin N\). We have \(A\le H\),
   \(E\ne1\) abelian, \(C_E(b)=1\) and \(C_H(b)=A\le N''\)
   for all \(b\in B^\#\). In particular \(C_{HE}(b)=A\).
   The orders of \(H,E,B\) are pairwise coprime. An explicit
   type II witness has factors \((N,E,B,A)\).
3. \(M\cap N=Z=A\times B\). The mixed set \(Z_0=A^\#B^\#\)
   is nonempty. Every \(g\) taking one of its members to another
   lies in \(Z\). In particular its normalizer and its element
   centralizers in \(G\) are exactly \(Z\).
4. On \(K^\#\) the canonical packet at \(x\) is \(xJ_x\), where
   \(C_G(x)=J_x\rtimes C_M(x)\) and \((|J_x|,|M|)=1\).
   The packets admit the [Dade data][dade] on
   \(K^\#\cup Z_0^M\), with trivial subgroup on \(Z_0^M\).
   The total packet support \(\Delta_M\) over \(K^\#\) is disjoint
   from both \(((N')^\#)^G\) and \(Z_0^G\). In particular it is
   disjoint from \(X_N^G\), where
   \[
             X_N=\{x\in(N')^\#: C_H(x)\ne1\}.
   \]
   On \(X_N\cup Z_0^N\) every returning conjugator belongs to \(N\).
   All signalizers for this second Dade datum can be taken trivial.

These data are common to the [free-action case](../FrobeniusPartner.md)
and to the opposite case \(C_H(x)\ne1\) for some \(x\in E^\#\).
In the latter case the fixed point may already be taken at a
prime-order power of \(x\). The two support sets for the crossed
argument are \(\Delta_M\) and \(X_N^G\). Adding the full mixed set
to *both* would destroy their disjointness.

## 2. Inputs from the minimal group

For a maximal \(L\), define
\[
 \sigma_L=\{r\mid |L|:N_G(R)\le L
                     \text{ for }R\in\operatorname{Syl}_r(L)\},
 \qquad D_L=O_{\sigma_L}(L).
\]
Here \(r\) runs over primes. The condition is independent of the
Sylow choice by conjugation in \(L\). A prime of \(L\) outside
\(\sigma_L\) is external. Call \(L\) ordinary if its cyclic external
Sylows act freely on \(D_L^\#\). The **positive** maximals in this
note are exactly those with \(\kappa(L)\ne\varnothing\), namely the
others. A plane at \(r\) is an elementary abelian subgroup of order
\(r^2\). A Sylow subgroup is narrow if it has elementary abelian
rank at most two or has a maximal elementary abelian subgroup of
rank two. Put \(\beta_L=\{r\mid |L|:\text{the Sylow at }r
\text{ is not narrow}\}\).

The following earlier paper lemmas are dependencies of this proof.
Section 8 identifies the source statements used in the comparison.

* [Rank three](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/rank-three.md),
  [normal Hall subgroups](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/sigma-core.md),
  [length one](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/length-one.md) and
  [separation §§1–3](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/sigma-separation.md) give \(1\ne
  D_L\le L'\), Hall at \(\sigma_L\) in both \(L\) and \(G\).
  For a complement \(F\) we have \(D_L=[D_L,F]\).
  The \(\sigma\)-sets of nonconjugate maximals are disjoint.
  The normalizers of global Sylows control fusion at their prime.
  In particular \(L\) controls fusion of subgroups of \(D_L\).
  Every normal Sylow of \(L\) belongs to \(D_L\), since its
  normalizer contains \(L\) and is proper by simplicity.
* [Plane action](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/plane-action.md),
  [rank two](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B4/RankTwoSylow.md) and
  [planes (6), (10)](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B4/Planes.md) give abelian external
  Sylows of rank at most two. For a noncyclic one, its plane is
  maximal elementary abelian in \(G\), is normal in every complement
  containing it, and has at least two lines acting freely on
  \(D_L^\#\). In that case \(D_L\) is nilpotent. Every other
  maximal containing the plane meets \(D_L\) trivially.
  At \(r\in\sigma_L\) every noncyclic \(r\)-subgroup of \(L\)
  has its normalizer in \(L\).
* [Cyclic transfer §§1–2](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B4/CyclicTransfer.md) proves
  \(L'O_{r'}(L)/O_{r'}(L)\) is an \(r\)-group for narrow \(r\).
  At \(r\in\sigma_L\) the narrowness test agrees with that in \(G\).
  If \(r\in\beta_L\), every order-\(r\) subgroup in \(D_L\)
  belongs to a rank-three elementary abelian group in \(L\).
  Indeed adjoin a central line to obtain a plane, using any
  independent line if the original one is central. Then extend
  the plane. Thus the centralizer of that order-\(r\) subgroup
  has \(L\) as unique maximal overgroup.
* [Third factor](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B4/ThirdFactor.md),
  [the complement theorem](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B4/KappaComplement.md) and
  [the reciprocal pair](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/kappa-pair.md) give the following
  data before the character argument. In a positive \(L\), choose
  \[
    L=D_L\rtimes(V_L\rtimes Q_L),\quad
    Q_L\text{ Hall at }\kappa(L),\quad
    A_L=C_{D_L}(Q_L).
  \]
  Both \(Q_L,A_L\) are nontrivial cyclic. The group \(V_L\)
  is abelian and Hall at the remaining external primes. For
  \(b\in Q_L^\#\), \(C_{V_L}(b)=1\) and
  \(C_{D_L}(b)=A_L\le L''\). Thus
  \(L'=D_LV_L\) by the commutator identity for \(D_L\) and
  \([V_L,Q_L]=V_L\). For each prime-order \(Y\le A_L\), \(L\)
  is unique over \(C_G(Y)\), and \(N_G(Y)\le L\).
  When \(V_L\ne1\), \(\beta_L=\sigma_L\), \(D_L\) is nilpotent
  and \(|Q_L|\) is prime.
* Positive maximals, if present, form exactly two conjugacy classes.
  Representatives \(L,T\) may be chosen with \(Q_L=A_T\),
  \(A_L=Q_T\) inside one direct product \(A_L\times Q_L\).
  Its mixed set has the returning-conjugator property of §1.
  At least one of \(V_L,V_T\) is nontrivial. This uses the
  **counting** argument in [the reciprocal pair §§4–5](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/kappa-pair.md),
  including the all-trivial alternative. That count uses only
  the packets of [separation §4](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/sigma-separation.md)
  and does not assume the Dade data proved below.

A normal Hall subgroup is characteristic in its normalizer since
every subgroup involving only its primes maps trivially to the
quotient. Solvable Hall conjugacy and fixed-point lifting are used
as in [finite reasoning](../finite-reasoning/Hall.md) and
[the B1 foundations](../../B1/foundations.md). The nilpotence
implication for a solvable odd group with a fixed-point-free
automorphism of odd prime order is [Lemma 2.2](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/odd-order.md)
applied to the semidirect product. In this use the automorphism
acts on a group of order prime to it.

The signalizer argument behind rank-three uniqueness is
[odd-prime completion §1](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B4/OddPrimeSignalizer.md).
It minimizes over sections of this one \(G\) containing an
elementary abelian \(r^3\). Every \(r'\)-subgroup of each such
section is solvable, since its preimage is in a proper subgroup
of \(G\) or the section is \(G\) and the subgroup is proper.
The order formula and prime deletion are used only in this domain.
If the values involve two distinct primes, one is at least five
and [the normalizer formula](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B4/Normalizer.md) applies.
The one-prime case closes by transitivity. At 3 the separate
[odd prime-field argument](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B4/Three.md) supports
[local fusion](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B4/LocalFusion.md). This separates the
rank-three action from both global odd-order solvability and
the different signalizers \(J_x\) of §6.

## 3. A third maximal subgroup controls the inner complement

**Lemma.** Let \(L,T\) be paired representatives as in §2 with
\(V_L=V\ne1\). Write \(Q=Q_L=A_T\) of prime order \(p\).
For \(r\mid |V|\), let \(R\) be the Sylow \(r\)-subgroup of \(V\).
If \(S\) is maximal over \(N_G(R)\), then \(S\) is ordinary,
\(D_S\) is nilpotent, and
\[
  V=D_S\cap L,\qquad VQ=S\cap L,\qquad N_G(V)\nleq L.       \tag{1}
\]
In particular \(\pi(V)\subseteq\sigma_S\) and this set of primes
is disjoint from both \(\sigma_L\) and \(\sigma_T\).

First, \(VQ\le N_G(R)\le S\), since \(R\) is characteristic in
\(V\). The group \(S\) is not conjugate to \(L\). Otherwise \(R\)
would be Sylow in \(S\) by order and \(r\in\sigma_S=\sigma_L\),
contrary to \(r\) external in \(L\). Nor is \(S\) conjugate to
\(T\). Indeed \(p\in\sigma_T\), and the Sylow at \(p\) of \(D_T\)
is normal there. When \(V_T\ne1\) this follows from nilpotence.
When \(V_T=1\) use [the prime fixed-subgroup lemma, §1](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/prime-core.md)
with the group \(D_T=[D_T,Q_T]\), the cyclic complement \(Q_T\)
and the common fixed subgroup \(A_T=Q\) of order \(p\).
The length-one assumption there holds for \(D_T\) by
[the length-one theorem](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/length-one.md). Consequently if
\(S\) were such a conjugate, \(Q\) would lie in its normal Sylow
at \(p\). Then \(V=[V,Q]\) would lie there too, impossible.
By §2, \(S\) is ordinary and \(p\notin\sigma_S\).
Its normal Hall subgroup \(D_S\) is nilpotent. A noncyclic
external Sylow gives this by the plane theorem. If they are
all cyclic, take a prime-order element in one of them and apply
solvable fixed-point-free nilpotence.

**Placement of \(V\).** Suppose \(s\in\pi(V)\setminus\sigma_S\).
Put the Sylow \(V_s\) and \(Q\) together in a complement \(F\)
to \(D_S\) by Hall containment, using \(V_sQ\le S\). If \(p\)
is a noncyclic external prime of \(S\), there is a normal plane
of \(F\) containing \(Q\). Hence
\([V_s,Q]\) is contained in that plane and in \(V_s\), contradicting
\([V_s,Q]=V_s\). Thus \(p\) has cyclic Sylows in \(S\), so \(Q\)
acts freely on \(D_S^\#\) by ordinariness. It acts freely on the
nonidentity elements of \(D_S V_s\) as well, first by projection
and then in the kernel. This group is nilpotent. Thus \(V_s\)
centralizes \(D_S\), which makes the external Sylows at \(s\)
in \(S\) noncyclic.

Let \(J\triangleleft F\) be the plane of such a Sylow containing
the order-\(s\) elements of \(V_s\). It cannot be centralized
by \(Q\), since \(Q\) acts freely on \(V_s^\#\). If \(Q\) acts
freely on \(J^\#\), the same nilpotence argument applied to
\(D_S J\) makes \(J\) centralize \(D_S\), contradicting the free
lines on \(J\). Thus \(Y=C_J(Q)\) is a line, and \(Q\) moves \(J\).

Choose a global Sylow at \(s\) containing \(J\), and a maximal
\(P\) over its normalizer. Then \(s\in\sigma_P\) and \(J\le D_P\).
By the plane theorem \(F\le N_G(J)\le P\). In particular \(Q\le P\).
Since \(J\) is maximal elementary abelian in \(G\), \(s\) is
narrow. If \(Q\le P'\), then \(Q\le O_{s'}(P)\) by §2.
As \(Q\) normalizes \(J\), this forces \([J,Q]=1\).
Thus \(p\) is external in \(P\). There are two possibilities.

* If its Sylows in \(P\) are noncyclic, a plane through \(Q\)
  and the nontrivial \(Y\le D_P\) lie in \(C_G(Q)\).
  By the plane intersection property, \(P\) is unique maximal
  over \(C_G(Q)\). That unique maximal is \(T\) since \(Q=A_T\),
  contradicting \(p\in\sigma_T\).
* Otherwise the fixed line \(Y\) gives \(p\in\kappa(P)\).
  Thus \(P\) is conjugate to \(L\) or \(T\). Conjugacy to \(T\)
  is ruled out by \(p\) external in \(P\), and conjugacy to \(L\)
  by \(s\in\sigma_P\setminus\beta_P\) and
  \(\sigma_L=\beta_L\).

Hence \(V\le D_S\). Separation and \(p\notin\sigma_S\) now give
\(D_S\cap L=V\) by Hall order. Every element of \(S\cap L\)
therefore normalizes \(V\). We have \(C_{D_L}(V)=1\), since at
any prime of \(V\) there is a free element, by the free lines
or by exclusion from \(\kappa(L)\) for a cyclic Sylow. Since
\(D_L\) is normal and disjoint from \(V\), this gives
\(N_L(V)=VQ\). Finally, if \(V=D_S\), then \(S\) normalizes \(V\).
If \(V<D_S\), nilpotence gives \(N_{D_S}(V)>V\), again providing
a normalizer element outside \(L\). This proves (1).

## 4. Which local types can occur at the two places

Write \(Y_L\) for the product in \(L\) of its normal Sylows
and \(F(L)\) for its Fitting subgroup. This distinction is important
in the [witness][witness]. Always \(Y_L\le D_L\) by §2.

**Recognition of the given witness.** For any witnessed maximal
\((L,U,W_1,W_2)\), \(L=L'\rtimes W_1\) and \(W_1\) is a cyclic
Hall subgroup. Every prime in \(\pi(W_1)\) is external since
\(D_L\le L'\). The nontrivial \(W_2\le Y_L\) is fixed by every
member of \(W_1\). Thus \(\kappa(L)\ne\varnothing\). From §2
\(L'=D_L V_L\), so \(W_1\) has order \(|Q_L|\). By Hall
conjugacy we can and do choose the pair with \(Q_L=W_1\).
Then \(W_2=A_L\), by \(C_{L'}(w)=W_2\) and \(C_{V_L}(w)=1\)
for \(w\in W_1^\#\). In particular we have identified the given
subgroups, not just their orders.

The two alternatives for the inner group \(V_L\) distinguish the
needed types.

* If \(V_L=1\), then \(L'=D_L\). A nontrivial nilpotent
  complement \(U\) of \(Y_L\) in \(L'\) has a characteristic
  Sylow subgroup \(U_s\) which is Sylow in \(L\). Indeed \(Y_L\)
  is Hall in \(L\) and \(D_L\) is Hall in \(L\). Thus
  \(N_G(U)\le N_G(U_s)\le L\) by \(s\in\sigma_L\).
  This excludes type II, which requires a nontrivial complement
  escaping \(L\).
* If \(V_L\ne1\), then \(D_L\) is nilpotent and normal Hall,
  so \(Y_L=D_L\). Each complement \(U\) in the witness is conjugate
  to \(V_L\) inside \(L'\) by solvable Hall conjugacy. Hence it is
  nontrivial abelian with normalizer escaping \(L\) by §3. Types
  III, IV and V are all excluded.

These exclusions hold for **every** witness, including a different
one exhibiting the type. In the first case one does not assume the
source witness \(U\) is trivial. In fact types III and IV require
\(U\ne1\), whereas the external \(V_L\) is trivial in both cases.

No witnessed maximal is of type I. Indeed an
[exponent-preserving free subgroup][localfrob] of a complement to
\(Y_L\) would have order divisible by every prime of \(W_1\).
Every subgroup of order such a prime is \(L\)-conjugate to the
corresponding line of the cyclic \(W_1\), which fixes \(W_2\ne1\).
This contradicts freeness on \(Y_L^\#\).

Apply this to the given \(M\) of type III, IV or V. We have
\(V_M=1\), so \(K=M'=D_M\). Taking its partner \(N\) gives
\(V_N=E\ne1\), \(Q_N=B\), \(A_N=A\), and \(H=D_N\).
In particular \(|B|\) is prime, with no primality assumption
about \(|A|\). The groups \(H,K\) are Hall in \(G\) by §2.
Equation (1) gives
\[
    \pi(E)\cap(\sigma_M\cup\sigma_N)=\varnothing,\quad
    \pi(E)\cap\pi(M)=\varnothing,\quad
    \sigma_M\cap\pi(N')=\varnothing .                         \tag{2}
\]
Indeed \(\pi(A)\subseteq\sigma_N\), \(\pi(B)\subseteq\sigma_M\).
In particular \(M\cap N=AB\). Its intersection with \(H\) has
order at most \(|A|\), since \(M/K\) has that order and
\((|K|,|H|)=1\). Its image in \(N/H\) has order at most \(|B|\)
by the middle equality in (2). The product \(AB\) already lies
in the intersection. The mixed set assertion follows from §2.

## 5. The actual type II witness

We check the extra clauses to show that \(N\) really is of type II
in [the pinned sense][types]. This step works for every positive
maximal with nontrivial \(V_L\). Its proof also gives the
returning-conjugator property for the full type II support.

Since \(\sigma_N=\beta_N\), a prime-order subgroup in \(H\)
has \(N\) as unique maximal over its centralizer. If such a subgroup
lies in \(H^g\) too, uniqueness implies \(N=N^g\) and \(g\in N\).
Thus \(H^\#\) is a trivial-intersection set with normalizer \(N\).
In particular \(H\) is noncyclic. We have \(Y_N=H\).
Moreover \(Y_{N'}=H\) as well. At a prime of \(E\), a normal
Sylow of \(N'=HE\) would centralize \(H\), whereas the Sylow in
\(E\) contains a free element. These Sylows are conjugate in \(N'\).

Put \(C=C_E(H)\). Then \(C\) is normal in \(N\), since it is
invariant under \(EB\) and centralizes \(H\). Also
\[
       F(N)=H\times C=H C_N(H),\qquad N''\le H\le F(N)\le N'.
\]
Indeed the image of \(F(N)\) in \(EB\) is nilpotent normal,
so lies in \(E\). Otherwise it contains a conjugate of \(B\)
and then \(E=[E,B]\), impossible by the free action on \(E^\#\).
As \(H\) is normal nilpotent, \(F(N)\) contains \(H\) and its other
Sylow factors centralize \(H\). An element of \(HE\) centralizing
\(H\) projects to an element of \(E\) inducing an inner automorphism
of \(H\), necessarily trivial by coprime orders. Finally \(C_N(H)\)
has no element projecting outside \(E\), since otherwise its image
is normal in \(EB\) and contains \(E\), contrary to the free
element of \(E\). This proves the equalities. The bound on \(N''\)
uses \(N'/H=E\) abelian.

For each \(s\mid |C|\), the Sylow \(C_s\) is cyclic. Otherwise
its plane in \(E\) would centralize \(H\), contrary to the free
lines. Its unique order-\(s\) subgroup is normal in \(N\), hence
has normalizer \(N\). An intersection of \(F(N)\) with \(F(N)^g\)
containing such an order-\(s\) element forces \(g\in N\).
At the other primes use the assertion for \(H\). Thus \(F(N)^\#\)
has the required trivial intersections and exact normalizer.
All clauses of the witnessed configuration now hold for
\((N,E,B,A)\), including \(A\le H\cap N''\) and
\(C_{N'}(b)=A\) for \(b\in B^\#\).

For [the local Frobenius-type predicate][localfrob] on \(HE\)
take \(E_1=E\) as the normal abelian subgroup containing the
inertias in \(E\). We also need a free subgroup \(E_0\) of
**full exponent**, which can be proper. At each prime \(s\mid|E|\)
we exhibit a cyclic subgroup of maximum exponent acting freely
on \(H^\#\). For cyclic \(E_s\) this is immediate from
\(s\notin\kappa(N)\). For noncyclic \(E_s\) of exponent \(s^a\),
its nonzero subgroup of \(s^{a-1}\)-st powers is in the plane
\(\Omega_1(E_s)\). If this subgroup is the whole plane, lift
a generator of any free line. If it is a single line, the line
is characteristic in \(E_s\). Its normalizer is not contained
in \(N\), since \(s\) is external and \(E_s\) is Sylow in \(N\).
It must act freely. Otherwise its centralizer would contain both
the plane and a nontrivial part of \(H\), so would have unique
maximal \(N\) by the plane intersection property. Its normalizer
would then lie in \(N\). Lift a generator of this line. Any
nonidentity power in the resulting cyclic subgroup has a power
on the chosen line, so acts freely. Multiplying the chosen cyclic
subgroups at the separate primes gives the required \(E_0\) by
commutativity and coprime orders. This argument is valid also
for a plane of exponent \(s\).

This gives all the [type II clauses][types], including
\(N_G(E)\nleq N\) by (1). In particular one must still distinguish
a free \(E\) from a nonfree \(E\) in the character argument.

## 6. Identifying the canonical signalizer

For this section let \(L\) be any maximal subgroup. For
\(x\in D_L^\#\), take \(P\le\langle x\rangle\) of prime order
\(r\), and put \(R=N_G(P)\). If \(R\le L\), put \(J_x=1\).
Otherwise take a maximal \(S\ge R\). By
[separation, (5)–(6)](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/sigma-separation.md),
\[
  S=D_S\rtimes(L\cap S),\qquad
  C_G(x)=J_x\rtimes C_L(x),\qquad J_x=C_{D_S\cap R}(x).       \tag{3}
\]
Here \(S\) is not conjugate to \(L\), \(D_S\) is nilpotent and
\(r\) is external with noncyclic Sylows in \(S\). Indeed the
projection to \(L\cap S\) fixes \(x\), and therefore carries
\(C_G(x)\le R\) into \(C_L(x)\). The centralizer formula also
holds when \(R\le L\).

**Positive \(L\).** We have
\[
                         (|J_x|,|L|)=1.                       \tag{4}
\]
For \(V_L\ne1\) every \(r\in\sigma_L\) belongs to \(\beta_L\),
so \(R\le L\) by uniqueness over \(C_G(P)\). If \(V_L=1\),
the partner \(T\) has \(V_T\ne1\), and the only external primes
of \(L\) divide \(|Q_L|=|A_T|\), with \(A_T\le D_T\).
The only primes in \(\sigma_L\) that can occur in \(T\) divide
\(|Q_T|\), by §3. Their Sylows in \(T\) are cyclic. Thus the
\(S\) of (3) is conjugate to neither \(L\) nor \(T\), since
it has a noncyclic Sylow at \(r\in\sigma_L\). Separation gives
\(\sigma_S\cap\pi(L)=\varnothing\), proving (4).

**Additional argument for ordinary \(L\).** This part can be
omitted for the noncoherence assertion. It yields the other
clause of [full support coprimality][coprime], namely
\[
       (|J_x|,|C_L(y)|)=1\quad
       (y\in L^\#,\ C_{D_L}(y)\ne1).                          \tag{5}
\]
Suppose a prime \(s\) divides both orders. Then \(s\in\sigma_S\)
and \(s\) is external in \(L\). A global Sylow at \(s\) cannot be
narrow by [cyclic transfer, §2 after (4)](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B4/CyclicTransfer.md).
Indeed the external \(r\)-plane in \(L\cap S\) has a line acting
freely on \(D_S^\#\), hence on the characteristic global Sylow at
\(s\) in \(D_S\). If the latter were narrow this would give
\(r<s\). Conversely an \(s\)-Sylow of \(L\) normalizes a Sylow
at \(r\) in \(D_L\), by the orbit count since \(s\nmid |D_L|\).
That Sylow is global and narrow because it is conjugate to one
containing the nonextendable \(r\)-plane. Thus the action is
trivial by \(s>r\). Conjugating in \(L\) to put the plane in
this Sylow gives \(s\) dividing the order of its plane centralizer.
This centralizer lies in \(L\cap S\) by the plane theorem, whereas
\(L\cap S\) has order prime to \(\sigma_S\) by (3).

Consequently \(s\in\beta_S\), and the Sylows of \(L\) at \(s\)
are cyclic, since an external plane would give global narrowness.
Take \(z\in C_L(y)\) of order \(s\). By ordinariness \(z\) acts
freely on \(D_L^\#\). Take a complement \(F\) containing \(z\).
Projection along \(D_L\) gives \(C_L(z)\le F\), so \(y\in F\).
Let \(v\) be any power of \(y\) of prime order \(t\).
As \(v\) fixes a nonidentity member of \(D_L\), the Sylows at
\(t\) in \(L\) are noncyclic, and \(t\ne s\). By the plane
intersection theorem \(L\) is unique maximal over \(C_G(v)\).
Thus \(N_G(\langle v\rangle)\le L\).

Conjugate \(S\) to \(S_1\) so that \(z\in D_{S_1}\), using its
full Sylow order. Since \(s\in\beta_{S_1}\), we have
\(v\in C_G(z)\le S_1\). There are three possibilities.

* If \(t\in\sigma_{S_1}\), then \(v\in D_{S_1}\), so it
  centralizes a global Sylow at \(s\) by nilpotence of
  \(D_{S_1}\). This is impossible since \(C_G(v)\le L\)
  and the Sylows there at \(s\) are cyclic.
* If \(t\) is external with noncyclic Sylows, the plane through
  \(v\) in \(S_1\) and \(z\in D_{S_1}^\#\) give \(S_1\) as
  unique maximal over \(C_G(v)\), contradicting \(S_1\ne L\).
* Otherwise \(t\) is external with cyclic Sylows and belongs
  to \(\kappa(S_1)\), since \(v\) centralizes \(z\).
  Put \(v\) in a Hall subgroup at these primes of \(S_1\).
  By [reflection, (3)](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/kappa-pair.md), every maximal
  over \(N_G(\langle v\rangle)\) has \(t\) in its \(\sigma\)-set.
  This contradicts \(t\) external in \(L\).

This proves (5).

**Canonicity.** In both cases \(J_x\) is normal Hall in
\(C_G(x)\), by (4) or (5) at \(y=x\). Consider the set of
maximals \(L_1\) with \(x\in D_{L_1}\). All are conjugate to
\(L\) by separation. If \(L_1=L^g\), then \(x^{g^{-1}}\in D_L\)
is conjugate to \(x\) by a member of \(L\), by fusion on \(D_L\).
Thus \(C_G(x)\) is transitive on these maximals, with stabilizer
\(C_L(x)\) at \(L\) since \(N_G(L)=L\). Equation (3) gives
regular action of \(J_x\) on them. In particular their number
is \(|J_x|\). By uniqueness of a normal Hall subgroup at its
prime set, \(J_x\) is the core in \(C_G(x)\) at the primes of this
multiplicity, precisely the [canonical signalizer][canonical].
This also proves independence of \(P,S\) and the same formula at
every supporting maximal. If \(J_x\ne1\), (3) supplies the extra
maximal \(S\) over \(C_G(x)\), with \(x\in L\cap S\),
\(J_x\le D_S\) and \(\sigma_L\cap\sigma_S=\varnothing\).

## 7. Packets, support and induction

Return to §1. For \(x\in K^\#\) use \(J_x\) of §6. For
\(x\in Z_0^M\) take \(J_x=1\). This last prescription uses
\(C_G(x)=Z^m\le M\) for an \(m\in M\). It requires no convention
for the canonical signalizer at points outside its domain.

The set \(K^\#\cup Z_0^M\) is \(M\)-invariant and avoids \(1\).
There is fusion control on \(K\) by §2. No member of \(K\)
is conjugate to a mixed element, since the latter has an
\(A\)-prime in its order. For conjugacy between elements in
\(Z_0^M\), move both into \(Z_0\) by members of \(M\).
Then the adjusted conjugator belongs to \(Z\) by §1(3).
Equations (3)–(4) give the remaining [Dade conditions][dade],
including coprimality **across** all pairs of points of the set.

In particular \(J_x\) consists of all \(\pi(M)'\)-elements of
\(C_G(x)\), by projection to \(C_M(x)\). Thus whenever the indicated
points are in the set,
\[
 C_G(x)\le C_G(y)\ \Longrightarrow\ J_x\le J_y,\qquad
 J_x\cap J_y\le J_{xy}.
\]
The first applies in particular to powers with \(y\ne1\) still in
the set. For \(j\in J_x\) the \(\pi(M)\)-part of \(xj\) is \(x\).
There is exactly one transported packet over each conjugate of
\(x\), since \(J_x\) is normal in \(C_G(x)\) and is equivariant
under conjugation by \(M\). Put
\[
                      \Delta_M=\bigcup_{x\in K^\#}(xJ_x)^G .
\]
Every element there has order divisible by a prime of
\(\sigma_M\), and by (4) none has order divisible by a prime
of \(A\). Thus (2) gives
\[
         \Delta_M\cap ((N')^\#)^G=\varnothing,\qquad
         \Delta_M\cap Z_0^G=\varnothing.                       \tag{6}
\]
The first disjointness works for any nonconjugate positive
maximals \(L,T\) in place of \(M,N\), with \(D_L\) in place of
\(K\). Indeed \(T'=D_TV_T\), and \(\pi(V_T)\) is disjoint from
\(\sigma_L\) by §3 when \(V_T\ne1\). This proves even the
stronger whole-derived-set version of [the support premise][support].

For the partner, let \(S_N=X_N\cup Z_0^N\) with \(X_N\) as in §1.
It is a nonempty \(N\)-invariant subset of \(N^\#\).
Suppose \(x,x^g\in S_N\).

* If the order of \(x\) has a prime in \(\pi(H)\), take a power
  of this prime order. The corresponding powers of \(x,x^g\)
  lie in \(H\), since \(H\) is normal Hall in \(N\).
  The trivial-intersection assertion of §5 gives \(g\in N\).
  In particular this deals with every mixed element.
* Otherwise both points lie in \(X_N\) and are conjugate in
  \(N'\) into \(E\), by solvable Hall containment. Take a power
  \(v\) of \(x\) of prime order \(s\). It fixes a nontrivial part
  of \(H\), as does \(v^g\). As \(s\) divides \(|E|\), it is
  external and outside \(\kappa(N)\). Thus its Sylows in \(N\)
  must be noncyclic. The plane theorem applied to each point
  gives \(N\) as unique maximal over each of \(C_G(v),C_G(v^g)\).
  Hence \(N^g=N\) and \(g\in N\).

This proves the exact normalizer, trivial intersections and
centralizer equalities for \(S_N\). All subgroups for its Dade
data are trivial. The proof holds for every type II witness,
since §4 identifies its two cyclic groups and the core for that
witness. In applying (6) the pure support \(X_N^G\) suffices.

Finally a packet over one local class has size
\([G:C_G(x)]|J_x|=|G|/|C_M(x)|\) after conjugation.
In particular \(|\Delta_M|/|G|=(|K|-1)/|M|\).
Extending local values constantly over packets and by zero
elsewhere preserves inner products and the coefficient at the
trivial character. On mixed support this agrees with induction,
since fusion is controlled and \(C_M(x)=C_G(x)\) there.
The same holds throughout \(S_N\) on the other side.
Integrality for virtual characters is the separate
[Dade argument](../coherence/dade.md), which uses the pairwise
coprimality proved here.

## 8. Dependency and size checks

The [source proof][proof] at revision
`a41915e0ff87cecea74bdae2913db9b498a39c90` lists nine local inputs.
The table distinguishes replacing an application from establishing
the universal source statement. All the deductions here take
place in the minimal simple odd group of §1.

| Source hypothesis | Use and discharge |
| --- | --- |
| \(h_1\), [five-type classification][five] | §4 excludes types I and II at the given \(M\). This suffices in place of unique classification for all maximals. |
| \(h_2\), [maximal dichotomy][pair] | §§2–5 construct a partner aligned to the given witness. There is no need to classify every ordinary maximal or identify every positive maximal with \(V_L=1\) by a type number. |
| \(h_3\), [witnessed factors][factors] | §4 gives \(Q_M=W_1\) Hall at \(\kappa(M)\) and \(C_{D_M}(W_1)=W_2\), for any witnessed maximal. |
| \(h_4\), [support disjointness][support] | §7 proves disjointness even from the full nonidentity derived set on the opposite side. |
| \(h_5\), [core identities][identities] | §4 gives the derived subgroup in types III–V. §§4–5 give the product of normal Sylows in type II. |
| \(h_6\), [prime second factor][prime] | §4 identifies \(W_2=Q_N\), of prime order since \(V_N\ne1\). |
| \(h_7\), [full support coprimality][coprime] | §6 proves both clauses. Only (4) enters the pilot. |
| \(h_8\), [canonical structure][structure] | §6 identifies the normal Hall subgroup by its multiplicity and proves regularity and the auxiliary maximal assertion. |
| \(h_9\), [type II support][ti] | §7 proves the entire returning-conjugator assertion, including mixed points. The nonfree case uses its restriction to \(X_N\). |

**What is left to justify.** The direct implications use the
earlier finite-group proofs cited in §2, §3 and §6 as mathematical
lemmas. They are not consequences of the witness alone. In
particular the critical steps from minimality are the rank-three
uniqueness and length-one arguments, the maximal-plane and
cyclic-prime arguments, separation and the reciprocal-pair count.
There is a further use of the prime fixed-subgroup lemma **only**
for normality of a Sylow in §3. None requires noncoherence, the
character exclusion of the reciprocal pair or the full odd-order
theorem. Subject to those earlier paper proofs there is no
additional local hypothesis for §1. A proof of the full universal
classification and dichotomy as separate statements would still
have to treat the types omitted in the first two rows.
The equal-degree pair in the nonfree case and the virtual character
calculation belong to [ordinary characters](../ordinary-characters/README.md)
and [coherence](../coherence/README.md). See also the
[coefficient criterion](../Noncoherence.md).

**Size and exceptional parameters.** No large-prime inequality
is imposed in §§3–7. The free line of §5 is required even when
\(s=3\) or the two cyclic Sylow factors have unequal exponents.
The possibility \(V_L=1\) has been separated before choosing
\(r\mid |V_L|\). A source complement \(U\) in type IV may be
nonabelian. For type V neither the cyclic-complement divisibility
by \(r-1\) nor the exceptional order \(r^3\) with divisibility by
\(r+1\) enters. Only the triviality of the source complement in
the type V witness is used. In particular \(e\) may be composite.
Oddness and coprimality give \(e,p\ge3\) and exclude \(e=p=3\).
The orbit bounds in [the free-action count, §1](../FrobeniusPartner.md)
apply before the split into cases,
\[
                       |K|\ge p(2e+1),\qquad |E|\ge2p+1.
\]
For the first one lift fixed cosets of \(K'\) under each
\(a\in A^\#\). Their representatives lie in \(B\le K'\).
Thus \(A\) acts freely on \((K/K')^\#\), which is nonempty
by solvability. For the second use \(B\) on \(E^\#\).
These checks include \(p=3\) and \(e=3\) separately.

All choices made here are finite over the table of \(G\) of
size \(n\). Its subsets have \(2^n\) masks and subgroup–normal
subgroup pairs at most \(3^n\) nested masks. Complements,
supporting maximals, Sylows, powers and conjugators are selected
from these lists or the original \(n\) elements. The auxiliary
centralizers are proper because their defining subgroups are
nontrivial and \(Z(G)=1\). Normalizer climbs inside prime-power
groups take at most \(n\) strict inclusions. In the earlier
minimal-section proof, subgroups of sections lift to nested masks
in \(G\), so minimization is over a fixed finite set even if the
ambient group changes. Subsets of sections used as signalizer
values can be listed before minimization. The separate field and
character arguments have their own bounds. No minimum over all
possible ambient groups or over a space of isometries enters the
local argument.

[goal]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Statements/TypeIIIIVExclusionStatements.lean#L573-L578
[types]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Definitions/LocalTypesIIThroughV.lean#L74-L208
[witness]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Definitions/TheWitnessedPConfiguration.lean#L38-L64
[dade]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Definitions/DadeData.lean#L16-L26
[localfrob]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Definitions/TheLocalFrobeniusTypePredicate.lean#L17-L24
[canonical]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Local/CanonicalSignalizerStructure.lean#L40-L66
[proof]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Representations/TypeIIIToVInducedFamilyNoncoherence.lean#L50-L75
[five]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Statements/FittingOverlapKappaStatements.lean#L462-L471
[pair]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Statements/FittingOverlapKappaStatements.lean#L594-L598
[factors]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Statements/NonabelianAmbientPlaneStatements.lean#L352-L357
[support]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Statements/TauThirteenTypeIStatements.lean#L654-L660
[identities]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Statements/TauThirteenTypeIStatements.lean#L663-L667
[prime]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Statements/TypeIIIIVExclusionStatements.lean#L602-L606
[coprime]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Statements/KappaResidualCoreStatements.lean#L217-L225
[structure]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Statements/KappaResidualCoreStatements.lean#L228-L242
[ti]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Statements/SignalizerTypeStatements.lean#L712-L721
