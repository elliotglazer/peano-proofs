# Bounding the point search from the equation

The references below use EQ for rank-equality, CE for census, ML for modularity and LW for returns. Line numbers refer to the LF-normalized sources in the accompanying digest list. Throughout, $X=1+|A|+|B|\ge2$ and $\Delta=-16(4A^3+27B^2)\ne0$. The input is the integral short equation. These bounds concern the size of rational points and the finite searches. They impose no bound on the successful analytic precision.

## End of the calculation

Write $D_*=2^{2^{24}}X^{30}$, $y=D_*^{3000000}$, $T_0(x)=x$, $T_{i+1}(x)=2^{T_i(x)}$, and $H_*=T_5(y)$. EQ 154–190 and 5294–5353 use a fixed threshold $16J_0\kappa_E$ at all lengths $m<J_0$. For $D$ as in CE 203–230, with the two equations combined by addition, put $D_0=6|\Delta|$. Then
\[
 \ell=\operatorname{bits}(2^{576}D_0^{19})\le576+19\operatorname{bits}(D),\qquad
 J_0=3(\ell+5)\le D .
\]
Indeed for $D\ge2^{20}$, $\operatorname{bits}(D)\le D/2^{14}$, by testing the left endpoints of binary intervals. Also $\kappa_E=2\operatorname{bits}(8!(8X^2)^7)+8\le D$ with the choice of adjugate bound below.

Suppose the lower comparison produces the required frame when the least successful index $r$ is positive. The empty tuple handles $r=0$. The frame and the strict box estimate below give $m\ge r$. By the converse pivot test every selected tuple is independent modulo torsion. A prefix of length $r+1$ would contradict the upper comparison at the least successful index. Consequently $m=r$. The upper comparison on the tuple augmented by any $Q$ supplies a relation whose last coefficient is nonzero by independence. If this is initially a relation modulo torsion, multiply through by the torsion order. Thus the saturation of $\Gamma=\sum_i\mathbb Z P_i$ is the entire group. This also covers $m=0$.

### Why the basis needs no additional iteration of the tower

ML 288–386, 391–401 and 424–457, CE 1208–1291 give a short direct calculation. Let $C=8!(8X^2)^7$, $K=16X^2$ and $N$ be the least power of two at least $m+1$. The two height inequalities are
\[
 H(Q)^4\le C H([2]Q),\qquad
 H(Q+R)H(Q-R)\le K H(Q)^2H(R)^2 .
\]
Pad signed digit sums by identities to length $N$. A balanced sum of $N$ points has height at most $K^{(N^2-1)/3}\prod_i H(S_i)^N$, since the exponent of $K$ changes by $a\mapsto 4a+1$ at each level. This gives
\[
 D(\mathbf P)=C\max_{e_i\in\{-1,0,1\}}H\Big(\sum_i[e_i]P_i\Big)
 \le C K^{(N^2-1)/3} H_*^{N^2}=H_1.
\]
For $[a]Y=\sum[b_i]P_i$ with $0\le b_i<a$ the sequence
$Y_t=[t]Y-\sum[\lfloor tb_i/a\rfloor]P_i$ is periodic of period $a$. Its doubling transition is $Y_{2t}=[2]Y_t+R_t$ with a signed digit sum. Hence $H(Y_t)^4\le D(\mathbf P)^2 H(Y_{2t})^2$, using $C\ge K$. Maximizing over the period bounds $H(Y)=H(Y_1)$ by $D(\mathbf P)$. This uses only the first height assertion of ML 2.4. The larger padding length in the separate relation count of ML is immaterial here.

The additive coordinates $\lambda(Y)=(b_i/a)$ of any saturation point are well defined by independence. Their kernel is precisely torsion. Subtracting integer floors gives a unique representative in each coset modulo $\Gamma$ with coordinates in $[0,1)^m$. Distinct cosets can have identical coordinates, so the pigeonhole step should use actual representatives. At most $B_1=1+2(2H_1+1)H_1$ points have height at most $H_1$. The first $B_1+1$ multiples of any representative have two equal representatives. This bounds the denominator by $B_1$ with all numerators in $[0,v)$ for denominator $v$. The zero numerators detect exactly the torsion points.

