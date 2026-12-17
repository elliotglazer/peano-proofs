# PL-03 · From bias to one small list in ungrouped coordinates

17 December 2026 UTC. This note describes the extension from the signed endpoint argument of [PL-01](conversion.md) to arbitrary fixed negative loss. The two proof routes have different purposes.

## The obstruction

A positive Gram kernel can have phases of odd or mixed order. Knowing a phase $z_{ij}$ at a pair supplies a random binary sign with expectation $\Re z_{ij}$. Even if all pairs have the same phase, the resulting binary masks can have high typical rank. At $z_{ij}=\mathrm i$ they are completely unbiased. A rank argument based on a uniformly near-real product no longer applies. Instead the desired information is a common list of root arrays for the phases themselves, and a measurement in rotations chosen after learning from a small set. This is the purpose of [the prediction argument](../../../phase-symmetric/log/drafts/04/predict.tex).

## Two routes to a row relation

I first considered a partition into two large sets of sites. After squaring the Bernoulli mean, Cauchy in the second set removes interactions internal to it. Conditional on the two choices $X,X'$ in the first set, the remaining average factors as the product of terms
\[
      1-p+p\prod_{i}w_{ij}^{X_i-X'_i}.
\]
For unit entries $w$ the product is small unless the two products of rows are close in Euclidean distance on the multiplicative torus. Thus some subset-product ball of constant radius carries constant probability. One might seek a classification of high-dimensional torus random walks with such a concentration probability. The following finite special use avoids that classification.

Take the first set to have a fixed cardinality $m$ large only in terms of the bias threshold $c$. Then at most $m$ columns are missing, and adding them back contributes at most $2\sqrt m$ to the radius. The entire binomial mass at any one cardinality is less than the mass captured. This last assertion uses $p\in[c,1-c]$ and can be proved by comparing the mode with a sufficiently long fixed list of its right neighbors. Two subsets of different sizes must therefore have products nearly equal. Subtract the smaller and obtain a signed relation whose **sum of coefficients is nonzero**. The same relation-producing argument holds on any $m$ rows.

Take a maximal set with no short signed relation, including zero-total relations in the exclusions. This is important since a newly adjoined row must occur in the offending relation. There are fewer than $m$ chosen rows. They give at most $3^m$ signed products approximating every row. If a class has $m$ members, apply the first observation inside the class. The prototype raised to a power $\ell$ with $1\le\ell\le m$ is near the identity in Euclidean norm. Its coordinates are near roots of order dividing $m!$. Merely having an equality between two subsets of the same cardinality would give no such conclusion. The small classes contain boundedly many rows and cost linear squared error in total.

The symmetric dictionary is made by enumerating the row prototypes and their assignments and taking the smaller exponent of the two predictions at a pair. The squared error sum is bounded by the sum of the two directed errors. Closing an arbitrary list under all permutations by hand could cost $k!$ at length $k$, too large for the learning argument. Here the rule commutes with relabeling and the direct count is $2^{O_c(k)}$.

## Modulus loss and the size filter

Before applying this to unit lifts one must control the loss already present in the original disk entries. Put $D=\sum(1-|z_{ij}|)$. On the Bernoulli set the expected loss is $p^2 D$ and the variance is at most $2kD$, since disjoint pairs are independent. A mean bounded below forces $D=O_c(k)$ by Chebyshev and the product bound. Independent chord lifts preserve the complex expectation. They have total mean square change at most $2D$, so a single lift retains substantial bias and the required linear discrepancy.

Sampling the original sites independently is essential in this calculation. For multiples of a fixed $L$, I first averaged Bernoulli probabilities over a short macroscopic interval and used the beta integral. The [first list draft](../drafts/03/dictionary.tex) retains that proof. In the [current comparison](../drafts/04/dictionary.tex) one takes $N=k^4$ slots, assigns distinct slots to the sites, and selects a uniform cutoff in the interval. Averaging over the longer full interval of possible cutoffs bounds each size mass by Vandermonde counting. The probability of leaking past the intended interval is small by a single variance bound. Sampling with replacement costs twice the collision probability bound in total absolute error. The filter $L\mathbf 1_{L\mid h}=\sum_{\xi^L=1}\xi^h$ then restores the desired law up to this small error and picks a Bernoulli law with a twist at singletons. No pair coefficient changes. At an even-size filter, the phase $(-1)^{|S|}$ already shows that the twist cannot simply be dropped.

A proposed alternative was to compare only products on disjoint large blocks. A hidden pair phase can be invisible on all such grouped comparisons. The finite sampling argument gives the estimate on the actual pair array and does not need a simultaneous model on different blockings.
