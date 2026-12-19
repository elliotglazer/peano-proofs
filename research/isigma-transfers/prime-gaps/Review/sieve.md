# The 34-shift comparison, the two marked factors and a fixed rational lower sum

## Scope and sources

I checked [the variable-endpoint argument](../G2.tex), §§12–14 of [the paper](../prime-gaps.tex), from the distribution estimates through the strict inequality and the selection of consecutive primes. The claim is one proof in $I\Sigma_1$ of $\mathcal K\to\exists x_0\,\forall x\ge x_0\,B(x)$, where $B(x)$ asks for consecutive primes $x<p<q<2x+156$ with $q-p\le156$. The paper supplies $\mathcal K$ separately. I use G2:pnt, G2:dist and the collection and conservation argument at their stated strengths. This review checks their applications here. It does not repeat the complete-sum, distribution or conservation proofs.

The numerical inputs belong to [PG, pg156-v1.0.0](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/pg156-v1.0.0/prime-gaps-156-pa.tex), in the public tree at commit 6edd00c8bd8b5f804e899241593ad09293353378. I checked the formulas against that edition, including [the inherited findings](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/prime-gaps-156/REVIEW.md), especially F5, F13 and F17. The computational boundary is specified in [the PG inventory](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/prime-gaps-156/CHECKS.md), [the reproduction record](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/prime-gaps-156/COMPUTATIONS.md) and [the recorded comparison](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/prime-gaps-156/offline-output.txt). I used the internal mathematical bounds of PG §§14–17 and Appendices G–L, with its 256-frequency computation. I did not regenerate the native enclosures. The new calculation in §4 below reads just the integer inputs of the price comparison.

SHA-256 for the principal texts, measured on the files as read, is as follows.