For each $i$, among representatives whose earlier coordinates are zero and the extra candidate $P_i$, minimize the positive $i$th coordinate. Any point with earlier coordinates zero can be reduced in that coordinate by the chosen point, leaving a remainder smaller than the minimum. Reducing all coordinates by integer floors would retain a positive such remainder, which is impossible. This proves generation by successive elimination. The positive diagonal proves independence. All chosen generators are already in the enlarged box. The empty list gives the basis when $m=0$.

One has $N\le2J_0\le2D_*$, $K,C\le D_*$. Therefore
\[
 \log_2 H_1\le 10D_*^2T_4(y)\le T_4(2y)\le T_4(D_*y).
\]
For the middle inequality the ratio of the two tower terms is $2^{T_3(2y)-T_3(y)}\ge2^y\ge10D_*^2$. This proves the claimed $T_5(D_*^{3000001})$ bound.

For the finite search the strict first box contains at most $1+2(2H_*-1)(H_*-1)$ points. Leading minors can be tested by permutation sums. In the second box rational square tests on the cubic use reduced numerators and denominators bounded by $XH_1^3$ before taking square roots. The multiplication bound $H([s]P)\le K^{s(s-1)/2}H(P)^{s^2}$ gives $L_1=(KH_1)^{(B_1+1)^2}$ for all multiples required in the bounded relation tests. Balanced sums stay below $(K L_1)^{N^2}$. These are elementary bounds even for variable tuple lengths. List coding and trial enumeration may use further fixed exponentiations. EQ 1.2 does not claim the same five-exponential bound for the size of these codes.

## From the two equations to the separator

For either short equation put $Y=1+|A'|+|B'|\le X$. This includes $y^2=x^3-x$ even when $X=2$. In the duplication matrix each coefficient has modulus at most $M=8Y^2$. The maximum coefficient sum in a row of the adjugate is bounded by $8\cdot7!M^7$. This same value bounds the quartic coefficient sums. The determinant is nonzero by the duplication identity, and the Bézout determinant for $F,F'$ is nonzero by nonsingularity. Thus in CE 203–230 one can take
\[
 |d_E|\le8!M^8<2^{40}X^{16},\qquad B_0=8!M^7<2^{37}X^{14},
 \qquad B_1=|d_E| B_0<2^{77}X^{30}.
\]
The five by five Sylvester system needs at most $5!(3Y)^4$ in its two combined coefficient sums. The remaining variable terms beside the three displayed terms total at most $(96\cdot31+96+5!\cdot3^4)X^4<2^{16}X^4$. Doubling the sum still fits below $2^{90}X^{30}$. The two fixed terms $2(2^{20}+2^{2^{23}})$ together with this bound fit below $D_*$. This is the estimate used at EQ 5258–5292. Here $B_1$ denotes the local clearing constant, unrelated to the point count above.

For the rest of this calculation $C$ denotes the separator constant, not the duplication coefficient. In CE 215–224,
\[
 Z=D^{10000},\qquad J_{\rm row}=D^{1000000},\qquad
 C=D^{1100000},\qquad C_E=D^{1200000}.
\]
The four section allowances and $Q_{\rm bad}$ are $D^4$. At CE 713–724 take $s=2^{60}C^2\le D^{2200003}$. The numerator bound $C_A=4s+8001$ dominates the Gaussian square $2s\log 2$ with the additive margin. Since $\lceil\log_2 C\rceil\le C\le s$, $m_1\le D^{2200004}$, also $C_A\le D^{2200004}$. Consequently for $r<J_0\le D$,
\[
 u=10^6+m_1+r+D+C_E+C_A,\qquad
 11u<D^{3000000}.
\]
Each estimate here only uses $D\ge 2^{20}$ and the definitions. In particular no precision distinguishing Taylor coefficients enters $u$.

### Keeping the height at five exponentials

Use the prescribed bounded prime searches of CE 689–704 and 784–802. For $M=2^b$, $b\ge4$, any prime power exactly dividing $\binom{M^2}{M^2/2}$ is at most $M^2$ by the factorial floor formula. If no prime divisor exceeded $M$ then the binomial would be at most $2^{2b M}$, whereas it is at least $2^{M^2}/(M^2+1)$ and $M^2>2bM+2b+1$. The first application with the least such power above or equal to $Q_{\rm bad}$ gives $Q_{\rm bad}<p'\le4Q_{\rm bad}^2$. The second uses $M=2^P$, with $P=2^L$ already prescribed and $400\mid L$. It gives $P<\log_2 p\le 2P<2^{400}P$, hence the largest admissible multiple in XIII 184.1 is exactly $L$. The separate factorial recipe of CE 804–821 is unnecessary for this bound.

