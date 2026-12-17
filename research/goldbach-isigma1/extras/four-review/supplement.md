# Challenge of the 8192-bit alternative and the smaller conductor range

17 December 2026. This is separate from [TG-RF01–08](first.md). I read both standalone and appendix proofs, including the numerical table calculations and their dependence on the analytic portion of the [first assembly](../../v4/drafts/first/goldbach-isigma1.tex). Scope is Protocol A author verification. The proof of the proposed numerical ERH itself is outside the scope.

| Reviewed text | SHA-256 |
|---|---|
| [Standalone](../odd-finite/smaller/drafts/03-smaller.tex) | `679976611a83e9f72e38e3664573a8d8f08df4222f59a3189ec2734458febc06` |
| [Appendix](../odd-finite/smaller/drafts/02-appendix.tex) | `95ed06b3b41f0e512c5144438a9c590603af8eb491f882f519bec90978773482` |
| [Additional comparison at twelve](../odd-finite/smaller/twelve.md) | `775dc01f858e1b2d1a7c3660878c403467114ddc336087ef9ef8b98d1f698c87` |
| [Horizontal lattice argument](../twelve/twelve.md) | `edcff242aa4cb79cbfe960419c2826caa504fcccbad8a1044b41e6fb267827d7` |
| [Reader checks through the appendix](appendix.py) | `8b1d7266a3405ecd6d8b8dd4db5c1d88836bfa814c2ae4ea1c43922cbea1da7d` |
| [Output](appendix.out) | `15ec70e579d0150e2e5c630d1f4ae57df30b87418074798a3f8bbbf8f9c3edeb` |
| [Reader checks through the additional comparison](harmonic.py) | `cbdb40dd6c653b28bf90b366d927bf0bbc7045e9937432bc9015367178c2041c` |
| [Output](harmonic.out) | `a39f25b5b55dc789c41d26927a8fbb293def1d184a7af0e018f63d26c8693c75` |

Run here using CPython 3.9.6 with assertions enabled. These checks repeat [the original replay](replay.py) before carrying out the supplementary comparisons.

```sh
python3 -I -B appendix.py ../../v4/drafts/first/goldbach-isigma1.tex ../odd-finite/smaller/drafts/02-appendix.tex
python3 -I -B harmonic.py ../../v4/drafts/first/goldbach-isigma1.tex ../odd-finite/smaller/drafts/02-appendix.tex ../odd-finite/smaller/twelve.md
```

## TG-RF09a. Interface and finite calculation

The first extension concerns $2^{27}<N<2^{28}$ odd. It uses exactly the premise at $d^2\le13N$ and gives $100R(N)l(N)^3>N^2$. The upper range has the stronger coefficient six by the existing theorem under this same premise. In the new range $T=N/2>2^{26}$ is strict. This is needed at the limit of the disjointness test for $s\le64$. The integer at equality is even. The first assembly supplies the primitive bound at $1\le d,r\le t$ with no further lower bound on $\log t$, so even the mass arguments at $t\ge T/66>1000^2$ and the revised minor range are legitimate.

The finite argument applies the algorithm of the first assembly with $B=16384$ and $h=16170$. My independent repetition by trial division and least summands gives 1899 odd primes, 8190 even targets from 6 through 16384, maximum least odd prime 173, and all 8300 translated covering intervals with gaps small enough to meet on the odd lattice. The 27 candidate residues through 127 use 29914 tests, the last successful prime 134211001 leaves 6726, and the sieve bound includes every possible least prime factor. The exceptional even target four is still separate. These are closed number computations.

## TG-RF09b. Restoration, Euler and residual terms

For the full comparison one has either odd $q$ or $4\mid q$. Allowing numbers twice an odd number here could double the factor for restoration at 2. In the stated cases the full-list fraction descending through the complementary prime-power divisor at 2 is at most $1/2$ when 2 divides $q$. For the selected half it is zero. At an odd $p^a\Vert q$ the restoring slots have exactly the fraction $1/\varphi(p^a)$ in either applicable list by the same orthogonality as in TG-RF03. Their contribution in absolute value is allowed additively for every prime. With $q<60000$ there are at most five different odd primes and at most one additional prime. The largest sum of the six displayed individual upper bounds is $1.6$. Thus $1.7(L+1)$ for the mean suffices. The initial adjustment for even powers and the removal of nonunits cost at most $7(L+1)$ in total, paid outside the factor $\eta\sqrt q$.