| Text | SHA-256 |
| --- | --- |
| G2.tex, initial review | d44918e3d595b95478d667942d09c80ed8d04895ea3454fe0728af426c73b19d |
| G2.tex, after the positive-support inversion | bf33921d7ea52ec4a6fb22c6843d70c6f11dbf3eb48953dc4672cd17d35ec410 |
| prime-gaps.tex | 0fccbdbfd4f1ec336ff441d7e73746287c8b74f856a348a7321de52ee540368e |
| [G2 notes](../G2-notes.md) | 5e4d5e79cd29059c8945a335fb5243cf9c991521883a8ff8ad6b89a85aad37ac |
| [G2 record](../G2-record.md), including F9 | 7c1a6e0beaa7056319c835d738709af47684ad1caa1defb2797cb68ec99099b5 |
| [Initial study](../FEASIBILITY.md) | 502509a74ecfffaa3d69dbfb7d522ddb1417b97e6d44d6faeb29eb740c449359 |
| PG, prime-gaps-156-pa.tex | ad8bad1621b2eb69ab259cace776b9589469a71bbcd8d87460bbbc650d5b26a6 |
| [Conservation appendix, v1.28.0](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/erh-isigma1.tex#L16190-L16388), whole TeX file | 46ad9d4c40c49d5598a8083ad6f35f59177f28e33a7fcd6bec30dbf8ac2f0e0d |

The G2 line numbers below refer to the version with the explicit inversion. The earlier changes to the reflected and spacing estimates are recorded at G2-F7 and G2-F8. The argument here uses the corrected G2:dist interface.

## 1. Finite configurations and the normalizations

G2:major and G2:erase, lines 1289–1375, agree with [PG lines 3259–3418](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/pg156-v1.0.0/prime-gaps-156-pa.tex#L3259-L3418). For the small primes use $b_W$ congruent to the negative of the displayed missing residue of the shifts. For $p>34$ there are at most 34 residues to avoid. The cutoff for $W$ may move by $O(1)$ as in G2:ground. It still exceeds 156 eventually, $W\le(\log L)^2$ eventually by G2:pnt, and $B_0=L\varphi(W)/W$, $L=\log x$, tends to infinity. The bump on $[5/4,7/4]$ gives $x<N=n+h_i<3x$ throughout. A prime value of $N$ cannot divide a divisor in the tuple because the total exponent is at most $.2866$. At that site the product of $X_{p,i}$ is $1/\varphi(d_i)$, giving one erasure with weight $1/(B_0\varphi(d_i))$ on allowed integers.

The two empty probe components minus the last two entries give $A(G),A(G-Z)$. The difference of their squares is $H$ and the additional skew term vanishes. The positive-minor input at [PG lines 5465–5503](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/pg156-v1.0.0/prime-gaps-156-pa.tex#L5465-L5503) applies to these entries in this order. The trailing pivots give $0\le D$ and $H\le D$ regardless of the sign of $H$. Only the two empty components couple to the deletion entries. On the deleted set the two vectors agree there, so integrating their product gives $Q=P_{22}+\Pi P_{12}+P_{12}^t\Pi^t$. The identity $2B(B-C)=B^2+(B-C)^2-C^2$ yields the coefficients $Q_{11}+Q_{12},-Q_{12},Q_{22}+Q_{12}$ in the order $B^2,C^2,(B-C)^2$.

For G2:factorial and G2:ordinary, lines 1376–1488, the local factor of the all-divisor Laplace sum at $p\nmid W$, after removing the zeta factor, is
$$
 (1+p^{-s}/(p-1))(1-p^{-1-s})=1+(p^{-s}-p^{-2s})/(p(p-1)).
$$
Its log error is bounded by a constant times the tail of $\sum p^{-2}$. At $s=a/L$ for fixed positive integer $a$, the correction from $W$ after division by $\varphi(W)/W$ tends to one. Thus the sum divided by $B_0$ tends to $1/a$. Tilting by $e^{-v}$, $v=|d|_x$, gives the uniform moments $1/(j+1)$ in $e^{-v}$. To undo the tilt for $v\le Y_1$ one can restrict the continuous ramps to $u=e^{-v}\ge e^{-Y_1}/2$, where $1/u$ is Lipschitz. This gives uniform convergence for intervals by a fixed mesh of endpoints. In particular the erasures of the bounded arrays are uniformly bounded.

After marking $l$ distinct primes $p_i$ with exponent at least $\delta=.000002$, the residual mass is multiplied by $\prod_i1/(p_i-1)$. Dropping its coprimality to these primes costs $O_l(x^{-\delta})$ by one more marking and the bounded residual mass. The ordered mark law therefore uses $\prod_i du_i/u_i$ and the remaining Lebesgue total. Inclusion and exclusion tests the first $m$ entries but constrains the sum of all $l=m+j$ entries. Indeed the multiplicity of a specified $m$-subset in a list of length $r$ is $\sum_j(-1)^j\binom{r-m}{j}$ after division by $m!j!$. The cutoff makes this finite. For the product of two erasures first identify the 33 retained sites and keep the two erased sites independent. An affine test that becomes identically zero must take its prescribed truth value before any strip estimate. For every remaining wall, bounded densities on $u_i\ge\delta$ give the strip estimate by a one-dimensional integration after fixing the other variables. These operations also cover the one-sided small cuts and ties.

Ordinary local expectations are $0$ for a singleton, $1/(p-1)$ for a square, and $-1/(p-1)^2$ for two different sites. The error from different sites is negligible after normalization since the absolute Euler majorant through $x$ is $O(B_0^k)$ and the sum of marked $p^{-2}$ is $o(1)$. For the prime forms the analogous distribution at $p\nmid W$ deletes the omitted residue, changing these moments by $O(p^{-2})$. Each prime outside $W$ is eventually larger than every shift difference. For the prime density the bracket and both 33-site arrays contribute the factor
$$
 B_0^{34-66}\frac{W}{\varphi(W)L}=B_0^{-33}.
$$
This gives precisely 33 copies of the mass normalization. Replacing exponent 34 of the bracket by 33 would lose one power of $B_0$.

The remaining restriction on labels in G2 lines 1489–1523 agrees with [PG lines 3597–3643](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/pg156-v1.0.0/prime-gaps-156-pa.tex#L3597-L3643). Leave $x<N\le3x$ to the bump so the total wall does not cut along the entire limiting simplex. Sum the last prime at scale $x/m$, where $m$ is the other product. Its reference exponent $u_j=1-|m|_x$ is at least $\eta/2$ when the last prime contributes. Partial summation supplies $x/(mLu_j)$ away from the fixed walls. The other variables have the reciprocal-prime laws uniformly on compact exponent intervals away from zero. The endpoint strips have arbitrarily small limiting mass. On the single-prime case use the prescribed empty key near one. This removes any discontinuity on an entire limiting simplex.

## 2. A simultaneous choice of the logarithmic powers

I checked G2 lines 1551–1730 against [PG lines 3645–3787](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/pg156-v1.0.0/prime-gaps-156-pa.tex#L3645-L3787) and [3789–4033](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/pg156-v1.0.0/prime-gaps-156-pa.tex#L3789-L4033). The following choices give an explicit separation between the accuracy for exceptional integers, the integration orders, and the savings requested from G2:dist. They are intentionally large.

Let $H_*(j)=2^j$. We use
$$
 \sum_{m\le Cx}\tau(m)^j/m\ll L^{H_*(j)},\qquad
 \sum_{m\le Cx}\tau(m)^j\ll xL^{H_*(j)}
$$
from G2 lines 174–189. At most 14 prime arguments occur, since $15\cdot.07>1+\log 3/L$ eventually. The number of integer arguments is at most three. Thus $d+c\le17$ and one common bound for the number of separated factors is $r=32\cdot14+512\cdot3=1984$. Here $d,c$ count arguments of the weight, before convolution. Each inverse has at most $1+2\cdot15=31$ factors. A differentiated logarithm adds one. In the integer group this gives $1+31+15\cdot32=512$, retaining a distinguished constant-one factor. The truncations are valid because $16(.07-L^{-A-2})>1+\log 3/L$ eventually for any fixed $A>1$.

**The exceptional support.** Before expanding inverses the error $E$ is bounded by $O(\tau(N)^{17})$ on at most $O(xL^{-A})$ integers. Indeed the cutoff width $\sigma=L^{-A-2}$ gives $O(x(\sigma L+x^{-\eta}))$ changes at each normalized wall. For primes in $[x^{\eta-\sigma},x^\eta)$ the cost is $O(x(\sigma L+x^{-\eta+\sigma}))$ by the harmonic sum over integers. Higher powers $p^k\ge y=x^{\eta-\sigma}$ with $k\ge2$ cost $O(x/\sqrt y)$ by using the first power at least $y$ below $\sqrt y$ and the square otherwise. All constants and the divisor exponent of the unexpanded expressions are independent of $A$.

The fourth moment of $A_{33}$ is at most a constant times $xL^{H_*(264)}$. In fact a fixed imposed tuple costs $O(\prod e_j/\varphi(e_j))$, since each unconstrained cofactor mass is $O(B_0)$ before normalization. The sum over divisors of the shifts is bounded by $O(\prod_{j\ne i}\tau(n+h_j)^2)$. Take the fourth power and apply Hölder with 33 equal exponents. For $E$ its fourth and second moments use $H_*(68)$ and $H_*(34)$. Applying Hölder to the support indicator, $E$ and the two arrays, and using $WB_0^{34}\ll L^{35}$, gives a normalized error of order
$$
 L^{35+(H_*(68)+2H_*(264)-A)/4}.
$$
The principal part of the error costs at most
$$
 O\big(L^{35+H_*(10)+(H_*(34)-A)/2}\big),
$$
by Cauchy and $q/\varphi(q)\le\tau(q)$ in the harmonic sum with weight $\tau(q)^9$. It is sufficient to take $A=2^{268}$ for both bounds. Subtract this principal part from the original error to control its **signed** discrepancy. Taking absolute values separately for all progressions before this subtraction would require a stronger small-support estimate.

**Coherent classes and padding.** Each imposed prime has 33 possible sites, three choices of side or sides, and coefficient cost at most four. The inverse-probability factor for the site choice is included in $33\cdot3\cdot4<2^9$. The resulting bound on the sum of absolute discrepancies uses $\tau(q_0)^9$. The omitted nonunit error before the factor $1/\varphi(q_0)$ is $O(\omega(q_0)x^{1-\eta})$ since the original label is rough. The sum after normalization is negligible.

For padding, choose $x$ large enough that $|q_0|_x\le T_0+10^{-7}$. For $N_0=400000$ added primes, the lowest exponent in the first interval is then at least $4\cdot10^{-7}/N_0$, and the largest endpoint of either interval is at most $.573210/N_0<\delta$. The interval widths are fixed positive numbers independent of $q_0$. Uniformity of the reciprocal-prime law on this compact range gives a positive lower bound for the sum of $1/\varphi(e)$, allowing division by $N_0!$. Removing repeats and the primes of $q_0$ costs $O(x^{-\kappa+o(1)})$, $\kappa=10^{-7}/N_0$. Averaging the unit extensions at $q_0e$ yields the original discrepancy with the mask $(N,e)=1$, divided by $\varphi(e)$. At any fixed integer $N$ of scale $x$ a forbidden shared prime costs $O(x^{-\kappa+o(1)})$ after the sum over padding products. The progression length and coprime mean contribute $O(x^{1+o(1)}/q_0)$, so the total error also saves a power. The red and blue assignments determine the factorization uniquely at each retained modulus and cost at most one additional power of $\tau$. All expectations are finite sums. The primes of $W$ have prescribed unit class $b_W+h_i$ on $N$, and the red primes have the prescribed differences $h_i-h_j$.

**Frequency separation.** The dyadic factors give $O(L^r)$ boxes. On each there are $s\le r$ twist variables. Before separation one can test all the possible integer tuples simultaneously for a nonzero coefficient as in G2:ground, then keep the first witness per nonempty box. After rescaling, a derivative of order $j$ costs $O_j(L^{(A+2)j})$. Integration by parts in a largest coordinate outside radius $L^{A+3}$ therefore costs
$$
 O_j\big(L^{(A+2)j+(A+3)(s-j)}\big)
       =O_j\big(L^{s(A+3)-j}\big)
$$
for $j>r$. Inside, the absolute transform integral is $O(L^{r(A+3)})$ by the trivial bound. A separated convolution is pointwise $O(L^r\tau(m)^r)$ uniformly in the twists.

For an explicit crude bound at $q\le x^{.61}$, group prime factors of $m\le Cx$ until no two groups have product at most $x^{.2}$. At most one group has size at most $x^{.1}$ and there are at most 11 groups eventually. Those above $x^{.2}$ are single primes. Hence
$$
 \tau(m)^r\le 2^{11r}\sum_{e\mid m,\ e\le x^{.2}}\tau(e)^{11r}.
$$
In a reduced progression modulo $q$, the multiples of any such $e$ number $O(x/(eq))$ because $eq\le x^{.81}$. This also bounds the unit average after summing over $e$. Thus the absolute discrepancies of the separated convolution summed with $\tau(q)^{10}$ are $O(xL^{r+H_*(11r)+H_*(10)})$. It suffices to choose
$$
 j=100+r(A+5)+H_*(11r)+H_*(10)
$$
for the Fourier tail. After the boxes, coefficients, integral and normalization are counted, the remaining logarithmic power is at most $-65$.

For the inner frequencies request saving $100+r(A+5)$ from G2:dist. This allows even an extra $L^r$ for the logarithmic factors. All twists have size at most $L^{A+3}$, so the variation on a dyadic factor is bounded by a fixed log power. When a group has scale $\gg x^\lambda$, a factor has scale at least $x^{\lambda/(2r)}$ eventually. Freezing the others gives the small-conductor test in G2 lines 372–403 with the same power two of $\tau(v)$, also for grouped factors carrying a mask. One may now take the conductor exponent and then the saving in that test. Parts 3 and 4 of G2:dist have a power saving, which absorbs each fixed logarithmic power. These are all standard choices made before $x$. No iteration of a variable number of distribution propositions is required.

## 3. Dispatch of the rectangles and the two square completions

At G2 lines 1524–1549 and 1705–1787 the low cases have exponent at most $\max(.2133+.2866,.23698+.26292)=.4999$ before $W$. For the first family the two small-cut bounds, when both floors are exceeded, use
$$
 \max(s,P_0-Y)+\max(s',P_0-X)\le T_0.
$$
Expand the four possible sums and use $s\le X$, $s'\le Y$, $s+s'\le T_0$ and $P_0\le X+Y$. When just one floor is exceeded, subtracting the other floor in its bound gives the joint test directly. From $.007$ on the two linear intercepts sum to $P_0$. The floors bind at $.049$ and thereafter. For the outer pair use the two separate bounds since $X_0+.010<Y$. Assigning a shared prime to just one source can only lower the tails. This verifies the exact families in G2:dist.

In the free trichotomy at $a=.399999$, in the absence of a middle subsum and of a single long factor, each exponent is below $a$. Adding a factor at most $1-2a$ cannot make a first crossing over the entire closed middle interval. If there were at most two larger exponents, place them in separate groups and distribute the others, contradicting total one. Each pair of large exponents exceeds $a$ and therefore $1-a$, so there are precisely three. The remaining exponent is below $.0999985$ and the large factors are smooth. With a single long factor, the complementary exponent and modulus exponent sum to at most $.4+.525860<1$. In either alternative, the nominal exponent changes from the retained witness are $O(1/L)$ and scales change by bounded factors. On the low part separating the largest factor when there is no long one leaves both scales above $x^{1/(2r)}$ eventually.

The replacement argument [PG lines 4072–4191](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/pg156-v1.0.0/prime-gaps-156-pa.tex#L4072-L4191) uses disjoint supports to remove the principal part. For an unconstrained integer group every short argument other than its distinguished smooth factor has exponent below $\eta=1-2a$ at the chosen tuple. A crossing supplies the middle interval. Without a crossing the smooth argument has exponent at least $1-a-\zeta-O(1/L)$. With three nonempty small groups either a pair of smooth exponents is at most $1-a$ and can be completed to a crossing, or every pair exceeds $1-a$. Adding the two inequalities involving one exponent gives a lower bound $\eta+\mu-O(1/L)$ on it. The C short-block caps minus $\eta$ give $.14,.135,.135,.10,.07$ respectively. On S, adding the three inequalities gives $(3a-1)/2$ as the bound for $\mu$, up to $O(1/L)$. In the five-prime replacement $a\le.428231<3/7$ ensures $3\eta>a$. On the five possible triples of counts the combination $(1,2,-6)$ gives $1,0,0,0,-24$. Every prime in a five-prime tuple with all pair sums below $a$ has exponent $>1-2a$ by pairing the other four. Thus the five-prime locus is contained in the required rough support.

For G2:selberg, [PG lines 4193–4361](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/pg156-v1.0.0/prime-gaps-156-pa.tex#L4193-L4361), the omitted-site imposed divisor has coefficient
$$
 b_e=\frac{\mu(e)e}{B_0\nu_\sigma}
       \sum_{e\mid d,\ d\le x^\sigma,\ (d,W)=1}\frac{\mu^2(d)}{\varphi(d)}
       \ll_\sigma e/\varphi(e).
$$
All selected primes of $M$ exceed $x^\sigma$. Thus $t=M[e,e']$ is squarefree, has exponent at most $.552$ and coefficient $x^{o(1)}$. The remaining smooth length is at least a constant times $x^{.448}$ as required by part 3. In the unit mean the variation error is $O(\tau(q)/\varphi(q))$ per $t$, giving $O(x^{.552+o(1)})$ before normalization. The main term is $x/(qt)$ for $(q,t)=1$, zero otherwise. Conditioning on $M$ leaves $1/M$ and at the finitely many primes dividing it all other-site nonempty patterns cost $O(\sum_{p\mid M}1/p)$. The extra site has diagonal $\nu_\sigma/\nu_\sigma^2$. In the 335 bin selections, the bound $t_{\rm bin}\le999$ means the selected bins $g\ge20$ have exponents strictly above $\sigma=t_{\rm bin}/10^4$. For the five-prime pair polygon of [PG lines 4486–4586](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/pg156-v1.0.0/prime-gaps-156-pa.tex#L4486-L4586), the lower exponent is at least $.2-2\beta_i\ge.143538$ on the closure. Both pairs $(V,\sigma)$ in G2 satisfy $V+2\sigma\le.552$. The common rough-support indicator is bounded by $W_{.0699}^2$ since this weight equals one there. This pays the uniform additive errors in the minorants.

The signs in [PG lines 4637–4696](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/pg156-v1.0.0/prime-gaps-156-pa.tex#L4637-L4696) matter. In the first square use
$\tau_m=k_m^0/(w_*K_0^0)$ on the end row. For each $m$, the cost of the shifted outer square is at most $w_* \kappa_m(\|\Xi\|^2+\tau_m^2\|z_{\rm end}\|^2)$ up to the asymptotic error. The negative mixed term involving the end row subtracts twice this last diagonal term in aggregate. All other mixed inner terms vanish to within the prescribed error by the free rectangle, since their row supports are disjoint. The diagonal from $\mathfrak p^2/K_0$ is $1/(w_*K_0^0)$. Together the coefficient is
$$
 \frac{K_0^0-\sum_m\kappa_m(k_m^0)^2}{w_*(K_0^0)^2}.
$$
For the second completion, $24\sum_j w'_j s_j/d_{S_j}$ equals $24v_k$ on the $k$th annulus. The positive last share makes every $v_k$ positive. The cost of the $i$th diagonal is then at most $c_i=\sum_{k\le i}\omega_k/v_k$ before its mixing coefficient. Minimizing $d(1-\alpha)^2/w_*+\alpha^2 c_i$ gives $d c_i/(d+w_*c_i)$ at $\alpha=d/(d+w_*c_i)$ for $d=d_{C_1}$. This is increasing in $c_i$.

For $b=3191,\ldots,3477$, the two telescoping identities follow from $\sum_{b\ge\ell}\varrho_b=1/q_\ell$ on the positive outer range. The inner $z$ is supported in the first 3189 shells. Its product with $g_{>3190}$ vanishes in the limiting inner product, and $3189+3190=6379$ gives the free level for the remaining cross term and the negative square. The latter costs precisely one additional unit of inner price. In particular the correction to the price for C4 and C5 appears once and with a negative sign in G2:primebound.

## 4. An independent two-sided check of the prefix prices

I used [the integer price data](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/prime-gaps-156/data/numbers.json) and their [sparse format](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/scripts/prime-gaps-156/numbers156.py#L116-L144). The zero-based inner sparse entries encode excess over $10^{18}$ in integer units. The 287 outer records start with shell 3191 and use 82 sparse raw shares each. The first 81 shares have the S order and the last is $w_*$. I compared the scalar normalization with [PG's checker](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/scripts/prime-gaps-156/check156.py#L216-L280). The independent [arithmetic check](sieve/check_prices.py) computes both upper and lower bounds directly at the corrected C prices, with exact rational suffix sums. Its [output](sieve/output.txt) is archived here.

* If the raw shares sum to $M$, I compute $Mv_k$ by exact suffix addition and form the annular cost as $M\omega_k/(Mv_k)$. Bound each $\omega_k/v_k$ by its lower and upper multiples of $2^{-256}$. Apply the increasing rational expression for $V_{S_i}$ to the two accumulated values separately.
* The charges $10^{18}\varrho_b V_r^{(b)}$ are themselves enclosed to the same dyadic precision. In the C and end ranges use the exact rational costs before this enclosure. Keep the two correction terms as separate integer ceilings in units of $10^{-18}$, exactly as in [PG lines 4698–4723](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/pg156-v1.0.0/prime-gaps-156-pa.tex#L4698-L4723). Check that the stored price plus those ceilings covers the upper endpoint for every shell.
* All 3189 comparisons succeed. The five C-row upper-shell margins in units of $1/(3477\cdot10^6)$ are $269176,262280,255384,151190,6340$. The ceiling of $10^{12}$ times the end coefficient before division by $w_*$ is $2700172048054$, below $2700180000000$. The ceiling of $10^{18}\max_\ell34d_\ell(X'-(\ell-1)h)$ is $12167617920776337$, matching the coefficient in the price loss.
* In the negative test, withhold the corrections while retaining the actual C costs. The uncorrected prices are **below the lower endpoints** in every shell from 3016 through 3189, all 174 affected shells. This is a genuine violation of the price test, beyond any ambiguity from rounding. It confirms the need for the correction already in the paper.

Reproduction uses CPython 3.12.16 with the standard library, arbitrary-precision integers and fractions, no floating point. From this Review directory, with the pinned public checkout designated by PUBLIC, run

~~~sh
python -B sieve/check_prices.py "$PUBLIC/research/prime-gaps-156/data/numbers.json"
~~~

The output file uses UTF-8 with LF endings. The following SHA-256 values identify the inputs and result.

| File | SHA-256 |
| --- | --- |
| numbers.json | f09f383320be2371bdd764c950d1905926cebb3059d2f0e32dba736bc247178c |
| sieve/check_prices.py | f3a655b1fcfd491b290c0f376c21d41b44a62838d4085eeb6d6df4b4723fe5cc |
| sieve/output.txt | 5792f7a9dca5a7b9211aa6c2fd5a7d8b47cfb177704903be12b405ea83c1f58f |

This check assumes the arithmetic of the interpreter and its rational library. It uses the PG bounds for the C cells and the two polygon estimates. It verifies the application of those bounds to the prices. No numerical routine from PG is imported.

## 5. The probe integral and the positive-support inverse

For G2 lines 1957–2128 the two enlarged total supports and ten marks cost at most $2(.28661+.213)=.99922$ in the exponent, leaving $.00078$ for the ordinary progression error. The absolute local-density bound on one side is $CL^{C_1}\mu^2(d)N^{\omega(d)}/d$, with fixed integers $C_1,N$, by counting the finitely many incidence patterns. The harmonic sum over ordered $N$-factor factorizations costs $(1+L)^N$ overall. At a radial jump a largest factor has size at least $x^{.0599995/(2N)}$. Its harmonic mass in a strip of width $2\epsilon$ is at most $2\epsilon L+O(x^{-.0599995/(2N)})$. Thus taking $C_0=C_1+N+2$ and $\epsilon=L^{-C_0}$ pays both this strip and the $O(\epsilon)$ pointwise perturbation off the jumps. This smoothing width can depend on $x$ without affecting the static mesh in §6.

The Euler comparison in [PG lines 4837–4892](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/pg156-v1.0.0/prime-gaps-156-pa.tex#L4837-L4892) uses the cap $.14825$, strictly above the largest mark $.148$. At a marked residue the local $X$ is $-1$ and the other sites are $O(1/p)$. Hence the first-order marked term is $(-v_1-v_2+v_1v_2)(1-z_1)(1-z_2)/p$ in the indicated local variables. At primes above the cap every monomial inserted with a mark integrates to zero, since the corresponding marked divisor already exceeds its support. The relative Euler error $O(\sum_{p\nmid W}p^{-2})$ is uniform, so it suffices to bound the integral of absolute values independently of $x$.

For the vertical lines, $D_x(y)=1+\min(|y|,L)$ is submultiplicative under addition. On $|y|\le2H$, at least one of $D_x(y+b_j)$ is at least $D_-/2$ by the triangle inequality. The other reciprocal costs one logarithm before saturation and the integral of $D_x(y)^2/(1+|y|)^2$ is $O(L)$ after saturation. For $|y|>2H$ both denominators are comparable to $D_x(y)$. Thus the integrated ratio costs $D_+/D_-$ up to powers of logarithms. The inverse ratio is bounded, apart from logs, by $D_x(b_1)^2\le D_+^2D_-^2$. For the inverse at the sum of two mark frequencies, split any additional logarithms between the two variables using $1+|y_1+y_2|\le(1+|y_1|)(1+|y_2|)$. The exponent of $D_+$ at a site is at most $-1,0,3$ for zero, one, two marks respectively. Ten marks therefore leave exponent at most $-14$ in the total frequency sum after integration of the rapidly decreasing site transforms.

For $|\Gamma_1+\Gamma_2|\le L$, absorb fixed logarithms in the two factors $(1+|\Gamma_j|)^{1/4}$. At given sum the Cauchy bound for the part where one $|\Gamma_j|>R$ uses $\int_R^\infty (1+y)^{-3/2}dy=O(R^{-1/2})$, then takes a square root. This gives $O(R^{-1/4})$ after integration against the remaining power $-14$ of the joint sum. Outside the strip the total is $O(L^{-14}\log^C(2/\epsilon))=o(1)$ even with the preceding $C_0$. Consequently one can choose the total box first, then the site boxes, then the mark boxes, and finally mesh the bounded domain. The local Euler error is now harmless. This order precludes any implicit uniformity assumption on discontinuous signs of moving frequencies.

For the compact limit of $G_x$ the log expansion on $p>x^\rho$ gives the exponential of $-\int_\rho^\infty e^{-wu}du/u$. At $\Re w\ge c>0$ the tail after $R\ge1$ is $O_c(e^{-cR}/R)$ by partial summation. In the inverse this exponential translates both coordinates by the same sum of $j$ variables $u_i>\rho$ with signed weight $(-1)^j\prod du_i/u_i$ divided by $j!$. At the fixed positive smoothing used for inversion, the tilted absolute sum has exponential-series tail bounded using $\int_\rho^\infty e^{-2u}du/u$. Already $2\rho=.2965>.28661$ makes every term of order at least two vanish on the support. There are at least 24 unmarked sites. One such bounded diagonal density controls the total jumps as the fixed smoothing tends to zero. The surviving signed translation is therefore precisely the single subtraction in the PG integral.

### An explicit inverse for the marks

The first version justified the mark inversions via continuity and uniqueness. A positive-support formula makes the use of Fourier inversion transparent. This is now included at **G2 lines 2203–2238**, recorded in G2-F9.

For fixed spatial rates $\Re w_j=1$, put $w_+=w_1+w_2$. Define, for $t\ge0$,
$$
 r(t)=\sum_{j=1}^2\frac{1-e^{-w_jt}}{w_j}
      -\int_0^t e^{-w_1v-w_2(t-v)}\,dv,
 \qquad h(t)=\frac{w_1w_2}{w_+}(1-e^{-w_+t}).
$$
Extend by zero on $t<0$. Both are continuous at zero and bounded for the fixed rates, including $w_1=w_2$. Their Laplace transforms are
$$
 \widehat r(\eta)=\frac1{\eta(\eta+w_1)}
   +\frac1{\eta(\eta+w_2)}
   -\frac1{(\eta+w_1)(\eta+w_2)}
   =\frac{w_++\eta}{\eta(\eta+w_1)(\eta+w_2)},
 \qquad
 \widehat h(s)=\frac{w_1w_2}{s(s+w_+)} .
$$
Thus on the positive quadrant the inverse for two marks is
$$
 \frac1{w_+}\left(r(\alpha)r(\beta)
   +\int_0^{\min(\alpha,\beta)}
         h(t)r(\alpha-t)r(\beta-t)\,dt\right).
$$
After tilting by $e^{-\alpha-\beta}$ the absolute tails are bounded by integrals of a linear polynomial times that exponential. The change to $\alpha-t,\beta-t$ gives the extra transform $\widehat h(\eta_1+\eta_2)$. This verifies both the support and the normalization $1/w_+$, without a division by a difference of rates. Continuous inversion follows by compact approximation with the stated tails on each side of the Fourier identity.

The spatial representation of that transform is [PG lines 5016–5089](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/pg156-v1.0.0/prime-gaps-156-pa.tex#L5016-L5089). The 44 fractions with clearing degree 16 are also checked by G2-C4. In the gap variables a term $a h_j/64$ integrates to $a/(2L_j\prod L_i)$, since the rates are $L_i/2$. A square on a line contributes $\pm1/(2L_j^2\prod L_i)$ by the second moment of an exponential. At $Q=D$ the line parameter is $t$ and each reflection contributes $\min(t,\alpha,\beta)^2/8$. At $P=S$ the sign is negative and the density is $\min(t,\alpha,\beta)^2/16$ in $dQ$. Continuity in both positive marks requires keeping both reflections when $\alpha=\beta$. Identical Laplace moments imply equality there by the tilted Bernstein argument. The finite change of probe center counts $(34-l)!/(34-m)!$ injections for the discarded positions, with the original $g_m$, followed by $34!/(34-j)!$ choices of the surviving distinct sites. This gives the same integral as the expansion at the initial center.

## 6. From the continuous comparison to a closed arithmetic assertion

I checked G2 lines 2289–2484 against [PG lines 5140–5448](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/pg156-v1.0.0/prime-gaps-156-pa.tex#L5140-L5448). The scalar is the restricted one, with the sum of the inner price and correction on $EZ$. This avoids denominators approaching zero at an outer face. Keep the full list of components for the volume constraint in each term, including the untested inclusion–exclusion variables. The total per side bounds the number by $N=\lfloor.2866/.000002\rfloor=143300$. There are at most 35 total variables in the erased products. In the probe part substitute line parameters and shifts before deciding the affine tests. This covers identically vanishing comparisons and both coincident reflections. Reciprocal factors use lower bounds $\delta,\rho,.01,1$ as appropriate.

On each piece the coefficient sums in G2 give a supremum bound $B$ and a Lipschitz bound $L_0$ in the sup metric. In fact for one monomial the sum of the supremum bounds of its partial derivatives is at most its degree times its coefficient modulus. Apply the product rule including the affine exponential and the reciprocal factors. For a proper affine wall with normal vector $b$, all undecided cubes of side $2^{-m}$ lie in a strip of half-width $\|b\|_1 2^{-m}$ in its defining form. Its volume is at most $2d'2^{-m}$ by a maximal coordinate. The loss on these cubes is at most $2B$ per unit volume. On the remaining included cubes subtract $L_0 2^{-m}+Ba_0^{m+1}/(m+1)!$ from the Taylor center. Doubling the Taylor error is bounded by $2^{-m}B3^{\lceil2a_0\rceil}$ from the single term of the exponential series at $2a_0$. This proves the claimed two-sided estimate for each piece and in particular the lower inequality in $T$.

For the count of pieces the two orders use at most $38N$ bits, the count lists at most $36\cdot35$ bits. PG's test bound
$$
 2(N+1)34\cdot16 + 2N\cdot64 + 2\cdot34\cdot28\cdot575+10^6<2^{28}
$$
allows each omission at each moving endpoint and the rounded fixed cuts. Including $10^4$ more bits of discrete choices gives fewer than $2^{2^{29}}$ terms. The two lists and the profile denominators give dimension and denominator count below 300000. The profile inputs [PG lines 9107–9129](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/pg156-v1.0.0/prime-gaps-156-pa.tex#L9107-L9129) with affine argument norm at most four give $a_0,b'_j<2^{12}$ and reciprocal lower bounds at most $2^{19}$ in inverse units. In the notation of PG lines 5413–5443, $p,p'<2^{10000}$ and $C<2^{6000000}$, so each error coefficient is below $2^{7000000}$. Since $2^{29}+7000000+17<2^{30}$, the mesh at $m=2^{30}$ loses less than $10^{-5}$. This is an estimate on a generator with $2^{2^{30}}$ panels per axis.

The [signed 256 comparison](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/pg156-v1.0.0/prime-gaps-156-pa.tex#L12255-L12290) implies the allowances of [PG lines 10568–10610](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/pg156-v1.0.0/prime-gaps-156-pa.tex#L10568-L10610) since both radii are nonnegative. One counts the additive allowance $1+2\cdot255=511$ times. The centers, radii and absolute tail give the upper numerator $954976963730268195$ for $D_{\rm int}$, in units of $10^{-18}$. Subtracting this and the three [losses](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/pg156-v1.0.0/prime-gaps-156-pa.tex#L5947-L6008) from $955507995706169844$ gives $72944011408252$. The mesh leaves at least $62944011408252$, greater than $10^{18}/20000$ by $12944011408252$. The 192-frequency comparison is not used.

The lower sum is a standard rational computation with a bounded trace check. The external argument proves that this particular computation returns success. Hence expanding the defining recursions gives a finite proof of its accepting trace in $I\Sigma_1$. No uniform soundness assertion about numerical software or truth predicate is involved. Inside $T$ the inequality $l(2^{30})\le\mathfrak L$ and the single prescribed error $1/40000$ suffice. For each of the three comparisons take one third of that allowance and propagate it through the fixed linear combinations using their absolute coefficient sums. All denominators $v_k,w_*,K_0$ on the relevant support have fixed positive lower bounds, and eventually $\nu_\sigma\ge\sigma/2$ at the prescribed finite list of cutoffs. The estimates on variable lists above apply before this tolerance propagation. Thus a common stage works for every later $x$.

A positive summand of the comparison excludes both zero and one prime translates by $D\ge0$ and $D\ge H$. Two translates supply $x<p<p'<2x+156$ and $p'-p\le156$. Bounded search for the least prime in $(p,p']$ gives the consecutive pair. The resulting implication is $\Sigma^0_2$ since failure of $\mathcal K$ has a finite verification and $B(x)$ is bounded. Prefixing a dummy universal permits the $\Pi^0_3$ conservation result with set-parameter collection from the appendix cited above. No new mathematical gap remains in this application. The upstream uniform estimates, published-input audits and the reconstruction of the PG enclosures retain their separate verification records.
