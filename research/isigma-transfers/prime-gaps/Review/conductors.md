# Uniform character estimates with one exceptional conductor

## C1. Result and texts

The direct argument of [G2](../G2.tex), lines 191–329, supplies the claimed bounds in $T=\mathsf{WKL}_0+\mathsf B\Sigma^0_2$ with set parameters. For each fixed pair of positive integers $A,D$ one threshold and one constant suffice for every primitive nonprincipal character of conductor $d\le(\log X)^D$. This includes moving, possibly nonstandard conductors. The prime estimate at the same endpoint is unconditional. There is no use of the conditional remark in lines 331–356. The rational version in C4 below eliminates even the choice of an exact real zero.

The relevant working texts and their SHA-256 digests are as follows. Line numbers refer to these versions.

| Text | SHA-256 |
| --- | --- |
| [G2](../G2.tex) | `d44918e3d595b95478d667942d09c80ed8d04895ea3454fe0728af426c73b19d` |
| [Working notes](../G2-notes.md), lines 5–23 | `5e4d5e79cd29059c8945a335fb5243cf9c991521883a8ff8ad6b89a85aad37ac` |
| [Claim record](../G2-record.md), G2-LOG, G2-01 and G2-02 | `95cc24da8845e054129ff6df389ed495dbfc48897c60bed15a01621287650865` |
| [Preliminary alternatives](../FEASIBILITY.md), lines 18 and 30–41 | `502509a74ecfffaa3d69dbfb7d522ddb1417b97e6d44d6faeb29eb740c449359` |
| [Main statement](../prime-gaps.tex) | `0fccbdbfd4f1ec336ff441d7e73746287c8b74f856a348a7321de52ee540368e` |
| [PG, pg156-v1.0.0][pg], lines 2745–2902, 3101–3117, 3148–3169, 3968–3995, 7298–7316 | `ad8bad1621b2eb69ab259cace776b9589469a71bbcd8d87460bbbc650d5b26a6` |
| [Conservation and induction conventions, v1.28.0][logic], lines 194–273 and [Appendix A][cons], lines 16190–16388 | `46ad9d4c40c49d5598a8083ad6f35f59177f28e33a7fcd6bec30dbf8ac2f0e0d` |

[pg]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/pg156-v1.0.0/prime-gaps-156-pa.tex#L2745-L2902
[logic]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/erh-isigma1.tex#L194-L273
[cons]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/erh-isigma1.tex#L16190-L16388

In the later G2 snapshots `81fc8eab51977b3a0959b17228f20dfd2ce2c739a643e91a31ca5c04cd2a1c6c` and `0d5dc555f5c616fb5e9bbbb5acfd0a90fccee5ec07f591368a7a4827d9d0bb46` the small-conductor section at lines 191–404 has SHA-256 `8eebd45b6ddcdf377aff9da34186d6367eb4014a6d7d6f1cb5cf973c14730a4c`, taking those lines in UTF-8 joined by LF with no further newline. The relevant calls now occur at lines 618, 803–822, 1413, 1509, 1699–1702 and 2057, with conservation at 2432–2458. The explicit bound $v/\varphi(v)\le\sum_{e\le v}\tau(e)/e$ at 814 is consistent with C6 since $v/\varphi(v)=\sum_{e\mid v}\mu^2(e)/\varphi(e)$ and $e/\varphi(e)\le\tau(e)$. The updated [record](../G2-record.md) `67d265c4add9bbed1ec1e781848d8f47aab65f3f3facdfba43e3719f381361e0` also records a change to the ratio spacing in the hybrid sieve outside this review.

## C2. Analysis and weak induction

G2 lines 38–140 give the operations used here. In a finite abelian unit group the character phases are rationals modulo one. Testing primitivity, reality and agreement on generators is finite. Reduction of units onto a divisor is surjective by prime powers. Thus two real primitive characters that agree on all units of the least common multiple have the same local conductor exponents and the same values on units. Their conductors and characters coincide. For distinct ones the product character on modulus $dd_0$ is nonprincipal even if imprimitive.

A periodic coefficient of modulus at most one and mean zero has interval sums bounded by twice its period $d$. Partial summation with $n^{-s}$ gives the tail at G2 lines 207–211. Inserting $\log n$ costs at most a constant times
$$
 d M^{-\sigma}\left((1+|s|/\sigma)\log(2M)+1/\sigma+|s|/\sigma^2\right).