For the remaining terms division by $\eta P$ gives the displayed two fractions. The exact factor $1/\sqrt r$ in the first can be bounded by one. The second uses $r\le1.62\sqrt T/q$ in the first case and $5.06\sqrt T/q$ in the second, with $q\ge4$ there. The resulting upper bound is below $.001186183$. Using $.0012$ and its half where needed is sound. Weights of conjugate errors can first be bounded by the common $\sqrt q/\varphi(q)$ on the chosen list, so the pairing of errors is legitimate.

For balanced parity at $u=.5+.65r$, the one-unit digamma shift follows immediately by the gamma recurrence. The bound at $u=1.15$ after subtracting $\log(2\pi r)$ is below $-2.1745317$, and the stated derivative has numerator $-u^2-2$ after multiplying by the positive denominator. The exceptional unbalanced list at four has $r>100$, so the same $2.17$ reduction works individually. At modulus one below $r=100$ the proof keeps $g=1$. For the selected half, the ramified conductor savings offset the possible positive Euler contributions as in TG-RF03. This is a separate use of the descending fractions from paying for the restoration, which is funded out of the residual allowance. The exceptional progression costs below $.021732$ at $X=13200$ and less thereafter. Thus $2.145$ holds.

## TG-RF09c–d. Global arcs and local comparisons

I used both rows from the actual appendix. In the middle range the bound is convex in $y$ where $y^2=X/\sqrt T$. The small and doubled bounds increase with the allowed endpoint. The largest upper bounds are below $1.137559$ and $1.111273$ for the respective doubled entries. Even the second small entry is below $.799931$. The new $Q,K$ suffice for the principal estimate. For $q=1$ the intermediate estimate keeps the weak subtraction until $r=100$. The function $f$ applies on $[\sqrt3,18]$ and, subject to the same bound on $X$ as for the full wave, also beyond 18. The periodic error still costs below $.000001$. The cubic bound uses $4(.6)(3.75)=9$ after completing a square. Its constant part costs below $.0044$ using the actual translated union length.

The local windows have $X\le8192$, so the full wave bound is available. For $s$ through $12.25$ the endpoint check with $\sqrt2\,s$ works by convexity of the maximum with $.03$. From there $3.6(.09)=.324<d(12.25)$. For a minor sample at $q\le191$ the omitted radius implies $s^2\ge4K$ on both pieces. Beyond $X=324$ the combined comparison is convex in $\sqrt X$ and lies below $.27$ at both ends. At $q>191$ use the inner and outer endpoints $13.7$ and $27$ respectively, retaining $m_2=1.6$ on the outer piece. All six printed upper bounds pass. The closest to its printed upper rounding is the outer value below $.356830$ at $s=27$ against $.357$. The two signed lower bounds use $4100\cdot20$ in place of $5800\cdot25$. The factors after squaring are enough for $.315,.124$.

## TG-RF09e. One checker error, its correction, and the count

The last linear segment of $d$ now has nonzero intercept. The displayed formula for each lower credit is
\[
 (D-.84)F_j'(64)+.02(2j+F_j(14)-F_j(2j))
                   +\frac{.48}{37}(F_j(64)-F_j(27)).
\]
The coefficient of $\log(64/j)$ after expansion is $2(D-.84+.48\cdot64/37)$. I found that the [first checker](../odd-finite/smaller/drafts/01-margins.py), SHA-256 `21496794f8f42f41f5269d8e891d9478e0ff6e55de5855632e60c72e5e74c586`, used $2D$, overstating the two credits by more than $.0809296,.0674413$. Consequently its passing tests did not establish the claimed lower comparisons. Both manuscript versions already had the correct unexpanded expression. The [corrected checker](../odd-finite/smaller/checks/margins.py), SHA-256 `a800fb4d3cc0fbb466b95d740811dbcf5b999c470ad8a229c7690145e6546b38`, now evaluates that expression. I reproduced its [output](../odd-finite/smaller/checks/margins.out), SHA-256 `99d43e606efd2dd05b0ba9eaab0345748da98ab21c358c975033f651fd4a6396`. My independent check gives lower comparisons of $8.417064609,6.902603414$ and $8.165236644,6.686980967$. These validate the original conservative entries with the printed values of $D$.