Write $f=2^u$, $G_*=2^{f^8}$. CE 713–790 and 969–1003 are checked by the following estimates. Each fixed decimal factor used below is smaller than $f$, with $u\ge10^6$.
* Since $f_0\le f$, $\ell_0=f_0^3\le f^3$ and $m_0=(2\ell_0)!\le2^{4f^6}\le G_*$. The pole bound is at most $f^7$. The other two factors in $r_0$ are at most $2f^3$ and $3f$, giving $r_0\le f^{13}$ even after rounding. Thus $W\le f^{14}$, $w_0\le f^{15}$ and $\beta_0^{-1}=8w_0 f_0^2/\eta_0\le f^{18}$.
* In $L_{\mathcal A}$ the powers besides $m_0^2$ are at most $f^{6+15+2}$ before fixed factors, so $L_{\mathcal A}\le f^{24}G_*^2$. In $F_D$ this gives $F_D\le f^{28}G_*^4$. The square $10^4(1+C_0+C_E)^2$ is at most $f$ since $C_0=10C_{\rm s}\le10D$ and $u\ge 10^6+D+C_E$. This gives $R_0\le f^3$. The largest possible powers in $Z_0^+$ arise from $w_0m_0^2$ and $WR_0$, at most $f^{15}G_*^2$ and $f^{17}$ respectively. The prime allowance $4D^8$ also fits, so $Z_0^+\le f^{20}G_*^2$.
* The product in $L_0$ has power at most $28+20+18=66$ of $f$ and power six of $G_*$. The fixed factors, the additive terms and the ceiling to a multiple of $400$ fit in $L\le f^{70}G_*^6$. Taking a binary logarithm gives $70u+6f^8\le f^9$, whence $L\le T_2(9u)$.
* Now $d=P^{100}=2^{100L}\le T_3(10u)$, since $100T_2(9u)\le T_2(10u)$. Also $L\ge m_0$ by $F_D$ and the lower bound on $L_0$. Therefore $\log_2 B_c=2+\log_2 m_0+L+d\le2d$ and $1+2B_c^2+\kappa_E\le2^{8d}$. Finally $8d\le T_3(11u)$, so $H^+=2^{1+2B_c^2+\kappa_E}\le T_5(11u)<T_5(D^{3000000})\le H_*$. The same estimate includes the signed center codes in the claimed range.

This argument uses monotonicity only for the final bounding expressions. It needs no monotone choice of primes as the equation varies.


## Constants before the prime

### Scalar allowance, retained chart and the two refunds

CE 3519–3557 and 3568–4054 fix $K_{\rm s}=2^{2^{18}}$ for the operation bounds. In CE 3638–3673 the five parallel counts total $416<1024$, and $65536^{1024}=2^{16384}$. With this last exponent denoted by $D_{\rm bit}$, $2^{22}D_{\rm bit}<K_{\rm s}$, also after the indicated factorial estimate by $2^{2D_{\rm bit}+1}(2D_{\rm bit})!$ inside a logarithm. In the tree charge the geometric ratio $.99$ gives $\sum1/l\le100$ and $2\sum1/\sqrt l<400$. Thus neither order nor lane count occurs in $K_{\rm s}$. The translated-marker coefficient $2^{64}$ and the local width coefficient $K_{\rm s}^2$ permit $K_{\rm s}^4$ in the width comparison and $K_{\rm s}^{18}$ in case II. At $g\ge K_{\rm s}^2$ the entropy sum has multiplier $K_{\rm s}^{12}(1+g)e^{-10g}\le e^{-9g}$.

For the slopes in CE 4056–4210, telescoping at $s2^{-j}$ uses $\sum 2^{-j}=2$ and $\sum j2^{-j}=2$, giving $K_{\rm s}^7s\log(2/s)$. The induction at lower order only needs that its fixed coefficient times $S\log(2/S)$ tends to zero. For $t>(\exp(K_{\rm s}^2)/\lambda)^{20}$ take $z=\log t$. The inequality $576K_{\rm s}^{18}z^2\le \exp(z/5)$ holds already at $20K_{\rm s}^2$ and the quotient of right over left increases. It gives $\Delta\le t^{-6/5}+o(1)$ in case II. Iterating $t\mapsto t^{4/5}$ costs at most $5\log t$ in the sum of logs and $2(\lambda/\exp(K_{\rm s}^2))^4$ in the sum of inverse fifth powers before entering the first range. Hence the $K_{\rm s}^9$ bound there allows $t=K_{\rm s}^{32}\epsilon^{-2}$ and $F(t)/t\le2K_{\rm s}^{-7}\epsilon$. Dividing by $1-e^{-\lambda}\ge\lambda/2$ and including basis rounding gives the stated $K_{\rm s}^{12}$ price coefficient.

