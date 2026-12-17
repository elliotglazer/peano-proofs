# Finite-precision audit of the PA proof

This review checks the numerical route to $c_0=2\uparrow\uparrow6$ in the draft of 16 December. I used the released Astra manuscript, version 1.0.0 (v30, commit `f85acaa`, TeX SHA-256 `7c1efc131171eb39159f5b874516e597a1581bb73b8d4954b64fa7f533b403d7`). References below use the PA draft's stable TeX labels. References to C1–C6 are to the corresponding sections of the release. The closest source checks are `va/verification/NUMERICAL.md` (NC01–07), `FINDINGS.md` (A, B and N entries) and `FINAL-CHECKS.md` (FC01–05). The Peano references are in `pe/verification/`.

**Scope.** I checked the transfer from estimates in cuts to integer sizes, relative errors, orders of choices, and the final rank and induction inequalities. That includes an independent check of the budgets where the PA proof changes the source. The audit assumes the qualitative mathematical constructions in the separate modules, including the stated analytic lemmas at fixed input. This is a paper audit. It supplies neither a machine-checked PA derivation nor an independent proof of those analytic lemmas.

## Dependency chart

The input to a forward pass bounds the formats required independently of the requested accuracy. A reverse pass sends a numerical accuracy request to the earlier lemmas. All loops below have their length bound **before** they start. At fixed data the late choices in the rightmost column need no uniform rate only for the reason indicated.

| Stage and local addresses | What the next stage can use | Charge or reason a rate drops out |
| --- | --- | --- |
| `sec:logic` and `sec:target`, `th:main`, `eq:exponent`, `eq:arithpol`, `eq:arithrows` | One arithmetic sentence, including a common selection and a common matrix | Primitive recursive coding of the predicate, independent of the scale calculation |
| `sec:step`, `eq:indhyp`, `eq:indconcl`, `prop:step`, `eq:step` | One induction index, one of the two alternatives at $H_1,H_2$ | The dimension loop is external to the count for one step |
| `sec:cut`, `eq:smallcut` and `sec:scale` | Two separate proofs of the scale implications, by cuts or by numerical tolerances | Only the second can give the stated numeral. Initial data, preparation and both passes are charged |
| `rk:main`, `rk:separation`, `rk:jet`, `rk:lower`, `rk:numeric` | Gaps, raw templates, jet sizes, grade fraction uniform for $h\le D+1$ | At most $b_1$ level-eight applications per elementary stretch |
| `sec:gen`, `sec:cover`, `sec:wordcost`, `eq:wordbudget` | Presentation formats, ground field for the diagrams, shifts, arities, number of short steps | $b$ for the initial bound, another $b$ on a larger input for the slope multipliers |
| `rk:orders`, `rk:test`, `rk:kummer`, `sec:product`, `eq:mom`, `rk:cost` | Actual sheet, words, **marked** root tuple, then Kummer rows and packet list, expected logarithmic cost, mass $\delta$ | Algebraic size estimates at $b_1$ per stretch. Actual sample heights enter through integrals |
| `sec:registers`, `lem:registers`, `ss:register-budget`, `ss:register-active`, `ss:register-flags`, `ss:register-orbit` | Grid, grades, localization and error tolerances at the required radii | C3 and L1–L4 are included inside the geometric precision request |
| `sec:horizontal`, `lem:wordenergy`, `sec:wordgates`, `eq:gateslope`, `eq:wordrates`, `sec:compare`, `prop:comparison`, `sec:gatecost`, `prop:finite-gate` | Energy, transport and arithmetic comparison requests, one lower bound on midpoint count | $b^{10}$ per use. Tree turns and inner angular divisions enter through normalized averages and a summable error |
| `sec:arr-c5`, `eq:arr-ray`, `eq:arr-test`, `eq:arr-slope`, `eq:arr-markov` | Travel and grade divisions, enlarged amplitudes, $W$, request $W^{16}$ to the previous stage, other midpoint requirement, packet success | The array calculation including that call uses $b_2$. Window count retains its factor $k/S$ throughout |
| `sec:arr-histories`, `eq:arr-prob`, `eq:arr-bits` | One draw with all listed tests successful at arbitrarily late replica indices | Recurring successes, followed by fixed-data nets. No bound asserting success at every later index |
| `rk:ambient`, `rk:exterior`, `rk:out`, `sec:explicit`, `prop:numerical` | Joint rank bound, period deletion, one matrix and selection at $B=\lfloor k^{1/3}\rfloor$ | At most $20b^2b_2$ applications of $F_8$ including the reverse pass |

This is a dependency chart, so the geometry occurs twice. Prepare the forward formats of the diagrams and the real widths first. Decide the array divisions and auxiliary accuracy at those sizes. Request the finer geometric precision only then. Neither the final midpoint count nor a successful replica index is used in setting those formats.

## Arithmetic and the outer induction

