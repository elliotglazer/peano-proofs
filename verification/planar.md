# Verification of the planar estimate and description bounds

This is an author-side check of Parts IV–VI of the finite transfer paper and of their interfaces with Parts I–III. It covers (P1), the explicit word experiment, the program count and both rows of the graph bound. The spherical estimates and the periodic argument are separate applications. No example-specific geometric assertion is a premise of this record. The arguments below use the three-exponential vertex bound of (CC1)–(CC24).

## Version and claims

These SHA-256 digests identify the UTF-8 part bodies without an added part heading, before any subsequent editing. The review date is 12 December 2026.

| Body | SHA-256 |
| --- | --- |
| I | 2e95c48005b1e881e188773cf434489e994d34977a078e173ec5312360dbe8c0 |
| II | d329e115d50afbf4aff164cbbfbd9bcaf8aa796a6ff08ce84cc061714d245de0 |
| III | 196bb38f4d052d07aeb445a0e988cf595ecd9ecb70a3810240fef940f8697215 |
| IV | 342705857db2a8d30a20f192bd7390fe9fe1b12bc7626188eeed787f9c58bb09 |
| V | b54c41bc9082df85290972c29a2abece5fcfb7e0c32d01b69141169fca89e86c |
| VI | 92b07ed3f8ae89e8396b05f95d59125f71b2ec853eeaec68704c8494742dee09 |
| [Finite algebra and sign decisions](algebra.md) | 6f436fc06a3488d0d8fff1f04f8550b6a42dcb7a8039b227d4d906ef8a23c829 |
| [Arithmetic conservation](conservation.md) | 434551537b34566ad68279205db3c8269811d0e78a723ec9c0d50f296493bc68 |

**HP-C1. Planar estimate.** For rational $0<\eta<1$, (CC3), (CC6), (CC12) and (CC13) specify a positive integer $H_*(\eta)$ before any reference list is given. For any nonempty finite list of nonzero algebraic plane tests of lengths at least $c>0$, (CC18) gives a uniform multiset of algebraic rotations, with repetitions, of length bounded solely by $\eta$ and the list length. For every additive character, the mean on this list of rotations has a single approximation on all tests by nonnegative word masses of sum at most one on ordinary real linear forms of norm at most $H_*/c$. The approximation is in complex absolute value with error below $\eta$. The subprobability may be empty. The tests are fixed before the rotations, and all rotations before the character. Part II uses this for all suffixes in (12) and Part III for every preliminary rotation in (Y6).

**HP-C2. Size and descriptions.** For $n\ge2$ and $u\ge1$ integral, the points (Y13) fit the common program and term bounds of (CC24), uniformly in all other input data. Each of (CC2) and (CC24) has at most $E_3(Z)$ points. The coordinate degrees are at most $E_3(Z)$ and $E_2(Z)$ respectively, and integer polynomial heights and dyadic endpoint data at most $E_4(Z)$ and $E_3(Z)$ respectively. Here $X,Z,I$ are those of Part I, and $h_0=2^{\lfloor Z/8\rfloor}$. The subset carrying the rational weights of (Y5) fits both vertex sets. All statements concern finite specifications. Expanding all vertices or finding a short program by efficient search is a different task.

**HP-S1. Source boundary.** Part IV gives a complete elementary congruence proof with its own constants. The comparison at IV §2 is to Hugh L. Montgomery and Robert C. Vaughan, [*Multiplicative Number Theory III*, online text, §24.1, especially Lemma 24.4 on printed p. 45](https://personal.science.psu.edu/rcv4/571s25/Vol3.pdf#page=53), and to Trevor D. Wooley, [*Vinogradov's mean value theorem via efficient congruencing*, Annals of Mathematics 175 (2012), 1575–1627, introduction and §3](https://annals.math.princeton.edu/wp-content/uploads/annals-v175-n3-p12-p.pdf). The consulted texts give the historical context for the congruence method and conditioning on distinct residues. The uniform constants in (A4), the shifted-coefficient argument and the two-chord sampler are proved internally. No version of an external mean value theorem, or of a theorem for only a fixed degree, is used to obtain the variable-degree estimate here.

## Sampling and congruences

**HP-A1. Uniform sampling (BB3)–(BB4), used in (CC11).** For $Y\in[-1,1]$ and an independent copy $Y'$, convexity gives $\mathbb E e^{t(Y-\mathbb EY)}\le\mathbb E e^{t(Y-Y')}$. Symmetry and $|Y-Y'|\le2$ bound the latter by $\cosh(2t)\le \exp(2t^2)$ since $(2j)!\ge2^j j!$. The convexity inequality here follows by averaging the tangent line bound for the exponential. On $m$ independent draws the product bound and the inequality $\Pr(Z\ge a)\le\mathbb EZ/a$ for $Z\ge0$ give one tail at $\beta/4$ bounded by $\exp(-m\beta^2/128)$ on using $t=\beta/16$. The other sign uses $-t$. Both coordinates and every grid point together cost at most $4D_g^d\exp(-8(1+d\lceil\log_2D_g\rceil))<1$ for (BB3). The grid complex discrepancy is at most $\sqrt2\beta/4$. The two multiplier averages together are Lipschitz with constant $4\pi B<16B$ when $B>0$, since the vectors are integral and have $\ell^1$ norm at most $B$. For $B=0$ both are constant. The extra error at distance at most $1/D_g$ is at most $\beta/4$. Thus a grid comparison of both parts against $\beta/4$ suffices. At algebraic weights these are exact comparisons by AL-1 to AL-3. The length bound (BB4) follows from $D_g\le65(B+1)/\beta$, $\lceil\log_2D_g\rceil\le8+\log_2(B+2)+\log_2(1/\beta)$ and rounding the outer ceiling upwards by at most one.