At CE 4214–4335 the root residual costs $K_{\rm s}^{13}H_s$. The direction probability is at most $32\eta$, and averaging over at least $\eta/(4w)$ disjoint angles costs at most $128wK_{\rm s}^{13}H_s$. The target mass is at least $w/3$ and the ratio of frequency multipliers at most three, giving $1152K_{\rm s}^{13}H_s$. The fixed-field terms and $\log n$ contribute vanishing normalized error, and the width and discriminant multipliers have relative error tending to zero at fixed data. These fit in $K_{\rm s}^{16}$ on the original list. The factor $3/(8J')$ disappears after the fixed-pattern limits. In particular the coefficient of width tends to one.

The order of refunds is essential at CE 4350–4417 and EQ 6749–6855. Retain every prime of the top-field discriminant, all its prolongations, and an unramified test, then use a separate terminal prime. The first subtraction from $n_B(W'+hR_F/2+K_{\rm s}^{16}h\log(2/\ell))$ is $n_B(W'-y)$ per color. On the group above one lower-field color the second subtraction is at least $\#A\, n_B h(R_F-R_{F_0})/2$ before division by $\#A$. The rational aggregate has $R_{F_0}=0$. The scalar cap follows by the tail supremum with $C_{\rm s}=K_{\rm s}^{32}=2^{2^{23}}$. On a shorter prefix use its own thickness and the old ambient width $M=h\ell$, yielding at most $2v(h\ell+2C_{\rm s}h/\ell)\le10C_{\rm s}vh/\ell$. Omitting a discriminant test or dividing by the mass of a later selected cell would invalidate this calculation. EQ 6877–6922 applies the bound before those selections.

### Ordinary coordinates and grid

CE 342–477 uses $\chi(P+\delta(u),P)\le D^{410}|u|$ for $|u|\le D^{-101}$, by extracting the two coordinate series at radius $D^{-100}$ with numerator bound $D^{305}$. For $z=\chi(P,Q)\le D^{-1100}$, $|u(P-Q)|\le D^{420}z$ fits this radius. In the small-ordinate case, $|G(X)F(X)|\le2D^{61-400}$ and $|H_1(X)|\le2D^{121}$ leave $|F'(X)|\ge D^{-125}$ in the Bézout identity. The two slope tests then both give at least $D^{-410}/z$. This also covers the tangent. For IV 15342–15454 take $a=D^{-40}$, $c=a/4$, $B=2D^{3200}$. The step $D^{-3000}$ on the bounded abscissa box makes the ordinate change at most $D^{-1439}$ by $|F'|\le D^{122}$. It gives fewer than $D^{3100}$ terms per lift. With $M=\lceil16B/c\rceil+1\le D^{3260}$ the determinant gap $c^2/(8M)\ge D^{-3400}$ gives inverse norm $\le D^{6700}$. Its product with $2D^{420}$ is below $Z$.

In CE 479–620 the vertical Taylor radius $Z^{-50}3^{-k}$ gives $k\log3\le\log(N/i)$. Above level $k$ at most $2i$ copies in the replacement suffice. The cost
\[
 4i\log(2D)+10\log(2N)+i(50\log Z+k\log 3)
\]
fits $Z^3i\log(eN/i)$ for $1\le i\le N$, since $i\log(eN/i)\ge1+\log N$. For the ordinary jet radius $Z^{-10}k/n$ the two additional errors are at most $nD^{30} Z^{-10}k/n\le k$ and $n(Z^{-10}k/n)^2/6\le k$. The saving in the exponent is $n\operatorname{dist}^2/(48Z^4)$ after assigning to the nearest label. At width $A'/2$ and distance $100Z^2/\sqrt{A'}$ this is at least $10000/96>5$ in normalized units. The logarithm absorption uses $2d'A'/a>20$ in XII 6352–6405. Thus $J_{\rm row}=Z^{100}$ and $B_E=100Z^2$ have ample slack. The leading field and congruence errors vanish at each fixed list, before that list varies.

