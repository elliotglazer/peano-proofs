# Exponent five by a descending ramification order

Original working note for [the descent](../drafts/five/descent.tex), 17 December 2026. This route aims to leave only primes at least seven for the [direct height argument](one-packet.md).

**FL-F-N1, Euclidean division.** One can avoid cyclotomic class numbers and geometry of numbers. Use the five coefficients for $\sum a_j\zeta^j$ modulo simultaneous translation. With $M(x)=x\bar x$, $\sigma(\zeta)=\zeta^2$, the two nonnegative quadratic quantities satisfy
\[
 M(x)+\sigma M(x)=\tfrac12\sum_{i<j}(a_i-a_j)^2
       \le\tfrac52\sum_i a_i^2 .
\]
For $x/y$, all five coefficients can be rounded directly or after a simultaneous half shift. The two squared errors at each site sum to at most $1/4$, since their absolute values sum to $1/2$. Of the two roundings, one has squared error sum at most $5/8$. The bound on the fourth degree norm of the residual is $(25/32)^2$. Ordinary rounding in four independent coordinates would not give this bound. Thus the elementary least-norm argument supplies unique factorization by number induction.

**FL-F-N2, units.** Reducing a unit modulo $1-\zeta$ is insufficient to detect a fifth power. Require instead a rational integer residue modulo $5$. For $\eta$ with this condition, $\eta/\bar\eta$ has pairwise squared-difference sum four. It is $\pm\zeta^j$, and the congruence forces $+1$. The real units are $\pm\phi^k$ for $\phi=(1+\sqrt5)/2$. Dividing by powers of $\phi$ puts the positive value between $1$ and $\phi$ with the upper endpoint excluded. Its conjugate is plus or minus its reciprocal. The integer trace then forces the value to be one. The residues of $\phi^k$ determine $5\mid k$ because $\phi^5\equiv3\bmod 5$ and the coefficients of $\phi$ for $k=1,2,3,4$ are units modulo five.

**FL-F-N3, closed descent class.** A first case with none of the three integer bases divisible by five is impossible modulo $25$, using the four signed residues $1,-1,7,-7$. In the second case one must pass to ring elements, permit an arbitrary unit on the right, and minimize the positive parameter $n$ in
\[
 x^5+y^5=\epsilon\pi^{5n}z^5,\qquad \pi=1-\zeta,
\]
with nonzero pairwise coprime $\pi$-units $x,y,z$. The exceptional factor has order at least two because the quotients $(x+\zeta^j y)/\pi$ traverse all residues modulo $\pi$. As the other four orders equal one this gives $5n-4\ge2$. This check prevents the last step landing at zero. Rotate $y$ by a fifth root to put the exceptional factor at index zero. For the other factors normalize by $1-\zeta^j$ individually. The difference at indices one and two is a unit times $(x+y)/\pi$, hence has order $5(n-1)$. In particular the two normalized factors are congruent modulo $5$. Writing them as units times fifth powers and reducing the latter modulo $5$ gives a rational integer residue for the unit ratio. Absorbing the unit by FL-F-N2 produces another equation in the same class with parameter $n-1$. Pairwise coprimality survives because the remaining roots have disjoint prime support after removing $\pi$.