The new cutoff retains $3,5,7$ and their product. It permits the $.705$ upper bound on loss coefficients only through 37 here. All later losses are smaller than the sixth largest cost bound. The altered model, with its total tail explicitly subtracted, still exceeds $.3569$. The threshold $\sqrt N/2$ on prime bases costs at most $.607$ of the full weight for larger squares since $T=N/2$. The smaller primes cost at most $\vartheta(\sqrt N/2)$, giving the convex combination in the article and a bound below $1.12\sqrt N$. Higher powers cost below $.43\sqrt N$ by decrease. Thus the normalized proper-power cost is below $.007$. I obtain the same exact net scores $11777/5687500,4931/2250000$. Both exceed $.002$, enough for the stated bound via $\log N<.7l(N)$. All changes concern numerical tests and uniform inequalities. The conservation argument of TG-RF01 applies unchanged.

## TG-RF10. Smaller conductor range

In TG-S11–13 the count uses $d^2\le12N$ for all odd $N\ge2^{27}$. Above $2^{28}$ use TG-E01–03. Below it use the horizontal comparison of TG-E01, based on the exact first coordinate rather than the length alone. The two possible signs in the final companion pair ensure that a horizontal square at most six is available before doubling in units of $T$. If the nearer choice fails, its squared length exceeds six and the derived bound $6+4s-4\sqrt{6s-3.142^2}$ for the other choice applies. Both convex endpoint comparisons in E use only the normalized determinant $3.142$. The chosen vectors are still nonvertical at $\sqrt T>8192$, and $q^2\le24T$ guarantees $q<60000$ on the new interval. All other intervals use $X\le8192$ directly. With the enlarged $X$ ceiling the vertical bound uses $35(1.65)$ and the residual is still below $.0012$. At $X\ge13500$, $2.2(9\log X+45)/X<.022$ strictly by $\log13500<10$ and monotonicity.

I checked the new doubled harmonic estimate for all positive rational cutoffs. The midpoints $2k$ have successive decreases between zero and $1/(24k^2)-1/(24(k+1)^2)$ after subtracting the logarithm. This follows by the odd series at $1/(2k+1)$ and $4k(k+1)\le(2k+1)^2$. Starting at $k=2$ the total possible loss is at most $1/96$. On $[2k-1,2k+1)$ the signed logarithmic adjustment uses $1/(2k)<1.3/x$ for $k\ge2$ and $\log(3/2)<1.3/3$ for $k=1$. The opposite adjustment is always bounded by $1/x$. For $0<x<1$, $\log x+1.26-1.3/x<0<\log x+1.31+1/x$. This covers the small scaled cutoffs even before adding the primes.

Expanding the additions at 3 and 5 directly gives nine terms in $J(x/h)$, with coefficients obtained by multiplying the two triples $(1,1/6,-1/6)$ and $(1,1/20,-1/20)$. In each term one uses the indicated lower or upper bound according to its sign. The resulting constant exceeds $1.511907277$ and the $1/x$ cost is $8.625$, proving the stated $1.51,8.7$. The subsequent additions are nonnegative. Using these constants in the unexpanded terminal credit of TG-RF09e gives both pairs of printed lower bounds, in particular $G_2>6.952056088$ for the second row. The upper comparisons $1.127991600<1.128$ for the second even case and $.470496555<.4705$ for the first energy bound are close but sufficient. The readers' exact score fractions equal those displayed. I also reproduced the [original check](../odd-finite/smaller/checks/twelve.py) `9902467b5074d433aca1a1bb0e9c44b946e9a50f801e5e68b09dbb9be1433749` and [output](../odd-finite/smaller/checks/twelve.out) `ab22d29995ad84dad8dfbc664982d179f338b40e491cecdd51c6ecfe19ef368e`. No open mathematical issue remains in this review.