$$
The same calculation with two logarithms gives a uniform derivative modulus on a prescribed compact box in $\sigma>0$. For zeta use the counting error of absolute value at most one after subtracting the integral. At the pole, $(M^{1-s}-1)/(s-1)$ is regular by the exponential series. The Euler products and their inverses for $\sigma>1$ can be multiplied first at finitely many primes. Terms omitted beyond $M$ are bounded using the positive series at $(1+\sigma)/2$ times $M^{-(\sigma-1)/2}$. For fixed products of at most four factors a majorant there is $\zeta((1+\sigma)/2)^4$. This supplies evaluation bounds also when $\sigma-1$ is arbitrarily small and positive.

For a real nonprincipal character the Euler product is positive right of one, since its reciprocal is finite there. Hence $L(1,\chi)\ge0$. If it were zero, the pole in $\zeta L$ would be removable. On a disk at one the quotient $L(s,\chi)/(s-1)$ has the integral representation $\int_0^1 L'(1+t(s-1),\chi)\,dt$ with the preceding bounds. Thus the regular product has a coded bound on the circle of radius $7/4$ about 2.

The Taylor argument in G2 lines 218–229 works for variable Taylor indices. For $z=2-s$, integrate the series on $|z|=1/2$ to extract coefficient $j$. The error from omitting $n>M$ is at most $2^j\zeta(5/4)^2 M^{-1/4}$. Each retained coefficient is $a_n n^{-2}(\log n)^j/j!$ with $a_n=\sum_{k\mid n}\chi(k)$. The local geometric sums give $a_n\ge0$, and $a_{m^2}\ge1$. Each coefficient of the regular product therefore dominates that of any partial polynomial in Dirichlet terms. At $z=3/2$ the Cauchy tail has ratio $6/7$. For any finite cutoff $R^2$, expand its finitely many exponentials with their common explicit tail bound, or apply the Cauchy tail to the finite sum itself. This bounds $\sum_{m\le R}1/m$ by a constant independent of $R$, impossible by dyadic blocks. No monotone convergence principle or induction on an assertion about limits is needed. Finite sums of coefficient inequalities use weak inequalities of named reals, for which $\Pi^0_1$ induction suffices.

## C3. The exceptional branch in the manuscript

Fix $\delta=1/(120D)$ and rational $0<\epsilon<\min(1/8,\delta/200)$. The dichotomy in G2 lines 236–251 is one classical case distinction in $T$. In the branch with a zero, take its character $\chi_0$ and a name of one such $\beta$. A rational $r>0$ with $1-\beta>r$ is supplied by strict inequality. This choice is made before $X,d,\chi$. All real operations can use that one name as a set parameter. If there is no such zero, take $\beta=1-\epsilon/2$. Positivity at one then forces $L(\beta,\chi)>0$. Indeed, in the absence of a zero, strict signs at rational midpoints can be found by search. Induction on the existence of a finite trace of those searches gives bisection for any prescribed length in the event of opposite endpoint signs. Recursive comprehension gives the nested sequence and the derivative modulus gives a zero, a contradiction. Also $\zeta(\beta)<0$, since the alternating series is positive and equals $(1-2^{1-\beta})\zeta(\beta)$ by subtracting twice the even terms through $2M$ and cancelling the two integral tails.

For the two-factor product $F=\zeta L_\chi$ this gives $F(\beta)\le0$. For the four factors $\zeta L_{\chi_0}L_\chi L_{\chi\chi_0}$ with $\chi\ne\chi_0$ it gives $F(\beta)=0$. In the latter case the local series in $z=p^{-s}$ is one of
$$
 (1-z)^{-4},\quad(1-z^2)^{-2},\quad(1-z)^{-2},\quad
 (1-z^2)^{-1},\quad(1-z)^{-1}.
$$
The last three cover the cases where one or both character values vanish. In particular all coefficients are nonnegative, $a_1=1$, and the residue $\rho$ at one is positive by C2, also for the imprimitive product.

