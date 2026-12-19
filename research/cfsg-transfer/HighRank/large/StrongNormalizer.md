# A Sylow subgroup normalized at high odd rank

Let \(G\) be finite. A 2-local means the full normalizer of a nonidentity 2-subgroup of \(G\). Assume the following for the 2-locals \(D\).

* \(C_D(O_2(D))\le O_2(D)\).
* \(r_3(D)\le3\), where rank here and below is elementary abelian rank.
* Each nonabelian simple section of \(D\) admits the catalogue certificate of [v2 §§3, 23–24](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex).

Take \(H<G,\ 1\ne T\in\mathrm{Syl}_2(H)\) and an odd prime \(p\). Suppose
\[
    r_p(N_H(T))\ge4,\qquad
    D\text{ a 2-local},\quad r_p(D\cap H)\ge2\ \Longrightarrow\ D\le H.
                                                               \tag{1}
\]

**Theorem.** Then \(T\in\mathrm{Syl}_2(G)\), and every 2-local containing \(T\) lies in \(H\). In particular, if \(H\) is itself a 2-local it is the unique maximal 2-local containing \(T\).

The assertion uses neither simplicity nor strong embedding. For this theorem the three assumptions on \(D\) are needed just for those 2-locals containing \(T\), including its normalizer. The second clause of (1) still ranges over **all** 2-locals.

## 1. Proof

Choose \(P\le N_H(T)\) elementary of order \(p^4\). The second clause of (1) applied to \(N_G(T)\) gives \(N_G(T)\le H\). Normalizer growth proves \(T\) Sylow in \(G\). If a 2-local \(D\) contains \(T\) but escapes \(H\), choose \(X\le D\) minimal with \(T\le X\nleq H\). Then
\[
         R=O_2(X),\qquad C=\operatorname{core}_X(X\cap H),
         \qquad W=T/R,\qquad Y_*=X/C
\]
are exactly the objects of [StrongSolvable §1](StrongSolvable.md). In particular \(1<O_2(D)\le R<T,\ C_X(R)\le R\). We have \(r_3(X)\le3\). By that paper, including the individual binary translate argument in its §4, \(Y_*\) has no nontrivial abelian normal subgroup.

[VisibleKernel §§1–3](VisibleKernel.md) gives the primitive socle \(N=N_1\times\cdots\times N_m\) of \(Y_*\), consisting of simple factors transitively permuted by \(W\). The actual binary module \(\Omega_1 Z(R)\) carries commuting perfect central lifts of the factors with odd central kernels. Its elementary subgroups coming from largest elementary groups in \(T\) satisfy the displacement inequality in StrongSolvable (3), and some such image is nontrivial. The natural homomorphism \(X\to Y_*\) exhibits \(N_1\) as a simple section of \(D\). Use its catalogue certificate, transporting along conjugacy for the other factors. The abelian tag is impossible. The remaining checks are as follows.

| Certificate | Exclusion |
|---|---|
| Alternating | [StrongAlternating](StrongAlternating.md), including the nine-letter case. |
| Lie groups over even fields | [StrongEven](StrongEven.md), with [StrongLine](StrongLine.md) for all even projective lines and [StrongOddLine](StrongOddLine.md) for the order-168 overlap. |
| Odd linear or unitary, rows 0–1 | [StrongOddLine](StrongOddLine.md) for dimension two, [StrongOddA](StrongOddA.md) from dimension three. |
| Odd symplectic or orthogonal, rows 2–5 | [StrongOddForms](StrongOddForms.md). |
| Odd exceptional rows | [StrongOddExceptional](StrongOddExceptional.md), with the fixed-chart geometry specified there. |
| Sporadic presentations, rows 0–25 | [StrongSporadic](StrongSporadic.md), using the actual presentation paths and finite comparisons. |

Here [StrongCosts](StrongCosts.md) passes from inner involutions to arbitrary elementary groups, including permutations and outer actions. [OneTransport](OneTransport.md) excludes the natural and deleted possibilities in StrongLine and StrongAlternating using the **same** \(P\) as in (1). In comparisons at three, [VisibleKernel §§4–6](VisibleKernel.md) works in the original odd kernel \(C/R\), independently of its image on the binary module. Thus none of the exclusions needs monotonicity of elementary rank under arbitrary quotients. This exhausts the certificates, a contradiction.

## 2. The strongly embedded application

Suppose \(H\) is a maximal 2-local as in [ExceptionalClosure §3](ExceptionalClosure.md) when \(e_3(G)\le3\), with \(r_p(H)\ge4\) and the second clause of (1). If \(H/O_{p'}(H)\) has odd order, the first clause follows. In fact a subgroup of order \(p^4\) of the required type in \(H\) permutes the Sylow 2-subgroups of \(O_{p'}(H)\). Their number divides a \(p'\)-order and some such Sylow is fixed. It is Sylow in \(H\), and conjugacy gives (1) for every choice of \(T\). More generally it suffices to have the first clause of (1) directly, regardless of this quotient.

For a simple \(G\) in this situation strong embedding at **two** is impossible. By [II, Chapter 12](../../Embedding/12-recognition.tex), [Chapter 2](../../Embedding/02-models.tex) the Sylow normalizer in each of the three strong embedding models has cyclic quotient by the Sylow subgroup, contrary to \(P\le N_G(T)\). Thus when \(r_2(G)\ge3\) and \(K_C(G)\) holds, the hypotheses of [U2](../quasithin/Unique-escape.md) are met. There is a smaller confining subgroup \(S<T\) and a minimal escape \(J\) as there, with some odd rank at least three. The theorem above alone does not exclude such a smaller escape, and the elementary group \(P\) need not normalize \(S\).

## 3. Finite inputs

The simple-section certificates are supplied for sections of the containing 2-local. Only their individual chart data or signed presentation derivations are used. The group operations, elementary subgroup maximizations and orbit selections are on the supplied groups, and the field extensions, tensor products, transported Sylow copies and their size bounds are those in the indicated arguments. For the fixed sporadic computations see the replay paragraphs of StrongSporadic, including the copies of the two earlier Janko scripts checked by hash. The additional centralizer calculations in that note have no bearing on this theorem. No assertion of solvability of \(X\cap H\) or of \(H\) occurs in the proof.
