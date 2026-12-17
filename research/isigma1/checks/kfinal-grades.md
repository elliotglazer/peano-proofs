# Words, chart bounds and the graded dimension comparison

This note reviews the passage from the two-letter systems to the dimension estimate in *Specialization of the measurements* and *A dimension bound on a separated sheet*. Its main question is which quantities have to be small **before** choosing the height scale. Three quantities can be arbitrarily large in this argument. They are the degree in the polynomial obstruction to the product formula, the degree of the final marking field, and the number of copies in the exterior-algebra construction. Each requires a different justification.

The inputs to this review are the product formula and lifting lemmas in *Fields with sampled embeddings*, the frame and filtered image estimates for the measurements, the scalar grid and transport estimates, and the word, path and array constructions. The calculations below check their use in the dimension argument. They are conditional on those inputs, including the existence of a common sampled comparison for the prescribed finite tests.

## Scales and finite tests

Write $F_1(x)=2^x$ and $F_{j+1}(x)=F_j^{[x]}(1)$, where brackets denote iteration. In the argument for the $F_5$ bound the small cut is

$$
 I=I_4(X)=\bigcup_{j\ {\rm standard}}[0,F_4^{[j]}(X)],
 \qquad \log k>I .
$$

An error $o_I(1)$ is smaller in absolute value than $1/v$ for every positive $v\in I$. A subpower factor is at most $k^{1/v}$ for every such $v$. The latter estimates survive fixed products and powers with exponents in $I$. A product of a subpower number of subpower factors requires a separate bound. In particular one must sum logarithmic heights in a common field.

For a list of length in $I$, fix the desired final precision, pull the required precisions back through the list and use the resulting joint finite tests. Induction applies to the internal numerical bounds. Induction on the external property of having negligible error would leave a gap. The auxiliary cuts for limiting prices, metric constructions, heat evolution and replicas are chosen **above** $k$ with primitive recursive closure. Their closure properties give no additional closure of $I$ below $\log k$.

## Two letters, orders and chart costs

The finite jet test in *Two letters and finite requests* uses a regular system $D(s)Y'=A(s)Y$ with $D(0)\ne0$. For rank $a$ and the degree bound $e$ there, the coefficients through $8(a+1)^3(e+1)$ suffice. One follows the span of the differentiated rows over the rational function field. At its first stabilization the derivative rule keeps the span invariant. Clearing powers of $D$ bounds the degree of a nonzero maximal minor. The order of that minor bounds the loss in passing from the row span to Taylor coefficients via the Wronskian. At a Laurent graph choose a maximal minor of least order before reducing. Cramer's rule makes the corresponding graph entries regular, so reduction and the prescribed projection recover the limiting flag.

Keep a formal numerator and denominator over the actual coefficient field until after substitution. For instance at $Y=\sqrt2$ the denominator $Y+\sqrt2$ is a unit, whereas its coefficient-field norm $Y^2-2$ vanishes. Taking the norm first would introduce an invalid chart exclusion. For the fixed charts the logarithmic height bound has the form $O_I(1+\operatorname{ht}(\text{input}))$.

In the path calculation the finite-place radius at a vertex $c$ is

$$
 |4|_v^i \rho_v,\qquad
 \rho_v=\min(1,|c|_v,|c-p|_v)
$$

for a cover group of order $2^i$. The archimedean radius is $\rho_v/2$. The resulting mean slope costs at most $2\operatorname{ht}(c)+\operatorname{ht}(c-p)+i\log4+\log2$. The prescribed widths, including Smith allowances, give $i=O_I(\log k)$. Larger coefficients of an individual cover may enter additive offsets fixed before amplification. A coefficient multiplying the amplification parameter would require a slope bound of its own.

## A polynomial obstruction of arbitrary degree

Let $t$ consist of the $r$ separated coordinates, $H_1=\lfloor k^\gamma\rfloor$ and $H_1^c\le k^{1/100}$. The separation input is $|P(t)|\ge e^{-2H_1^c}$ for integral nonzero $P$ of degree and logarithmic coefficient maximum at most $H_1$. Put

$$
 U_*=2k\log k,\quad \xi=\frac{\gamma}{100\cdot32^{r+1}},
 \quad\epsilon=\xi/16,\quad\lambda=\epsilon/100 .
$$

For $L(R)$ equal to the log coefficient maximum minus the log supremum on the polydisk of radius $e^{-U_*}$, the obstruction excludes

$$
 \deg R\le m,\qquad \log C(R)\le m k^\xi,\qquad
 L(R)\ge m k^{1-\xi}
$$

for every positive $m$. The order of the quantifiers matters. Fix a proposed counterexample of arbitrary budget $m_0$. At depth $j$ use $v=16^j\xi$. The factor estimate gives an irreducible factor of degree $m'$ with $L/m'\ge k^{1-2v}$ and $\log C/m'\le k^{4v}$. The small-degree case violates separation. Otherwise translate a variable of degree at least $m'/r$ to the disk center and take the resultant with the derivative. The first $q_0=\lfloor L/(8rU_*)\rfloor$ output rows of the Sylvester matrix have log entries at most $-L/2$. The favorable term $q_0L\ge(m')^2 k^{1-5v}$ dominates the losses $2(m')^2k^{1/500}+2m'\log(2m')$ uniformly even for unbounded $m'$. Here $\log(2m')/m'\le 2$. The next budget is $2(m')^2$ with exponent $16v$.