Here is a direct contour verification of the smoothing in lines 259–271. Write $K(s)=8!/\prod_{j=0}^8(s+j)$. On $\Re s=2$ integrate $K(s)y^{-s}$ with measure $ds/(2\pi i)$. For $0<y<1$ close on the left at $-R$, for $y\ge1$ on the right at $R$, with heights $\pm R$, $R\ge16$. The added sides cost $O((1+y^{-2})R^{-8})$. The residues on the left sum to $\sum_{j=0}^8(-1)^j\binom8j y^j=(1-y)^8$. The right encloses no pole. This proves the kernel formula including its endpoint. Apply it termwise to $F(\beta+s)Y^s$ on the initial line by the C2 majorant.

The shifted line has $\Re(\beta+s)>5/8$ and distance at least $1/4$ from one. On it the growth is at most $C_0 d^3(1+|s|)^4$ by periodicity, using modulus $dd_0$ for the product. The horizontal sides at height $R$ cost $O(C_0 d^3Y^2 R^{-5})$, and the new vertical tail beyond $R$ costs $O(C_0 d^3Y^{-1/4}R^{-4})$. Thus all truncations have moduli. The poles at zero and $1-\beta$ are separated by $r$ in the exceptional branch. The former contributes $F(\beta)$ and the latter at most $\rho Y^{1-\beta}/(1-\beta)$, since $K(t)\le1/t$ for $t>0$.

For $Y=C d^{32}$ the term $n=1$ contributes at least $1/2$ once $C\ge32$. Choose $C$ large enough that the whole new vertical integral has modulus at most $1/8$, using $d^3Y^{-1/4}=C^{-1/4}d^{-5}$. Even allowing $F(\beta)\le1/8$ gives
$$
 1/4\le \rho Y^{1-\beta}/(1-\beta)
       \ll_{\epsilon,\chi_0,\beta,C} d^{32\epsilon}\log(2d)L(1,\chi).
$$
Here $|L(1,\chi\chi_0)|\ll_{d_0}\log(2d)$ follows by stopping at $dd_0$. Absorb the logarithm with exponent $\delta-32\epsilon>0$, then include $\chi_0$ itself by a positive rational lower bound on $d_0^\delta L(1,\chi_0)$. This proves a **single** bound $L(1,\chi)\gg_D d^{-\delta}$ in either branch. Its constant may be ineffective. None of the choices needs uniform search in $D$.

## C4. Independent rational proof of the uniformity step

There is a version in which the only exceptional-character question is enumerable. It also gives a check on where the denominator $1-\beta$ matters.

Set $a=1-\epsilon/2$. Ask once whether any real primitive nonprincipal $\chi_0$ satisfies $L(a,\chi_0)<0$. This is an existential numerical question by the tail bounds. If there is no witness, $F(a)\le0$ for all two-factor products, including exact zeros at $a$. If there is a witness, fix it. By C2 choose a rational $a<b<1$ with $L(b,\chi_0)>0$. Take rational $m>0$ less than both endpoint absolute values. Choose integers $J,R\ge1$ such that on $[a,b]$
$$
 |L'(s,\chi_0)|\le J,\qquad
 |\zeta(s)L(s,\chi)L(s,\chi\chi_0)|\le R d^2
 \quad(\chi\ne\chi_0).
$$
These follow by partial summation at $M=1$, using the distance $1-b$ for the zeta pole and the periods $d_0,d,dd_0$. The choices of $b,m,J,R$ are independent of the moving character.

At each $d$ put $e=\min(m/4,1/(32Rd^2))$. Take equally spaced rational points of $[a,b]$ at spacing at most $e/J$. Approximate $L(\cdot,\chi_0)$ there to absolute error $e$. The first nonnegative rational approximation is preceded by a negative one. At this first point $\beta$ the true value lies in $[-e,2e]$ by the derivative bound. Hence $|F(\beta)|\le1/16$ and $1-\beta\ge1-b$. Apply C3 with $1-b$ in the constant in place of $1-\beta$. The estimate is uniform even though the point now depends on $d$. A mesh approaching one with no fixed $b$ would lose precisely this control. The mesh and approximants use finite traces with known precision, including at a rational point of exact vanishing.

A second check avoids Taylor indices in C2. Under $L(1,\chi)=0$, apply the same smoothing to $\zeta L_\chi$ with $\beta=1/2$ and the same shift. The new line has real part $1/4$ in the product argument, which is enough for the partial summation bounds. The putative pole at $s=1/2$ is removable. The sum is then $F(1/2)+O_\chi(Y^{-1/4})$, bounded independently of $Y$. Choosing $Y=32R^2$ gives a lower bound $\tfrac12\sum_{m\le R}1/m$ from the squares. This argument evaluates a finite weighted sum at each $Y$ and makes no convergence assumption for the original series at $1/2$.

