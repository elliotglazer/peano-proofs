# The explicit ninth-level cutoff and the rational odd-zeta test

## N1. Statement and texts

This checks Z01, Z10 and Z11 of the [application record](../Z-record.md), and the numerical inputs of Z05–Z09 used there. In [Z](../Z.tex), *A uniform rational inequality* and *The finite test*, take all coded $k\ge0$ and nonzero integral polynomials in $h=k+1$ variables after collection. Write $J=\{2i+1:1\le i\le k\}$. The exact choice is
$$
 X=\max(10F_2(6),H),\qquad R=F_9(X),\qquad K=2^R,\qquad M=2^{10K^2}.
$$
The target in $I\Sigma_1$ is the universal rational inequality $2^{3K^2}|P_0(p_M,(z_{n,M})_n)|\ge1$. The second theorem has an unspecified standard iteration count. These two statements use different arguments. I verified the numerical implications in both, including the application of the ordinary separation estimate to standard data.

All locations refer to the following TeX bytes. The pinned public sources are the v1.28.0 reading copies in the [bibliography](../Z-bib.tex).

| Text | SHA-256 |
|---|---|
| [Z](../Z.tex) | `c811c1391708b5c1d1a11843f54cba673d106d79132d442b0d5b63ccbb35f407` |
| [Assembled text](../odd-zeta.tex) | `45b2298f26fddc4c9448a939a5ddfb749d1e37c91563754919e33a6b2a4f7213` |
| [O, Odd zeta in PA](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/oddzeta.tex) | `92aea5f052d06ef755d2476c663355f444a9ed86308d078d4b9264fee2138a2f` |
| [P, Primitive Recursive Schanuel in PA](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/schanuel.tex) | `bd3a30718b53e103273f59e3234aaaf2164d8ead927a45ea8d2290a91065b0d6` |
| [M, Maxwell states](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/maxwell-pa.tex) | `60651181cc94369196b53f402d881974b91906363413a768c0b637663d99b9b3` |
| [S, Schanuel with restricted induction](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/schanuel-isigma1.tex) | `acd258cebcf4a4400bda0e33648b5d07ade1e758849c26128e5218da2a998be9` |
| [E, ERH with restricted induction](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/erh-isigma1.tex) | `46ad9d4c40c49d5598a8083ad6f35f59177f28e33a7fcd6bec30dbf8ac2f0e0d` |

The [initial study](../FEASIBILITY.md) and [working arguments](../Z-notes.md) separate the standard-input question from the new word comparison. The scope here is the quantitative application. I take the word and measurement results at their specified interfaces and check the substitutions, without a separate proof of the geometric construction. All numerical checks below are inequalities and finite identities. No evaluation of a large tower or software computation is an input.

## N2. Arithmetic representation and the standard-code issue

Z 11–85 and O 113–174 agree, including the ceiling logarithm and the $M$ terms in each sum. One concrete choice is deterministic sorting by exponent tuple, signed addition within each run, deletion of zeros and re-encoding by iterated pairing with the length. Invalid lists and an empty resulting polynomial return success for the implication. Compute $D=\max(1,\deg P_0)$ and $L=\sum|c_\nu|$ **after** this step. The least $j$ with $2^j\ge N$ for $N\ge1$ is searched through $N$. All levels up through $F_9$ use fixed definitions. The additional function $(b,x)\mapsto F_8^{[b]}(x)$ is one primitive recursion in $b$. There is no recursion on a variable hierarchy level.

For explicit cross multiplication use the positive integer
$$
 C=\left(\prod_{j=0}^{M-1}(2j+1)\right)(M!)^{k(k+2)} .
$$
Indeed $\sum_{n\in J} n=k(k+2)$. Every denominator divides $C$, even for $k=0$. Form the integer vector $A=C(p_M,(z_{n,M})_n)$ by exact divisions on each summand and then
$$
 N_0=\sum_{\nu}c_\nu C^{D-|\nu|}\prod_{i<h}A_i^{\nu_i}.
$$
The test is $2^{3K^2}|N_0|\ge C^D$. All exponents are nonnegative and $|N_0|\le L(4C)^D$ by N6. This also shows that the use of unreduced rationals in a trace is harmless. One can implement the recursive program on a fixed register machine whose transitions test only bounded numerical conditions. A trace includes the coded configurations and the data to decode them, for example by the remainder coding of finite sequences. A failing trace ends with a valid input and a strict reverse inequality. All local tests are bounded with the code present. Existence of a completed trace for each fixed primitive recursion follows by $\Sigma_1$ induction on existence of its successive trace prefixes, concatenating the already total subcomputations. Agreement of two traces to their common length is bounded induction. Consequently universal exclusion of such a trace is a first-order $\Pi^0_1$ presentation.