Thus the preassigned table $M_0=m_0$, $M_{j+1}=2M_j^2$ and coefficient moduli bounded by $2^{2M_jk}$ suffices for all $j\le r$. The terminal obstruction in zero variables would have $L>0$ for a constant. This finite descent supplies the obstruction needed at $A_0=k^{\xi/2}$ and $A_1=k^{1-\xi/2}$ without a degree cutoff in terms of $k$.

## Packets and common markings

Let $s$ be the number of independent endpoint functions, $h=s+1$, and suppose $r<h$. Set

$$
 C_0=16,\quad A=\lceil 8C_0/\lambda\rceil+10,\quad
 d=A^{D+1}+1,\quad m=Ad,\quad q_*=\binom{d+h}{h},
 \quad\tau_0=\lambda/(10q_*^2),\quad w=\lfloor\tau_0\log_2 k\rfloor .
$$

For the component $V$ over $E$ put $F=E(V)$. Adjoin the primitive root and endpoint roots at width $w$ to obtain $F'$ of relative degree $b_0\le2^{wh}\le k^\lambda$. At positive $r$ the cutoff integral $\rho_0$ and the simple sheet give packet mass at least

$$
 \delta=\frac{\rho_0}{8b_0[E:\mathbb Q]\deg(V/T)} .
$$

The factor eight allows the conjugate disk and compact restrictions. At $r=0$ use $\delta=1/(b_0[E:\mathbb Q])$. The moment bound and the local root estimate for the separate equations give

$$
 L_0=\operatorname{ht}(p_0)+k^\lambda\le\delta k^{1-20\lambda}
$$

for the generic coordinates $p_0$. When the chart and higher marking field is fixed, retain **all** prolongations of each lower packet. This preserves old masses and normalized heights. Choosing one prolongation could divide the mass by an uncontrolled field degree. Construct prices and the geometric functional directly on the final common field. The argument needs no identification of prices computed on different fields.

At full width $w_1\ge w$, write $r_j=\exp((L_j+\theta t_j)/2^{w_1})$, $\zeta=\exp(\theta u/2^{w_1})$, $\theta=2\pi i$. A relation $\prod x_j^{a_j}=1$ gives $\prod r_j^{a_j}=\zeta^b$ and therefore

$$
 \sum_j a_j t_j-ub\equiv-\sum_j a_jL_j/\theta\pmod {2^{w_1}} .
$$

The bounded-angle correction on the right controls the analytic line even with large full-width shifts. Coincident endpoints use the same root mark while retaining the required path indices.

## Distinct charges and repeated copies

Write each equation as a signed binary sum of monomials. On the subset basis of $N=2^{b_{\rm mon}}$ copies the diagonal $D_*$ records subset products. Creations $L_\nu$ and signed contractions $C_\nu$ satisfy

$$
 C_\nu D_*L_\nu D_*^{-1}+D_*L_\nu D_*^{-1}C_\nu=R_\nu 1_N .
$$

Distinct indices cancel by anticommutation. If $z_0$ bounds absolute exponents, at most $(2z_0+1)^{D+1}$ distinct tuples occur. Their combined height and width charge fits $\delta k^{1-8\lambda}/2$. Removing observations deeper than $k^{1-4\lambda}$ then costs a relative $O_I(k^{-4\lambda})$. This uses a common observation for repeated occurrences.

After the center change, test the rational minors of the ambient system and its restriction to $Q=0$ on one copy. Their total height is at most $k^{o_I(1)}L_0$. The relative packet loss from the absolute log test at $k^{1-4\lambda}$ is bounded by

$$
 \frac{2 k^{o_I(1)} L_0}{\delta k^{1-4\lambda}}
 \le k^{-16\lambda+o_I(1)} .
$$

For residuals $w'=(1-L)x-Bf$, the block matrix has $L^2=0$, giving $x=(1+L)(w'+Bf)$. Substitution reduces both restricted right-inverse problems to orthogonal sums of the one-copy problem. Their norms take maxima. This avoids a determinant estimate in dimension proportional to $N$ and gives active log bounds $k^{1-3\lambda}$, within the allowance $\beta\ge1-7\lambda/4$.

The specialization compares the **prescribed image tests**. A covolume formula for an arbitrary output would require additional frame control. For example the columns $(1,0)$ and $(1,2^k)$ agree modulo all $2^j$ with $j\le k$, although their Euclidean lengths have different orders of magnitude.

## The joint loss over the grades

Use the action $\rho(g)Q(X)=Q(Xg)$ and the packet convention $\mathrm{ev}_b\circ g_i$. If $e_*$ evaluates at the identity and $e_i=e_*\rho(g_i)$, the transported row on a grade of width at most $w$ is $e_i\rho(g_i)^{-1}=e_*$. In changed bases it is