The model argument in `sec:logic` expands a model of PA by its arithmetically definable tables. Induction with fixed tables as parameters reduces by substitution to a single arithmetic induction. A finite string of nonstandard length is a number code. A variable string of independently chosen subsets would need an extra argument. The applicable replacements are a simultaneous table, a finite trace with a fixed query table, or a compact set of joint witnesses with a uniform test for an empty intersection. In the last case finite uncovered boxes test failure and a nested sequence yields the joint point. Finite unions of the same class of measurable tests may be indexed by a single variable. Recursing to a new comprehension level at every variable stage would defeat this argument. In particular the later histories must be one family of finite-prefix tests, and the analytic estimates must pass through simultaneous constructions. Compare AC-1–2 (`conservation.md`), SZ-A2, SZ-A6, SZ-A13 (`sz.md`), P-SZ1–4 (`precision.md`), AL-1–3 (`algebra.md`) and ER-A3 (`172.md`). Completeness and the finite-satisfiability argument in `sec:cut` are employed externally. Neither is an arithmetic truth predicate.

The list in `eq:arithpol` can be generated before testing any selected values. Root separation from the discriminant of a squarefree part, integer grids avoiding collisions of conjugate pairs in a primitive element, and exact sign tests have primitive recursive bounds even when an intermediate degree exceeds $H$. Products of degrees bound these intermediate degrees. Thus rejecting a combination after the degree test costs no oracle. The graph values for the conclusion are Taylor polynomials. Strict tests in `eq:indhyp` use rational interval witnesses, weak ones the absence of contrary witnesses. The intermediate induction formula can contain number quantifiers.

For $N_0=(H+1)^a\le H^{2a}$ and $L=H^{(D+4)^2}$ the coefficient equation for every allowed algebraic coefficient has size at most $2^He^{H^2}<2^{4H^3}$. On the larger finite list the conjugates are at most $2^{5H^3}$. Clearing with the product of the leading coefficients costs at most $4H^3N_0$ in logarithmic units. The norm has degree at most $H^2$. Both its logarithmic coefficient bound and the logarithmic loss to recover the chosen factor are at most

$$
 H(\log N_0+4H^3N_0+5H^3+H^2)\le16H^{2a+4}<L.
$$

This uses the *same variables* in each factor. It includes constant polynomials. At $B\ge100(L+a+2)$ the result is $e^{-B/8-L}\ge e^{-B/4}$. The first omitted term at degree $B^5$ with a geometric tail gives polynomial error below $2^{-2B}$. Thus $e^{-B/4}-2^{-2B}>2^{-B}$ and $2^{-B}-2^{-2B}>e^{-B}$. The common projection gives residual at most $aB2^{-4B^2}$ and is real on real input. For $u=a$ the empty matrix has zero projection. Continuity for each of a finite list of recurring choices is sufficient for the interpretation over ordinary complex tuples.

The assertion $\mathcal D(a,r,c)$ starts at $r=-1$ with an impossible small test on the empty tuple. At $r=D$ its premise is vacuous. The $D+1$ applications with $p_0=c_0-1$ leave $D+1$ applications spare in `eq:exponent`. One suffices to absorb $(D+4)^2$ when the last input is $L$. The arrow level is fixed, and the iteration in $D$ is primitive recursive. At the one-step scale put

$$
 X\ge\max(D,c,c_0),\quad
 w_*=F_8^{[b_3]}(X),\quad C=F_8^{[c_0-1]}(X),\quad
 k=H^{\lfloor C/4\rfloor}.
$$

Then $\log k>w_*$, $H\le k^{1/w_*}$, $k^4\le H^C$. With $\gamma=1/(10^4(c+1)^2)$, $H_1=H_2=\lfloor k^\gamma\rfloor\ge H$ and $H_2^c\le k^{1/100}$. On the previous-index alternative the premise is evaluated at $H_1$ and its conclusion includes every test at $H$. On the separated alternative the common projection is bounded by $\sqrt a\,e^{-k^2}\le 2^{-4B^2}$ and $B/8\ge k^{1/20}$. Both use $B\le H^C$. This proof only needs the theorem's $H_\infty=H$.

## Passage from the cuts to sizes

Use $b=2^{2^{32}}$, $b_1=b^8$, $b_2=b^{16}$, $b_3=b^{32}=2^{2^{37}}$. In `eq:smallcut` the implication for all smaller cuts gives an *internal* implication on individual errors $1/a_i\to1/a_{i+1}$. Induction on these inequalities is legitimate. For an asserted numerical value this is replaced by a specific modulus for each use. Arithmetic maxima over finite lists are safe only with a uniform estimate. For sums count the length, the total mass or the normalization explicitly. A fixed-data offset may be dropped only after identifying its vanishing multiplier.

