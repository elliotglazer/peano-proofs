# PW-N3. An odd-order estimate by a shorter relation

17 December 2026 UTC. Original alternate proof attempted for the finite-group bias bound, superseded by the disk induction in the companion Bias section. The relation below is of independent elementary interest. It gives the target for all odd-order groups at degree at least eight, without any 3-prime exception. It is not an input to the manuscript.

**PW-N3.1. Parity variance.** Let Q map a finite abelian H to R/Z, have additive degree at most d, and vanish at zero. Translate its phase by half a turn, writing θ(x) in [−1/2,1/2) for Q(x)−1/2 modulo 1. Suppose one has a signed relation
\[
     Q(0)+\sum_{u\in I}s_u Q(X_u)=0,\qquad s_u=\pm1,\quad
     \sum_{u\in I}s_u=-1
\]
in R/Z with X_u individually uniform on H. Then the sum of the s_u θ(X_u) is a half integer, of absolute value at least 1/2. If at most L ordered pairs of distinct inputs may fail independence, Cauchy–Schwarz bounds the variance by (|I|+L) times the variance of θ at one uniform point. The squared mean is just the squared one-point mean, so
\[
   \tfrac14\le (|I|+L)\,\mathbb E\theta^2,\qquad
   1+\Re\mathbb E\,e(Q)\ \ge\ 8\mathbb E\theta^2
                        \ \ge\ 2/(|I|+L).
\]
Here the elementary inequality is 1−cos(2πu)=2sin²(πu)≥8u² on the indicated interval by concavity of sine. With the usual (d+1)-cube of independent increments all the different nonempty subset sums are pairwise independent, since their coefficient rows have a minor ±1. This gives |I|=2^{d+1}−1 and L=0. It misses the desired denominator 2^d.

**PW-N3.2. A six-point relation of order three.** For two independent variables A,B, choose the three positive forms A,B,−A−B and negative forms −A,−B,A+B. Translate all by −A. The coefficient rows are
\[
 (0,0),(-1,1),(-2,-1)\quad\text{and}\quad
 (-2,0),(-1,-1),(0,1)
\]
with signs +,+,+,−,−,−. In commuting translation symbols U,V the original signed combination is
\[
 U+V+(UV)^{-1}-U^{-1}-V^{-1}-UV
   =-(UV)^{-1}(U-1)(V-1)(UV-1).
\]
Multiplication by U^{-1} effects the translation. In particular the six-point difference is a product of three ordinary differences times an invertible signed translation. No division by two on the circle or interpolation of additive polynomials is involved.

**PW-N3.3. Mixed relation.** Use three independent such blocks, and q=d−8 single ordinary blocks with rows 0,1 of signs +,−. Their product is a signed sum of 216·2^q terms, annihilating Q as the total number of differences is 9+q=d+1. The zero row has positive sign and the total sign sum is zero. Each other row has a coefficient ±1 or ±2, a unit for H of odd order. Every two distinct nonzero rows are jointly onto H² if their reductions over each odd prime are independent. Indeed full row rank at all such primes implies the gcd of all their 2 by 2 minors is coprime to |H|. Applying each adjugate gives that minor times any prescribed pair in the image. Integer combination and invertibility of multiplication by the gcd on H then give surjectivity and hence uniformity.

Inside one six-point block, the absolute determinants of distinct nonzero rows run through 1,2,3. The only pair proportional modulo an odd prime is (−1,1) and (−2,−1), negatives of each other modulo 3. No two rows coincide modulo an odd prime and no nonzero row reduces to zero. Therefore any two distinct product rows proportional at some odd prime must be negatives modulo 3. All ordinary bits are zero. Every full block has both rows zero, or one of those two exceptional rows in either order. This bounds the number L by 3³−1=26. Thus
\[
  |I|+L\le216\cdot 2^q+25<256\cdot 2^q=2^d,
\]
giving even a strict improvement in this range of orders.

**Scope and failure cases.** Even order invalidates the uniformity of (−2,0) and introduces many proportional rows. The relation with only one or two six-point blocks still has too many nonzero inputs for the sharp variance estimate at small degrees. The argument supplies neither the full mixed-order statement nor an equality theorem. The companion disk proof is much shorter and avoids these limitations.
