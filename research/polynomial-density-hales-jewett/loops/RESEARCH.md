# HJ-L. Binary moments, label transfer and witness order

17 December 2026. This supplement preserves my research and independent mathematical checks for the two-endpoint binary square problem, including loops. The verification procedure is Protocol A, edition 2 with the December 16 research handoff amendment. This is a review archive for the proposed Peano project. It makes no claim of formal verification, independent release, or a result about the broader polynomial density theorem.

## Scope and editions

For a finite abelian group $H$ of order $d\ge2$ with perfect symmetric pairing $B$ and quadratic refinement $q$, the reviewed chapters concern the consistent, bounded-moment waves (B3)–(B4) on symmetric fair bits and independent letters, including arbitrary linear parts of $q$. They seek weighted lower-order orbit witnesses on $m$ disjoint blocks with arbitrarily accurate marginal balance and positive pairing independent of $m$. See [the initial statement of separation](../root/drafts/03/plateau.tex) and [its revision](../root/plateau.tex). The change at (B5) expressly permits adjoining independent random coordinates fixed under every bit flip and using invariant exterior data. The weights constructed in both reviewed branches obey this convention. In particular one may clip and round the exterior coefficients as functions of those coefficients, and use an independent random permutation for the singular vector. The argument needs no new choice of a law for each test.

[The source manifest](INPUTS.sha256) pins the exact editions read, including source files used only for exploratory work. Edition numbers below refer to each folder's numbering. The mathematical premises are internal project arguments, including (B3)–(B6), the marked transfer and the selection theorem, the elementary group lemmas, and the arithmetic probability construction. I checked the applications and the internal proofs of the specified steps. This review does not separately prove the extremal construction, separation or the selection theorem, or audit the other large-Weyl branch. No external preprint is used as an established theorem here.

## Research and review records

| Record | Result and scope |
|---|---|
| [HJ-L01–03](notes/hybrid-01.md) | Superseded mixed continuous-alphabet idea with an off-diagonal order and a random-cut approximation. The unresolved step was a general joint extension across binary loop changes. [An obstruction](../bridge-energy/obstruction.md) motivates retaining binary loops and using actual edit orbits. The hybrid argument is outside the final proof. |
| [HJ-LA1–4](notes/atoms-01.md) | On [b01](../rank-recurrence/drafts/b01/binary.tex) through the affine case, the coarse labels, rectangle reduction, threshold counts, subgroup lemma, support bound and partial site forms work. A proposed global extension of a partial bilinear form would be false, and the manuscript avoids it by subtracting representatives. |
| [HJ-LA5–9](notes/atoms-02.md) | The second half of [b01](../rank-recurrence/drafts/b01/binary.tex) and [the display revision b02](../rank-recurrence/drafts/b02/binary.tex). The low-energy case separately controls repeated labels, equal tails, deficient subtuples, product-measure frequencies and coupled marks. The two choices of frequency cutoffs have different quantifier orders. |
| [HJ-LB1–4](notes/transfer.md) | [Bridge 03](../bridge/drafts/03-short.tex) and [the revised bridge](../bridge/short.tex). The counting, damping, interpolation and block estimates preserve the prescribed target data. The revision makes the rational-array induction explicit. |
| [HJ-LW1–5](notes/moments.md) | [Moments 03](../moments/drafts/03-binary.tex) and [04](../moments/drafts/04-binary.tex), through (W18) and the contradiction to (B6). Singular covariances, uncapped density squares and shared Gaussian totals require care. The proof treats them using independent noise, a capped likelihood and the preserved total law. |
| [HJ-LP1–4](notes/witnesses.md) | A separate common-witness proof for the nested PA quantifiers. A schedule independent of $n$ admits a pair of windows selected separately for each late $n$. It supplies the required simultaneous estimates. |

I found no outstanding mathematical objection within those applications and the stated input boundary at the pinned editions. A later change to a hypothesis, sign, window, selection rule or error order requires rechecking its consumers. The individual project records address the remaining applications and assembly.

## Reproducibility

These are new standard-library diagnostics on finite examples. They supply checks on formulas and controls, and none serves as a premise of the proof. The recorded interpreter is [Python 3.9.6](checks/python-version.txt). From this folder use the following commands.

~~~sh
LC_ALL=C shasum -a 256 -c INPUTS.sha256
LC_ALL=C shasum -a 256 -c SHA256SUMS
(python3 checks/partial.py && python3 checks/orbits.py && python3 checks/gaussian.py) | diff - checks/replay.txt
(python3 -O checks/partial.py && python3 -O checks/orbits.py && python3 -O checks/gaussian.py) | diff - checks/replay-optimized.txt
~~~

[Standard output](checks/replay.txt) and [optimized output](checks/replay-optimized.txt) match byte for byte. [Partial forms](checks/partial.py) checks the nonsplit example over $\mathbb Z/4$ with an affine empty-system control, inverse sign and nontrivial linear loop term. [Orbit tests](checks/orbits.py) use exact Gaussian integers for all words in the specified two-block examples. [Gaussian tests](checks/gaussian.py) use rational elimination on joint covariances and precision matrices. The [obsolete first Gaussian diagnostic](drafts/gaussian-integer-input.py) failed its total-covariance check when integer division introduced a float before conversion to a fraction. The correction converts the input matrix before any division. This was a checker defect. The replacement passes all cases including the negative controls in LW4. The old file is retained for provenance and excluded from the replay commands.

