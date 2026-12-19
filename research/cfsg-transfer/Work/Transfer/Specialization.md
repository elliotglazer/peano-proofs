# Specializing a recognition argument to its use

Write $C(X)$ for existence of an accepting catalogue record on $X$, including its trace in [the indexed test](../../../../releases/cfsg-v2.0.0/cfsg.tex#L446-L590). It is a positive existential formula. Work in classical $I\Sigma_1$.

## 1. Removing a stronger intermediate conclusion

Suppose the goal is $H(X)\to C(X)$. Under $H$ a cited proof derives $D(X)\lor R(X)$ by proving $C(X)\to D(X)$ and $\neg C(X)\to R(X)$. If the sole use is to apply $D(X)\to C(X)$ or to contradict $R(X)$, it suffices to transfer
$$
             H(X)\land\neg C(X)\longrightarrow R(X)
$$
and the exclusion of $R$ on that input. In the positive case the desired witness is already given. The case split on $C(X)$ is ordinary logic. It requires no decision bound for finding a witness.

This also works if the caller keeps parameters $m$ and wants $C(X)\lor W(X,m)$. Preserve all parameters used by the negative branch. The argument does not allow deletion of $D(Y)$ for a different group $Y$, or at a use extracting more structure from $D(X)$.

## 2. Induction in the presence of the negative premise

A fixed external premise $\neg C(X)$ need not enter an induction formula. Under that premise prove the base and step and instantiate the original induction axiom. This alone does not permit a varying test $\neg C(Y)$ inside a positive existential invariant.

For a bounded list of tables $Y_0,\ldots,Y_{m-1}$, consider the assertion that at least $j$ distinct positions have positive witnesses. It is $\Sigma_1$ by recording the selected positions and their witnesses. Some feasible size is greatest. Otherwise every feasible selection can be exceeded in size, so $\Sigma_1$ induction from the empty list gives $m+1$ distinct positions. Store the mask of a greatest selection and its witnesses. The mask is exact since an omitted true position could be appended. This gives all negative tests on the supplied finite domain.

Alternatively induct on the positive assertion that all simple sections of a fixed original table up to the current order have answers, with these answers collected into a list. A proper subgroup section of such a quotient arises by preimages, so the smaller input has already been covered. At a fixed order §1 returns $C$ for each next table. Induct on the length filled so far with the answers as witnesses. Both induction assertions remain positive existential. See [the section conventions](../T30/Assembly.md).

## 3. The second rank-three outcome

In [Part Two, Setup](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/PartTwo/Setup.lean#L96-L118), Item433 takes the standing assumptions and an indexed witness and returns an II model. The proof splits on the [indexed predicate](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/InCatalog.lean#L10). The positive branch uses only Item433. The negative branch adds the denial of this predicate on the very same group to the hypotheses, giving the assumptions for Items 236 and 2011. These two results and the stated equivalences give the local core conclusion.

At [the caller](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/RankThreeEven.lean#L2748-L2771) the goal is the indexed predicate. In the second prime branch, split on $C(G)$ **before** applying the model-to-catalogue implication. The positive case retains the given index, map and any presentation evidence on the same labels. The negative case gives the local core condition, contradicting the exclusion. The first prime branch still needs its own model comparison.

This removes Item433 at this call. The transfers of the negative-branch inputs and the core exclusion remain necessary, including any distinct uses of a model comparison there.
