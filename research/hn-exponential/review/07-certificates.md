# Protocol A review 7 — Derivative certificates and whole-frequency verification

**Verdict.** Pass for §§10.1–10.6 of the version below. I found no mathematical defect in the Bessel argument, Proposition 26, the twenty numerical inequalities or their application in Theorem 25. An independent integer calculation gives the stronger bound $F(s)\ge 2^{-52}$ for every $s\ge0$ in all twenty rows, with $B$ as in §10.6. This margin is for the interpolated data in the paper. It makes no claim about the sharper upstream density bounds.

**Scope.** I checked the analytic argument through the transfer to rational finite graphs, inspected both supplied implementations, ran them, and wrote a separate verifier. I checked the invocation and box parameters against Theorem 1 and the construction in the cited lattice paper (release v1.17.0). I take that theorem as an input. I did not reprove the earlier lattice theorem, audit the original external archives, or formalize the argument in a proof assistant.

## Version and reproduction

SHA-256 digests for the reviewed inputs and the independent program follow.

~~~text
6a71921dbd605ea93b79f211c231714f20e6c1410329afccd03f13c21e895062  double.tex
33eb4c0be7459bb35afc9ca468e7a61f2a7fe88a11bec16fc198f0cf810c349c  notes/coefficients.json
a02e7cc8d3ce77bd98dde384bda6a480d37a67b20b2273e9ee4d9e0336c0447d  notes/profiles.py
b3a93f2fc559fb5e89f36360d5c38cab8b969055bdd131e8148a96db292ac734  notes/verify.py
70596f3802ac6493dcacc78c29a1d96b83bd0bb639867a2c26fa2b9601f37ca0  notes/recheck.py
5e2c0a9e2187739d56c6ce7fc7e95e3bceb5756ec118038fdc8ca32b6ccc0e90  07-direct.py
~~~

I used CPython 3.12.14 with assertions enabled. From the directory containing the manuscript, substitute the directory of this review for REVIEW.

~~~text
python -E -B -X utf8 notes/verify.py
python -E -B -X utf8 notes/recheck.py
python -I -B -X utf8 REVIEW/07-direct.py .
~~~

Both supplied checks passed all 9,608 unit intervals and 20 tails with the table's thresholds and endpoints. Maximum branch depths on the bounded intervals and tails were respectively 9 and 0 for the Bernstein check, 12 and 4 for the power-basis replay. The statement that no tail subdivision was needed concerns the Bernstein check. The independent run had maxima 18 and 9 on a different partition. Its row-by-row output is in 07-direct.txt.

## Analytic argument

* **Lemmas 19–20.** Along a translated segment, a bad starting point belongs to the last $\alpha r$ of occupied length. This proves the exceptional-set estimate even for a segment wrapping around the torus. The divided-difference denominator is at least $\sigma^\ell i!(\ell-i)!$, giving precisely $(2/\sigma)^\ell$ after multiplication by $\ell!$ and summation. The finite projection is essential here. Its highest required derivative has order $2m+1=\nu$. The sphere moments give $\sqrt{c_{2j}}/c_j\le2^j$, and $(1+D/\nu^2)^m<e$ since $mD/\nu^2=1-\nu^{-2}$. Both error terms in the final contradiction are strictly below $2^{-2D-5}$ already at $D=16$ and remain so.
* **Lemma 21.** Convexity and integration over the last $a^{1/3}$ before $a$ give the stated $3/5$ slope factor. The cosine kernel stays positive because $p_0(x_0-a)<1/2$. With $V=\sqrt p\,Y$ I get $V_w=Y'/\sqrt p+bV$ and $q=-b_w-b^2\ge0$. Thus $\int_{w_0}^w q\le b(w_0)=1/2$. The angle starts below $\pi/2-1/3$ and $w_0>1/4$, leaving a strict $1/12$ allowance. Indeed $\partial_a I_a(s)=-\arccos(a/s)$ and $\nu-a=1/[4(\nu+a)]$. The floor counts an endpoint zero, which matters for the strict quantile inequality.
* **Lemmas 22–24.** The midpoint error change on the central pair is at most $-4h^2$, versus at most $4h^2/3$ elsewhere. The zero-offset upper bound is $2(1-\ln2)+1/6<5/6$. For the mixture, the two possible peaks of the secant density are bounded by $3/4$ and $9/8$. Together with the lower bound $3/7$ this gives the stated variation constant, including $x=0,1/2$ by continuity. The identity $\nu(1-F(\nu/s))=I_\nu(s)/\pi$ gives $r_i>\nu/j_i$, in the direction needed to shrink the product on $[0,1/2]$. Clamping extra roots at $1/2$ creates no sign change below $2\nu$. The phase derivative outside the removed interval has magnitude at least $sh/2$, giving $2h+8/(sh)\le6/\sqrt\nu$. The resulting factor $2e^{11/6}(147/32)$ is strictly less than 60.
* **Transfer.** For the odd term $j=2r+1$, the factor $-\mathrm i(v\cdot\xi/s)\phi'(s)$ combines with $\mathrm i^j(v\cdot\xi)^j$ to give $(-1)^r c_{r+1}s^j\phi'(s)$ after averaging. Keeping all of $L$ maintains the cut inequality and positivity above the cutoff. For a largest class, $\rho(\rho-B)\ge\delta/k$. In the first case $\beta-j/2\ge d/4$ for each used term. In the critical case one band works simultaneously for every direction since the mass being divided is that of $X$. Here $N^{-1/2}+C^{-m}\le2/C=1/(EA)$. The remaining upper bound $4MU/E\le\delta/(2k)$ is contradictory.
* **Order and coordinates.** The two branches give $\log_2 u\le9852$ or $\log_2 u<2^{9822}$, respectively. For odd $d$ the last unit coefficient vanishes exactly in dimensions 7 and 11. The integer tests in 07-direct.py check the indicated choices row by row. In §10.4 one gets $kB=15/16$. The pointwise strict agreement bounds only imply a weak bound on the infimum, which suffices since the lattice error is $1/(32u)$. Its unit-distance denominator uses each level exactly $\lfloor(M-1)/H_\ell\rfloor$ times. Adding zero coordinates and taking a minimal induced obstruction preserve the claimed coordinate bounds.

