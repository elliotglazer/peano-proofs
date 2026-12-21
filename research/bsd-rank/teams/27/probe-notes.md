# Keeping the chosen probes on one arithmetic presentation

The articles probe (`teams/27/probe.tex`), spectators (`teams/27/spectators.tex`) and orientation (`teams/27/orientation.tex`) study the step after the common two-column comparison (`teams/27/frames.tex`). The equations in this note use the conventions of those articles. The application is conditional on a simultaneous old family and spare positions. The [joint audit](joint-audit.md) records what is needed upstream and downstream.

## Scales before selecting rows

A useful way to compare b22:frame (`teams/22/proof.tex`), b21:cal (`teams/21/proof.tex`) and b24:criterion (`teams/24/proof.tex`) is to fix the scale constant before asking for the small errors. Choose $C\ge1$ bounding $r,\alpha,\alpha^{-1}$ and the indicated $L^2$ norms on both laws. The coefficient bounds and the positive lower bound in b27g:frame make this choice independent of the final accuracy. For mesh $h=2^{-b}$ use

\[
    \delta_{\rm cal}\le h^2/(2^{14} C^4),\qquad
    \delta_{\rm frame}\le4\delta_{\rm cal}/13.
\]

In the units of b22:frame the deviations of the moment and determinant tests are at most $9\delta_{\rm frame}/4$ and $13\delta_{\rm frame}/4$. Its variance error at unit probes is at most $170\delta_{\rm frame}$ and under b22:variance the arithmetic summand test $\beta\mathbb E B$ is at most $253\delta_{\rm frame}$. Keep the latter bounds at their own scales. The calibrated labels use $G=4C^3,L_0=12C$, with the mixed second moments $\operatorname{diag}(r,r,r/2)$, $\mathbb E\det T=0$ and distance from the endpoint at most $4h$.

On $J$ independent path factors the normalization $1/\sqrt J$ cancels the factor $J$ in the variance. For a finite proxy one must first fix the path lengths and sum all product errors as in b22:productlaw, including the factor $\lambda=r/(\alpha p)\le4C^2/3$. The lower Gram bound in b27r:cutoff (`teams/27/realization.tex`) is chosen before the last accuracy. Then $v\le g/8$ and $C_2u\le g/256$ suffice at b27r:states. This does not replace the common Hermitian principal block or the signed surface comparisons at the projected event.

## What a single conditioning can retain

The pure rank measures on a long list of spare positions need not be independent. Conditioning on one empirical profile in b07:a-condition (`teams/07/angular.tex`) makes every reserved frequency concentrate. I initially considered a second selection by the degree. This could undo the first selection, particularly when several old parameters share one frame. There is a more direct covariance estimate.

For an active signed argument $W$ take positive nodes $W+ibI$ with $1\le i\le m+1$, where $m$ counts the active diagonal variables and excludes all spectators. At each node use square midpoint inequalities up to a common split scalar $tI$. The cost is at most $2^m$. At zero the interpolation weights have total absolute value $2^{m+1}-1$. Since the old degree splits at the scalar node,

\[
 |D(W;S)|\le M_W R(S),\qquad
 M_W=(2^{m+1}-1)2^m(2t)^k|d(tI_l)|.
\]

Thus a rare outcome has a small numerator even when its rank nearly vanishes. With the selected profile $C$ retained and all remaining outcomes denoted by $S$, take the signed mass $z_S=D(W;C,S)/(R(C)m_*)$ and the probability $\pi_S=R(C,S)/(R(C)m_*)$. By deletion the split defect is $m_w\sum_S(T_w-\mathbb E T_w)z_S$. Its absolute value is at most $m_w M_W\sqrt{20|\mathcal W|/n}$. This proof avoids testing whether any $R(C,S)$ is zero. No probability is lost per active width. Interpolation for finitely many derivatives costs the sum of the absolute coefficients. These calculations split off an isolated pure block. In particular they do not identify the objects on two disjoint lists with their tensor product.

The analogous exact argument on a successor interval needs less conditioning. Once the unused measurements have product rank and individual copies are exchangeable on that interval, the mean of $n$ indicators has variance at most $1/n$. A subquotient of default mass $p$ has $|R'(w)-pR(w)|\le m_w/\sqrt n$. Bounded slopes give the same argument for its signed degree. Here $n$ is arbitrarily large with the compared entries fixed. Sending $n$ to infinity after allowing the compared entries to change would be invalid.

