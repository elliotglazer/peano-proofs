# B2 · Strong embedding in first-order arithmetic

**Result.** Let $G$ be a finite nonabelian simple group with a strongly embedded subgroup. Assume that every odd-order section of $G$ is solvable. Then
$$
G\cong \mathrm{PSL}_2(2^n),\qquad
\mathrm{PSU}_3(2^n),\qquad\text{or}\qquad
\mathrm{Sz}(2^{2m+1})
$$
with $n\ge2$ or $m\ge1$ as applicable. Every strongly embedded subgroup is a solvable Sylow 2-normalizer. The proof supplies the actual [v2 catalogue output](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex#L439-L598), including the alternating output at $q=4$.

**Status.** This is a paper proof intended for $I\Sigma_1$ with finite bounds for the reductions, representation calculations and witness construction. It includes double transitivity D, a regular normal complement N and the three recognition cases S. No MM0 derivation has been checked here.

**Dependencies.** The simple rank-one exclusion comes from [B3](../B3/RankOne.md). The solvable-group normalizer lemma comes from [B4](../B4/Normalizer.md). For standalone B2 the odd-order premise follows from B1 by [the fixed-section argument](../B4/OddSpan.md). In the combined induction on an even simple input satisfying $K_C$, [B4 catalogue parity](../B4/CatalogueParity.md) supplies this premise independently of B1. In both versions the smaller-model hypothesis $P(G)$ used in N and S is constructed by the induction in [reduction.md §4](reduction.md) over **simple sections with strong embedding** of a single fixed table. $K_C$ alone supplies catalogue answers on proper simple sections and hence does not directly assert $P(G)$.

## Read in this order

1. [Finite reduction](reduction.md) derives the smaller induction, the involution calculus, sufficient remaining assertions and their exact use.
2. [The three catalogue bridges](models.md) give output witnesses and the additional Borel property needed for recursion.
3. [D](double.md) establishes double transitivity. [The odd normalizer lemma](odd-normalizer.md) supplies the additional case at three used here and in the centralization argument.
4. [Centralization](centralization.md) derives control of pointwise stabilizers. [Transfer](transfer.md) isolates the possible obstruction to N.
5. [The Frobenius case](frobenius.md) uses the [Hering theorem](hering.md) and the [coprime action lemma](coprime.md). [The residual case](residual.md) derives the remaining primes and subgroups.
6. [N](normal.md) finishes the contradiction using the displayed model equations. The minimal normal supplement is regular off the base point.
7. [The fixed-point-free automorphism theorem](thompson.md) and [the regular subgroup](root.md) give nilpotence, a field on the involutions and smaller fixed-point actions.
8. [The mixed case](mixed.md) and [prime field automorphisms](field.md) rule out the odd part of the regular subgroup. At this point every 2-local subgroup has characteristic two.
9. [The 2-group structure](higman.md) and [the three cases](cases.md) reduce the recognition to groups of orders $q,q^2,q^3$ acting regularly off the base point.
10. [Elementary abelian recognition](elementary.md) constructs the linear model. [Suzuki recognition](suzuki.md) determines the product parametrization and twist in the order-$q^2$ case. The [projective coordinates](charts.md) and [unitary recognition](unitary.md) determine the involution acting in the order-$q^3$ case.
11. [Verification](verification.md) documents the four independent finite tests and their limits.

The source comparison uses [AxiomMath/CFSG at a41915e0](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ThirdParty/QiuzhenCFSG/BenderSuzuki) and [Peano Proofs, review v2](https://github.com/elliotglazer/peano-proofs/tree/public-v1.41.0/research/cfsg-mm0). The statements below define the local hypotheses explicitly. The linked Lean theorems identify the intended interfaces. They are not invoked as theorems of arithmetic.