**HP-A2. Primes for (A4).** The domain here is a positive integer $N$, $R\ge2^{16}$ and $2\le r\le R$. For $N\ge2^{R^2}$, $Y=\lceil N^{1/r}\rceil\ge2^R$ and $4Y\le8\sqrt N\le N$. For $m=2l+1$ with $l\ge1$, primes above $l+1$ through $m$ divide $\binom{m}{l}$, at most $2^{2l}$ since the largest terms occur twice. Induction, the bases $m=1,2$ and the absence of new primes at even $m>2$ give $\prod_{p\le m}p\le4^m$. Each prime power in $\binom{4Y}{2Y}$ contributes a factor at most $4Y$ in aggregate for that prime, because at level $p^j$ the difference of the factorial floor counts is zero or one. These counts follow by counting successive multiples of the prime powers. If at most $R^3$ primes were in $(Y,4Y]$ the central coefficient would be at most $4^Y(4Y)^{2\sqrt Y+R^3}$, contradicting the lower bound obtained by dividing $2^{4Y}$ by $4Y+1$. Indeed for $x=\log_2Y\ge R$ one has $x^3+2\le2^{x/2}$ and $x+2\le2^{x/2}/2$ by comparison at $2^{16}$ and increasing ratios, giving $(2\sqrt Y+R^3+2)\log_2(4Y)<2Y$. The product of any $R^3$ selected primes exceeds $N^{R^3/r}\ge N^{r(r-1)/2}$.

**HP-A3. Moment and conditioning in IV §2.** For $s=tr$ with $t\ge1$ the finite Fourier grid has denominator $1+4sN^r$ exceeding each possible difference of the power sums. The geometric series in each coordinate therefore select integer equalities, also with residue restrictions and doubled factors for a repeated entry. For a forced equality on the left, one sum of modulus at most $N$ replaces two factors. The integral of the remaining modulus is bounded by $V_s(N)^{1-1/s}$ by concavity of $x^{1-1/s}$ on nonnegative numbers. If repetitions in the first $r$ entries account for at least half, this gives $V_s(N)\le(r^2N)^s$. It suffices since $D_r-\alpha_t\le tD_r/r\le s$ by the binomial inequality and $(r^2)^s\le2^{(t+1)R^5}$.

Otherwise HP-A2 and the nonzero product of differences give a prime with at least $V_s(N)/(2R^3)$ solutions distinct in those left residues. The expression $\mathbb E F_p f^{s-r}\overline{f}^s$ counts those solutions. Squaring the lower bound and applying Cauchy–Schwarz leaves $4R^6\mathbb E|F_p|^2|f|^{2(s-r)}$ after cancellation of $V_s(N)>0$ by the diagonal solutions. For positive $b=2(s-r)$, use $|\sum_c f_c|^b\le p^{b-1}\sum_c|f_c|^b$ by convexity, then maximize after averaging. For $s=r$ the empty product is one and no residue split is needed. The finite convexity and concavity inequalities follow from the signs of the second derivatives, extension by continuity at zero and induction on the number of terms. The complex Cauchy–Schwarz applications here and below follow by expanding the nonnegative squared norm of the component orthogonal to a nonzero vector, with a zero vector immediate.

**HP-A4. Congruence lifting and (A5).** After translating the equations by $-c$, powers of the other entries on either side are multiples of $p^j$ in degree $j$. The first right block therefore has $p^{\sum_{j=1}^r(r-j)}$ possible target vectors modulo $p^r$ for its sums. To check the fibre size, reduction modulo $p$ determines the multiset by the coefficient identity in IV §2. Every division uses a nonzero residue since $p>r$. Reversing the polynomial with nominal length $r$ preserves any zero entry. There are at most $r!$ orderings, and every one has distinct residues. At a lift from level $v$ to $v+1$, $v\ge1$, quadratic and higher digit terms vanish because $2v\ge v+1$. The linear term has matrix $(j(y_i-c)^{j-1})_{j,i}$, invertible by polynomial interpolation at distinct residues and $p>r$. Thus there is at most one lift for each ordering and each fixed target vector. Each final residue has at most one site since $p^r>N$.

After fixing both first blocks, divide the translated remaining entries by $p$ and the specified differences in degree $j$ by $p^j$. A nonintegral requirement means zero solutions. The divided entries lie in one integer interval of length at most $\lceil N/p\rceil$. If $a(v)$ counts tuples with power vector $v$, the specified difference costs $\sum_v a(v)a(v+b)\le\sum_v a(v)^2$ by Cauchy–Schwarz. The right side is a mean value count, unchanged under common translation by the binomial theorem and enlarged by extending the interval. This includes the case of empty residual tuples. Together with at most $N^r$ choices of first left block this proves (A5).

**HP-A5. Explicit induction to (CC5).** The base $t=0$ uses $V_0=1$. The small $N$ branch follows from $R^2D_r\le R^4$. In (A5), the exponent $2(s-r)-D_r+\alpha_{t-1}\ge s-r\ge0$ by the same binomial inequality as in HP-A3. Thus $\lceil N/p\rceil\le2N/p$ has the correct direction. The exponent left on $p$ is $r^2-\alpha_{t-1}\ge0$. Substitution $p\le8N^{1/r}$ produces $2s-D_r+(1-1/r)\alpha_{t-1}$ on $N$. The logarithm to base two of the extra constant is at most $2+6\log_2R+r\log_2r+8R^3+3R^2<R^5$, since $t\le4r^2$. At $R=r=B$, $t=4B^2$ the residual exponent contributes at most one bit for $N\le L$, by $1-x\le\exp(-x)$ and $B^{14}\exp(-4B)<1$. This proves (CC5), including for polynomials of smaller degree padded with zeros. Translation by one identifies the counts on the two intervals.

## Polynomial inverse and simultaneous line estimate