## Direction and sign of the phase entry

In the left-linear convention the retained reading on $p,q$ has $Q(pu,qv)=h_0\Re(rH(u,v))$. The second orientation has $\bar r$. For $H(u,v)=e_j$ and $r=\bar e_j$ the first is $h_0$, the second $\sigma h_0$ with $\sigma=\Re(e_j^2)$. Consequently $pu-qv$ and $qu-\sigma pv$ are the two null vectors. Keeping a minus sign in both expressions would fail for every imaginary basis element.

The two mixed rank derivatives $c,c'$ are related already on a pure split test. In the imaginary case the polar identity gives $c+c'=0$. In the real case $(p-q)^2$ is a null direction of the rank derivative. Mixed nonnegative square derivatives force it to remain null on an open set below the split width, hence identically. This yields $c=c'$. Thus the required ordering costs one rank reading.

Let $f(a,b)=Q_{A_0\oplus(ap^2+bq^2)}(yu,zv)$. At $(1,1)$ each first derivative is $h_0c$ to within $2\sqrt{\rho M}/h$, obtained by subtracting the tests in directions $(P_1\pm y)^2$ and using the appropriate null vector. A derivative is insufficient by itself because

\[
 f(a,b)=A+Ba+Cb+Lab,\qquad
 (\partial_a+\partial_b)f(1,1)-f(1,1)=L-A .
\]

Taking the difference of $f(t,t)/t$ at $e,e^{-1}$ isolates $A-L$. Endpoint bounds $|f(t,t)|\le2M_1t$ yield exactly

\[
 \left|\tfrac12Q_D(yu,zv)-h_0c\right|
    \le 2\sqrt{\rho M}/h+2M_1e/(1-e^2).
\]

For four probes at widths $(1,1)$ the derivative omits the active pair's factor of two, hence is in units of eight. The resulting $Q$ is in units of sixteen. This lets all four measurements use the unchanged grade. If directional probes are available, the real derivative and a single imaginary direction determine the scalar needed on a cell. No division by the phase mass is required. The remaining phase input is the rank integral $c_j=\int_J s_j\,d\kappa_U$ **on the same quotient**, along with dominance of the grade quadratic forms by the aggregate. A displacement formula on another split chart does not imply this.

## The signed rays and the cokernel

The rank-one link direction has a degenerating ray $X_t$ of rank $Lt$ and degree $Dt$. In a marker pair the relevant boundary is $(a,b)=(-c,c)$, so the grid has to admit $a+b>0$ even for negative individual widths. b07:a-signedgrid (`teams/07/angular.tex`) constructs such grids with the indicated bundle and generic tests. This is stronger than neutral data at separated positive widths. In particular the generic polynomial alone does not control the possible degree on small rank.

For the link $f$ and its pencil partner $g$, the generic kernel rank is periodic by the unit pencil and convex by the fine pencils. Thus it vanishes. I first tried to use generic exactness on the cokernels to prove that $f$ is strict. The degree sign needs the last surjection to be strict. Let $J_t$ be the cokernel with its quotient structure. The last arrow on the fine pencil of $J$ is admissibly epic because the original strict composite factors through it. The first arrow, generically an isomorphism to the kernel, can only increase degree. Hence

\[
 2d(J_{t+a})\ge d(J_t)+d(J_{t+2a}).
\]

The defect $h(t)=D-d(J_t)$ is convex and nonnegative. The map $g$ gives $h(t+1)\le h(t)$, so $h$ is nonincreasing. An embedding of $X_{1+t}$ into $b$ copies of $X_2$ gives $h(t)\le bC_s(X_2)+(sL+|D|)t$. Choosing $s$ first then $t$ forces $h=0$. This proves strictness on each such ray, including grades under the common ray hypotheses. Cokernel rows on these grades are then strict by additivity. This proof uses no semistability of the grades.

## Why a bad slope can improve a different state

A product of cuts on linked copies would require a tensor identification that the degree calculations do not supply. The substitute is to evaluate an opposite list on a transported prefix. One keeps a fixed vector $\Gamma$ of primitive old readings on a frame. The current row choice determines a score $s=b\cdot\Gamma+c$. It is essential to freeze this row when evaluating the opposite list on the successor grades. Once a new state has been chosen it may make its own row choice.