For $t'=F_1^{[6]}(t)$ the bounds $t^2(t')^{-1/t}<1/t$ and $t^5<\sqrt{t'}$ pay for up to $t$ terms with roots of orders at most $t$, including logarithmic powers when $r_k=\log k\ge t'$. A subpower coefficient still demands a bound on the degrees and logarithmic heights of its outputs. The elementary rules in `sec:scale` by themselves do not estimate exponentials of those coefficients.

I found an entry-cost issue in the previous loop display. If reaching the initial size takes $a$ calls and preparation takes another $a$, the count $2a(m+1)$ can fail even at $m=0$. The current `sec:scale` uses $2a(m+2)$, which covers the initial data, preparation and every update in both directions. For $y=F_j^{[a]}(v)$, $v\ge b_2^2$ and $a\le b_2$, the first application of $F_{j+1}$ passes $v+2a(y+2)$ and the second suffices to perform the count from $v$. Compare C1, NC01, PRF-01 in `reviews/front.md` and FC05. A precision-dependent loop length can be used in this calculation once its own bound has been obtained independently of that loop.


## Algebraic and rank sizes

In `rk:numeric` put $\xi=\gamma/(100\cdot32^{r+1})$, $\epsilon=\xi/16$, $\lambda=\epsilon/100$, $\zeta_0=\xi/10^4<\lambda$. For $z\ge v\ge10^6$ one array operation bounded by $z^{(100v)^{100}}$ takes input exponent $1/v'$ to output exponent $1/v$ for $v'=F_1^{[6]}v$, $r_k\ge(v')^2$. Multiplication and derivatives use sums of heights with logarithms of term counts, and a determinant uses the sum of the entry heights with the logarithms of the monomial and permutation counts. Arity and derivative order precede the reverse request. Unbounded degree in the obstruction never enters $v$. The resultant estimates have a factor $m^2$ in $q_0L\ge m^2 k^{1-5v}$ and $\log(2m)/m\le2$ in the normalized remainder. This absorbs the $m\log(2m)$ terms even for arbitrarily large degree. The descent count is at most $r+1$, with $v=16^j\xi$, so the power gaps survive.

The initial field of constants is bounded before taking endpoint exponents. The selected component over the marked point precedes the interpolation rows. Choosing a new marking afterward could change a translation coset by $(u-1)t$ under $\alpha\mapsto\alpha\zeta^t$. The revised order in `rk:kummer` and the jet paragraph avoids that ambiguity. The field bound, the two pivot bounds $D!(2d_0H)^D$, the specialization grid, packing and interpolation are independent of the chosen root summand. The number $u_0$ in the grid denotes the translation exponent, distinct from the input parameter $u_0=1$ in the scale formula. Request

$$
 (d+1)2^{u_0+l}\le k^{\tau_0/2},\qquad
 2^{v_*}\le k^{1/(2y)},\qquad \tau_0=\lambda/(10q_*^2).
$$

The first inequality fits the grid into $w=\lfloor\tau_0\log_2 k\rfloor$ digits and the second gives the final joint kernel tolerance. The modulus $b_0$ of the simultaneous marking is at most $k^\lambda$.

With $M=\operatorname{ht}(T)$ the input is $M+k^{\xi/2}<k^{1-\xi/2}\rho_0$ and $\delta\ge\rho_0/(8b_0[E:\mathbf Q]\deg(V/T))$. Thus

$$
 b_0 k^{1-\epsilon}\delta\ \ge\
 \tfrac18 k^{\xi/2-\epsilon-\zeta_0}(M+k^{\xi/2}).
$$

The right hand side exceeds $k^{\zeta_0}(M+2)+k^\epsilon$. Hence $L_0\le\delta k^{1-99\lambda}$, with abundant room for $1-20\lambda$ in `rk:cost`. At $r=0$ one uses the point and its finite lifts directly. The number of *distinct* Laurent exponents is bounded by $(2z^2+1)^{D+1}$, even when the number of binary subsets is much larger. With the $1+\log k$ terms and the arities this pays less than $\delta k^{1-8\lambda}/2$. The conditioning on a compact part can lose half its mass. The comparison later divides by this mass once.

The discarded fraction from the one-copy minors is at most $2k^{-15\lambda}$. The inverse estimate uses a nonzero pivot and all its cofactors, giving log loss at most $2k^{1-4\lambda}+2\log(s_0+1)$. Rank zero has a zero image and needs no pivot. For propagation through the two passes the multiplier $2^{1000(D+m+s_0+1)^4}$ is part of the bounded forward data. The remaining gap $\lambda$ gives the log bound $k^{1-3\lambda}$. Direct sums take maxima and normalized ranks use the fractions of copies. Applying the cofactor estimate to a matrix of the replicated dimension would invalidate this calculation. The active perturbation $e^{-k\log k/4}$ meets any single requested $e^{-wk}$ once $r_k\ge8w$. The number of grades, Tate range, row types, arities, $\lambda^{-1}$ and rank data are in $v_0$ before setting

$$
 y_0=2^{20}(v_0+1)^{10},\qquad Y=100y_0\,2^{1000(v_0+1)^6}.
$$

Even successively summing at most $100(v_0+1)^4$ errors the same number of times gives amplification below $Y/y_0$.

## Word and register budgets

The raw template bound $2^{2^{x^{100}}}$ in `rk:numeric` matches `sec:wordcost`. The latter charges $F_1^{[100]}$ per batch of array arithmetic. A projection variable, a Smith pivot and the factor list after clearing denominators are charged at the current size. The next pivot uses the updated size. The primitive-element grid and coefficient enumeration at each projection are finite. Iterating projections, pivots and derivative passes costs at level two, then producing generic charts and forced slots costs at level three, processing lists at one dimension at level four and descending dimensions at level five. The respective $10^{160}$ and $10^{170}$ level-five allowances fit easily in `eq:wordbudget`. For the finite slot test one must first take $n=m'+1$, $J=8(t+1)2^{8t+6}$, $D'=(m'+1)(J+1)+1$, $M'=D'+m'+1$ at the old input. Later slots are indexed by these bounds. The $(m'+2)^2$ primitive relation rewrites act in parallel. The Wronskian pivot test uses the explicit bound $8(a+1)^3(e+1)$.

The bound $C_t=2^{2^{t^{32}}}$ is available for the depth and local estimates. Near zero one divides the pivot order before applying the regular graph bound. On the sample one keeps the singular power of $|s|$ in the price. A product over all calls can have unbounded degree. The slope bound `eq:wordrates` takes the maximum of the individual slopes after taking the product in one common variable. The mode allowance is $m_0=1000(l+1)D_1+O_k(1)$, with $\limsup_B\lambda_B m_0\le V\sqrt\rho$. Multiplying this by the number of sites or by the cover degree would change the required accuracy. The $O_k(1)$ term becomes harmless only at fixed data before the later comparisons.

In `ss:register-budget` the initial enlargements $x_0=F_1^{[512]}(x)$, $v=F_1^{[512]}(u)$, $w=F_1^{[6]}(v)$ pay for localization and the scalar constants. In particular $p=20(P+2)$ may exceed $x$ when $P=x$. It is inside the preliminary exponential $64(x+1)+1\le 2^x$ and the enlarged $v$ at which the path is used. This is the boundary test in NC07 and `FINDINGS.md` N02. At input error $1/w$ and $r_k\ge w$, 256 applications of $e\mapsto 2^{512}(v+1)^{64}e^{1/16}$ to $2^{-2^v}$ still yield less than $2^{-v}$. For $H_0=2^v$ the theta constants satisfy $(100B)^{100}\le2^{300v}$, $B,U,D_B\le F_1^{[3]}(v)$. The large constant multiplies $r_k^{-1/4}$ or an input error. The tail has its own bound $2^{2^{20}+1-v}$, independent of this constant. Thus $\rho\le2^{-v/4}$ and $\gamma_*\le2^{-v/8}$. With $2^m\ge4(p+1)A_1u$ the first terminal loss is at most $1/(4u)$, and $Q_*,Z_*,L_*r_k^{-1/4}\le2^{-v}$. The forward speed and localization come from the stops. Including the accuracy-dependent multiplier $L_*$ as a new grid size could create a circular demand. The two disk estimates use $\epsilon=2^{-2^{2v}}$, $R=2+\exp(12/\epsilon)\le F_1^{[4]}v$. The extra six units on each side are counted at the stages where required.

For `ss:register-active` the number of drops of the envelope is bounded by $4P+1$. The choice $100v^3\le m'\le r_k^{1/4}$ makes the averaged cumulative loss small. The shifts of order $\log v/r_k$ fit within the subdivisions. The endpoint error does not acquire a factor $m'$. The second comparison uses blocks of length controlled by $1/(100v^2)$ and a contraction $1/(100v^3)$, independent of the number of tests on the grid. The powered scale maps in `ss:register-flags` are included before requesting trial precision. For many copies use the largest singular-log bound within a block and the normalized rank sum for changes of grade. In `eq:reg-size` and `eq:reg-reflect` this counts both switched sectors. Signed exchanges use their square-root losses. The number of C3 stages is at most $2^{40}(x+1)^8$ and the level-three iterations for the stages fit two level-four applications. The L1–L4 calls with the subsequent level-six and level-seven loops fit the register allowance. Compare NC04 and `FINDINGS.md` B02–04.


## Gate, array and history checks

Throughout $\beta\in[1-7\lambda/4,1-5\lambda/4]$, $\gamma_0=1-4\lambda$, $\alpha'=1-6\lambda$. In particular $2\beta-1-\alpha'\ge5\lambda/2$ and $\beta-\gamma_0\ge9\lambda/4$. Thus residual packet depth divided by the logarithmic scale and the local analytic losses have a power gap. The proof uses individual bounds for one summand and sums of normalized multiplicities for the product.

At $M=kr_k^{1/4}$, $K=kr_k$, $\varepsilon=r_k^{-1/2}$, the lifetime term $M^2/(K^2\varepsilon)$ equals $1/r_k$ and the logarithmic exit term $k/M$ equals $r_k^{-1/4}$. Take the matrix stopping norms to be Frobenius, as allowed at the beginning of `sec:horizontal`. The increment of $H-g$ then has first-order norm at most $s\delta/4$ before the stop. The squared increments sum against $\sum\delta^2=\varepsilon$. The final quadrature can use error smaller than $\min(1,s^2,\delta^2)/(kn)$ with the listed scalar factors. It gives `eq:gate-exit`, $2^{20}(v+1)^8r_k^{-1/4}$, with no remaining factor $n$ or $s^{-2}$. Submean bounds propagate to the root before the finite list of replacements. Applying `eq:gate-step` at every turn instead would lose the bound. The finite list including `eq:gate-half` takes at most $L=2^{2^{(v+1)^{100}}}$ steps of $d\mapsto K_vd^{1/8}$. From $w_0=\max(u,L,K_v)$ iterate $w_{j+1}=F_1^{[6]}w_j$, so $K_vw_{j+1}^{-1/8}\le1/w_j$. Requiring $r_k\ge w_{L+10}^{64}$ covers the elementary losses. The resulting request, including the register calls, is covered by $F_8^{[b^{10}]}$.

For `sec:arr-c5` take $y\ge\max(x,Y)$, $T=1/2$, $u=\lceil2^{20}(x+1)^3y\rceil$, $l=\lceil2^{22}(x+1)^3y\rceil$, $A=\lceil2^{18}(x+1)l\rceil$, $m_1=A^2$, $J=A+2$. Use actual capped grades before taking segments. The six division errors cost at most $96x/A<1/(20l)$. Take $Z=\lceil1000v^4\rceil$ at the size already bounding $l$ and $a\le2v^2$. Include $Z$ and the new sizes in $v$ before $W=2^{2^{v^{32}}}$, then use the single $\eta_0=1/W$, $\sigma=W^{-8}$ and the finer request $W^{16}$. In particular $W^8>Y$. The one-sided squared comparison error $2^{52}v^4\sigma^{1/8}$ is smaller than $M_1^2g_1^{1/3}$ for $M_1=2^{16}v^4$, $g_1=2^{20}v^8/W$. Recovery therefore does not require an extra stage. For the two-link estimate take $m_2=L=\lceil10^5(C_4+C_5+1)l^2\rceil$, $b_{\rm clip}=\sqrt2 L$. The sum $16C_4/b_{\rm clip}^2+2C_5/m_2$ is less than $(1/(10l))^2$ with slack.

Two cautions about the volume comparison are substantive. First $P$ is proportional to $k/S$ at fixed coefficients from the two radii. The scalar thresholds in unnormalized units must retain the factor $1/P$. The gap $1-\beta$ controls rounding. Second, following `FINDINGS.md` B07 and `reviews/crossvol.md` CV01–04, only the sample and branch selector is compressed to zero. Each leaf must stay at every temperature. Repeating the selector on a further leg and cancelling two Fourier matrices would be invalid. The error with $\lambda_B\log(e\mathcal N)$ times the fixed temperature and replica factors disappears in the block limit at fixed $k,n$. Arithmetic shifts are rational and the marked root tuple remains the original one.

After clipping and placement take $h=\tau=(2^{14}(v+1)^4l^2)^{-1}$ at the new size. Then $12a(4v\tau+2h)<1/l^2$ and `eq:arr-test` gives $|d_*-d'_*|<20/l$. The two quotient differences in `eq:arr-ray` followed by division by $T$ cost at most

$$
 4\left(\frac{20(16x+u\sqrt x)}{ul}+\frac{256x^2}{u}\right)<1/(4y).
$$

The remaining nested-grade comparison can be required at the same precision. Summing over packets is already included in the size for the joint success test.

For `eq:arr-markov` the integrated slope is at most $VH$, the normalized boundary mode term at most $V\sqrt\rho$ and $\lambda_B B_0\to0$ for each fixed input. The exponential gap is applied after `eq:arr-slope` and the marked-score comparison, then conditioning costs at most $2/\delta$. Include $1/\tau$, packet counts, both quotients and all tests for **one** midpoint in $V$. Now set $m'$ to the maximum of $V$ and the geometric request. The total bound in `eq:arr-prob` is $2^{40}m' V^{16}k^{-1/x}$ and $r_k\ge2^{2^{m'}}$ implies both $m'\le r_k^{1/4}$ and failure below $1/2$. Taking $m'$ inside the definition of $V$ would be circular.

The compact restrictions in `sec:arr-histories` sum losses $\delta2^{-j-5}$ over the nonzero field elements and less than $\delta/4$ on chart interiors. The limit tuple therefore retains all inverses. At each block take one joint draw for all listed tests and dyadic counts. For each finite prefix take the common block limit on a subsequence selected by the table. The recurrence quantity $\inf_j\sup_{q\ge j}\mu(w\ \&\ {\rm one}[j,q])$ in `eq:arr-bits` yields a path with arbitrarily late successes. A lower bound on each separate probability could not ensure success for all later indices. Only after obtaining the tuple are the nets for each pair of disks needed. Eventual realizability at all sufficiently large counts for each pair meets the unbounded successful set, with the same quotient lengths. Compare NC06 and FC04–05. This is the reason the truncations, hub limit, replica counts and nets cost no uniform rate in $k$.

## Final losses and disposition

The clipping of $\eta$ to $[0,1]$ costs at most $4Pq_*/y_0$ in each source or total size and preserves $\eta\ge\lambda$ since $1-\beta\ge5\lambda/4$. At most $(v_0+1)^2$ comparisons plus the source and total targets with allowance $100(v_0+1)^3/y_0$ each cost less than one. The joint kernel test has the separate requirement on $2^{v_*}$ above. For $r<h$, $C_0=16$, $A=\lceil8C_0/\lambda\rceil+10$, $d=A^{D+1}+1$, $m=Ad$ and $q_*=\binom{d+h}h$, `rk:lower` gives $h_F/q_*\ge(A-1)d$. The upper bound $2\lambda h_F\le8C_0dq_*+1$ contradicts it strictly. Period deletion costs at most one row in the stated cases.

In `sec:explicit` the five groups may each take $b$ blocks with $b$ earlier calls per block. Recursions within a block have already been charged below level eight or use normalized simultaneous estimates. Even doubling for both passes gives $20b^2b_2+2<b_3$. Consequently $w=F_8^{[20b^2b_2]}X$ satisfies $w^2+8w<w_*$. This covers the extra square used for polynomial inputs and the factor eight in the active perturbation. Since $c_0=2^{2^{65536}}$ and $b_3=2^{2^{37}}$, the initial comparison with $C$ has ample room.

**Disposition.** The initial-data correction, the original marking before interpolation, and the ordering of selector compression are material to this audit. Each is present in the reviewed draft. I found no remaining mismatch between an asserted cut comparison and the listed numerical tolerances under the fixed-input and uniform estimates identified above. The record is limited to those applications. Separate proofs of the product law, the analytic assertions, arithmetic cover comparison, the fixed-table constructions and their compatibility are required for the full PA result. The manuscript's later edits and the assembled release require their own checks.


## Revision check of the arithmetic sentence and the two induction endpoints

**16 December 2026.** This supplement concerns the new rational test algorithm in §1, the explicit matrix shape, the corollary immediately following §1, the induction in §3 and the use of §16 by §20. The first §1 snapshot reviewed above had SHA-256 `c3c1eabb11ef16c8d099e44ef876ae175057a9bc14b30030681b216a2b22073a`. The new algorithm was inspected in `db3ff03d110458b9b0351ffee4d453abeffcf1e16ee399587f672be7fb250591`. I asked that the row count of $A$ be written explicitly to remove a possible ambiguity in interpreting $(AA^{\mathsf t})^{-1}$. The current text below includes that clarification.

| Text reviewed | SHA-256 |
| --- | --- |
| V v30, `exponential-graph.tex` | `7c1efc131171eb39159f5b874516e597a1581bb73b8d4954b64fa7f533b403d7` |
| §1, `target.tex` | `e842807ad3f252d5da9376a748d1dc0b62bdec3dbc6871a09ae363ebf981ee16` |
| Corollary 1.2 and guide, `guide.tex` | `d304c71a8e042161292069db970e4c2350cd41ffb2706967d5dee69ea2057058` |
| §2.3 sign algorithm in `logic.tex` | `92cbe5635dde92813702a8b6cb5172e13a9683347927d06342b2decd3f1439b3` |
| §3, `induction.tex` | `09a0eca7ce774c9a9a246893a5def99f90bcb92e86f9352efc5005883f76813e` |
| §16, `rank.tex` | `3c14ab5e0a5ffdbe84b4103d9f62ada6c575403a3114c440ab0ebec303792c2f` |
| §20, `numeric.tex` | `ee927031755561a04887005834e05ca522816c5d5077073bd259e6500f7ab831` |

### The statement being proved

V lines 154–171, 181–201 and 203–224 specify an integer $a\ge1$, integer $H\ge2$, maximum complex modulus, $D=1+2a$, the joint affine logarithmic Weil height with a common field of degree $\le H$ for each test separately, and $c(D)$ with $c_*=2\uparrow\uparrow6$. The output dimension $r$ of V is $u$ in this article. The intermediate dimension $r$ in §3 can exceed $a$ because the tuple there includes the period and all $2a$ graph coordinates.

The numerical closure is over codes for $a,H,z$, restricting to the stated integer ranges and valid Gaussian rational inputs. The input test $\max|z_i|\le H$ is rational after squaring. Inside this universal closure are one $B$, one $u$, one selection of coordinate indices and one full-row-rank matrix $A\in\mathbf Z^{(a-u)\times a}$. These witnesses precede every polynomial test. Matrix rank can be tested by determinants and the square of the projection norm by rational arithmetic. Full row rank makes $AA^{\mathsf t}$ invertible, with the separate zero-operator convention at $u=a$. For the interpreted conclusion the stronger bound $\|A\|_{\max}\le B$ implies both the complex bound $2B^2$ and the real bound $B$ in V. The strict distance and residual inequalities follow from $2^{-4B^2}<e^{-B^2}$ and $aB\,2^{-4B^2}<e^{-B^2/2}$. The same projection works simultaneously for all rows. For real $z$ it is real.

At fixed $a,H$ there are only finitely many choices for all these witnesses, even though the allowed $B$ can be huge. Gaussian rational approximation inside the closed ball followed by retaining one recurring tuple of witnesses gives the non-strict squared polynomial and projection tests at the limit. The Taylor estimate and row margins then yield the strict conclusions required by V. The last sentence of V Theorem 1.1 is present as Corollary 1.2 (`guide.tex`, lines 2–9). If $u<a$, at least one nonzero row obeys $\|n\|_\infty\le2B^2\le2H^{2c(D)}$ and $|nz|<e^{-B^2/2}\le e^{-H^2/2}$, contradicting its assumption. V's simultaneous correction theorem starting at line 231 is a different assertion and is not needed here.

### Exactness and termination of the revised coefficient test

In `target.tex` lines 78–135 take $t=\binom{H+u}u$ including the constant monomial. Even when $u=0$ one has $t=1$. Each candidate list of primitive irreducible integer equations, positive leading coefficient and the bounds in §1, has $d=\prod\deg p_i\le H^t$. Allow $X$ as the equation of a zero coefficient. Primitive irreducibility with this convention forces positive degree, since a primitive constant is a unit. For a polynomial of degree $n$ interpolation at $n+1$ nonzero evaluations from $2n+1$ integer arguments finds every primitive factor by enumerating signed divisors, with the candidates checked back by rational polynomial division. Each step is bounded by the values of the polynomials at those arguments and explicit finite counts.

Separability in characteristic zero and interpolation give the product description of $R$ over a splitting field even if some $p_i$ repeat. Its points are **tuples** of roots, including distinct assignments of the same roots to different coefficient slots. For distinct tuples, their difference in at least one slot makes their linear-form difference a nonzero polynomial in the $c_i$. The product has degree $\le d(d-1)/2$, less than the size of each grid, so some grid choice separates every tuple. The determinant of the powers of $\omega$ is a Vandermonde determinant after scalar extension, hence is nonzero over the rationals. For $d=1$ the empty product is one and the basis is just $1$.

For that basis $\mathbf Q[T]/(G)\simeq R$ where $G$ is the monic degree-$d$ relation. Each $X_i$ is $b_i(\omega)$ with $b_i\in\mathbf Q[T]$ of degree $<d$. At every root $\alpha$ of an irreducible factor $g$ of $G$ one has $\alpha=\sum_i c_i b_i(\alpha)$. Thus the generated field is exactly $\mathbf Q(\alpha)$ and its degree is $\deg g$. The coefficient vector is zero precisely if all $b_i$ vanish modulo $g$. This proves both inclusions of the finite list. As boundary checks, repeated equations $X^2-2$ may give a joint quadratic tuple despite a tensor of dimension four. In contrast, a pair of coefficients with equations $X^2-2$ and $X^2-3$ generates degree four, since $3$ is not a square in $\mathbf Q(\sqrt2)$ by comparing the two rational coefficients of a square. At $H=2$ the former tuple passes the field-degree test and the latter fails. An all-zero tuple is always discarded.

For any retained $g$, let $m_i$ denote the Gaussian rational value of monomial $i$ at $y_B$ and put $P_*(X)=\sum_i m_i b_i(X)$. A violation is exactly the existence of reals $x,y$ satisfying

$$
  \operatorname{Re}g(x+iy)=\operatorname{Im}g(x+iy)=0,\qquad
  2^{2B}\big((\operatorname{Re}P_*(x+iy))^2+
             (\operatorname{Im}P_*(x+iy))^2\big)<1 .
$$

All entries are rational polynomials in two real variables. The strict comparison keeps equality in the required lower bound. In §2.3 the squarefree root and derivative-root tests find every sign pattern, including one in each bounded complementary interval by the change of sign of the derivative. If all polynomials are constant after zero tests, their signs are immediate. A constant derivative supplies no additional test. The signed remainder test counts each pattern by expanding the sign indicators in powers $0,1,2$. At each parameter specialization the procedure branches on leading zeros and signs, cancelling common factors before the variation count. There is no need to numerically decide that two approximations to roots have converged to the same complex number.

To see primitive recursiveness uniformly, with $s$ current input polynomials of total degree sum $D_0$, at most $3^s$ sign patterns and $3^s$ sign monomials need be used. A sign monomial has degree at most $2D_0$, while its product with the derivative in the numerator has degree at most $3D_0$. Each remainder chain has at most the corresponding degree plus two entries, with division reducing the degree after each cancellation. Rational coefficient operations and clearing of parameter denominators are finite list operations, performed only on branches on which the required denominators are nonzero. One can bound output lengths and degrees by iterating the size update for each operation and branching at most three ways per sign test. The second elimination uses the finite output size of the first. No recursion on the number of quantifier blocks or on definitions of sets occurs. These loops and the initial enumeration and matrix searches are primitive recursive, including the test of candidates rejected only at the last step.

The joint bounded-height class in V lies in this possibly larger list since each minimal polynomial has coefficient bound $2^H e^{H^2}<2^{4H^3}$. Conversely the norm calculation preceding this supplement uses each *actual* joint field after the degree test. It is valid if the list contains many unrelated fields. The criterion at $L=H^{(D+4)^2}$ tests the **true** graph before the Taylor replacement. Since $B\ge100(L+a+2)$, the margins $e^{-B/8-L}\ge e^{-B/4}$ and $e^{-B/4}-2^{-2B}>2^{-B}$ prove the rational test. In the opposite direction $2^{-B}-2^{-2B}>e^{-B}$ suffices for V. Thus the coded conclusion and the interpretation use their respective inequalities in the correct directions.

### Induction and the exact value

In §3 the proposition concerns the arithmetic formula $\mathcal D(a,r,c)$ universally over $H$ and rational $z$. It can have number quantifiers for real comparisons. The finite coefficient search bound $2^{2H}$ contains all integers of absolute value at most $e^H$, with the original test retained. Strict inequalities have rational separation witnesses. Weak inequalities are expressed by absence of a contrary witness. The arithmetic induction never requires deciding equality of exponential values. Increasing $c$ makes the premise stronger and the upper bound on $B$ weaker.

At $r=-1$ the nonzero integer constants cannot be small. At $r=D$ the universal premise over $(D+1)$-subtuples is vacuous. For the step assume $\mathcal D(a,r-1,c)$ and the premise at $C$ for the current input. If **every** $r$-subtuple has **some** small test at $H_1$, the induction hypothesis applies because $H_1=H_2$, $\|z\|_\infty\le H\le H_1$ and $H_1^c\le H^C$. Its output works at $H$. Otherwise **one** $r$-subtuple has **every** such test at least $e^{-H_2^c}$ in modulus, which implies the weaker $e^{-2H_2^c}$ bound in §16. For each additional coordinate the old $(r+1)$-premise supplies a nonzero test of size $H$ on that extension, with value $<e^{-H^C}\le e^{-k^4}$. There is no demand for a single polynomial common to these extensions. This reasoning includes $r=0$ and the empty list of extensions at $r=D$.

Section 20 uses $p_0=F_2(6)-1$, $X\ge\max(D,c,p_0+1)$ and $C=F_8^{[p_0]}X$. The prescribed $w_*$ ensures $\log k>w_*$ and $H\le k^{1/w_*}$ uniformly in $H\ge2$. With $H_\infty=H$ both $\|\operatorname{Im}z\|_\infty\le H$ and $H_\infty+4\le k^{1/1000}$ hold, and $H_2^c\le k^{1/100}$ by the specified $\gamma$. The last lines of §16.11 give the same $B=\lfloor k^{1/3}\rfloor$ for the projection, entry, and polynomial tests, with $k^{1/20}\le B/8$ and $100(H+a+2)\le B\le H^C$. This proves the uniform step at this specific iteration count using the numerical estimates. The separate compactness argument in §3.2 for existence of some standard count does not identify that numeral.

Iterate in the arithmetic formula $D+1$ times from $x_0=\max(D,F_2(6))$ using $X=x_j$. At the enlarged height $L$ the final bound is $H^{(D+4)^2x_{D+1}}$. Of the $F_2(6)(D+1)$ allowed applications, $D+1$ remain. One application at $x_{D+1}\ge F_8(D)\ge16$ absorbs the factor $(D+4)^2$. This verifies the eight-arrow bound in V, with the *same* numeral $F_2(6)=2^{2^{65536}}$.

**Verdict on the revisions.** I found no outstanding coding or quantifier error in these sections at the listed hashes, assuming the internal estimates consumed from §§5–19. The corrected matrix shape and Corollary 1.2 together give the literal row and full-coordinate conclusions of V Theorem 1.1. This recheck concerns the applications and the rational predicate. It does not independently rederive every estimate used by §20.


**Additional §2.3 check, 16 December.** I subsequently checked `logic.tex` SHA-256 `a382815870207a3f0f5241eb6bc55894a24ee93a3c582932f2549f47827b20cf`, lines 234–338. Lines 247–251 now direct the algorithm to return immediately on an all-constant input and skip the derivative-root branch for a constant derivative. This resolves the degenerate sign cases above, including specializations in which a previously nonconstant polynomial becomes zero. The two-variable test and the primitive recursion bound are unchanged.