If $X$ is standard then $100(2k+3)^2,2D\le H\le X$ and $L^2\le 2^{H-1}$, so $k,D,L,H$ are standard. There are at most $(D+1)^h$ surviving tuples, each numerical entry and sign bounded by standard data. Injecting the list into the box by base $D+1$ digits gives this bound internally. A canonical re-encoding is therefore standard even when the original code, multiplicities or cancelling coefficients were nonstandard. No conclusion of standardness is needed for an original padded encoding or its entire computation trace. The evaluation after collection has prescribed standard arguments, so the fixed recursion equations give the ordinary result, by external finite iteration. This is the precise use of standardness in Z 1696–1703.

## N3. Polynomial and period scaling

In Z 144–191, O 176–208, put $a_n=(2^n-2)n!$, $a=4\prod a_n^2$ and $G_n=a_n\zeta(n)$. The hypothesis on $H$ gives the useful stronger inequalities
$$
 H\ge900,\qquad (4a)^D L^2\le 2^{H-1},\qquad
 \max\{(4a)^DL,\ a^DL^2,\ LD4^D\}\le 2^{H-1}.
$$
The last entry uses $D\le a^D$ and $L\ge1$. In the sign product the largest exponent tuple in lexicographic order is twice the largest input tuple, and its coefficient is the signed square. All odd powers of $t$ cancel. A surviving term $c t^{2s}x^b$ has $2s+|b|\le2D$. The coefficient after substitution and clearing is
$$
 c(-1)^s4^{D-s}\prod_{n\in J} a_n^{2D-b_n}.
$$
The new exponent tuple is $(2s,b)$, so distinct surviving terms stay distinct and total degree is at most $2D$. Convolution and the coefficientwise divisions bound the new coefficient sum by $a^DL^2$. An input $x_n^D$ attains the exponent $2D$ in the product. These are coefficient calculations on finite lists, including at nonstandard length.

Thus $P$ meets O, Proposition 5.1 and Z, Proposition `Z:separation`, on their respective domains. At $\tau=2\pi i$, $-\tau^2/4=\pi^2$. The product identity in Z 1635–1640 has the factor $a^D$ on the correct side. Put $d=(2k+1)H$. In O 628–644 and Z 565–579 the changed term of $Q$ has tuple
$$
 (\alpha,b)\longmapsto
 (d-\alpha-\textstyle\sum n b_n,b)
$$
and sign $(-1)^{|b|}$. The first entry is nonnegative and the resulting weight is $d-\alpha$. This is injective and $e_*\rho(c)^{-1}Q=\tau^{-d}P(c)$ by $c^{-1}=(\tau^{-1},(-G_n/\tau^n)_n)$. The comparison has an additional common scalar $\tau^d$ on the line. It comes from $|b|$ pair factors and $\alpha+d-|b|$ Tate factors with $d-\alpha$ units in O 575–611 and Z 514–539. Their initial physical length is $\alpha+d$. With the common twist removed the reference degree is $\alpha$, giving $-D_*=-\sum\alpha$ for the index sum. The active shift from $[1-d,m-d]$ to $[1,m]$ is the same for every summand.

At $k=0$ one has $a=4,d=H,q_*=d+1$, no pair factors and no translation interpolation. The Tate functional is independently available by the diagonal part of the loop calculation and $\log x$ lifts it. There are exactly $d+\alpha$ Tate factors and $d-\alpha$ units. The cyclotomic grid alone has $d+1$ distinct values, as checked in N5. A nonzero constant input gives $D=1$, $P=aP_0^2$ and $Q=aP_0^2T^d$. The direct test in that case already follows from $|P_0|\ge1$.

## N4. Exact hierarchy reserve at standard data

O 788–805, 1255–1291 and 1477–1514 use P §§17–20 with P's large parameter equal to $K$ and log scale $r_0=R\log 2$. Use $b_{\rm P}$ for the numerical budget to distinguish it from Z's unknown iteration count. Since the first four iterates of $F_1$ from one are $2,4,16,65536$,
$$
 F_2(6)=2^{2^{65536}},\quad b_{\rm P}=2^{2^{32}},\quad
 b_1=b_{\rm P}^8,\quad b_2=b_{\rm P}^{16},\quad
 b_3=b_{\rm P}^{32}=2^{2^{37}}.
