# Read of the 4096-bit alternative

17 December 2026. This review concerns [the proposed supplement, first version](../odd-finite/shorter/drafts/01-appendix.tex), SHA-256 `315d6e8f2d6098b9af7349d4a2d9603eb6f86c2190a9d59dbf4c65ddcec1a794`, read against [the fourth paper](../../v4/goldbach-isigma1.tex), SHA-256 `2addd64df5085ad439dbe1dadf8b9e05b09f23cb0dcf291d54a047cb7e9f49cc`. Line numbers here are for that supplement. The general proof inputs were checked on the fourth paper in [the corresponding review](../four-review/final.md), including its [first full reading](../four-review/first.md) and [lower-threshold checks](../four-review/supplement.md). The exact rational checks below can be reproduced from [the separate calculation](checks/limits.py) and [its output](checks/limits.out). The paper arguments determine the implications. No correctness assertion about a program is used as a premise.

## TG-SR01. Scope

The new numerical implication is the same as the one in Appendix A of the fourth paper, with $2^{26}$ in place of $2^{27}$. Its upper range uses that Appendix with **all the same** record hypotheses, including $d^2\le13N$. For the interval strictly between the two powers, put $T=N/2$, $L=\log T$. The logarithmic row endpoints, $T/66$ and the estimates at $X=qr\le5.06\sqrt T$ suffice. In particular

\[
  d\mid q,\quad 1\le d\le q\le X,\quad
  1\le r\le X,\quad X^2\le5.06^2 T<13N,\quad X<T.
\]

The mass estimate uses $d=r=1$ and $t\ge T/66$. In this application $t=T/(j+2)$ or $T/2,T$. All are rational. The primitive result in lines 1458–1476 of the fourth paper has the indicated range without the cutoff of its §7. Hence it is applicable below the older analytic threshold. For $t>700^2$ its residue and vertical allowances and $15c$ have sum less than ten in units of $\sqrt t$ by decreasing $(3.5\log t+23)/\sqrt t$. The factors for positive masses in lines 88–93 use $t\ge T/2>4000^2$, giving $1.0025t$. Negative masses use $10/700<.015$. The displayed quotient increasing in $U$ has the correct sign. This takes account of the sign of $L+\frac12\log2-\frac12$ as well.

## TG-SR02. Cover and bit interpretation

For the odd sieve, $d^2+2kd$ is a **number** whose bit has index $(d^2+2kd-1)/2$. One must not clear bit $d^2+2kd$ itself. The shifts for the first interval use $j=(p-1)/2$ and $j'=(p'-1)/2$ and give $k=j+j'$ with $p+p'=2k+2$. In a later row $iW-a$ is odd and exceeds every prime in $A$. The other summand at bit $k-1$ has index $k-1+(a+1)/2$, giving $2k+a$, so here a right shift is necessary. All potential second summands are odd in $[3,8023]$. Each interval $[iW+2,(i+1)W]$ on the even lattice starts just after the previous one. The sum at $4$ is supplied separately by $2+2$.

I recomputed the rows by **explicit pair sums** and trial division without using the bit operations. The complete first interval is contained in the sum of the 39-element list with the 1027-element list. For each later row remove every covered large even sum using the odd prime $iW-a$ and every prime of the larger list. The first offset where all are removed agrees with line 48 for all 15 rows. This takes 1321 candidate tests and 526 successful primes. For these and all candidates $iH+a$ in the final extension the gcd tests give exactly the trial-division answers. The extension has 1831 tests. In this rerun the largest gap including the initial gap from three is 120222, smaller than $B-2$, and the remainder at the last prime is 81902. Thus every odd integer in the required range lies in a translated interval of the correct parity. The number of gcd tests for the two prime products is 3152. The elementary offset-filtering gcds with $W,H$ are separate from this figure. The large product has 11634 bits. The uniform bounded-loop translation of the fourth paper, lines 184–238, applies unchanged to these closed computations.

## TG-SR03. New wave and arc estimates

Here $q\le5.06\cdot8192<60000$. In deleting nonunits, all characters use the same original sum, so no new factor multiplies the deletion cost. In restoring at a prime $p\mid q$ there are only slots descending through removal of the entire $p$-part. The proportion is $1/\varphi(p^a)$ for odd $p$ on both lists, since $1+q/2$ on the quotient of the selected list still gives the order two element. At two there are no such selected slots, and the whole list uses at most half for the even case $4\mid q$. This last restriction is needed. The proof never uses the bound at $q=2$ or $q\equiv2\bmod4$. There are at most six prime factors of which at most five are odd. With the per-prime estimate $L+1$, this gives mean restoration at most $1.7(L+1)$. In units of $\eta P$, $\eta=1,1/2$ and $P=L^2\sqrt{X/T}$, the three costs in question are bounded by

