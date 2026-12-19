# The odd-order test for transfer

**18 December 2026 · First mathematical draft.** Start with [the strict coefficient theorem](Noncoherence.md). It answers the noncoherence question in the [original experiment][plan] given the local lemmas identified below. The second result is a [finite-field count](final-contradiction/Field.md) that supplies the last norm estimate. The remaining local and character arguments between these results are a separate issue. The status here concerns an argument in first-order $I\Sigma_1$.

## Why this is a useful test

One input to classification is that every group table $G$ of odd order $n$ satisfies $G^{(n)}=1$. Derived subgroups are formed by generating from commutators. Each strict change drops the order, and an equality persists. The usual minimal counterexample can be taken among sections of this one table. If a section $Y$ is a smallest nonsolvable one, its proper subgroups and its quotients by nontrivial normal subgroups are solvable. All of them are sections again by inverse images. If $1<N<Y$ is normal and the quotient and kernel have derived lengths $a,b$, then $Y^{(a)}\le N$ and $Y^{(a+b)}=1$. Thus $Y$ is nonabelian simple with every proper subgroup solvable. Minimization uses a bounded list of sections with the derived-series test.

The difficulty is to rule out this $Y$. A proposed isometry on a character lattice can be tested by finite arithmetic, but the test alone gives no reason for failure. The pilot instead derives an impossible coefficient from **one required degree-zero relation**. This permits a shorter individual proof while retaining the original family of inputs.

## How to read the proof

1. [Local analysis, §§1–5](local-analysis/README.md) starts at an arbitrary witnessed configuration of type III, IV or V. It uses the earlier local papers listed in §2 to find a partner of type II with the same cyclic subgroups in reverse order. The earlier papers are mathematical inputs under review. In particular, this step requires rank-three uniqueness, the plane and cyclic normalizer arguments, separation and the reciprocal pair count.
2. [Local analysis, §§6–7](local-analysis/README.md) identifies the canonical normal Hall factors in the centralizers and checks coprimality across **different** support classes. [Dade, §§1–3](coherence/dade.md) proves that copying values to the resulting packets preserves inner products and integrality. The latter proof cancels terms indexed by subsets in pairs.
3. [Ordinary characters](ordinary-characters/README.md) constructs the character data. [Coherence, §2](coherence/README.md) gives a single global array even for a composite first cyclic order. [Three characters, §2](alternative-proof/three-characters.md) gives the signed degree $D$ and the congruence required on that same array.
4. [Two images](coverage/two-images.md) derives the principal-column identity from the norms of two vectors and one difference. [The coefficient theorem, §2](Noncoherence.md) obtains these vectors from any coefficient of absolute value at least $|D|$.
5. The partner action is either free or has a nontrivial stabilizer. In the latter case [the equal-degree pair, OC-13–15](ordinary-characters/README.md) and [the opposite column, §4](coherence/README.md) give a test function on disjoint support. In the free case [the group count](FrobeniusPartner.md) and [the column bound](alternative-proof/three-characters.md) bound the same proportion of elements in incompatible directions. These two arguments prove the strict coefficient bound.
6. A coherent map would give an irreducible coefficient of absolute value exactly $|D|$. This contradicts the bound and proves the [required conclusion][nc] under the assembled inputs. The [six direct uses](coverage/README.md) take that same universally quantified assertion. The auxiliary character statements in the source have different domains and need not all be inferred from it.

The partner calculation in the source calls the normal Hall result in addition to the nine arguments displayed at the noncoherence declaration. The local paper uses exactly the Hall property in the ambient group for the count. A Hall subgroup only inside the partner would not justify conjugating an arbitrary element of prime order into it.

## What was transferred and what was proved separately

The following count is by mathematical **families of inferences** in the argument above. Each numbered row groups uses of one justification. It is not an estimate of how many source declarations have formal proofs.

| Shared deductions | Individual arguments |
| --- | --- |
| T1. [Tables, sections and dependent choices](finite-reasoning/README.md) | E1. [Aligning the specified pair](local-analysis/README.md) |
| T2. [Hall existence and coprime action](finite-reasoning/Hall.md) with [fixed cosets](finite-reasoning/Coprime.md) | E2. [The extra maximal subgroup and the full-exponent free subgroup](local-analysis/README.md) |
| T3. [Common fields, simultaneous flags and change of scalars](fields-modules/README.md) | E3. [Canonical packets and separation including mixed elements](local-analysis/README.md) |
| T4. [Ordinary character bases and integral induction](ordinary-characters/foundations.md) | E4. [Array orientation and the signed local degree](alternative-proof/three-characters.md) |
| T5. [Restriction, Clifford theory and induction](ordinary-characters/README.md) | E5. [The two-image congruence and parity argument](coverage/two-images.md) |
| T6. [Packet isometry and integrality](coherence/dade.md) | E6. [Constructing equal degrees with the required kernels](ordinary-characters/README.md) |
| T7. [Lattice coordinates and the degree-zero kernel](coherence/README.md) | E7. [Opposite-side support and the crossed array](coherence/README.md) |
| T8. [Rational positivity and counting by conjugation](FrobeniusPartner.md) | E8. [The free-partner count and strict coefficient bound](Noncoherence.md) |

Eight shared families and eight individual arguments are supplied relative to the indicated prior papers. Of the nine named source premises, the first two have been replaced by their needed consequences. The remaining seven are addressed in the [local comparison, §8](local-analysis/README.md). These counts have different denominators. The [source audit](coverage/README.md) gives the examined ranges, omissions and counterchecks. The full lower dependency sets of the nine premises remain uncounted. In particular there is no basis for extrapolating the fraction of a full CFSG proof covered by this experiment.

## Beyond the pilot

* [Comparison of proof routes](alternative-proof/README.md) compares the Axiom and MathComp arguments and the previous direct paper. The [derived-core calculation](alternative-proof/derived-core.md) and [principal-row calculation](alternative-proof/principal-row.md) propose uses of the new obstruction. Their downstream conclusions require their individual hypotheses.
* [The final contradiction](final-contradiction/README.md) works from specified elementary pairs and a normalizer condition. Its [field calculation](final-contradiction/Field.md) obtains $\sum c_{ij}(c_{ij}-1)=(m-1)(m-2)$ by solving a pair of linear equations for two distinct points in a cell. When the extension degree is three, prescribing the constant term and value at one of a monic cubic leaves at least two root-free choices. This treats the case in which the moment estimate alone is insufficient.
* The [prior direct proof][prior] and [its review][audit] are a different route to the same endpoint. They should be assessed on their own dependencies. A step in one route cannot be imported into the other without checking the hypotheses, especially normalizer control and the exact Hall core.

**Remaining work on this route.** Check the earlier local arguments against every use here, finish the alternatives before the elementary pair, and settle the all-ordinary case or substitute the direct proof with its dependencies verified. The [odd-order endpoint][endpoint] is still under review. Neither this paper nor the source comparison asserts a completed arithmetic classification.

[plan]: https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/verification/public/transfer/earlier/R077/research/feit-thompson/README.md
[nc]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Statements/TypeIIIIVExclusionStatements.lean#L573-L578
[endpoint]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/OddOrder/OddOrderTheoremUnconditional.lean#L782-L797
[prior]: ../B1/README.md
[audit]: ../B4/B1Audit.md