$$
In particular $b_3$ is Z's $b_*$, with $X\ge10F_2(6)>10b_3$. The monotone lower bound $F_s(t)\ge2^t\ge2t$ for $t\ge1$ follows level by level from iteration. For $X\ge8$ the first $\lfloor X/2\rfloor$ steps from one reach at least $2^{\lfloor X/2\rfloor}>X$. There remain more than $b_3+4$ steps. Therefore for $U=F_8^{[b_3]}(X)$,
$$
 R> F_8^{[4]}(U),\qquad r_0>R/2>2^{2^U}.
$$
The factor $\log 2>1/2$ follows by integrating $1/t$ on $[1,2]$. In particular $\sqrt{r_0}>8U^3$ and
$$
 2\log U+U\log(1+r_0)<r_0/U,\quad
 U^2(1+r_0)^U<K^{1/U},\quad U^2K^{-1/U}<1/U.
$$
Use $\log(1+r_0)\le2\sqrt{r_0}$. The same reserve gives $U<K/2$.

Here are the numerical interfaces for the cost comparison. The initial $x=F_8(X)$ dominates $m,2d,q_*,1/\tau_0$. In fact $d\le X^2$, $q_*\le(X^2+1)^X$, $m=10^6dq_*$ and $1/\tau_0=2000q_*^2$ are all below $2^{X^3}$, while $F_8(X)\ge F_2(X)>2^{X^3}$ at this floor.