\[
 \frac{1.7(L+1)+3.5L+23}{L\sqrt{Tr}}
       +\frac{(2\log q+35)r}{LT}.
\]

For the second term use the decreasing $(2\log q+35)/q$ with $X/\sqrt T\le1.62$ on the full list or $q\ge4$ with $X/\sqrt T\le5.06$ on the selected list. Both give $(2\log q+35)r/\sqrt T\le35(1.62)$. Together these give the printed $.00172$ uniformly. Deletion satisfies $7L(L+1)/T<7(.003)^2(1+1/17.32)<.00007$. Using opposite ends of the entire $L,T$ range independently would miss this last comparison.

On the full list use the character average in Appendix A, including the negative Euler sign and the recurrence at $u+1$. In the balanced case differentiation and substitution at $u=1.15$ give the allowance $2.17$. For the selected list the only unbalanced case has $q=4$ and $r\ge9300/4$. The unbalanced argument for $r\ge100$ on either list uses $(u+1)/r\le.665$. The selected list excludes the principal pole. Its ramified Euler terms are absorbed by the average conductor loss, with the $\log p$ charged at the same descending slots as in the fourth paper. The exceptional unramified cost is $<.032$ from $9300$ by the integral comparison there, leaving $2.138$. Full-list poles give the sharper $15.1c$ coefficient by $2.6/(.65^2-.25)<15.1$, or the coarser $32c(L/\sqrt T)X^{-1/4}$ from $q^3\le16\varphi(q)^4$. The two uses in lines 95–151 are consistent.

The length threshold for the two lattice choices is independent of these coefficients. The same companion argument of the fourth paper, lines 2055–2097, keeps a nonvertical primitive vector. At the upper breakpoint $X=1.62\sqrt T$ the ordinary estimate is valid. Beyond it $4\mid q$, the principal term vanishes and $X>9300$. In the middle interval $X\ge.2(5792)$ rules out $q=1$ with $r<100$. The error in that interval includes both the decreasing pole cost and $.00007$. In order of lines 121–127, testing both endpoints of the convex middle bound, upward bounds rounded to $10^{-8}$ are

| $U$ | Small | Middle left | Middle right | Large |
|---:|---:|---:|---:|---:|
| 17.55 | .87599728 | .48407305 | 1.23527828 | 1.25288541 |
| 18.03 | .85983164 | .47484041 | 1.20561146 | 1.21656184 |

On the major arcs $q/\varphi(q)\le35/16$. On all the retained intervals with $q\le4096$ the ratio is at most $1155/480$. These give the stated $X$ bound for the major arcs and the pole bound in $f$. At $q=1$ use $g=1$ with the smaller pole allowance until $r=100$. The endpoint tests at $1,\sqrt{25.2},10$ give the two bounds there. The ordinary $f$ applies from $\sqrt3$ at the other odd moduli, and also at $q=1$ beyond that special range. Its upper bound at $\sqrt{248}$ is $.09991684$ by upward rounding. The additional $.000002$ is valid since $2L/T<.000002$ and $|z|/T\le248/T<1/2$ on major arcs. The factorization giving $3.6,4.75$ follows by $3ab^2\le.6a^2 b+3.75b^3$ at $a=|S|$, $b=|S-M|$, hence the integrated constant remainder is less than $.0041T^2$.


## TG-SR04. Cubic comparison, pairing of samples and endpoints