**HP-A6. Leading coefficient in V §2.1.** For any real $t$ and positive integer $q$, the normalized geometric sum of $e(kt)$ for $0\le k<q$ has modulus at most $\min(1,1/(2q\|t\|))$, reading the second bound as infinite at an integer. This follows from the geometric formula and $|\sin(\pi t)|\ge2\|t\|$ by concavity on a quadrant. This covers degree one here and both factorization arguments below. In degree at least two the grid denominator exceeds $sN^B$. Each box in the proof has grid mass at least $\prod_j\tau_j$ since the side count at radius $\tau_j$ is at least the denominator times $\tau_j$ whenever that product exceeds one. The shift error is at most $2h/N$, and across a box the error is at most $2\pi B/(100B^2)$, leaving modulus at least $1/(4B)$. Dividing the moment bound by this mass times $(4B)^{-2s}$ gives at most $K$ disjoint boxes because
$$
 6B^7+8B^3\log_2(4B)+B\log_2(100B^2)<B^8 .
$$
Assigning boxes to a maximal disjoint family clusters at least $\sigma N$ shifts. In particular the coordinate $r=d-1$ occupies one arc of length at most $4\tau_r$.

The cluster contains a positive gap $p\le2/\sigma$ by comparing successive shifts, since $\sigma^2N\ge4$ follows from $N\ge C$. A residue class modulo $p$ contains at least $\sigma^2N/2$ cluster members. Along that class the signed step is the shortest lift of $pd\alpha_d$, of modulus at most $1/(20N^r)$. The full lifted range is at most $1/20$ including $r=1$. Two different lifts of the short arc are too far apart to meet that range. Comparing the extremes, separated by at least $\sigma^2 N/4$ steps, gives the leading bound. Both $2B/\sigma$ and $4/\sigma^2$ are below $C_1$.

**HP-A7. Common denominator (CC4).** We have $N_0\ge L/(200BdC_1)\ge C$ by (CC3) and $d\le B$. In a progression modulo $q_0$, the integral numerator part of the top coefficient has constant phase. The residual derivative costs at most $dC_1/(q_0 L)$ per unit in the argument and each block has range at most $q_0N_0$. Thus removing the top term costs at most $2\pi d C_1 N_0/L<1/(10B)$ in modulus per block. The omitted fraction is at most $q_0N_0/L\le1/(100B)$. If every complete residual block had modulus below $1/B$, these bounds would contradict the threshold $2/B$. The coefficient of degree $d-1$ in the selected block is $q_0^{d-1}\alpha_{d-1}$. If it vanishes take $p_0=1$ directly. Otherwise apply HP-A6, including degree one for $d=2$. Multiplying the old estimate by $p_0q_0^{d-2}$ and the new one by $L^{d-1}$ for comparison gives constants at most $C_1^d$ and $C_1(200BdC_1)^{d-1}$ respectively, each at most $C$ by taking binary logarithms. The denominator $q=p_0q_0^{d-1}$ is at most $C_1^d$.

**HP-A8. Phases in (CC6)–(CC10).** Each polynomial has integer coefficients and degree in $[1,D_0]$ with the next coefficient zero. Thus (CC9) follows by expanding in the integer $k$ before taking the additive phase. All divisions and noninteger scalings are on the arguments of the character. The identity $\lceil-x\rceil=-\lfloor x\rfloor$ gives $0\le ALz(n)+j_0<1$ even for a negative input or an exact integer. For degree $d\ge2$ the threshold $\varepsilon$ gives a fraction at least $\varepsilon/2$ with inner modulus at least $\varepsilon/2$ by the triangle inequality and the unit bound. By (CC4) and counting the at most $C$ eligible denominators, one $q$ works on fraction at least $\varepsilon/(2C)\ge\beta_0$. The leading coefficient and thus its nearest representative $\theta$ after multiplication by $q$ are independent of $n$. Using $1/\gamma\le A$ gives $|\lambda|\le C A^{D_0+1}$.

In subtracting $\lambda$, first replace $q\alpha_d$ by $\theta$ only in the integer multiple $d(HL+j_0)q\alpha_d$. The remaining ordinary real term from the subtraction is $d ALz(n)\theta$. The sum of these two contributions has size at most $d AL|\theta|$. This gives exactly (CC10), since $L>32B(1+64B^3)C^2$ by (CC3). In particular the estimate has no dependence on the size of $j_0$.

**HP-A9. One slope for the full list.** The finite kernel in V §3.2 has weights $(F-|h|)/F^2$ for $|h|<F$ by expanding. They sum to one and the constant weight is $\beta_0/4$. The real parts in the short arc are at least $\cos(\pi/4)$, so the average kernel is at least $\beta_0/2$. Some positive $q'<F$ therefore gives modulus at least $\beta_0/4$ by conjugate symmetry. Independence gives a product of geometric sums of modulus at most one, so each has modulus at least $\beta_0/4$. By HP-A6 the resulting distance bound is $2/(\beta_0 Q)<\delta'$. For every $x$ select its entry with the same $m=q'q\le CF$ in (CC7). Multiplication by this integer takes the argument exactly to $x$. Thus the fit is simultaneous. In degree one the polynomial is $t$. The geometric sum bound gives $|\theta|\le1/(2L\varepsilon)$ and $|\lambda|\le A^2/(2\varepsilon)\le H_0$. The residual floor error costs at most $\pi/(L\varepsilon)<\varepsilon/2$ by $B\ge4/\varepsilon$. The factors at $m=1$ give distance at most $1/(\varepsilon Q)<\delta'$. An empty real list imposes no constraints.