$$
 e_i\rho(B_s)\rho(B_t^{-1}g_iB_s)^{-1}=e_*\rho(B_t).
$$

Only these short grades require the row identity. The relation lines and integral graphs reduce on the full band by split changes of lattice.

The interpolation minor has dyadic order bounded by $v_*=o_I(\log k)$. On a grade of width $j$ the Smith exponents $a_l$ contribute $\sum_l\min(j,a_l)\le v_*$ to the logarithm to base two of the joint kernel order. After the two real copies and division by $N\log k$ the loss is at most $2v_*\log 2/\log k$ per grade. The determinant already charges all $q_*$ rows. There are at most $G=1+\lceil 10(B_0+1)/\tau_0\rceil$ grades.

The source lower bound is $2B_0q_*-4C_0dq_*+2\lambda h_F+o_I(1)$. The graded image inequality bounds each destination sum by its full scalar image size, at most $2B_0+4C_0d+o_I(1)$. Cancellation gives

$$
 2\lambda h_F\le8C_0dq_*+o_I(1),
 \qquad h_F/q_*\ge Ad-A^h\ge(A-1)d ,
$$

which contradict the choice of $A$. Thus $r\ge h$.

For the separate argument at standard dimension and infinite height, $Z=2H$ need not be subpower. The explicit replacements with $\alpha=T^{-4}$ give $2^{v_*}\le k^\alpha$, $L_0\le\delta k^{1-99\lambda}$ and one-copy height multiplier at most $k^\alpha$. The preceding packet estimate becomes $2k^{\alpha-95\lambda}$. The total joint loss is at most $2G\alpha<1$, still below the deficit. The scalar arrow also requires the direct weighted norm estimate $k^{-C_0d}k^{2d}k^{2d}<1$. This restricted step leaves the ordinary exceptional instances for a prescribed numerical constant. Their independent evaluation and a numerical threshold for the exceptions remain open checks.

## Growth and further checks

The manuscript's $F_5(K_4(D+1))$ argument uses fixed iterates of $F_2$ per prepared vertex, fixed iterates of $F_3$ for a fixed-dimension list and fixed iterates of $F_4$ for the dimension descent. Here $K_4$ is a standard constant. The list bound must be fixed before traversal. For example $F_j^{[2h(m+2)]}(u)\le F_{j+1}^{[2]}(u)$ when $u$ is sufficiently large and dominates $h,m$. The uniform scalar and transport estimates are numerical recurrences on these lists.

Two possible refinements have different verification requirements.

* The proposed $I_3$ argument for an $F_4$ bound uses elementary estimates per vertex for the formal Taylor, pivot and lattice operations. The fixed-dimension and descent counts must use these estimates throughout, including the exceptional charts.
* A further $I_2$ argument for an $F_3$ bound requires elementary control of the **whole expanded request tree**. A saving for the scalar grid is available by charging a fixed number $2^{60}(P+1)^{10}$ of exponential steps per comparison with geometric parameter $P$ fixed throughout the list. Even $\exp_2^{[6]}(x)$ comparisons with $P\le x$, where $\exp_2(t)=2^t$, then fit $F_2^{[2]}(x)$ for sufficiently large $x$. This saves a level only if the other tree, projection, lattice and chart costs fit the same accounting.

Two additional checks support the latter proposal. First, for $n$ atomic polynomial tests of degrees at most $d\ge1$ in $r$ variables, order the products over subsets of indices by decreasing cardinality and greedily retain a rationally independent list. Every realizable support of nonzero entries is retained, since its product is nonzero at the realizing tuple and all preceding products vanish there. At most $(nd+1)^r$ products survive. For one support with inequation product $G$, failure in one eliminated variable is equivalent to membership of $G^d$ in the ideal of its equations. The univariate gcd has degree at most $d$ unless every equation vanishes, in which case membership means $G=0$. Successive Bézout identities and the final quotient use multipliers of degree at most $nd+nd^2$. In the resulting column rank tests retain a rational basis of the minors of each size as polynomials in the parameters. This preserves simultaneous vanishing. For starting size $h_0\ge\max(8,r)$ the projected size bound $h_0^{100(r+1)}$ can therefore be iterated through $r$ variables with the same original $r$. Only this compressed formula passes to the next elimination.

Second, formal pivot branches can be recorded throughout an expanded diagram in the original transport symbols, testing all orders together before reducing a whole loss graph. The final projection, intersection and sum then use only the chart field. Lattice choices can likewise be made on pairs $B\subseteq A$ in the original rational ambient space using $(A\cap\mathbb Z^n)/(B\cap\mathbb Z^n)$. The tensor rule follows from bases adapted to the two nested saturated lattices in each factor. This avoids feeding the output of repeated Smith reductions into the next integer basis search. Both savings depend on the order of operations in the word construction.

These are separate sharpening proposals. A complete check must propagate the improved bounds through the common precision choices and every enlargement of the lists, including the preparation of the charts used by all packets. The grade calculation alone gives no reduction of the growth level.
