# Short index calculations

## Which polynomial is fixed

I kept the full level N and D of the growth draft, the actual deleted Euler coefficients, K equal to bits(2^576 D^19) + 8, b_* equal to 7 + 3K and the exact RA logarithm cutoffs for every k. In particular the finite rank hypothesis has a precision parameter of its own. Changing that parameter cannot change b_* in the polynomial.

I checked the earlier tilt first. In the coordinates S = 3(1+y)/(3-y) and P = 3(s-1)/(s+4) one has P(S) = 12y/(15-y) with nonnegative Taylor coefficients. The boundary equation gives |s|² = 3 Re s and |s-4|² = 16-5 Re s. The left portion of the real-part bound reduces to 88 x² - 71 x + 16 ≥ 0 with discriminant -591. The other portion ends at 6/7. This verifies the exponent 7/8. At y = 9/19 we gain P(7/4) = 9/23. The difference is 89/184 and the spare 3/184 absorbs (3 + log N)². The current level-sensitive cutoff in gt:tilt works directly with 2^59 sqrt N and 19^13 > 2^14 9^13. For d = bits N the factor remaining is at most 2^(59-68) × 19/10 < 1/256. The conversion d ≤ 2 bits D + 13 gives the displayed D cutoff.

The complex estimate survives a single finite agreement. At inverse height u ≤ 2N the discarded terms are at most 384 u^7 / Z^4 for a cutoff Z ≥ 8(2N)² by reserving the decay exp(-Z/u). This is the only place a Hasse bound at unlimited indices of the matching cusp would initially seem to be needed. Later comparisons use |u_n| ≤ σ(n). In particular it would be unsafe to apply Hasse to an arbitrary normalized trace at every untested prime.

## Constructing a positive polynomial filter

Write s = 1 + W(y), W(0) = 0, W(t) = 3/4, and seek W with positive coefficients. Filtering by ((1+r y)/(1+r t))^M leaves the target value unchanged and preserves the sign of each coefficient weight in every truncated power. If M ≥ q log N, the N-dependent part on |y|=1 will be at most ((1+r)/(1+r t))^M provided
```
Re W(y) ≥ 1/2 + q log (|1+r y|/(1+r)).
```
The logarithm itself has alternating coefficients. Its quadratic term blocks positivity. Adding a positive constant also breaks W(0) = 0 and lets untested translated coefficients into the prefix. I instead added a polynomial C with zero constant and Re C ≥ -1. If v is any real vector and R = sum v_i², then
```
C_j = 2 sum_i v_i v_(i+j) / R
1 + Re C(y) = |sum_i v_i y^i|² / R.
```
For a long flat vector the first coefficients approach 2. The endpoint discontinuities create a linear loss at small shifts. Tapering the vector by v_i = (i+1)(30-i) gives smaller losses there. Positivity of the second coefficient essentially demands a ≥ q r²/(2 C_2). Positivity of the harmonic comparison demands a ≤ q log(1+r) - 1/2, less the truncation remainder. To hit the prescribed value at t one must also impose a = (3/4-qT(t))/C(t) where T is the degree 29 logarithm. These three conditions compete. Pushing r toward one while using this correction made the second coefficient fail. Taking t very near one raised the total multiplier loss or forced a large correction.

I selected r = 7/12, q = 27/20 and t = 3/5. Exact integer floors after scaling by 10^8 are 12007929 for a, 22650 for the smallest corrected coefficient and 359588858 for the value W(1). The unit-circle comparison follows from the autocorrelation identity and a finite geometric series with derivative denominator at least (1-r)². The bound on |s-4| needs its own argument. The crude triangle estimate 3+W(1) exceeds five. In the right half-plane use the lower bound for Re W. In the left half-plane multiplication by 1-y and the decreasing coefficients give |C| ≤ 4/sqrt 2. This yields the radius five needed for the larger Mellin domain.

## Constants and arithmetic transfer