**HP-A10. Empirical sample and count in (CC11).** The coefficient of $1/(AL)$ in (CC8) is the integer $HL+j_0+k$, with $|j_0|\le1+ALQ b_z Z_z$. Together with $\sum_i n_i\le Q b_z$ this gives the stated coefficient bound. Each ordered monomial of degree $j$ uses $(b_z+1)^j$ slots and its expansion costs at most the $j$-th power of this bound in absolute coefficient sum. Including the degree-zero slot and keeping the multipliers $\gamma$ in the real generators gives the stated $b_g,B_g$ by summing over the finite family. Evaluate a block by setting its frequencies equal to the phases of the corresponding scaled monomials and the other frequencies to zero. HP-A1 therefore approximates every indicated average on one empirical list. The triangle inequality takes the threshold $2\varepsilon$ to $\varepsilon$.

Subtracting $\lfloor ALz_i\rfloor/(AL)$ from each generator only for the expansion adds exactly $\sum_i n_i\lfloor ALz_i\rfloor$ to the integer coefficient. The ceiling recomputed from the reduced generators changes by the same integer. Hence the target and its law are unchanged. All reduced generators lie in $[0,1/(AL))$. This gives the count independent of input magnitudes. HP-A8 and HP-A9 are still applied to the original generators. One can choose $\varepsilon$ rational as in (CC12), so all comparisons required for the empirical search use the stated rational version of (BB3).

## Two chords and the common product

**HP-A11. Chebyshev and chord formulas.** The cosine addition law gives the polynomial recurrence with $T_0=1,T_1=t$. Induction gives leading coefficient $2^{d-1}$ in positive degree, the indicated parity and absolute coefficient sum at most $3^d$. Since $|d-r|\le d+r-2$, (CC14) has exactly the data required by HP-A8 for degree $d+r$. The bounds $2\theta^2/\pi^2\le1-\cos\theta\le\theta^2/2$ on $[0,\pi]$ prove the asserted angle interval. The identity $b^{i-j}-b^{j-i}=2\mathrm i\sin((i-j)\theta)$ gives the first of (CC15) after multiplication by $b^{i+j}$. Subtraction of the two cosine addition formulas gives the minus sign in the second. Every input to $K$ here is algebraic because $b$ and its inverse are algebraic and $x_d=(b^d-b^{-d})/\mathrm i$.

**HP-A12. Plane recovery (CC16).** Distinct $M$-th roots have separation at least $4/M$ by the sine bound in HP-A6. The area formula for the two chords follows by writing each difference of roots as its signed sine length times the unit at the mean angle plus a quarter turn. Thus the absolute determinant is half the product of the three lengths and is at least $M^{-3}$. For any fixed second tag $v$, three successful first tags give a slope vector with two entries at most $2H_0$ in absolute value after subtraction. Its norm is at most $2\sqrt2 H_0$. The inverse chord matrix has norm at most $2\sqrt2 M^3$, using the sum of squares of its entries and the two chord lengths at most two. Their product gives the claimed cap. Each real coordinate contributes the two slope errors from a chord difference, giving total error below $4\delta'$ on every descendant.

For distinct second tags $u,v$, the multipliers $\alpha,\beta$ satisfy $\alpha+\beta=1$ and $u\alpha+v\beta=0$. Their moduli are at most $M$. Composing the recovered forms with these multipliers and adding gives the required fit on $B'$ with cap $H_*$ and error below $8\delta'$. This is impossible outside the band. At most $M+2(M-1)$ ordered tag pairs can succeed, counting the constant character from second tag one. HP-A10 gives empirical modulus below $2\varepsilon$ on all other pairs for each fixed polynomial. This proves the bound after (CC16), with the same probe list for every possible successful triple.

**HP-A13. Tree, uniform counts and choice of node.** The finite initial list is tag-closed. The unions (CC17) preserve this because plane rotations commute and the term $m=0$ contains the parent. One step multiplies the list bound by at most $(4J+1)d_{\rm in}$. For each query there are at most $2M^3(1+2M^2)|B_s|$ real probes in HP-A12. Padding and HP-A10 give a common target count at the node. All numbers of nodes, generators and words are thus bounded by finite recursions in $\eta,d_{\rm in}$ alone. In (CC18) use one separate exponent for every occurrence, including identical generators. All are sampled before character estimates. At fixed character the band events are on that single product and nested on each branch. Their probability drops telescope to at most one. The expected sum over a random branch is at most one, so some nonterminal node has average drop at most $1/r_*$. Since $r_*\ge8/\xi$, at most an eighth of the indices there exceed $\xi$. A single child index advances the lists for all queries. Consequently the successful indices do not have to be intersected over the queries.

**HP-A14. Indicator and Gram comparison (CC19)–(CC21).** The kernel is the sum over product outcomes and two tags of nonnegative multiples of additive characters. Its Gram matrices are positive semidefinite by the squared modulus identity for a single character. It is also pointwise nonnegative by the original square, even by conjugation, and invariant under the tags by permutation. The discarded mean at the putative exceptional query implies $K(1)\ge a^2$ since $\Pr(E)\le1$. The cyclic exponent shift by $m$ wraps with probability at most $2J/(2P_{\rm box}+1)\le\xi$. Outside wrap, a child fit precomposed with $b^m$ gives a parent fit at the shifted word with unchanged norm. Exit mass is at most $\Delta_l+\xi$ and entry mass equals exit mass since the shift is a permutation. This bounds indicator difference by $2(\Delta_l+\xi)$. An additional $\xi$ covers the kernel comparison on wraps because squared moduli are in $[0,1]$. This proves (CC20) for every fixed argument.

Cauchy–Schwarz for the Gram vectors and the vector at zero uses $K(0)\le1$. Diagonals cost at most $1/(J+1)$. For each selected pair the additional shift is $i+j\le2J$ and the quarter turn is a tag, so (CC20) applies a second time. In each round $v-5\xi\ge v/2$. The two resulting lower bounds are at least
$$
 a^4/4-(2^{-14}+5\cdot2^{-20})a^8\ge a^4/16,\qquad
 (2^{-10}-2^{-14}-5\cdot2^{-20})a^8\ge2^{-12}a^8.