## Rational data and supplied programs

For each cut write $b_*=\sum b_i$. Its contribution to $L(0)$ is $-w(b_*^2-b_*)/2$. An unordered distinct pair contributes $-wb_ib_j$ at squared radius $q$. The constant term is recovered by subtracting all nonconstant weights from $L(0)$. This checks the diagonal correction and the factor of two independently of the ordered-pair implementation. The 32 cuts give 118 active radii summed over rows. All three normalizations agree exactly after clearing scales and restoring the independent verifier's extra margin. The smallest $1/k-B$ occurs at $d=22$ and equals $35813/15210430000000000000$.

The first verifier recomputes the full differential residual of the rounded polynomial. The coefficient of degree zero vanishes at the singular origin, permitting division by $t$. The energy controls the derivative error by $\sqrt q$ times the value-error allowance. Only $q=1$ needs that derivative inside the interval. In the tail the factor 2 in the derivative allowance covers every $\sqrt q$. The integer Bernstein rows have the common positive multiplier $n!$, and the subdivision edge lists have the common multiplier $2^n$. The reversed tail arrays represent twice the two normal-form polynomials after clearing rational denominators. The factor $16T^2$ on the constant is consequently correct.

For the second verifier, let $n=100$ and let $v_j$ be the stored integer coefficients. At $c>0$ each solved residual coefficient after division by $c+t$ costs at most $j(j-1)/2$. At zero it costs at most $j(j+d-2)/2$ after cancelling $t$. The unresolved terms on either kind of interval are bounded in the same units by

$$
n(n+d-2)|v_n|+4(2|v_n|+2|v_{n-1}|+|v_{n-2}|).
$$

Thus the code's $n(n+24)^2$ debit for solved coefficients and factor 1024 for $1/\sqrt q$ suffice. Its dyadic transformations compute $2^np(t/2)$ and $2^np((1+t)/2)$. Charging just negative coefficients gives valid lower bounds on $[0,1]$.

## How the independent check works

07-direct.py reads only the two pinned data files. Dividing the coefficient of $s^{2i}$ by its counterpart in $\phi_d$ turns the even basis element at $j=2r$ into

$$
(-4)^r\prod_{h=0}^{r-1}(i-h)(i+\lambda-h).
$$

For $j=2r+1$ multiply by $2(i-r)$. The T input at index $j$ has ratio $\prod_{h<j}(i+\lambda-h)/(\lambda-h)$ with each denominator inside the product. The D and C ratio is $(-2/\lambda)^j$ times the falling factorial. The program eliminates by descending degree in $i$, proving equality for all series coefficients.

Each block has radius 4. At every center $c$ the program recomputes $f_q(c)$ and $f_q'(c)=-(qc/d)\phi_{d+2}(\sqrt q\,c)$ directly. With integer $X>\sqrt q\,c$ it evaluates the spherical series by nested multiplication through index $n=2X+512$ at scale $2^{400+2X}$. The total scaled rounding cost is bounded by the sum of absolute partial products, at most $e^X$. The unscaled truncation error is at most $X^{2n+2}/(2n+2)!<(3/4)^{2n+2}$ by the real integral representation. Both errors are below $2^{-400}$ before the final conversion to scale $2^{384}$.

The differential equation supplies the individual Taylor coefficients through degree 120 with upward-rounded absolute error bounds. The integral representation gives $|f_q^{(j)}|\le(\sqrt q)^j$, so $8^{120}/120!$ covers the omitted value remainder and the required $q=1$ derivative remainder. No enclosure is passed from one block to the next. For the resulting lower polynomial $p(y)=\sum p_j y^j$ on $[-1,1]$, a subinterval with center $t$ and radius $r$ passes if

$$
p(t)-r|p'(t)|-r^2\sum_j\binom j2 |p_j|\ge0.
$$

This follows from Taylor's theorem. At each tail endpoint a fresh series evaluation bounds the same nonincreasing energy as in §10.6. The polynomial for the squared tail inequality is built in $y=2T/s-1$, covering the infinite endpoint as well. All 1,201 blocks and all 20 tails passed after debiting $2^{-52}$ from $z$.

## Optional improvements

1. In both standalone verifiers, replace the optimization check by an explicit runtime exception when Python assertions are disabled. An assertion on the debug flag disappears with the other assertions under optimization. The documented unoptimized runs and the main wrapper avoid this problem.
2. For readers reproducing the second verifier, include the unresolved-residual bound above and distinguish the two tail subdivision counts explicitly.