| Input and consuming calculation | Quantitative check |
|---|---|
| P 19815–19914, O 1269–1278 and 1477–1509 | The forward pass counts ranks, precision-independent lists and reciprocal gaps. The reverse pass starts above these and the desired reciprocal accuracy. A loop of prebounded length $l\le F_j^{[a]}(v)$, $a\le b_2$, $v\ge b_3=b_2^2$, costs at most $F_{j+1}^{[2]}(v)$ by P's $2a(l+2)$ iteration bound. Thus a variable number of pivots does not cost that many level-eight iterations. |
| P 19939–19963, 19967–19993, 20123–20161, O 1293–1343 | Before restrictions the rank is at most $q_*2^{2d(m+1)}$. A word contributes at most $2^m$ signed loops with at most $m$ increments per loop of size at most $(2m+1)^m$. Thus $2^m(m+1)(2m+1)^m$ covers the winding and moment entries. The de Rham bound is $2^m m!$. Even taking the larger of these entry bounds, raising to $2d$, multiplying by $2^H$ and by the square of the rank has log base two below $x^{10}$. This fits the raw format $2^{2^{x^{100}}}$. At enlarged $t\ge m,2d$ put $J'=8(t+1)2^{8t+6}$. The loss $m-1$ permits word length $m$ and $4d\le2t$ slopes, with arc bound $J'$ and last precision $m(J'+1)+1+m$. The ordinary word allowance is $b_{\rm P}$ level-eight applications per use. |
| P 20450–20462, 20575–20616, 20724–20736, O 1345–1377 | In O's choice of stems the lengths with returns and square boundaries are $11/4$ and $35/4$. The squares have perimeter one. Steps of $1/256$ therefore cost at most $2240<2^{14}$ per loop, with clearance $1/8$ and both distances below $16$. For size $t$ enclosing bands and Smith losses, $2tr_0/\log 2+2+t\le16tr_0$ digits suffice. Binary log order is at most $16t2^{t+1}r_0$ per analytic word cover. The fields for the ordered radical markings enter only fixed-data offsets. |
| P 17550–17617, 17747–17760, 20770–20790, 21052–21091, 21104–21116, 21156–21166, 21274–21329, O 1421–1475 | With cap width $1/2$ include $U_*=2J+u+4$ from P's two divisions in the enlarged size $v'$ for the carry. Take $W=2^{2^{(v')^{32}}}$ after the amplitudes. The request $W^{16}$ covers the squared-distance tolerance $W^{-8}$. Geometry costs $b_{\rm P}^{10}$ and the array calculation including this request costs $b_2$. The midpoint count $m'$ is the larger of the geometric lower bound and the all-tests bound $V$ for one midpoint. Then $m',V,x'\le U$ and $r_0>2^{2^{m'}}$ gives $m'\le r_0^{1/4}$. The failure bound $2^{40}m'V^{16}K^{-1/x'}\le2^{40}U^{17}e^{-r_0/U}<1/2$ allows the simultaneous list. |

O allows seven groups of estimates in place of the five in P 21351–21366. Each group has at most $b_{\rm P}$ blocks with one estimate and at most $b_{\rm P}$ prior calls per block, paid at $b_2$ each. The two passes and four spare applications cost at most $28b_{\rm P}^2 b_2+4<b_3$. Initial stretches of $10^6$ batches of $F_1^{[100]}$ at this floor fit even one $F_2^{[2]}$ enlargement. The normalized count per unit $K/K^\beta$ is used for windows. Charging the actual window count or the degree of the joint high cover to the next format would invalidate this accounting. O 1494–1514 keeps both separate. O Appendix A 1645–1676, 1815–1838 uses the exact defect identity on localized data and the upper estimate on the completed locus. M, Theorem 1, lines 46–54, supplies the full identity with no further scale requirement.

## N5. Width, scale changes and strict deficit

O 656–675, 725–773, 1379–1418 and Z 581–694 use $\lambda=1/200$, $\tau_0=\lambda/(10q_*^2)$, $w=\lfloor\tau_0 R\rfloor$. With $e_E$ the initial field degree, put
$$
 u_0=2k+3k^3+\lfloor\log_2 e_E\rfloor,\qquad
 \ell=\lceil\log_2(4e_E(d+1))\rceil,\qquad
 v_*=q_*d\{k(u_0+\lceil\log_2(d+1)\rceil)+\ell\}.
$$
All of $e_E,v_*,1/\tau_0$ enter the forward size, so $w\ge\tau_0 R/2>v_*\ge\ell$. Even with no translations, $2^{\ell-1}/e_E\ge2(d+1)$ permits the interpolation. There are at most $10(B_0+1)/\tau_0$ grades on $[-B_0,B_0]$ since the total width is at most $2B_0R+2$. The packet fraction satisfies
$$
 \frac{1}{e_E2^{wh}}\ge K^{-\lambda/5},
$$
as $h\tau_0\le\lambda/10$ and $e_E\le U<K^{\lambda/10}$. The price $U^2(1+r_0)^2<K^{1/U}$ fits $\delta K^{1-8\lambda}$ even for this lower bound on $\delta$. With $\gamma=1-4\lambda$, $\alpha'=1-6\lambda$ and $\beta\in[1-7\lambda/4,1-5\lambda/4]$, the three margins $\beta-\gamma,1-\beta,2\beta-1-\alpha'$ are at least $9\lambda/4,5\lambda/4,5\lambda/2$, respectively. In particular the last is sufficient in the midpoint failure exponent.

O 1187–1251, 1308–1314, 1516–1539 and Z 1555–1631 use the same norm conversion. Since $1<|\tau|<8$ and $|G_n|\le2^{n+1}n!$, expanding each column gives both $\rho(c)^{\pm1}$ operator norms bounded by
$$
 q_*\big(10+2^{2k+3}(2k+1)!\big)^{2d}.
$$
The inverse uses $-G_n/\tau^n$. Each replacement of $Z_n$ by $T^n v_n$ only increases the $T$ exponent, so scaling by $K^{-\alpha}$ cannot enlarge individual entries. For a lattice basis $L'$ one can use triangular Hermite form, entries bounded by the index $I_0$ and inverse entries by $(q_*-1)!I_0^{q_*-1}$ via minors. Also $\log_2 I_0\le2dq_*m^2$. These are preliminary size data. If $|P(c)|<e^{-K^2}$, the relative correction of the line in lattice coordinates is at most $\|L'\|\|(L')^{-1}\|\|\rho(c)\|e^{-K^2}$ by $\|Q\|\ge1$. Even four times this bound is at most $e^{-K^2/2}$, small enough for all requested $e^{-uK}$ with $u\le U$.

On one real copy the scaled covolume is $K^{-D_*}I_0$. Hence $D_*-(1-\eta)D_*=\eta D_*$ in the size formula before doubling. The common twist cancels between covolume and indices. The scalar test on the altered line has norm at most $\sqrt{d+1}K^{-15d}$ and size at most $2B_0+64d$ up to error. The joint rows on a grade are multiplied by $L'$, so their determinant valuation is at most $v_*+\operatorname{ord}_2 I_0$. Truncating the individual Smith valuations at the grade width only decreases their sum. With $g$ grades, both real copies and the covolume correction cost at most
$$
 \frac{2g(v_*+\log_2 I_0)\log 2+2\log I_0}{r_0}
 \le\frac{4U^2+2U}{r_0}<1.
$$
At the common size $v$ of O 1422–1429, $y=2^{20}(v+1)^{10}$ and $Y=100y\,2^{1000(v+1)^6}$ give $Y/y>(100(v+1)^4)^{100(v+1)^4}$ by taking binary logarithms. Clipping the increments leaves $\eta\ge\lambda$ since $1/y<\lambda/4$. Even charging the two clipping costs separately, the other errors total at most
$$
 \big(100(v+1)^3((v+1)^2+2)+8vq_*\big)/y<1.
$$
Thus $2\lambda m=10^4dq_*>64dq_*+2$ contradicts the summed comparison. In Z's nonstandard argument the kernel and covolume costs are $o_I(1)$ directly, since their numerators belong to $I$ and $r_0>I$. Z uses the uniform negligible errors of Proposition `Z:compare` on the $I$-bounded list. A fixed ordinary $1/y$ bound alone would not give those errors. These calculations verify the numerical use of O, Proposition 5.1 on standard inputs and the final arithmetic of Z's separation argument.

## N6. A rational tail check and the final quantifiers

For the variable-index zeta names one may dispense with improper integration altogether. For $n\ge3,j\ge2$, expand the difference of powers to obtain
$$
 (j-1)^{1-n}-j^{1-n}
 =\frac{j^{n-1}-(j-1)^{n-1}}{j^{n-1}(j-1)^{n-1}}
 \ge \frac{n-1}{j^{n-1}(j-1)}
 \ge (n-1)j^{-n}.
$$
This telescopes on every finite tail, uniformly giving $M^{1-n}/(n-1)\le 1/(2M^2)$ and $\zeta(n)\le3/2$. For $p_M$ the finite geometric identity leaves the integrand $4(-1)^M x^{2M}/(1+x^2)$ on $[0,1]$, with integrated modulus at most $4/(2M+1)<2/M$. Finite alternating pairs bound $p_M$ between zero and four. Thus a degree $j\ge1$ monomial costs at most $2j4^{j-1}/M$ by the telescoping product identity. Constants cost zero. The summed error in O 1590–1610 and Z 1647–1667 is bounded by
$$
 LD4^D/M\le 2^{H-1-10K^2}<2^{-3K^2-1},
$$
by N3 and $K^2\ge H+2$. The weaker displayed $2^{2H}/M$ in Z also works since $2H+1<7K^2$. The second sign factor multiplied by $a^D$ is at most $2^H$. Since $e<4$, separation implies $|P_0(\pi,\zeta)|>2^{-2K^2-H}\ge4\cdot 2^{-3K^2}$. Subtracting the tail gives the rational test. Conversely the rational test minus the strict tail gives $|P_0(\pi,\zeta)|>2^{-3K^2-1}$. Inserting unused variables and clearing rational coefficients preserves nonvanishing as a polynomial.

For Z 108–142 and 1669–1731 work externally in a saturated elementary extension of a putative countermodel of $\mathsf T=\mathsf{WKL}_0+\mathsf B\Sigma^0_2$ with set parameters, as in S 453–521. For nonstandard $X$ the initial-half argument of N4 works internally by numerical induction. For every standard $j$ there are more than $j$ further steps, so $R>F_8^{[j]}(X)$. The union $I$ of the resulting initial segments is closed under $F_8$ by monotonicity, and under sums, products and exponentiation by domination. In particular $R>2u$ for $u\in I$, hence $r_0>I$. For $u,v\in I$, $v>0$, the logarithm of $(1+r_0)^u/K^{1/v}$ is at most $2u\sqrt{r_0}-r_0/v<-r_0/(2v)$ since $\sqrt{r_0}>I$. This supplies the subpower comparisons in the new proof. Also $R>I$ and $1/\tau_0\in I$ give $\lfloor\tau_0R\rfloor>I$ by multiplication. A uniform bound $o_I(1)$ summed $g\in I$ times remains negligible by testing against $1/(gu)$ when $g>0$. No induction on membership in the cut is used. For the tail theorem, failure for every standard count gives by compactness a single countermodel with count $b$ larger than every standard numeral, $X\ge\max(b,H)$ and $R\ge F_8^{[b]}(X)$. Every finite fragment uses a sufficiently large standard count because the very same iteration program works at all counts. This also yields $R>I$, excluding that failure.

In the exact theorem, standard $X$ gives the canonical ordinary data by N2. O's ordinary estimate at **that** $F_9(X)$ applies directly by N3–N5. No bound on the standard count obtained by compactness is inferred. In particular this is an external application of the argument on standard inputs, with no soundness assertion about PA inside arithmetic. Both resulting exclusions of a countermodel give $\mathsf T$ proofs by completeness. E, Proposition 2.1 (195–217) and Appendix A (16190–16388), applies to the first-order universal trace sentences, padding by a dummy existential if desired. Its model construction preserves failure on the number sort and supplies paths while retaining collection with set parameters. This gives the asserted $I\Sigma_1$ proofs.

**Finding.** I found no residual numerical, coding or model-split gap in the specified application and no necessary TeX change. The geometric and arithmetic comparison results are used as linked mathematical arguments at the hypotheses indicated above. The argument supplies no explicit numeral for the separate tail theorem.