$$
They concern the same kernel. The first chosen $x_d$ may depend on the list index and character and is fixed as the word varies. Evenness removes the sign of $P_{d,r}$. Averaging nonnegative values over all $J^2$ ordered pairs and the list indices yields $7\rho/8$.

For the upper estimate, freeze a product outcome in $E$ and fix $d,r$. The two uniform tags have the joint law of $u,uv$ by bijection. A band fit on $B_s/z_*$ for $w\mapsto\chi(Rz_* w)$ would give a parent fit upon division by $z_*$, since $1/|z_*|\le1/c$. Thus HP-A12 applies. All sampled targets already have coordinates in the product, so the extra uniform list index in the average of (CC21) is independent of that product. Interchanging the finite sums and using the empirical bound only on the entire index list gives at most $3/M+2\varepsilon\le(3/1024+1/16)\rho<7\rho/8$. No exceptional subset is discarded on this upper bound side.

**HP-A15. The simultaneous conclusion.** A failure at any one query on the same discarded event would give the contradiction in HP-A14. For each retained word a parent fit for $R$ precomposed with its final tag fits $U$ because the reference list is tag-closed. Give the resulting form its original word probability. These choices are common to the entire list. The retained phase error contributes at most $2\pi\delta$ in absolute value. The sum $a+2\pi\delta<\eta/2$ leaves slack for the finite selection in Part VI. This proves HP-C1. In (12), the projections have the required lower length by their untouched coordinate. In (Y6) all initial lengths are at least $1/p$ and all preliminary rotations preserve this. In both applications the cap is determined before the size of the list. The two consumers use exactly this quantifier order.

## Program and arithmetic checks

**HP-A16. Sizes through (CC23).** Write logs to base two. Since $X\ge2^{16}$ and $n,u\le X$, powers of two of fixed exponent $a$ can be bounded by $X^{a/16}$. With $a$ in (CC12) now $1/(1024u)$, exact substitution gives
$$
 (J,D_0,A)=(2^{94}u^8,2^{95}u^8,2^{196}u^{16}),\qquad
 (\rho_g^{-1},\rho^{-1},\xi^{-1})=(2^{92}u^8,2^{280}u^{24},2^{100}u^8).
$$
In particular $J,D_0,\rho_g^{-1}\le X^{14}$, $A\le X^{29}$ and $\rho^{-1}\le X^{42}$. The factors up to the dyadic ceiling for $M$ and the ceiling of $4/\varepsilon$ are below $X$, giving $B,M\le X^{43}$. Here $r_*=2^{103}u^8$ and $P_{\rm box}=2^{195}u^{16}$. The dyadic ceiling for $p$ gives $p<2^{17}nu^2$, and $T\le64\sqrt n\,u+1$. Hence $p,T,N\le X^{10}$.

Thus $\log C=2B^{10}\le X^{431}$ and $\log L=B^{12}\le X^{516}$. The terms $(D_0+1)\log A$ and the factors in $H_*,F,Q$ fit within $\log H_0,\log H_*,\log F,\log Q\le X^{432}$. The preliminary dyadic order is less than $2^{16}u(pH_*+1)$, independently of the tag order. This gives $\log d_{\rm in}\le X^{435}$. The bound after (CC17) gives $\log |B_s|\le\log M+\log d_{\rm in}+r_*(\log(4J+1)+\log d_{\rm in})\le X^{452}$. Each test in $B_s$ has length at most two, so descendants have length at most $2pM$. Each real coordinate in the chord equation has modulus at most $4pM^4$ using the other chord of length at most two in the numerator of Cramer's formula. Consequently for the **original** generators of (CC7) the choices of $b_z,Z_z$ in VI §1.1 satisfy $\log b_z\le X^{454}$ and $\log Z_z\le X^{531}$. The parenthesis in (CC11) has log at most $X^{533}$ by adding the logs for the products and allowing two further bits for the sum. Multiplication by $D_0$ raises this bound to $X^{547}$, leaving room for the factors outside the power and both ceilings in the stated bounds $\log B_g,\log b_g\le X^{548}$. Applying (BB4) now gives $\log t_0\le X^{550}$.

For a tree of depth at most $X^{16}$ the logarithm of the number of nodes is bounded by $X^{16}(1+X^{550})\le X^{567}$. Multiplying by the number of queries and the maximal target count gives at most $2^{X^{568}}$ exponent coordinates. Each contributes $\log(2P_{\rm box}+1)$ to the log word count. The two additional factors count the tags and preliminary circle, proving (CC23). The sphere quadrature of (Y11) is never a factor of (Y13).

**HP-A17. A common program.** Put $Y_0=2^{X^{600}}$. The preceding bounds apply also to actual initial and inherited references and to the unreduced integers in (CC8). The bound on the coefficient sum preceding (CC11) controls $j_0$ using $|j_0|\le1+ALQb_zZ_z$, regardless of its sign. Each integer literal of modulus at most $Y_0$ takes fewer than $100(Y_0+1)$ field operations even by repeated addition. For a dyadic unit use successive half angles with the nonnegative signs starting at a half turn and then multiplication. Inverses of units use conjugation. All these operations are permitted real instructions. At one node the outer loops have counts bounded by $Y_0$ each for queries, list indices, entries in (CC7) and integer literals for a target. The chord systems involve only two coordinates with nonzero determinant. Computing each power, dyadic unit or literal uses at most $100(Y_0+1)^2$ operations, and one target rotation adds one square root. Even a further loop over children, queries and the $4J+1$ exponents to build (CC17) fits $Y_0^{12}$ by these bounds and the reference lengths. Reusing the parent registers in increasing depth and adding the tag and preliminary lists costs less than $Y_0^{100}$ overall. Integer floors are chosen in the search before the program is written. No floor instruction occurs in it.