For the slope intervals on the current activation write $p_j,\lambda_j$ for their normalized ranks and means. After adjoining fresh old factors take the part of the degree of weight two in the new parameters. Its table is $\Gamma_j$. The intercept contributes $p_j\lambda_j$ and the odd term is killed by simultaneous sign reversal. The weight-two term of the sum gives $\sum p_j\Gamma_j=\Gamma$. This also needs the end intervals, which can have unbounded slopes. Their total polynomial still has degree at most two after scaling by $t,t^2$. Indeed the pencil comparison from a smaller split width to the scaled matrix uses subdivisions determined only by the marker block. Thus a fixed put bound gives a lower bound independent of $t$. Its reflected comparison to a larger split width gives the matching quadratic upper bound.

On the opposite list the greatest prefix at $s$ has degree at least $\sum_{\rm top}p_j(\lambda_j-b\cdot\Gamma_j-c)$ up to the allowed transport loss. The upper call of the opposite pair is small by a positive dominating square sum. For identical repeated rows their difference has squared length zero in the actual table. These estimates imply

\[
  \sum_{\rm top}p_j b\cdot(\Gamma_j-\Gamma)\ge C_s(X)-\epsilon .
\]

A call above $\delta$ forces $\sum p_j\|\Gamma_j-\Gamma\|^2\ge4D$ for $D=\delta^2/(16L^2)$ and $L\ge\|b\|$. The mean identity converts this into an increase of the squared norm at a successor. With $\|\Gamma\|\le B$, $\epsilon\le D/(16B)$ and discarded tail mass at most $D/(4B^2)$, some successor gains more than $D$. After fewer than $1+\lceil B^2/D\rceil$ such transitions the remaining calls pass. The finite bound concerns the number of transitions. Repetition identities used inside a state require a coherent supply of arbitrarily large measurements. A reserve of a fixed standard size would not justify this argument in PA.

Each retained interval of width $\xi$ is recentered by its own mean. It then has zero total degree and all slopes in $[-\xi,\xi]$. An initial hope that the next stage would therefore start neutral was too strong. The estimate in b27o:small propagates the actual residual as $2^k(D_++\xi)$ for $k$ dominating terms. Choosing $\xi\le\epsilon/2^{k+2}$ before the subdivision suffices. Each step recovers the same bound by selecting a fresh interval, without taking an additional filter limit per step.

## The right action can be used only on numbers

The grading operation respects permutations of unused positions. Right multiplication on every original parameter may change the active cut. Imposing right invariance on all successor grades would reintroduce a major hypothesis. There is a simpler approach for the actual test lists.

For the quaternionic Gram $H$ of a successor put $\bar H=8^{-1}\sum_{g\in Q_8}T_g^*H$. This is a numerical table on formal symbols. It is invariant, positive semidefinite and $H\preceq8\bar H$. The translated old **real** inputs suffice to use b24:align (`teams/24/proof.tex`) on $\bar H$. If the rows there have error $\delta$, then on the original table

\[
 \|w_{\alpha a p}-e_as_p u_\alpha\|_H
        \le \sqrt{8\delta}(1+S).
\]

Average just the real parts of the translated pairings of $u_\alpha$ and $u_\beta$. Conjugation preserves real parts. This recovers the common real Gram, with error at most $48\sqrt\delta$. Every same-axis entry and every real pairing along a common quaternionic direction now costs at most $128S^2\sqrt\delta$. This covers the ordered entries in a single phase test and the first horizontal marks on a list of axes, including all their repeats.

The stronger conclusion on arbitrary orientations is false from these data. In one quaternionic line set $u_1=1,u_2=i$ and $w_{\alpha a p}=e_a s_p u_\alpha$. Conjugation averaging kills the imaginary off-diagonal entry. The original real pairing of $iu_1$ and $u_2$ is one. In a simultaneous proof one must therefore separate the one-axis test from the joint relation test or give an additional off-axis comparison.

## Dependencies after the selection

A genuine realization of the old real tests on one category, positive extension through the intervals on that category, and the repeated-position rank and degree rules are used before the improvement argument. Afterwards one needs translations, indicators and the ordered rank integral on the selected phase grades. The opposite-list estimate here needs exactness of attachment on the selected prefix. It does not supply an external tensor identification with another selected coefficient. The sequential option in b29t:sequential (`teams/29/transport.tex`) has its own continuation hypotheses on each packet prefix.
