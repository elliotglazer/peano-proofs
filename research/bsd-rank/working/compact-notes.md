# From a compact transformation test to the cusp lattice

Manuscript (`compact.pdf`) · [Construction of the compact estimates](../teams/21/compact-notes.md) · [Coefficient argument](coeff-notes.md)

## Phase and compactness

The proportionality factor in a cross difference can be a poor numerical parameter. The reference value in its denominator can be small. Even a good estimate of that quotient would need comparison with the correct algebraic phase. The contour calculation of §2 retains the specified phase from the start and estimates the reflected series directly at complex arguments. This permits a choice of compact precision from the arithmetic transformation list without using an equality at all heights.

The successive argument at each letter of a transformation is determined by the suffix of its word. The reflected words and the inverse occurrences must be included when estimating the rectangle. For one coefficient test the input list is the edge corrections of EC. It is computed after the desired coefficient length and before choosing the numerical mask.

## The candidate is fixed

Let $B$ be the length of the generating coefficient table for the cusp space and $U$ its left inverse. The construction in EC compares a prefix of a series after a Hecke difference to the cusp form computed on the first $B$ coefficients of that difference. At central Frobenius the difference with sign $(p+1)-T_p$ retains the original reductions. Hence the reduced form is the vector in (10.1), which only uses the first $B$ reduced Artin coefficients. Increasing the range of tested primes can increase the precision, the sides of the rectangle and the size of the matrix. It cannot change that vector.

The conclusion at all primes in Corollary 10.1 still uses a comparison at each requested range. For a finite list there is just one such comparison. A local action test must keep its complete representation and its later projector. The argument with one reduced vector by itself would lose the action on the other basis vectors. This is the purpose of [the joint period criterion](vector-notes.md).
