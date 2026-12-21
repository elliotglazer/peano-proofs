# Searching at high Gaussian levels

## Why there are two different counts

The search in [I, Lemma 6.25](https://github.com/openai/math/blob/82134501e62799757b9ca899d24403885c3dd1bf/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex#L38672) and [IX 115.7](../../../releases/bsd-rank-v1.0.0/vol09.pdf#page=15) requires a trace comparison on a large first grid. Even one probe list can prescribe a different entry for each previous central cell. Counting all previous cells against an error controlled by the logarithm of $N$ would invalidate the argument. Their masses divided by the product of the earlier widths sum to at most one. The square in the likelihood argument, by contrast, is applied to one candidate per axis. Counting labels is harmless there. No count of histories occurs in either bound.

## Choice of parameters

I kept the scale conventions of IX and selected the integers from the inside out. This avoids locating a discontinuity of an integer part by approximating a logarithm. One can increase $H$ to accommodate any prior lower bound on $N$. The costs at small tolerances can be enormous. The point of the calculation is uniform primitive recursive dependence on the input dimensions.

## One plan before all tests

Computing optimal blocks separately for different first tests is legitimate for inequalities of a fixed join only if those tests can be presented on the same unpriced table. There is also an alternative using a finite mixed strategy. Retain the central contribution with exactly uniform bin and block probabilities. This is a rational linear functional. The greedy estimate is uniform under convex combinations of tables. Eliminating the weights therefore gives a single distribution on plans for all tables, even if the actual combination does not represent a single geometric test. Translation of thresholds plays no role in this distribution.

The useful quantifier here is a mean over scales. A menu selected from the observed scales would insert a different table in each summand. There is no inference of that kind in §7 (`search.pdf#page=13`).

## Joining the argument to actual measurements

The scalar route in the physical comparison (`teams/25/physical-proof.tex`) uses the case $D=d_*=1$. Its path endpoints must carry the two separate joint laws with the witness and with the test. Apply §6 (`search.pdf#page=11`) before replacing the unpriced histograms by their limiting expressions. The reverse rank bound is the part for which RP (`propagation.pdf`) can be used after supplying the inequalities for the successive axes. A fit for a different family of translated levels does not give those inequalities.