CE 622–685 and EQ 6924–7044 use $C_2=2(1+C_{\rm s}+J_{\rm row})$, $C_1=100(1+D)(1+C_2)$ and $C_0=10C_{\rm s}$. A single division field for a grid on one curve has degree at most $k^4$ and $R_{F_0}\le(4+2D)\log k$, independent of the number of axes. With $z=\log k\ge1/2$, $d_i=a_i/k^2$ and $\bar\nu\le2v$, the two coefficients to cover are $4+2(8+2D)C_2$ and $8C_2$, both below $C_1$. Sum the price bounds with the actual rank fractions. On the graded constraints use stability of the annihilators and equality of the whole degree at twist zero. Only the whole-degree comparison would be insufficient. Thus $1024(1+C_0+C_1)\le C_E$. The further $14000(1+C_0+C_E)+1$ of XIII 14442–14555 fits $C_*=10^4(1+C_0+C_E)^2$. It is not an inequality asking $C_E$ to dominate a multiple of itself.

For the fixed sections the weighted clearing bound is at most $2\log B_1+2$. For the uniform relation columns the normalized cost per unit depth is bounded by $\log U_E+\tfrac12\log B_1$ up to a vanishing basis error by EQ 7079–7108. This is a supremum bound before integral row substitution. The inverse onto the kernel comes from the exact pencil. The common $D^4$ exceeds these coefficients and the fixed prime exclusions. Exclusions attached to the candidate field occur after the initial choices.


## Passage from the first prime to a frame

The symbol $m_0$ denotes different integers in the displacement and detector. XII 12959–12970 takes the displacement order $2^s$. XII 1900, 1957–1976, 2017–2051 instead takes $\ell_0=\lceil f_0/h_0\rceil=f_0^3$, $m_0=(2\ell_0)!$. The two pole degrees on the curve are $2i^2$ and $3i^2$. For unsigned distinct abscissas the difference is nonzero by degree and has poles of degree at most $4\ell_0^2$. Inverting gives the same bound on pole degree. This proves the per-generator bound $4\ell_0^2+3$, sufficient for the pointwise order bound used there. XII 16143–16208 gives $B_J=3+2C_E h_0$. At XII 13219–13238 the requirements are $L\ge\max(4000000,m_1)$ and $20\mid L$, satisfied by CE 774–790. The numerator $2\sqrt{2s\log 2}+8000$ is at most $4s+8001$ by $s\ge1$ and $\log 2<1$.

