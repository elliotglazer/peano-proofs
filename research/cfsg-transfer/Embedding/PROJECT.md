# Part II · Project and limits

This volume gives a proof in first-order arithmetic $I\Sigma_1$ for specified finite group tables. [Part I](https://github.com/elliotglazer/peano-proofs/tree/public-v1.41.0/research/cfsg-transfer/OddOrder) is a mathematical prerequisite. The [v2 classification paper](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex) fixes the particular input, catalogue, test, representation conventions, component type and characteristic-two type. This volume addresses B2 and B4. It gives no proof of either the remaining low-rank theorem or recognition in the higher-rank branches.

## E1 · Group and action

Take any nonabelian finite simple group $G$ and any proper subgroup $H$ of even order with $H\cap H^g$ of odd order for every $g\notin H$. Exhibit a group isomorphism and an equivariant bijection for the action on $G/H$ to one of the three actions of [Theorem 12.1](12-recognition.tex#L12). In the linear and unitary cases $q=2^f$ with $f\ge2$. In the Suzuki case $f$ is odd and at least three. Include the conclusion for **every** such $H$. For a general group and a specified strongly embedded subgroup give the section assertion of [Definition 1.18](01-reduction.tex#L737) and the normal series of [Corollary 12.2](12-recognition.tex#L83), including the separate case of Sylow rank one.

## E2 · Indexed recognition

For a nonabelian finite simple group satisfying E1, or equivalently one whose commuting graph of involutions fails to be preconnected, construct the exact catalogue witness $C(G)$ of v2. The table is labelled on $[h]$ starting at zero. For a different identity position use the specified transposition before applying the test. For passing input codes the identity already has label zero.

| Case | Tag | Index |
| --- | ---: | --- |
| Linear, $q=4$ | 1 | 5 |
| Linear, $q\ge8$ | 2 | $(0,1,2,f)$ |
| Suzuki | 2 | $(13,0,2,f)$ |
| Unitary | 2 | $(1,2,2,f)$ |
| Simple abelian of prime order $h$ | 0 | $h$ |

The answer includes a list giving a product-preserving bijection from input to candidate. For each triple $h,b,c$ satisfying the input test with an abelian table or a non-preconnected involution graph, obtain the answer with an accepting trace on those same input data. This assertion concerns exhaustiveness on the indicated inputs. The paper does not claim irredundancy of the full catalogue.

In particular [Chapter 1](01-reduction.tex#L869) uses at most $3^h$ nested pairs of masks for the section induction. Fields of the catalogue search have size at most $h^2$, matrices dimension at most four, and the final map search needs at most $h^h$ assignments at a matching order. Auxiliary extension fields used to prove existence have separate bounds where they occur. No bound is inferred from a successful search on a particular standard input.

## E3 · Local and global odd cores

For an arbitrary finite group $G$ of 2-rank at least three with each involution in an elementary abelian subgroup of order eight, write $O(X)$ for the largest normal odd subgroup and $H_t=C_G(t)/O(C_G(t))$. Under the additional assumption that no $H_t$ has a component, prove
\[
  O(C_G(t))=C_{O(G)}(t),\qquad
  \langle O(C_G(v)):v\in V\setminus\{1\}\rangle=O(G)
\]
for every involution $t$ and every elementary abelian subgroup $V$ of order four. Prove the alternative between component type of $G$ and characteristic-two type of $G/O(G)$. Prove the coverage hypothesis for perfect groups in this rank range. In particular obtain v2 input O for every nonabelian simple group of rank at least three under its specified hypotheses. Example 13.16 concerns the attempted extension to all groups of that rank.

## Verification boundary and files

* The manuscript is [embedding.tex](embedding.tex) and [embedding.pdf](embedding.pdf). This edition and its [records](REVIEW.md) belong only in the research archive. The [research handoff](RESEARCH.md) describes the earlier work and the limits of the available history.
* The sources at the end of the paper identify the target specifications, mathematical comparisons and proof routes. No published classification theorem, proof-system result, numerical sample or computation outside the paper is entered as an arithmetic axiom. The general arithmetic proof obligations are those of the linked Part I.
* The [closing record](CHECKS.md) identifies the scope of `embedding-v1.0.0` and links the author checks. Codex performed the checks and the internal chapter readings. No external expert certification or formal verification is claimed. The [release files](../../../releases/embedding-v1.0.0/) include a complete single-file TeX version and PDF.