Lines 154–252 are the main change. It matters that **all** the numerators at fixed $q$ and fixed offset are mutually inside the same type of piece. In particular, using the tangent argument on a truncated list of numerators intersecting a neighboring major arc could invalidate the mean bound. Here the determinant lower distance of $1/(2qq')$ holds for classes modulo one, including translates. Indeed if two distinct fractions have different translate signs, equality is impossible since the original denominators are odd. For either common sign the usual denominator argument applies. Write $s=j\sqrt q$. For the retained intervals, $T|\beta|\le j^2/4$, $s^2\le4096$ give $T|\beta|\le1024/q$. Thus the sum of two radii times $2qq'$ is at most $2048(q+q')/T\le2^{24}/T<1$. To check interference with major arcs use $T|\beta|\le4$ and $T\delta_{q'}\le14$ with $q'\le155$. The product is at most $36\cdot4096\cdot155/T<1$. Only the center itself can have a major arc meeting its piece. This proves the needed synchronization, including $q=1$. Use the circle by joining halves across zero, and split interiors at $\pm\delta_q$ before choosing rational samples. The two signs of the translates do not change $|S|$.

At fixed $q,j,\beta$ the finite Ramanujan sum with weight $\mu(q)$ has value $1$ at an integer prime to $q$, and $1-p$ at $p^a$ with $p\mid q$ for odd squarefree $q$. The discrepancy therefore has factor $p$, accounted for by $q(L+1)$ since distinct prime divisors sum to at most their product. The case $q=1$ has empty discrepancy. By the reverse triangle inequality, the sum of the absolute values at all numerators is at least
\[
                  T/r-.0275 T/L-q(L+1).
\]
Using $q\le4096/j^2$, $L+1<20$, $T>2^{25}$ and $L>17.32$ gives the positive lower bound $a$ of the supplement for the mean of $t=L|S|/T$. The estimate holds also for the translated list. Passing from this information to a lower bound on individual $t$ would be invalid and is unnecessary.

Measure the error in units of $(T/L)^3$. After globally paying the major constant term, on a major portion $3.6L|S-M|/T\le d(s)$ gives a saving at least $(D-d(s))\operatorname{avg}(t^2)\ge(D-d(s))a^2$. For $s\le11$ the endpoint estimates used here follow from $f$ at $\sqrt7,\sqrt{1.87}\cdot4,\sqrt{1.87}\cdot11$ and the modified pole coefficient $.043$ at $\sqrt3,\sqrt7$ when $3\le X\le7$. In that last range the only relevant odd squarefree moduli below $7$ and above one are $3,5$. At $X=7$ itself the larger coefficient already works. The maximum with the constant $.027$ is convex as a function of the positive argument of $f$. Testing the two endpoints for the linear bound on $[4,11]$ therefore suffices. On the portion $s\le4$ bound from above by the same range ending at $4$ using the **lower** endpoint tests as well. The case $q=1$ uses $.0275$ at $r\le25.2$ and $3.6(.0275+.000002)<.10$.

On a minor portion we have $a\le d(s)$ because $a$ is at most the principal allowance. If $q\le155$ then $j^2\varphi(q)\ge4K$ by the omitted radius. This forces $s\ge\sqrt{56}>7.4$, with $.205<d(7.4)$. For $q>155$, $s>11$. We have $t+2a<D$ for every numerator as follows. Modulus one on these pieces is entirely major. Up to $X=156$ the bound $f(\sqrt X)+3(.205)$ follows since $q$ is odd, so $q\le155$. From $156$ to $7660$, add $132/X$ to $f(\sqrt X)$, using $3U(q/\varphi(q))<132$. The resulting function of $\sqrt X$ is convex with endpoint upper bounds $.91712017,1.08497017$. Also $X\le1.87s^2\le7659.52$. Hence $t+2a<1.1<D$. For $h(t)=Dt^2-t^3$, $h'(a)=a(2D-3a)\ge0$. The identity
\[
 h(t)-h(a)-h'(a)(t-a)=(t-a)^2(D-2a-t)
\]
now gives $\operatorname{avg}h(t)\ge h(a)\ge(D-d(s))a^2$ even if some individual $t$ exceeds $d(s)$. A bare convexity assertion for $h$ on $[0,D]$ would be false. The tangent identity is what is used here.

At all three portions multiply this mean saving by $2\varphi(q)(T/L)^3$, divide by $T^2$ and integrate in $\beta$. The common factor outside the integral in $T\beta$ is $2(D-d(s))/(L\varphi(q))$. Both signs of the offset belong to each integral. The three unweighted $1/r^2$ bounds are $.319,.129,.0374$ by the two arctangent comparisons in the fourth paper and the bound
\[
             1/(2\pi^2)-1/(24\pi^4)-1/(8\pi^2)>.0374 .
\]
The loss factors in parentheses in $a$ stay positive at $r=1.87,6.4,25.2$, respectively. Squaring and multiplying by the preceding bounds gives $.314,.125,.034$ as claimed. No multiplicity for translated centers is missing and the two offset signs do not contribute a second factor two.

All choices made here use one list at a time. At a common rational sample the finite signed sum follows first for a cutoff series and passes to the limit by the common geometric tail of the fourth paper, lines 1670–1746. The tangent inequalities use one array of named values indexed by the numerators, including translates. Add by induction on weak inequalities of their partial sums. The lower bounds for the pointwise averages concern exactly these sums. They integrate on rational subintervals with this common choice of offsets by the same uniform tails and moduli. No comparison of named reals depending on the offset has to be resolved on an infinite table. At endpoints use either valid estimate or discard the finitely many endpoints by the uniform bounds times omitted length.

## TG-SR05. Summation and final count

For $j=1,2,4$, the argument of the fourth paper, lines 2319–2365 applies at $y\ge 2j$. On the linear portion beginning at four one retains mass two from $q=1$ up to $k_j=\max(4,5j/2)$. This is permitted even at $j=4$ since the first mass occurs at four. Then $k_j\ge2j$ and one may integrate the lower density $F_j'$ up to eleven. The base term uses $64\ge2j$ and $D-.36>0$. Ordering the cut points and evaluating the constant masses on rational interiors uses just the rational squares of the endpoints and the argument of the fourth paper. Lower comparisons rounded down at $10^{-8}$ are

| $D$ | $G_1$ | $G_2$ | $G_4$ |
|---:|---:|---:|---:|
| 1.255 | 10.00216167 | 8.27119371 | 6.68170856 |
| 1.220 | 9.66316248 | 7.98093273 | 6.44083946 |

The odd singular sum keeps the full $3,5,7$ product at $Q=155$. The product of the seven smallest larger primes exceeds $2^{27}$. Each adverse loss through $31$ costs at most $.705/(p-1)^2$ since the remaining cutoff is at least five. Each later loss costs at most $1/36^2<.705/28^2$. This bounds the largest six possible costs, without exchanging actual prime entries in a truncated sum. The lines 2385–2475 comparison thus gives $.664$. In units of $T^2$ the periodic loss includes both $(Q+1)/(216K^2)$ and $64(Q+1)/T^2$. With these the result exceeds $.3557$. The upper bound for prime squares uses $e^{-1/2}<.607$ and $(.607+.393/2)\log4<1.12$. For higher powers use
\[
     (1/(2\cdot20)+1/8192)\,26\log2<.46,
\]
with decrease of $N^{-1/6}\log N$ and $N^{-1/2}\log N$. The bound after multiplying by $3C\sqrt2 L/\sqrt T$ is strictly below $.0095$. Using the printed rounded lower bounds for $G_j$ gives exactly $21143/7020000$ and $143411/45075000$, both greater than $.0029$. Since $100(2.71828)^2(.0029)>4(.7)^3$, the prime triple weights prove the count. The $I\Sigma_1$ transfer for this numerical assertion is precisely the first-order conservation argument of the fourth paper, with the same $d^2\le13N$ predicate.

## TG-SR06. Verification method and second text

[The first calculation](drafts/01-limits.py) tried to certify the deletion allowance by $7(18.03)(19.03)/2^{25}<.00007$, a false comparison obtained by separating endpoints. This did not test the stated bound with a common $T,L$. [The corrected calculation](checks/limits.py) instead uses $7(.003)^2(1+1/17.32)<.00007$ as justified above. All other arithmetic tests are unchanged. Logs are bounded by taking out powers of two and the elementary positive series for $2\operatorname{arctanh}v$ with a geometric tail. The positive exponential sums use 51 terms as lower bounds. The square roots and ninth-tenths powers use one-sided integer powers on a $10^{-12}$ grid. The script prints bounds in units of $10^{-8}$ and checks the exact rational inequalities first. It uses the proved brackets on $\pi,e$ of the fourth paper.

The [second text](../odd-finite/shorter/drafts/02-appendix.tex), SHA-256 `4edfd4988ba915993fc9fc13f2cc8f085ac7e4b24dc77595b51fe4024d4a25bf`, changes the sieve wording to explicit bit indices, spells out the coupled deletion estimate just checked and mentions the triangle inequality before division. These agree with TG-SR02–04. All other lines agree. I found no mathematical objection to this version on the hypotheses of the fourth paper.

## TG-SR07. Parallel finite cover at the older threshold

The [alternative finite section](../odd-finite/shorter/higher.tex), SHA-256 `776a3e1a02be5f49670a26d85d29bf70a6be29ae244b05dad62c3bbc63ae75ff`, concerns the **finite** interval ending at $2^{28}-1$. The argument of TG-SR02 applies with the numbers given there. [Independent repetition](checks/higher.py) by trial division and direct sums confirms both initial prime counts, all fifteen last offsets, 1660 candidate gcds, 628 successful right shifts and 3992 final candidate gcds. The prime product $M$ has 23451 bits, maximum gap 240342 is below $241920-2$ and the last remainder is 87358. See the [output](checks/higher.out).

Both successful calculations used CPython 3.9.6 without optimization. From this directory one can reproduce them by `python3 checks/limits.py` and `python3 checks/higher.py`. [Digests](files.sha256) identify the texts, drafts and transcripts.
