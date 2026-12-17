# A PA reduction for arbitrary histogram-invariant families

## The theorem

Fix positive r and k and rational 0 < delta <= 1. For every sufficiently large n, color the physical cells in the binary ordered powers [n]^j, 1 <= j <= r, arbitrarily with at most k cell classes. Let A be a family of arrays of density at least delta whose membership depends only on the k totals of 1s in these classes. The function of the totals is unrestricted. Then A contains a one-block polynomial Hales–Jewett configuration: one nonempty B, a common exterior, and all 2^r independent constant fillings of B^j. The dimension bound is uniform over the cell coloring and the decision rule on counts.

This is an arithmetic reduction to the [uniform PA polynomial Szemerédi sentence (P)](../polynomial-szemeredi-uniform.md), elementary finite Ramsey, and binomial bounds. It is not a proof for arbitrary families, a Lean formalization, or an audit of the [Hexagon proposal](https://hexagonmath.org/pdf/2612.02600v1#page=25). Compared with [phase flattening](torus-chart-flattening-2026-12-17.md), the histogram decision rule can oscillate at every integer; no common continuity modulus or phase approximation is assumed.

## 1. Canonical types inside a Ramsey reservoir

An ordered j-tuple on s distinct sites has a type given by the surjection [j] -> [s] recording the rank of each entry in its increasing support. For each s <= r color each s-set by the full vector of colors of the ordered tuple types on it, across all j. Iterate uniform finite Ramsey to choose a reservoir U of any given size R in which each type has a constant class color. There are finitely many types in terms of r alone, so the threshold depends only on r,k,R. Use R >= 2r. Every class that occurs on U contains at least R physical cells in the ambient space: choose one occurring type on s sites, and count binom(R,s) >= R distinct cells of that type.

Let C be these occurring classes. Condition on a joint vector of counts of the remaining classes for which A retains density at least delta. Such a vector exists by averaging, and the counts in C remain independent binomial variables. Classes outside C will have no changed cells. Denote the number of cells in each c in C by M_c.

For a t-element B inside U the number of cells of class c at level j in B^j is

    P_cj(t) = sum_{s=1}^j a_cjs binom(t,s),

where a_cjs counts the type surjections [j] -> [s] of class c. For sigma in {0,1}^r set P_sigma(t)_c = sum_j sigma_j P_cj(t). These are exactly the count displacements from the all-zero filling. They are nonnegative for positive integral t, have zero constant term, and have degree at most r. Put t=r!*u. The polynomials in u now have integer coefficients: every binomial numerator is a polynomial with zero constant term, and s! divides r!. The coefficient bounds and the number of different possible coefficient arrays are functions of r,k alone.

## 2. Convert binomial density to uniform box density

The allowed count vectors, after the conditioning above, have probability >=delta under independent X_c ~ Bin(M_c,1/2). In each coordinate take an integer interval I_c within [0,M_c] of distance at most T*ceil(sqrt(M_c)) from M_c/2. Choose a positive integer T with k/(4T^2) <=delta/2. Chebyshev and a union bound put probability >=delta/2 of the allowed set inside the resulting box.

The maximum binomial atom for M>=1 is <=2/sqrt(M). For M=2h use the product of (2i-1)/(2i) for 1<=i<=h, bounded by 1/sqrt(h+1) by squaring factorwise; the odd case has maximum at most the preceding even case. The interval has length at most (4T+2)*sqrt(M), so the product measure of each count vector in the box is bounded by [2(4T+2)]^k divided by the box cardinality (or refine the constants by the actual number of classes). The allowed count set inside the box therefore has uniform density >=delta/[2(8T+4)^k]. All needed inequalities can be written with integers/rationals, e.g. using ceil sqrt and squaring. As min_c M_c grows, all side lengths grow uniformly.

## 3. Apply (P) and realize all fillings

Translate each I_c to an initial interval of length L_c in Z/(2L_c). The allowed count set now has density at least gamma=delta/[2^(k+1)*(8T+4)^k] in the product group. Apply (P) to the nonzero P_sigma(r!*u) with coefficient vectors mapped into that group. There is one cutoff H depending only on r,k,gamma, not on class sizes, coefficients, or the decision rule. Choose R *before* the Ramsey selection large enough that R >=r!*H and all L_c, for M_c>=R, exceed every displacement coordinate for u<=H. This latter bound depends only on r and H. The containment of the shifted vectors in the initial intervals rules out wrapping: a wrapped positive displacement smaller than L_c would put the coordinate outside its initial interval. Thus the recurrence gives genuine count vectors x+P_sigma(t) in the box, for t=r!*u<=R.

Choose any B inside U of size t. At sigma=0 the allowed count vector is x. For each c the all-ones filling is also allowed, so x_c+P_all-ones(t)_c <= M_c. Consequently exactly x_c ones can be placed in class c outside the active powers, which have M_c-P_all-ones(t)_c cells of that class. Make that assignment once, along with any exterior setting realizing the conditioned other-class counts. All of the 2^r fillings then lie in A.

## What remains

This closes the all-density step for arbitrary histogram rules on a bounded number of classes, even if the coloring itself is completely noncanonical before Ramsey restriction. In particular odd-modulus diagonal and edge-count controls are exact tests, not obstacles, in this class. It does not say arbitrary functions of an array are approximable this way. To use the result for arbitrary dense families, a structural or counting lemma would need to preserve joint endpoint events for a common exterior; approximating just the marginal count distribution would not suffice. The next useful test is whether the finite conditional law of these histograms, under a relevant chart distribution, can model any of the manuscript's bounded-dictionary obstructions.