Since $100X^{600}<\lfloor X^{1024}/8\rfloor$, the prefix fits $h_0$. A single horizontal term of (Y13) applies powers of stored rotations, multiplies them and uses the grid integers and division by $p$. These take at most $Y_0^{12}$ field operations without any further roots. By (CC23) the term count is at most $2^{Y_0}\le2^{h_0}$. Coincidences only decrease the number of vertices. A shared sum compiles to a single program of length at most $h_0+(h_0+1)2^{h_0}\le2^{2h_0}\le I$ by concatenating the term continuations and inserting additions. For the last inequality use $1+\lfloor Z/8\rfloor\le Z-4$. The dyadic levels need fewer than $I$ instructions by binary expansion, including at $n=2$ when there are no such coordinates. Thus (CC24) contains (Y13) and lies in (CC2). Since $n\le I$ and $I$ exceeds 16, the logarithm of the program count in (K12) is at most $n(\log(I+2)+I(\log5+2\log(I+2)))\le I^4$.

**HP-A18. Degree, height and separation (VI §2).** Use AL-1 for real field operations, AL-2 for signed remainder counts, and AL-3 for factorization, embeddings and integrality. A square-root adjunction has degree one or two, even when an earlier radicand is reused or a radicand is zero. All embeddings of a subfield extend. A nonzero integral element has nonzero integer norm and the product of all conjugates except the distinguished one equals its norm divided by itself, still an algebraic integer. At a different embedding one omits its own distinguished factor, using multiplicities as in AL-3. Thus the reciprocal numerator has magnitude at most $bY^{d-1}\le Y^d$ with denominator at most $Y^d$ for field degree $d$. Together with the product denominator for binary operations and $(b\sqrt x)^2=b(bx)$ this justifies $Y\mapsto(2Y)^{2D_*+2}$ even at a division.