## C5. The rectangle and the actual error

Put $L_X=\log X$, $H=L_X^{1/60}$, $Y=e^H$, $h=H^{-20}$. For $|\sigma-1|\le2h$, $|t|\le4Y$, a truncation $M\asymp e^{5H}$ in C2 has a tail bounded by a polynomial in $H$ times $e^{-3H}$ even for modulus $H^{120D}$. The initial harmonic sums lose at most a bounded multiple of $e^{10hH}$. This gives $O(H),O(H^2)$ for $L,L'$ of nonprincipal characters. For a principal character write the unit indicator as its mean plus a periodic mean-zero sequence. The added pole terms have bounds $O(1/|s-1|)$ and $O(H/|s-1|+1/|s-1|^2)$.

At $1+h$ the trigonometric inequality in G2 lines 293–299 follows first for finite prime products, using $3+4\cos u+\cos(2u)=2(1+\cos u)^2$ at each power. The omitted Euler factors at primes dividing $d$ only retain $3$. The zeta cube costs $O(H^{60})$. If $\chi$ is nonreal, $\chi^2$ is nonprincipal. Otherwise when $|t|\ge H^{-4}$ the pole at height $2t$ costs at most $O(H^4)$. In these cases the fourth root gives $|L(1+h+it,\chi)|\gg H^{-16}$, with loss $O(hH^2)=O(H^{-18})$ across the strip. For the remaining real characters use
$$
 d^{-\delta}\ge H^{-60D\delta}=H^{-1/2},\qquad
 |L(s,\chi)-L(1,\chi)|\ll H^2(h+H^{-4})\ll H^{-2}.
$$
The latter is smaller than half the C3 lower bound for all sufficiently large $H$ with one threshold for all $d$. This proves the inverse bound $O_D(H^{16})$ throughout. For zeta outside a fixed disk around one the same horizontal argument gives logarithmic derivative $O(H^{18})$. Inside use $(s-1)\zeta(s)=1+O(|s-1|)$ and its bounded derivative. Thus $-\zeta'/\zeta$ has residue one and is $O(H^{20})$ on the new left and horizontal sides.

For half-integral $X$, $c=1+1/L_X$ lies inside the strip. For $u=\log(X/n)\ne0$, closing at real part $-Y$ or $Y$ as in G2 lines 313–319 costs $O(e^{cu}/(Y|u|))$, since the added vertical edge is exponentially small in $(Y-c)|u|$ relative to $e^{cu}$. For $X/2\le n\le 2X$, $|u|\gg|X-n|/X$ and the distances are half-integers. Summing with weights bounded by $1+\log n$ costs $O(XL_X^2/Y)$. Elsewhere use $\sum(1+\log n)n^{-c}\ll L_X^2$. This suffices for the stated $O(XL_X^3/Y)$ without a sharper pointwise kernel estimate. Absolute convergence permits termwise integration on the right.

The left vertical measure with $1/s$ costs $O(1+\log Y)=O(H)$ and each horizontal measure costs $O(1/Y)$. The asserted $O_D(X^{1-h}H^{22}+XH^{21}/Y)$ follows, with the single residue $X$ for the prime sum. Since $hL_X=H^{40}$, all these errors save any fixed power of $L_X$. The endpoint $\lfloor X\rfloor+1/2$ gives the same sum with an $O(1)$ main-term change. Taking exponent $D+1$ absorbs the logarithm comparison.

## C6. Applications and first-order meaning