An absolute series estimate at radius five would cost a large power of N and erase the benefit of the tilt. Instead split the Mellin expression on the actual boundary, use its absolute series at eight only for the tail, and compare the prefix at 1/2 with one finite inverse product at h = 2^34 10^K. This gives an error of at most 1/2 at radius five. Use one specified h per curve. There is no interchange of h and K. The power series at radius eight has the majorant of b21g:Hinfty times b21g:scaled, uniform in h. The factor (5/8)^K is enough against 2^136 D^12.

For the pointwise multiplier I initially bounded each long factor by exp(Re s/j + 25/(2j²)). This gave 2^16 before the Mellin term. Splitting off 1+Re s/j keeps the variance term (25-(Re s)²)/(2(j+Re s)²). Its sum from j=6 is at most (5-Re s)/2. Splitting the real parts into six unit intervals and retaining the first five factors explicitly reduces the bound to 7500. Thus 2^14 (3+log N)² suffices including the Mellin term and errors. Using log 2 < 52/75 yields the simple coefficient constant (104 d)² for d = bits N and the binomial power ceil(117 d/125).

The prior lower bound at 7/4 was .257. The positive Euler comparison involves a squarefree expansion whose product with a short sum over square factors remains a subseries of the same positive majorant. Distinct pairs (j,k) with j squarefree give distinct j k² even when gcd(j,k) > 1. Taking k = 1,5,7,11,13,17,19 improves .257 to .2673. This uses no modularity. It permits a tail budget 1/60 and leaves enough for two weighted comparisons and a positive difference from 1/16. For indices j ≤ K/10 the elementary binomial weighting by 1/2 gives translation loss at most 4^k(19/20)^k, so the actual coefficient under growth still exceeds 1/16 + 2^-15.

The final finite test uses the least m ≥ 1 with
```
(104 d)² (95/81)^ceil(117 d/125) (3/5)^m (5/2) < 1/60.
```
Its coefficient on bits D is strictly less than .585 asymptotically, with an additional logarithmic term. The all-input bound is ceil(3d/10) + 49 ≤ ceil(3 bits D/5) + 53. The continuous approximation points near d = 522. The exact proof uses a decreasing ratio of consecutive terms and two integer comparisons of 400th powers, so it also covers nonstandard bit lengths.

## Shortening the prime list

For shorter agreements it is expensive to replace all Dirichlet coefficients by the RA rationals in the radius-five norm. Apply the filter first to the exact finite K-term polynomial formed with the matching series. Only its value at 7/4 and the first m translated coefficients need comparison with the RA polynomial. The exact loss on a unit of l¹ error at four is bounded by
```
H = sum_{j<m} binom(K-1,j) 3^(K-1-j) (3/4)^j
  ≤ 8^m (99/32)^(K-1) < 2^(3m+31K/19).
```
Summing the divided powers at each n before summing over n saves a factor K. The one-cusp version therefore needs agreement to 2^l with l = ceil(31K/19) + 3m + 16. Replacing the entire polynomial on the complex circle would require extra precision.

The normalized trace actually yields a form on all of Γ₀(N). A bound merely stated to be primitive recursive for the other cusps need not help here. I obtained a coefficient-independent height bound using the same agreement. In each left coset choose the lower row (t,v) with t a positive divisor of N and |v| ≤ N. The cusp period h = N/gcd(N,t²) has t h ≤ N. This width prevents a spurious N³ in the inverse height on a full period. For reduced height between 1/2 and 2h the inverse height is ≤ 10 N². For greater height Fourier decay starts from that very period. This proves y |f(z)| ≤ 16 N(3+log N) globally, with all numerical constants explicit. Integrating the squared difference from a finite Fourier polynomial gives the first H absolute coefficients a bound of order H^(3/2), with a factor N(3+log N). Dyadic summation yields a tail decaying as Z^(-3/2). That gives l = ceil(7K/6) + 2m < 4K/3 for the actual cusp lattice rank test. In all versions K, b_* and the tested d_(j,4) stay exactly as in RA.

The rank consequence still has a large prime list. No comparison of 2^l with the determinant cutoff X is automatic. No claim about minimal analytic order or the winding comparisons follows from a finite agreement alone.