For $I$ instructions, $\log_2(2Y)$ grows by at most the factor $2D_*+3$ at each step, giving at most $2^{I^3}$ by $D_*=2^I$. The product polynomial over embeddings is integral by AL-3 and has coefficient sum at most $(2Y)^{D_*}\le2^{2^{I^4}}$. To isolate a real root first take the primitive squarefree part, whose leading coefficient divides the original one up to sign by primitive factorization in AL-3. The integral discriminant calculation in VI §3 uses at most $2d-2$ elementary symmetric factors in each product, since the highest exponent of one variable is that large. All other root differences have modulus at most $2(1+H')$ by the elementary root bound of AL-1. The discriminant of the squarefree part is a nonzero integer. Dividing its unit lower bound by the upper bounds for the leading coefficient and all other differences proves the separation in (18). With one distinct root no separation is needed. An open interval using a mesh point below and above the root, at most two mesh widths apart, handles an exact mesh root. A product polynomial and the same test distinguish roots of two descriptions. In (18) the resulting $J'\le2^{I^5}$ leaves both denominator and numerator below $2^{2^{I^6}}$. Here $I^6=2^{6\cdot2^{Z-4}}\le E_2(Z)$, which gives the larger graph bounds in HP-C2.

For the smaller graph each term uses at most $2h_0$ instructions and the entire sum lies in the field of its common prefix, of degree at most $2^{h_0}$. The denominator and all integral numerator bounds for the sum are at most $(l+1)B^l$ by multiplying the individual denominators, with $l\le2^{h_0}$ and $\log_2(2B)\le2^{8h_0^3}$. This includes the empty sum. The subsequent bounds on the logarithm of twice that quantity, on polynomial height and on endpoint data follow successively with exponents $10h_0^3,11h_0^3,12h_0^3$ as in VI §2, since a factor $2^{2h_0}$ in the endpoint exponent is absorbed by $2^{h_0^3}$. The inequality $12h_0^3\le E_1(Z)$ gives the smaller graph bounds. A common prefix is required separately for each coordinate sum. No assertion that all enumerated coordinates use a single field is required.

**HP-A19. Uniformity in VI §3.** AL-1 to AL-3 provide exact finite codes and terminating comparisons for the variable list of algebraic operations. For the grid roots of unity use the roots of $Z^{D_g}-1$ with the required cyclic order, computed by comparing half planes and oriented areas. On an additive group use a basis of the actual integer subgroup after one common denominator. Successive gcd pivots are unimodular and preserve that subgroup. Distinct pivot columns give rational independence. Real lifts on this basis then extend rationally, preserving every character value on the original subgroup. The domain may include all monomials, chord coordinates and word evaluations from the finite construction prior to extending. The geometric series give orthogonality on finite tori with one factor per coordinate, and vector components add under Parseval. These facts also underlie the sphere record's character extension check.

The probability drops and band predicates are arithmetic in the initial character parameters. Strict finite inequalities and a positive norm cap permit perturbing a witness inward and then to rational coordinates. On the displayed mesh in VI §3, rounding towards zero changes the norm of a frequency by at most the Euclidean norm of the perturbation, at most $\sqrt2\eta/(128(1+B'))$, and cannot increase it. The complex error on the tested vectors is below $\eta/8$. By HP-A15 one can therefore choose among finitely many rational replacements at each step of (12), leaving the same error budget. All finite histories use the initial lifts and rational coordinates of prior steps, so membership of a candidate in a successful history has a fixed arithmetic definition. One table contains the tests for histories of all required lengths. The induction on planes does not require successively more complicated comprehensions.

The generator, definedness checks, equality tests, edge predicates and exhaustive palette checks all have number codes. For the PA conclusion the input is the finite verification data, including whichever gap was actually certified. Universal number inputs and existential witnesses for output traces give a first-order statement. This is the domain of AC-1 in [the conservation proof](conservation.md). That proof substitutes number names and arithmetic set names into forcing over closed PA conditions, recovers arithmetic forcing as implication provability and generalizes over any fresh number constants. Its induction applies to arithmetic formulas with assigned parameters, exactly the histories and finite comparisons above. It yields no additional numerical estimate. An assertion quantifying over arbitrary colourings of all real points would have a different logical form.

## Reproducible checks

**HP-K1.** No computation is an essential premise of HP-C1 or HP-C2. All search termination estimates are mathematical. The following supplemental exact checks used CPython 3.14.7 with assertions enabled. The command from the repository root was

~~~console
python -B -X utf8 scripts/test_hn_chords.py -v
~~~

All seven tests passed. They exercise the chord identity, common-denominator slack, wrap coefficients, residue reduction, Gram margins and two example specification paths. The subset and near-input checks in this suite are examples, with no role in the uniform proof. SHA-256 values at this replay are as follows.

| Input | SHA-256 |
| --- | --- |
| scripts/test_hn_chords.py | a05374555efd7f687c6d412d3e709bdaec52b53199849160c2f35a38209271f7 |
| scripts/hn_compass.py | 68f4d26c2dcbff0b4e431bbd8f6b048651bba39d62ff9e2541a6d2d401820a22 |
| scripts/hn_near.py | 9207ffcfeb897dfda6d90819fcdd706c24e70b2d9d7d1e13073a2115425c8f5b |
| research/hn-radial/sphere3.json | d87983e3c0c691663e05d41e420afd403cd34f9bc9e4cc574dc1d8842abbd39a |
| research/hn-radial/spatial4.json | 561c9cf6116731ffeaabbd7dbd4f11ea3ee69f5be926ec3416153558fe7a54fa |
| research/hn-compass/sphere3-chords.json | a282d7dc24280ae4e89c70a3a79172c7dd740a6f5572aa385982429f86b4892b |
| research/hn-compass/spatial4-chords.json | 89465435ee396656493120a0b9da4a218014bfe28eb9c33fbfabdb7ef2d7d070 |
| research/hn-compass/three-levels.json | 3b97ec1a278995c5fa8547a0a94cda4978834208cd33947581f6aeae4442275c |
| research/hn-near/bipyramid.json | d541d9278c4c4bc4022725674f9c63312cb3eaa63f0fdf6fa7ff58e4ecc3a993 |

**HP-K2.** This self-contained supplemental code checks the small lift fibres in HP-A4, a negative control with repeated residues and all shifts of every indicator on three short intervals. In the shift test the largest allowed child is used, giving the smallest permitted drop. Smaller children can only increase the upper bound. The test block with LF endings and one final newline has SHA-256 2230b89c03ac7298e4ba4fef38854fab4555e751ba1d4548b44e4f55aca5fb50. Run with CPython 3.14.7 and assertions enabled.

~~~python
from collections import Counter
from itertools import permutations, product
from math import factorial

def lift_count(p, x):
    r = len(x)
    modulus = p**r
    def sums(v, q):
        return tuple(sum(pow(a, j, q) for a in v) % q
                     for j in range(1, r+1))
    residues = [v for v in product(range(p), repeat=r)
                if sums(v, p) == sums(x, p)]
    assert set(residues) == set(permutations(x))
    count = Counter()
    for v in residues:
        for digits in product(range(p**(r-1)), repeat=r):
            y = tuple(a + p*b for a,b in zip(v, digits))
            t = sums(y, modulus)
            if all((a-b) % (p**j) == 0
                   for j,(a,b) in enumerate(zip(t, sums(x, modulus)), 1)):
                count[t] += 1
    return len(count), max(count.values())

for p,x in ((3,(0,1)), (5,(2,4)), (5,(0,2,4))):
    r = len(x)
    assert lift_count(p,x) == (p**(r*(r-1)//2), factorial(r))
assert lift_count(3,(0,0))[1] > 2
print("Lifts pass. A repeated residue defeats uniqueness.")

cases = 0
for N in (5,7,9):
    for m in range(1-N,N):
        for A in product((0,1), repeat=N):
            T = A[m%N:] + A[:m%N]
            wrap = [not 0 <= i+m < N for i in range(N)]
            child = [a and (t or w) for a,t,w in zip(A,T,wrap)]
            drop = sum(A)-sum(child)
            loss = sum(a != t for a,t in zip(A,T))
            assert loss <= 2*(drop+abs(m))
            assert sum(wrap) == abs(m)
            cases += 1
print(cases, "cyclic indicator comparisons pass")
~~~

The replay gave

~~~text
Lifts pass. A repeated residue defeats uniqueness.
10656 cyclic indicator comparisons pass
~~~

## Findings

These findings concern the part-body digests above. The general argument uses the indicated domain conventions. The proposed clarifications have mathematical justifications here. Their presence in a later body must be recorded against that body separately.

| ID | Question examined | Evidence and resolution |
| --- | --- | --- |
| HP-F1 | Is the congruence method using a fixed-degree theorem with an unknown or nonuniform constant? | HP-A2–A5 reconstruct the required explicit constant, using no external bound. The bibliographic wording in IV §2 credits only Vaughan for the linked text. Its title page lists Montgomery and Vaughan. The reference should credit both as in HP-S1. |
| HP-F2 | Can lifting fail at a singular residue, a zero entry or an empty residual block? | HP-A3–A4 require distinct residues and a prime larger than the degree. The negative example in HP-K2 shows why this matters. A single zero residue does not affect the Vandermonde argument, and the empty product is one. The induction exponent and sign of its substitution are checked in HP-A5. |
| HP-F3 | In V §2.2 the residual block can have degree below $d-1$. | At a zero coefficient take $p_0=1$ instead of requiring exact degree. HP-A7 proves (CC4) in this case, with no change to the constant or any consumer. The applications in (CC9) include this possibility. |
| HP-F4 | Does (CC6) allow polynomials of degree zero or above $D_0$, or require (BB3) for irrational error parameters? | V §3 intends every member to have degree in the indicated range. State that universal condition explicitly. Otherwise a constant polynomial could bypass the line test. For (CC11) take rational tolerances as in (CC12), or use the same existence argument in HP-A1 at a real tolerance. This is a domain clarification. (CC14) meets all required hypotheses. |
| HP-F5 | Might floor cancellation and sample compression divide a phase or introduce a count dependent on the lengths? | HP-A8 uses the selected lift only with the integer multiplier before subtracting the ordinary slope. HP-A10 checks the reduced expansion in V §3.4 preserves every target even at integral and negative boundaries. This resolves the potential size dependence, without assuming that reducing the real generator preserves its character. |
| HP-F6 | Could distinct tags fail to give a common form on all references, or could the cap be too small by a matrix norm factor? | HP-A12 uses the inverse bound from the two full chord lengths and the Euclidean norm of the slope differences. The product is at most $8M^3H_0$. Two second tags give a form on the whole list. This verifies (CC13) without increasing it. |
| HP-F7 | The node, word and list index could be correlated, preventing the second use of the Gram inequality or the line estimate. | HP-A13–A14 fix the full product source, take drops on it, and only then average over a separate uniform index. Both uses involve the original kernel. The upper estimate uses every index after freezing the full product, and the lower estimate uses the successful fraction and nonnegativity. No conditional equidistribution is assumed. |
| HP-F8 | A zero retained mass might be excluded by the wording of (P1). | The proof gives a nonnegative subprobability with the empty sum allowed. Both (7) and (Y6) have exactly this convention. If a nonempty positive combination is desired one can add a mass less than $\eta/4$ at frequency zero when the retained mass vanishes, using HP-A15. |
| HP-F9 | Does the smaller degree estimate apply if different terms of one sum adjoin different square roots? | Such terms would not satisfy the definition in Part I. HP-A17 constructs all generators before any summand and continues using field operations alone. HP-A18 applies the degree bound to this single prefix field and gives both height comparisons after taking sums. |
| HP-F10 | Is a separate comprehension required at every overlapping plane, or is the output theorem quantifying over general real colourings? | HP-A19 uses bounded histories of mesh choices and a fixed arithmetic success predicate. The ordinary PA conclusion is for input and output number codes, conditional on the supplied finite checks as stated in VI §3. |

The review identified no open mathematical premise in these applications under the clarified domains. The record does not cover a different improvement of the word count, nor the independent geometry of a specific example. Changes in the proof or its claimed interface require a recheck of affected entries and consumers.

## Recheck after the domain and coefficient edits

**HP-R1.** The 12 December 2026 follow-up checked the revised UTF-8 bodies below against the first review, using the same digest convention. All changed paragraphs were compared and the affected applications and conclusions checked again.

| Part | SHA-256 |
| --- | --- |
| I | d038946f8418f40f856ecc594893075994da81ed6cd7dcb7be44f2515b32c070 |
| II | f62ce5cda479518b2affec102e3b145328535a3224500d0f6713ea69bf103baf |
| III | 48f04537ee330642d6b9668a8cade19c006ad009b1f29f4609a418617532f498 |
| IV | 0168cc271aa07742162e67027d7dda45a9ddfb7c29933649c68c047d5b5b7e89 |
| V | 0a150f3ca2e42da62b3e59296951b4257e97e1feac06f555053e58b01b9ea35c |
| VI | b6fc304e76bc312044167a32fbffdd9216964fd8a434bbd03f443f373dd6b902 |

IV §2 now credits both authors of HP-S1, states the positive integer range of $N$ and justifies use of the upper bound on the shorter interval by the sign checked in HP-A5. In V §2.2, when the degree $d-1$ coefficient is zero, $p_0=1$ gives zero error and the multiplier on the original degree $d$ estimate is $q_0^{d-2}\le C_1^{d-2}$. Thus (CC4) and its use in (CC9)–(CC10) are valid on that branch. V §3 now explicitly restricts all degrees and uses rational tolerances for the effective sample. Every polynomial in (CC14) and the values of (CC12) meet these conditions. The added vector and matrix bounds in V §4.2 multiply to $8M^3 H_0$, leaving the same cap. In V §5.2 the fresh index is explicitly independent of the product. This is the average over the entire list needed by HP-A14 after freezing the product. VI §2 now starts with a selected real root, as needed for HP-A18. These edits incorporate the resolutions of HP-F1–F7 and leave the data and program bounds of HP-A16–A18 unchanged.

II now expressly allows an empty retained combination in (P1), resolving HP-F8. That convention respects (7) and (Y6), and the subgroup paragraph agrees with HP-A19. The revised periodic comparison in III is after averaging the other blocks and uses the same common submass on both expressions. It still uses the same (Y13) sites and does not change HP-C2. The adjusted scalar entries in I lead to the integer $u$ computed from their certified gap. For the added real-input remark, merging coincident sites preserves the local tests on assignments pulled back from the merged sites. Since $|L|\le1$, increasing each $A_q$ by its local rounding budget covers that entire local error. The relative distance allowance is below $1/2$, and (B2) times the sum of original absolute coefficients gives at most $\eta$ error there. Together with the ordered scalar-entry budget the radial loss is at most $2\eta$. The objective increases by at most $\eta+\eta+2\eta\le g_0/4$, using $k-1\ge1$. This gives the stated gap before the optional radial check. Only the resulting rational input goes into the program count. No statement about exact rotations of the original nonalgebraic sites is used. The proof and consumers of HP-C1 and HP-C2 therefore remain valid in these bodies.