For XIII 3166–3268, let $Z_0$ be the sum in XIII 3175. It is at most $Z_0^+$ by $b_*^{-1}=32$ and the prime interval. Then $L\ge WR_0$, $T=P^{3/10}\ge L$, $R=T/W\ge R_0$ and $P^2\ge400rR$ using $R\le P$. Also $p'\le L$ implies $\log p'\le P/100$. The bound $10^{20}L^{10}\le2^{L/2}$ follows on squaring at $10000$ and using the successive ratios. It absorbs the two logarithms bounded by $10^7L$ and $N_1P(TL)/b_*\le P^2$ with $N_1\le L$ by XII 1383. With $d=P^{100}$, $M'_0=P^{40000}$, $A_0=P^{4000000}$ and $D'=P^{4000500}$ the ratio $dA_0/(D')^2$ is $P^{-4000900}$. The other signed-lift term $dP^2/M'_0$ is $P^{-39898}$. The two detector contributions satisfy
\[
 E_{\rm lift}\le 1000(C_E+1+C_A+b_*^{-1})/L,\qquad
 e_D+3/T\le1004(F_D+1)Z_0/L\le \sigma\beta_0/16 ,
\]
the last inequality by $1004\cdot16<10^6$. The number of copies denoted $J_0$ in XIII 3187 is $2^{8(d+2)}\ge T$, unrelated to the analytic index bound. Its factor in the demanded entry accuracy forces both the $1/32$ Gram error and the copy norm bound. A highest nonzero signed binary digit has larger weight than the sum of all preceding weights. This gives $P\le |c_i|<B_c/2$ without a probability-of-success factor.

The lower bound $R_0$ in CE includes $10^{123}(1+C_*)$, $10^{130}D^4$ and $(1+C_O+C_{\rm rel})/\beta$. They give $10^{-13}R\ge10^{110}(1+C_*)$, $C_\Delta\le 10^{-130}R$ and $C_O+C_{\rm rel}\le\beta R$. The length $10^{-12000}$ is allowed after the first scale by XIV 16889–16907 and 23236–23277. The extra exclusions, comparison polynomial, support field and list of rational candidates then enter the later width and accuracy choices. At EQ 7157–7183 the tolerance $Tb_*c_{\min}/(100P^2)$ is requested on each positive-weight node when its weights are available. The ratio of its largest to smallest weights does not multiply the scale. The lower comparison stops at rational supports, before any displacement of a supplied shorter tuple. This distinction removes the apparent dependence on an old tuple allowed by XIV 9024–9045. EQ 7185–7272 and 23438–23478 place the analytic gap and the repeated-entry accuracies at the later comparisons. The activation uses the actual numerical occurrences twice on one joint list.

### Which constants of EQ 27 can be fixed late

EQ 27090–27150 first bounds the excess of the cut price over degree by the lower put of the source and the upper call of the target plus the two graph losses. The requirement is exactness on generic spaces with the displayed graph losses. Small rank defect alone would leave a gap. EQ 27192–27251 instead bounds both errors by a common price sum minus the graph degree and then uses strictness of the limiting map. Restricting the earlier columns at EQ 27304–27366 therefore uses the old successful minor and the old bounded trace price. The auxiliary bound $k(K'_0+1)(\sum |t_i||z_i|)^2$ acts at a fixed finite list. It multiplies the price accuracy, with no change to $R_0$.

On EQ 27456–27499 the pure horizontal list precedes the choice of the translating argument. The extra replacement errors are paid at the fixed positive mass of that placement. For the row approximation of EQ 27576–27596 and 27683–27713, write $d_{\rm v}=4r$ for the initial real dimension, separate from the number $P^{100}$ of digit positions. Projecting off $k<r$ central directions removes at most $4k$ dimensions. Thus the sum of squared residuals is at least $(d_{\rm v}-4k)\lambda$ among $4d_{\rm v}$ candidates, giving one at least $\lambda/d_{\rm v}$. A factor two in squared volume changes the bound on the dual coordinates to $\sqrt{2d_{\rm v}/\lambda}$. This fits $K_0=1+\lceil2d_{\rm v}/\lambda\rceil$. With $L_0=rK_0$ and grid denominator $M_m$, the row error is at most $r/M_m$ in coefficient sum. The difference of two bilinear evaluations costs at most
\[
 \frac{2B_1^2 S_0^2 L_0r}{M_m}(1+\|w\|_1)^2 .
\]
The coefficient norms of the projection expansions sum to one per projection. The $B_1,S_0,L_0$ in this estimate are local orbit and compact-band bounds. They place no lower bound on the separator's $L_0$.

For EQ 27733–27798, after exchanging the two copies on a negative coefficient, the dominating form minus the signed form equals $(x-(1+t)y)^2/t$ termwise. The containing multiplicity is at most $2^{\#\{l\}}$ independently of $t$, on a fixed word. Taking $t$ small before increasing $m$ pays this multiplicity. The degree error at the signed kernel is the row error just computed times $2r_y$. Only the two split tails remain at fixed strike. In EQ 27845–27971 an additional power $b'$ in a fixed expression needs only the earlier power $k(1+b')$. In the trimming estimate one discarded factor contributes its discarded absolute moment times the other ranks, and the other moments times its discarded rank. Hence these terms vanish on the fixed product by the stated moment and rank hypotheses.

At EQ 28266–28328, a strict price violation for a numbered argument at a growing strike produces a numerical selector. The fixed-price limits and monotonicity would then force every fixed price to exceed the limiting formula by a common positive amount. A strict lower violation is witnessed by an index and an integer strike on the numerical presentation at that index. For a fixed list of possibly nonstandard length the bounded-existence and bounded-intersection rules of II 173–227 apply to these arithmetic tests. For a list whose length changes with an outer index one first retains the successful prefix. This distinction prevents a claim of simultaneous convergence on an unnumbered family. The rank in the correction on return to the full preimage is the actual rank. None of these strikes, coefficient denominators, reciprocal event masses or prefix lengths enters $D$ or $L$.


## From the returned packet to the binary pivot

For the single joint placement EQ 4576, 4668–4672, 4870–5020, 7274–7331 and 25470–25572 give a width $N<m_i\le2N$ for each axis and a positive-rank cut $B_i$. Its price is the one on the original width. The ordinary marker is a separate occurrence of the same point. The total product has degree per rank at least $-(\beta R+C_O)m_i$, and the two exceptional ranks are each bounded by $\zeta$ times the whole rank. The argument needs this estimate on the product, without a lower bound for degree on the packet intersection.

Put $h=d_0+2$, $k=\lfloor\sqrt{N/(16h)}\rfloor$ and $e=hk^2$. Since $N\ge64h$, the floor preserves at least two thirds of its argument. Thus $N/36\le e\le N/16$. Minimize the quadratic
\[
 m_i(Z_1-A)^2+m_i(Z_2-T)^2+je(Z_1-Z_2)^2
\]
in the sum and difference. Its residual coefficient on $(A-T)^2$ is $jm_i e/(m_i+2je)$. The least marker eigenvalue at $j=-3$ is at least $5m_i/8$ and the two half-widths retain margin $m_i/2-2e-1/8>0$. Consequently the three upper slopes in units $e\|A-T\|_g^2$ for the middle, first and last pieces are bounded by $-8/9,0,24/5$. The lift on the rectangle uses the nilpotence of the ideal with exponents $d_0K,K$ and the unit companion entry. The common twist of the last two pieces costs at most $C_{\rm rel}h$ per rank on their union. For $\zeta=1/(256r)$ the worst coefficient is
\[
 (8/9)(1-2\zeta)-(24/5)\zeta\ge1243/1440>64/75 .
\]
The other side is at most $C_{\rm rel}h+(\beta R+C_O)m_i\le 4\beta RN$. Hence $\|A-T\|_g^2\le(675/4)\beta R<169\beta R$. Positivity and the horizontal entry error $1/32$ give $13\sqrt{\beta R}+1/\sqrt{32}\le14\sqrt{\beta R}$ per unit of the coefficient one-norm. With $P^2\ge400rR$, either this coefficient or the weaker $33$ of LW 6580–6629 gives relative error at most $(33/20)\sqrt\beta<1/16$.

Write $\lambda=\log 2$, $B$ for the canonical Gram matrix and $\mathcal C=\operatorname{diag}(c_i)$. ML 1013–1075 gives
\[
 |\lambda b(Q)-2\widehat h(Q)|\le\kappa_E/3,\quad
 |q_l(Q)-2(a_l/\lambda)\widehat h(Q)|\le\kappa_E4^{-l}/3 .
\]
Indeed the binary duplication defect is at most $\kappa_E$ by ML 308–367, and the discrepancies in the rescaled binary sequence sum as $\sum_{j\ge l}4^{-j-1}=4^{-l}/3$. Multiplying by the same fixed $a_l$ before taking the other index to infinity gives the second bound. This fixed factor avoids a height-dependent loss. Since $\widehat h(P_i)\le(17/16)^2 c_i^2<B_c^2/2$ and $\lambda>1/2$, $b(P_i)<2B_c^2+\kappa_E$ and $H(P_i)<H^+$. The entry error of $\lambda M-8B$ is at most $2\kappa_E/3$ by polarization. Hence
\[
 \lambda M\succeq \big(8(15/16)^2P^2-2r\kappa_E/3\big)I
             \succ16J_0\kappa_E I .
\]
Here $R\ge10^{130}D^4$ and $r,J_0,\kappa_E\le D$. This gives the strict pivot and all prefixes. Conversely at level zero $G_0=M/8$. ML 1041–1075 gives $v^\mathsf T Mv\le 8(1+\|v\|_1^2)\kappa_E\le 8J_0\kappa_E\|v\|_2^2$ for any nonzero integral relation at a tested length. Multiplying a torsion combination by its order reduces to this case.

As a check on EQ 7401–7436, $a_1=2/3$ and $q_1(Q)=b([2]Q)/6$, so $G_1/2=M'/48$. The conjugated entry errors give quadratic error at most $r\kappa_E4^{-l}/(12P^2)<1/100$ at every $l\ge1$. Using $8/9\le a_l/\lambda\le1$ gives lower factor $617/800>3/4$ and upper factor $7289/6400<5/4$. Thus $36\mathcal C^2\prec M'\prec60\mathcal C^2$. The duplicate defect gives $|M'_{ij}-4M_{ij}|\le2\kappa_E$ and $16b(P_i)<15B_c^2+5\kappa_E$. This yields the smaller cutoff $2^{1+B_c^2+\kappa_E}$ for this test as well as the original pivot. The stronger cutoff is optional.