* **Masked factors.** In G2 lines 372–403, 793–810 and 1646–1690 the needed interface is PG lines 3107–3113. For $M\gg x^b$ on polynomial scales, put $L=\log x$. On a dyadic interval, an interval cut and a factor $\log m$ cost at most one extra logarithm in variation and supremum. A twist $m^{it}$ costs $O(1+|t|)$ there. For the constant coefficient, inversion over divisors of $v$ leaves incomplete character sums of size at most $d$ by complete periods, so the total is $\ll d\tau(v)L^{O(1)}$. For $\mu$, the local generating functions give $\mu\,\mathbf1_{(\cdot,v)=1}=\mu*g_v$, where $g_v$ indicates support on primes of $v$. For $j\le\sqrt M$ the inner scale $M/j$ has logarithm comparable to $L$, so C5 and partial summation apply at any desired fixed saving. For larger $j$ use the bound $O(M/j)$ for the count of multiples even near the endpoint. The two harmonic costs are at most $\tau(v)$ and $M^{-1/4}\tau(v)^2$, since $(1-p^{-1/2})^{-1}\le4$. Freezing the other factors at combined scale $\gg x^\lambda$ leaves one of scale at least $x^{\lambda/(2r)}$ for a fixed bound $r$ on their number. Thus $C_1=2$ works independently of $D$, saving and $v$. At squarefree $q=vd$ the number of characters per conductor is at most $\varphi(d)$, cancelled by the corresponding denominator. Summing over $d\le L^D$ costs at most $L^D$, and $\sum_{v\le x}\tau(v)^2/\varphi(v)$ costs a fixed power of $L$. The order of choices of G2 lines 803–805 and 1682–1689 is sufficient.
* **Prime masses.** G2 lines 358–370, 612–618, 1393–1435, 1459–1463 and 1495–1508 use only the prime estimate. Removing prime powers costs $O(\sqrt X\log^2 X)$. Partial summation with $1/(u\log u)$ leaves an error $O((\log z)^{-3})$ above $z$ at $A=3$. This gives the reciprocal-prime mass on fixed positive exponent intervals and the product comparison with $\log y$ by the square tail. The primorial cutoff gives $\log W=(1+o(1))\log\log L$ and $W\le(\log L)^2$ eventually. For the enlargement in PG lines 7298–7316, $P\ge C_0\log W_*$ gives $\gg P/\log P$ candidate primes while each excluded integer costs at most $\log W_*/\log P$ of them. Increasing $C_0$ handles the deletion of the primes of $k$ and the fraction $1/32$. For the last-prime sum away from the walls, $x/m\ge x^{\eta/2}$ gives uniformity in $m$ with denominator $\log(x/m)=Lu_j$. The box and strip argument applies to the specified piecewise smooth tests.
* **Unbounded frequencies.** At G2 lines 2037–2058 set $t=b/L$. For $|t|$ bounded away from zero take $H=C\log(3+|t|)$ with $C$ large. The zeta estimates of C5 depend only on this height parameter. They give polynomial bounds in $H$ for both zeta and its inverse in the strip, and the Euler bound $1+H^{20}$ suffices farther right. Near zero the pole gives size comparable to $L/(1+|b|)$ for $1\le\Re w\le4$. For $|b|\le\sqrt L$ the correction for $W$ relative to $\varphi(W)/W$ has logarithm $O((1+|b|)L^{-1}\sum_{p\mid W}\log(p)/p)=o(1)$. For larger $|b|$ the product bound and its inverse cost at most powers of $\log(3+|b|)$. The local factors of $G_x$ and those of the truncated zeta product agree through $p^{-1}$, with a summable $O(p^{-2})$ error. Partial summation with $\pi(y)\ll y/\log y$ gives the stated large-prime tail. This use requires no exceptional character.
* **Conservation.** G2 lines 2420–2444 use the numerical $\Pi^0_3$ result of [Appendix A][cons] on the $\Sigma^0_2$ implication after prefixing a dummy universal. The real-parameter proof stays in $T$. There is also a direct numerical consequence for C5 alone. For integer $X\ge2$ put $k(X)=1+\lfloor\log_2 X\rfloor$ by binary length. Use guard $d\le k(X)^D$ and error $C X/k(X)^A$ in both estimates, with $C,X_0$ existential integers. The result follows in $T$ by $D+1$ and comparability of the logarithms. At fixed $C,X_0$ a violation has an enumerable finite certificate, using the integer guard, rational phase codes and strict excess in a sum with explicit approximants. Thus this uniform statement is itself $\Sigma^0_2$ and passes to $I\Sigma_1$. Similarly one can use a positive reciprocal integer as the constant in C3 and the periodic tail at one to certify a violation. No need arises to conserve a sentence quantifying over real zero sets.

No change to G2 is required for these claims. The rational construction is an optional proof of the same step. The review concerns the small conductors and their stated uses, and leaves the complete-sum bounds, the rest of the distribution argument and the numerical inequality to their separate proofs.
