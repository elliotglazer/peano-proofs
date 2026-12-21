# Old preimages on one physical register

These are working calculations for the physicalwall fragments. The quantity I am trying to control is the unshifted blank cost of the old preimage, in the rank metric of the very register on which the two signed column readings and the direction tests are made. Write $[X:Y]=rX-r(X\cap Y)$ and $\Delta(X,Y)=[X:Y]+[Y:X]$. Rank and degree units must agree. $p>0$ below is a distance penalty in a blank pressure, so it divides the blank deficit when that pressure is put on the signed scale. The mark weights $p_i$ on product factors have a different meaning.

## Why I tried a common scalar test

For a fixed oriented column and strike use
\[
 J_s(X)=D(X)-N([B:X]+[X:A])-\sigma s\,rX,\qquad B\le A .
\]
A negative reading uses $B=0,A=K$ and $\sigma=-1$. A positive reading uses $B=K,A$ the full parent and $\sigma=1$. Each is supermodular. The sign in the secant calculation matters. At the two endpoints I need the join at $s-\sigma l$ and the meet at $s+\sigma l$. Exactly
\[
 J_{s-\sigma l}(X+Y)+J_{s+\sigma l}(X\cap Y)
 \ \ge\ J_s(X)+J_s(Y)+l\Delta(X,Y).
\]
This is true even if neither cut is optimal. Centering $D$ or adding the constant from the bottom term cancels in this inequality. If two cuts each achieve $G(s)-v$, and the two terms on the left are bounded by the respective predictions plus $v$, the total cost beyond the second difference of $G$ is $4v$. Using a slightly different strike for the retained cut costs at most $2Rw$ for a strike shift of at most $w$. That is the entire numerical content of the two-endpoint comparison.

The difficulty with applying this as written is the need for a near optimal, blank-cheap seed. Taking zero fails the signed inequality if the strike is above the first active mass. I replaced the seed by a finite improvement procedure on the charged score. On the same finite menu let
\[
 A(s)=\max J_s,\quad M(s)=\max (J_s-h/p),\quad
 h=H_0-e_0\ge0 .
\]
If $X$ attains the second maximum to tolerance $u$ and $Y$ is the old observation, the two endpoint inequalities follow simply by including their join and meet in that menu. Moving the blank term back to the left gives
\[
 l\Delta(X,Y)+h(X)/p
 \le A(s-l)+A(s+l)-2A(s)
          +(A(s)-J_s(Y))+(A(s)-M(s))+u .
\]
This version exposes two independent issues. First the old observation must continue to read correctly against the new offers. Then the unshifted charge must cause a small loss. The sum of both nonnegative discrepancies over all problems and centers is $\mathcal E$ in b28:pgdef. On disjoint windows the second differences sum to at most $2l\sum_i R_i$. A single minimizing window works for all retained entries there because the right side, except for $u$, is independent of the entry. There is no union bound over the number of offers.

A tempting shortcut was to estimate $A$ on one list and $M$ on another. This loses convexity of the chord calculation if the list varies with the strike, and can even lose positivity of $A-M$. It is enough to collect a finite union at the last stage and measure both scores there, including the earlier observations extended from the original word. Costs involving blank readings on arbitrary offers need have no small bound. Numerical floors are harmless only when the floored entries can no longer affect either maximum or a required center reading.

For a fixed column write $H_c(u,v)$ for the two-variable maximum with $u$ on the intersection with $K$ and $v$ on the remaining rank. Negative and positive laws are its restrictions to $v=u-N$ at $u=s$ and $u=N-s$, the latter with a known constant. The difference between the uncharged and charged laws is thus one nonnegative function on a segment. Converting its midpoint sum to the center losses uses the Lipschitz bound of the difference and disjoint windows for each orientation separately. The two orientations may cover the same segment. The bound in b28:pharea pays for both. For a small final error one may take a smaller averaging radius $l'$ inside a fixed window before imposing the integral accuracy. A numerical routine for an energy or the identity relating it to the midpoint sum computes this discrepancy. Smallness requires a further comparison.

## Keeping one history

Use $PB$ for the original position. I initially considered enlarging the blank by fresh factors and maximizing separately for each of the two copies. Such a procedure need not cover the meet of a maximizer from the first position with one from the second, or the common unshifted degree of the output. Instead I use
\[
 C_0=1,\qquad C_{t+1}=C_t C'_t B' A_1\cdots A_a.
\]
The three full lifts read $(B,C_t),(B',C_t),(B,C'_t)$ on the common product. The first pair tests the weighted angles and the last pair tests removal of *all* extra positions. This resolves the order problem created by adding new calendars during a selection. The $A_i$ cover the fresh checks in both required orders.

Every offered term is a finite sum, intersection, graph image or explicitly priced extra term. Promote only an improvement exceeding $3\xi/4$ in the rounded comparison. Carry all other entries by full extension. If the active position is $B'$, switch the two copies when promoting it. Each step increases the sum of scores by at least $\xi/2$ after charging the two readings, the old extensions and the permutation. A depth $1+\lceil8m_0(M+1)/\xi\rceil$ exceeds the budget for $m_0$ scores with the stated bounds. All possible next offers can be placed in a finite tree before reading the branch. A signed lower inequality on full extensions suffices. A signed upper inequality on every new competitor would be stronger and is unnecessary for this stopping step.

For the mix $J-h/p$ the extension cost includes the change in the blank upper constant, divided by $p$. This procedure may start at zero. On stopping, every retained offer is protected against the appropriate list but may still be beaten by an unrelated member of the final table. Include the whole set of comparison candidates as offers at its stage, with the same full extensions, so that the retained near-max inequality actually holds. Measuring arbitrary extra tests after stopping is safe only if they were among the tested offers or the near-max inequality is supplied.

Cells need not be disjoint. Put $A_a=\sum_{b\le a}E_b$, $o=\sum rE_a-rA_m$ and
\[
 T_a(Y)=E_a\cap(A_{a-1}+(Y\cap A_a)),\quad
 \widehat Y=\sum T_a(Y),\quad
 c(Y)=rY+o-\sum r(Y\cap E_a).
\]
For unweighted splitting compare the entries $Y,\widehat Y$ by offers against $Y$. For the weighted comparison order cells by decreasing weight. Replace a prefix by the proposed grades and leave the other grades as they were. A weighted improvement is the sum of prefix improvements times the successive drops of the weights. This gives $W(\xi+L+P)$ for the error of the whole-score tests, with $L,P$ the already computed grade and summation losses. The reference term involves the *weighted* distance of intersections plus $W$ times the two splitting costs. Adding another $W$ to the weighted distance would impose an unwarranted precision on the first choice of angle. I select the weighted mesh before $W,m$, then the finer unweighted mesh. Reverse both adjacent tests and the order of the selected indices for the negative orientation.

To remove $C_t$ use a projected basis of this whole word for the ordinary blank. The two distances and costs are controlled on the same list of graded cuts $Z_j$ on $PB$. Their average rank error is at most $a_0$ by intersecting the two cylinders and taking grades. Their average deficit is at most $a_1+R e_C+H_0$ with $e_C=H_C(0)+\vartheta\log(5\dim C)$. Thus
\[
 a_0/\delta+(a_1+R e_C+H_0)/\delta'<1
\]
selects one actual cut with both requirements. Using a signed projected basis here would create a new hypothesis on the two metrics. The final transfer of rank to the old observation is by the triangle inequality from the table on $PBC_t$. The two inverse column maps are the sum of the projections and the common coordinate-axis pullback. Both cost at most twice the distance, followed by the specified kernel and invariance errors. The unshifted test is then a test on these actual blank terms.


## Getting a lower measurement by rational rows

A problem with transferring the random row argument directly is that a measured projected length need not be a dimension over a field. A degree bound on a determinant polynomial would introduce the dimension, even if there were such a realization. The following relation calculation removes both dependencies. For distinct nonzero $u_j$, put $K_j=\ker_A(L+u_jM)$. For a relation $\sum c_jx_j=0$ with all $c_j\ne0$ and $x_j\in K_j$, the row
\[
 z=\sum c_j u_j^{-1}x_j
\]
lands in $\ker_A L$. In the kernel of this row, projection dropping the last block is injective and the new relation has coefficients $c_j(u_j^{-1}-u_m^{-1})$, still nonzero. Induction pays $r\ker_A L$ per eliminated block. Subtracting the resulting bound on the kernel of summation gives
\[
 \sum_j r\operatorname{im}_A(L+u_j M)\ge(m-1)r\operatorname{im}_A L .
\]
Lifting the pair of matrices to $(L,M),(M,0)$ on $A\oplus\ker_A L$ adds $(m-1)[M\ker_A L:LA]$ to the right side. At a nonzero parameter the extra output is already in the first output. This strengthened inequality should only be used away from zero. All the rows, kernels and restrictions can be put in one common finite list. Generic rank equalities here do not identify the price of one actual lifted kernel with another.

Sampling $q$ output rows, using $T$ tests for surplus outputs and $L_0$ nonzero integer choices per coefficient, now gives
\[
 \mathbb E[X^q:J]\le qR\{q/T+(n+1)/L_0\}.
\]
This allows repeated targets $[U^q:F]$ and a nonnegative combination of them. For local terms the capacity condition $\sum_i a_i q_i/n_i\le1$ must be verified on each shared component in the registration. Separate physical height bounds on two overlapping components cannot both spend its entire budget. The selected common expression has small actual height on the specified arrays. Where blank height is different, I require that price on the same expression separately.

A direct version of the center test is useful. Suppose real targets $F_i$ can be replaced by blank-cheap terms $\widetilde F_i$ with $\sum a_i\Delta(F_i,\widetilde F_i)\le z$. For each endpoint bound the original score only on a finite menu of PP expressions in the replaced targets, and at the center read the original observation. The averaging inequality yields the upper comparison for every registered competitor, including the particular join and meet in the proof. Accounting for the two replacement directions gives $(4v+3\eta+6z)/l$ beyond the secant variation. The alternative empirical measurement gives $3\eta_1+3\alpha+\kappa+\mu/p$ per center when the signed discrepancy from the generic score is at most $\alpha$ in the needed directions, the old score is at least $b_t-\kappa$, and the selected witness has blank deficit $\mu$.

The forward support inequalities in the axis construction give a useful source of the replacement terms. Setting the extra local observation to zero transports a first witness of cost $h_1(V)+Q\Delta(V,U_1)\le b$ to a second one of cost $h_2(W)+p_1\Delta(W,U_2)\le b+e$. The first witness is needed at $Q$, the larger price determined by $p_1$. A bound on a residual divided by the number of copies, or a bound $\lvert J\rvert\mathcal B$ that need not tend to zero, does not automatically give this first test.

## The other source of signed upper comparisons

For a flag of independent axes I need a one-sided upper on arbitrary portions of its grades. Knowing the degree of the entire signed image only gives the knot values. At controlled price $n$ with $C_{n/2}(L)-C_n(L)\le\eta$, choose nested optimizers $L'$ by uncrossing. Comparing the two prices using the expensive optimizer gives
\[
 n\Delta(L,L')\le2\eta,\qquad
 0\le d(L')-C_n(L)\le 2\eta.
\]
Clamp an arbitrary $Z'$ on the moved interval by $(Z'\cap T)+D$ for original endpoints $D,T$. The rank cost is at most $4\eta/n$. With the original affine upper tests this gives error $e+10\eta$ on the new factor grade. At product price $p=rn$ (here $r$ is the number of axes), the positive part inequality applied to the controlled grade convolution costs $rK^{r-1}(e+10\eta)$ per product grade. Moving one of at most $K$ rectangles one factor at a time gives error $2rK^r\eta/n$ in rank at a knot. The accumulated error for $m$ grades is
\[
 E=mrK^{r-1}(e+10\eta)+(3+6m)2r^2K^r\eta.
\]
One can bracket intermediate prices by two such trials with a controlled total drop, paying $3E+a$ for top drop $a$. This is a finite bracketing statement. It gives no estimate for arbitrary later physical indices.

A second proof uses ordinary projected flags with explicit logarithmic costs in place of convolution. For nonincreasing slopes a prefix selected by $u_j>s$ is an actual lower witness. The affine error on an arbitrary competitor implies that the rank outside the strip $\lvert u_j-s\rvert<l$ is at most $(E'+v)/l$ off the chosen prefix when the observation is within $v$ of the prediction. A rectangle prefix can be expanded in the old generators and priced directly. The order on each axis is needed to make the selected set an actual lower set. Sorting a nonmonotone family of arbitrary grades may give a numerical upper with no corresponding cut.

## Independent spread factors and noncommuting coefficient maps

Let $K_i\le P_i$ have rank $t_i$ and let $A_i=K_i\cap D_i$ have rank $a_i=t_i-m_i$. In signed units write total loss $E_i$ on $K_i$. For a mark with sufficiently large penalty charge $E_i/a_i$ on $A_i$ and $p_i$ on the quotient. To retain the order I need $E_i/a_i\le p_i$. For all other axes use the constant $(E_i+p_i m_i)/t_i$. The loss $L$ is the sum of these independent variables. The prediction and actual cut are
\[
 G(s)=\mathbb E(s-L)_+,\qquad Z_s=\sum_{L(\epsilon)<s} R_\epsilon.
\]
Here $R_\epsilon$ is the product of the selected factor endpoints. The constant choices avoid the need to price any of the small-penalty marks. On each such axis $Z_s$ is a cylinder, so its exact penalty is the mean penalty.

Initially I tried to grade an arbitrary competitor in a basis simultaneously splitting all marks and the competitor. Even three lines in a plane need not split in any common basis. The repair uses only ranks of successive images. On the coarse grid of the large marks the directed penalty dominates the rank of the selected images on the quotient cells. For the small marks form a second grid on their axes alone. The excess of the mean penalties above the true ones is bounded using the positive part of the sum of independent centered bits, hence contributes at most $\tfrac12(\sum_{i\in J}p_i^2)^{1/2}$. The two grids can give different rank lists for the same competitor.

For each nonempty coarse factor grade $S$ take a projected flag with line slopes $\lambda$. Block means $\lambda^*$ of its decreasing majorant control $\int(\lambda-\lambda^*)_+$ by $|S|\vartheta_i\log(5\dim S)$. The upper call at zero and the complementary tail at $T_i$ bound clipping the means into $[-T_i,0]$. On each coarse cell the clipped slopes fluctuate in mean absolute value by at most $\tfrac12(\sum T_i^2)^{1/2}$ by the variance bound for a bounded variable. Independence is only used for the *full* cell. Saturating the images of the competitor in the grades gives the required inequality direction. Thus the signed upper error in the ordinary alternative is
\[
 E_\mu+2B_*+\tfrac12(\sum T_i^2)^{1/2}
                 +\tfrac12(\sum_{i\in J}p_i^2)^{1/2}.
\]
The smallness of these explicit errors is a numerical assumption whenever logarithmic mesh losses or cutoffs grow.

For the blank expression replace every $K_i$ by $P_i$ and each selected mark by a cheap $D_i^0$. First extend the actual expression using the $D_i$, retaining the old subspace by intersection with the product of the $K_i$. Then change one $D_i$ at a time, grouping all cells that use the same changed argument. A basis adapted to two subspaces suffices at that step. The relative rank cost is bounded by
\[
 (\prod d_i^0/\prod t_i)(1+\sum_{i\in I}\rho_i/d_i^0)-1.
\]
Here $d_i^0$ is the blank parent rank and $\rho_i$ the mask replacement error. A sum over all corners in the rank estimate would be disastrous for a large list. The actual price propagation through PP formulas *does* use their occurrence count, so this needs the later inner precision. No unshifted cost bound on a signed kernel $K_i$ has been used.

For coefficient space $P$ one can also charge relations $\mathcal R(F)=\sum_\epsilon R_\epsilon\otimes F_\epsilon$ with decreasing $F_\epsilon$ in the product order. Coefficient targets on the same cell may be noncommuting. After a split on the mask axes only, PP operations by fixed coefficient maps, intersections, sums and existential linear witnesses act separately on the cells. Locally adapted splittings exist for the determinant computation and the rational filtration fixes the determinant identification. An arbitrary map coupling the spread axis with $P$ has no reason to preserve the displayed form.

The independent coefficient solutions might fail the nesting required to assemble $\mathcal R(V)$. Index the cells and reversed strikes by $k$, with $k\le j$ meaning the target weakens and the reward increases on passing from $j$ to $k$. The inequality
\[
 f_k(X+Y)+f_j(X\cap Y)\ge f_k(X)+f_j(Y)
\]
uses both the monotonicity of the targets and the sign of each charge. For chosen near maximizers $U_j$ replace $U_k$ by $V_k=\sum_{j\ge k} U_j$. Each new summand costs at most $2\xi$ by testing only the corresponding meet at $j$. This provides a single nested family with error $2M\xi$ for $M$ indices. It avoids choosing a greatest optimizer or testing every actual coefficient subspace. For an upper on arbitrary product competitors include their images on the projected lines in the coefficient upper tests. The blank comparison now pays the preceding relative rank error times $rP$.


## Counterexamples and the point of the restriction

A first attempt at deriving the missing comparison from the marginal data was to identify a signed optimizer using all its rank incidences in a pencil, then to transfer that rank type to the blank. In a pair of quarter-turn blocks the shear $(x,y)\mapsto(x,y+Mx)$ commutes with the simultaneous rotation. Transporting the signed metric and its named cuts preserves those incidences, and independent spectators cannot detect the shear. The ordinary unshifted scalar price of the selected graph changes. This gives b28:pfseparate. It leaves an evident objection, since there are two potentially unrelated metrics.

I therefore tried to generate the same phenomenon using only one standard lattice, passing to a nearly full carrier, then making one uniform scalar shift. Simple diagonal choices fail. If the same scalar recurrence acts on both entries of each pair, the rotation preserves both recurrences. In signed coordinates the compressed graph stays cheap on both blocks and gives no separation of the old events. If the recurrences differ on every block there may be no cheap low-slope block left. The workable choice is to use a common recurrence on the first block and two opposite recurrences on the second, with a padded triangular coupling visible to the blank.

Here is the calculation. Write $B=2^a$ and $D_\pm=1\mp Bz$. The coordinate lists have length $m$ and the original four lists have length $m+1$. Use $r=\dim/m$, degree $-\log\mathrm{covol}/(am)$, and
\[
 \chi(u,v)=(D_+u_1,D_+u_2,\ u_1+D_+v_1,u_2+D_-v_2).
\]
Each multiplication starts with coefficient one. Recovering $u$ and then $v$ recursively proves the lattice is saturated. After dividing the induced metric by $B$ the map is an isometric shift with signs plus an operator of norm at most $2/B$. Thus the change from standard degree on every signed subspace, including the doubled carrier, is bounded by $\lambda r$ with $\lambda=4/(aB)$. Put $A=\operatorname{im}\chi$, $W=\chi(u,0)$ and $W'=\chi(0,v)$.

For the simultaneous quarter-turn $N_0$ let $\overline K=\Gamma_{N_0}$, $K=\overline K\cap A^2$. On the $u$ block the output is $Ju$ with no restriction. On $v$ it solves $D_+v'_1=-D_-v_2$ and $D_-v'_2=D_+v_1$. Coprimality over the rationals gives two half graphs of the form $(D_-w,D_+w)$ after reordering and signs, with $m-1$ parameters per half. Recurrence checks integrality separately. The norm identity
\[
 \|D_-w\|^2+\|D_+w\|^2=2(1+B^2)\|w\|^2
\]
cancels the off-diagonal terms. Consequently $r(P/A)=4/m$ and $r(\overline K/K)=6/m$, while the two signed graph losses are $\beta_0=\log2/(2a)$ and $\beta_1=\log(2(1+B^2))/(2a)$ per rank. Their gap stays positive.

A trap is to infer the upper quotient slope from its degree and rank. I used an explicit full-rank sublattice in the dual perpendicular. In each half the equations are
\[
 r_j+s_j+B(r_{j+1}-s_{j+1})=0 .
\]
Use $r_j=-Bb_{j+1}+b_j$, $s_j=-Bb_{j+1}-b_j$ up to the last pair, then $c\pm b_{m-1}$. The squared norm is $2b_0^2+2(1+B^2)\sum_{j=1}^{m-1}b_j^2+2c^2$. Dualizing the inclusion puts the actual quotient *inside* the reciprocal orthogonal lattice. Integer minors there give the upper on every subobject. Saturation of the displayed dual vectors is unnecessary and has not been used.

The signed tests at $1/4\le s\le1/2$ select $T_-=K\cap W^2$ and $T_+=K+(W')^2$ to errors bounded by $8\lambda+4\beta_1/m$ in each reading. The missing and excess rank terms each have margin at least $1/8$ by the subobject and quotient estimates. Clamping at penalty two pays at least $2-s-\beta_1$ per lost rank. Inverting the two columns gives $W,W'$ exactly. Thus the center and paired endpoint comparisons for the signed law alone are strong.

To show failure of cheap unshifted recovery I needed a lower bound against *every* replacement, including those that change the original carrier. The degree of $W$ alone is insufficient. Intersect with $y_{\mathrm{odd}}=0$ and project to $(y_{\mathrm{even}},x_{\mathrm{odd}})$ in both components. On $W$ the two free even sublists give $m$ scalar graphs $x=-By$, rank one in total. This map on subspaces contracts rank distance. Each coordinate step weakly increases standard blank degree by supermodularity, the kernel inequality and contraction. Testing the intersection with the scalar graph and projection to its quotient gives
\[
 d_0(U)\le\min(0,-b(1-\Delta(U,W))),\qquad b=\log(1+B^2)/(2a)>1/2.
\]
At distance at least one the penalty alone suffices. Otherwise the displayed estimate gives $d_0(U)-p\Delta(U,W)\le-p$ for $0<p\le1/2$. The same estimate applies from the first projection of a competitor for $T_-$.

Finally set $D_4(X)=\sup_{Y\le A^2}\{d(Y)-4\Delta(X,Y)\}$. Joint submodularity of distance and the join and meet of approximate witnesses prove supermodularity. $D_4$ is bounded above by $8\lambda$ and its full value is at least $-8\lambda-32/m$. Even this nearly neutral total measurement has a failure on the negative interval. The whole objective $F_s=D_4-2[X:\overline K]+srX$ loses at least $1/8$ times the distance to $T_-$ up to $16\lambda$. For distance at least $1/2$ this gives a loss exceeding $1/32$. Below $1/2$ the projected blank estimate gives more than enough loss in $F_s+d_0/p$. This proves the gap on the entire band. Its contribution on midpoint meshes of step at most $1/16$ on $[0,4]$ is at least $1/256$ after the shift to strike $2-s$. This persists with independent normalized standard tensors.

The example deliberately lacks a common zero-query neutral approximation of the selected prefix. It excludes the inference from nearly full carrier, cheap endpoint graph, scalar shift and signed two-mass comparisons alone. The stronger simultaneous diagram in the rank manuscript includes exact rank-preserving visible-to-neutral functors and common identifications. The nearest-clear argument there transports a distance that is already small in such a diagram. No contradiction with those hypotheses follows. For the weak physical application the remaining issue is to supply that simultaneous input on the old phase-dependent terms, the charged loss bound on the measured list together with old signed calibration, or an actual presentation by the controlled PP and product programs above.

## Checks which changed during the calculation

The pencil test originally looked for equality in the strengthened bound in cases having positive escape. Repeating an escaping direction in every nonzero row can leave a strict margin, so this is an inappropriate requirement for covering the induction. I count escape cases and nonzero equality cases separately. The projected-flag tests with the smallest two-dimensional auxiliary word gave equality throughout. Increasing the auxiliary dimension to three detects strict inequality. The scalar example is checked by exact rank and norm identities in small dimensions, including the explicit dual vectors, and by elementary inequalities on the constants in the proof. Those checks do not sample enough rational subspaces to establish the unrestricted estimates. The argument by the coordinate projection and integer minors is essential.


## Changing the target and retaining the old carrier

For an actual charged target I initially tried to prove it was a direct sum in the tensor flags. That can fail at maximal rank distance, even with exact equality of all the desired calls. The necessary upper estimate only sees the projections to the successive lines. A target containing the proposed coefficient target after each allowed independent row rotation on these lines gives a weaker lower bound on the charged loss. A target contained in the proposed coefficient target gives the desired upper bound on the score. In the approximate version charge the directed excess of each actual grade over its comparison. In the opposite direction only test the resulting candidate $X_s$ against the whole target. This distinction allows unit triangular changes preserving the graded comparisons and the chosen corners. Take a graph with identity plus a nilpotent block from the second half to the first half. The full upper grades are unchanged, and a nested pair of corners is carried to itself. Its distance from coefficientwise repetition can remain macroscopic. I used the two bounds separately in b28:plactual and b28:plmix.

A further problem was returning to the actual ambient after the leaf price comparison of b29lc:one. The old hard space $K$ and the chosen carrier $H$ can differ, with the low mark moved at the same time. For $F=H\cap Z$ the useful comparison, after translating the mark and accounting for the rank changes, takes the form
\[
 -d_0(X)-b|X|\ \ge\
      \max(0,E-T[F:X])-L[X:H]-\kappa .
\]
The exterior term is essential. Intersecting every old competitor with $H$ before passing to a regularized price would cost that entire price times the displaced rank. Instead use the increment bound for $V/H$, obtained from the exterior inequality and the top reading at $H$. On a price witness $X$ of $U$, the change of a signed linear term and all the charged rank losses costs at most the sum of their Lipschitz constants times $\Delta(X,U)$. The excess exterior slopes contribute the additional $L$ and the positive part of the strike. Choosing the witness price above the sum absorbs those terms, and keeps the rank error of $U$ at the smaller coefficient. In b28:pmone one indicator suffices after listing the ordinary graded prefixes and the exterior case. The comparison requires the same measured leaf and the ordinary indicator test on the selected term. It does not follow from the list of individual scalar pressures alone.

## How the joins recover a blank

The one-axis contact proof only needs a lower bound for $c(X)-b|X|$ and a bound on intersecting $X$ with a low mark. In both steps the price of a join is discarded. The idea behind b28:pntwo is to keep those joins as the actual output.

For a possibly overlapping cover $B_i$ put $A_i=\bigcap_{j\le i}B_j$, $A_0=V$. On a standard rational factor use
\[
 B_i'=B_i+(A_{i-1}+B_i)^\perp,\quad
 L_0=A_k,\qquad L_i=A_k^\perp\cap\bigcap_{j\ne i}B_j' .
\]
Then $A_{i-1}\cap B_i'=A_i$ and $A_{i-1}+B_i'=V$. The map to the sum of the $V/B_i'$ is onto by dimensions, with kernel $L_0$. Restricting to $L_0^\perp$ gives a genuine splitting. Hodge duality preserves cost in the ordinary lattice, and telescoping shows $\sum c(B_i')\le 2\sum c(B_i)$. Enlarging the local receiving space was important. Arbitrary smaller disjoint pieces could destroy the directed specialization bounds.

Now each $X_{i-1}=X\cap A_{i-1}$ gives a join $J_i=X_{i-1}+B_i'$ and a projected term $Z_i=J_i\cap L_i$. The determinant comparison pays $\tau[X_{i-1}:B_i']$ out of the cost of the input. This sums to $\tau(|X|-|X\cap L_0|)$. The projected sum $\mathcal G X=\sum_i Z_i$ has precisely this rank before multiplication by $\tau$. It is order preserving and contracts both directed rank distances because $\mathcal G(X\cap Y)\le\mathcal G X\cap\mathcal G Y$ and the lost rank $|X\cap L_0|$ is monotone. The sum of the costs of these projections is small if the input is cheap after the shift.

A cheap graded output can be far from $X$. To get back to $X$, use the same determinant inequality on the hard top $H$ with the receivers $W_i=B_i'+Y_i$, where $Y_i=Y\cap L_i$ and $Y=\mathcal G X$. Their intersection is $Y+L_0$. Include a final ordinary intersection with $L_0^\perp$. The total duration gain off $Y+L_0$ pays the linear shift on $H/(H\cap Y)$ up to $\tau|L_0|$ and the unfunded shift. Thus $Y\cap H$ is an actual competitor on the old hard domain.

For a previously charged spectator the first estimates lost its error once per slot. Instead keep the full join $U$ in the complement argument and write $f_q=c_q-\lambda|\cdot|$. The terms $f_q(B_i')+f_q(L_i)-f_q(U)$ then cost only the complementary defects. At successive indices $q_{i-1}\ge q_i$ the extra terms are bounded by $f_{q_{i-1}}(U)-f_{q_i}(U)$ plus the separate variation defects. Their sum has just one spectator variation. On the return, let $D$ be the current remainder of $H$ and keep the projections $Z_i=(D+W_i)\cap L_i$, including index zero last with $Y_0=0$. Their direct sum has rank
\[
       \sum_i (|Y_i|+[D:W_i])=|Y|+|H|-|Y\cap H|=|H+Y|.
\]
This uses the new $D$ at each step. Hence the only lower bound charged for this sum is a top test, which can be taken at a stabilized earlier price. The proof would fail if $f_q$ were treated as monotone under inclusion. No such monotonicity is used.

The word procedure first strips the last axis and proceeds backwards. Reinsert the hard carriers in forward order. Operations on any other axis preserve the positive graded summands already produced. Let $QX=\mathcal G X\cap H$ for the resulting hard domain. On the original event take $\mathcal G Z$ for the blank. On its signed twist test $Q_2 X$, where subscript two denotes the same program applied to both copies. This requires only the actual defect $[Q_2 K:K]$ or $[K:Q_2 K]$ on the column $K$, multiplied by the signed penalty. The negative sign uses the row image of $X$ in $Z$. The positive sign uses the inverse image of $X$ by the column perpendicular to that row. This permits rank comparison of $Z$ and $\mathcal G Z$ even if $X$ itself has a substantial signed degree loss. No blank price on the signed column is inferred. The finite pencil tests give positive column defects in 720 of 2304 cases, including repeated cases, so this input cannot be erased from that argument just by rank contraction.


## The carrier is a section

In the application $H=J_q$ is almost all of the old section $J$. The fraction of the complete product occupied by $J$ can be tiny. Iterating the previous tensor argument on individual interacting factors would charge the wrong rank loss. The replacement in b28:prcover first takes one slot of each scalar cover and forms their cylinder sum $M_\nu$ in the whole product. Only then take $J\cap M_\nu$. Taking every tuple exhausts the product in the required dual sense, because the sum of the tensor annihilators is the tensor of the sums. At each axis its time displacement can be chosen so the union of prime windows is disjoint from the other axes. Thus the durations add. The same primes can be used in the next tuple as this is a distinct determinant comparison.

A dangerous step here would be to identify the intersection of two specializations with specialization of the intersection. For $J$ and $M_\nu$ the excess of the first over the second costs at most $c_q(J)+c_q(M_\nu)$ summed on a permitted list. This follows by retaining the total local excess in b09:jpdet. It suffices because $\bar H\le\bar J$. The relative complement needed on $J$ is $J\cap S^\perp$, whose cost can be bounded by the sum of the full parent costs of $J,S$. The ambient Hodge identity suffices. In the proof of b28:prsectionword this produces an explicit multiple of the already requested section cost. For a direct sum, include the entire section of all other summands in each slot. Nothing about the tested mixed subspace has to decompose.

## Delayed tests on the new terms

The use of an arbitrary $W_i$ in the return at first seemed to require preserving the angular law through further choices. For the ordinary interval calculation compare $D\le K$ against $W'\ge B$. The outgoing kernels give monotonicity in the source. For the target one needs a surjection on successive increments and this may fail for outgoing kernels. Instead use the cokernel of the injection at the other end. Since each source image surjects after enlarging the receiving subspace, so does this cokernel. The common ordinary increment is then bounded by the fixed one for $K,B$ as well as by the generic directed rank $c=[D:W']$ times the step length.

In the section it suffices that $W\ge J\cap B$. Take $W'=W+B$ in the full parent. Then $D\cap W'=D\cap W$ generically. Locally, passing to $\bar W+\bar B$ incurs at most $|\bar J\cap\bar B|-|\bar W\cap\bar B|$. Going on to $\overline{W+B}$ adds at most $|\bar W\cap\bar B|-t|W\cap B|$. The middle term cancels and $W\cap B=J\cap B$. Thus the full-duration error is at most the earlier $E(J,B)$ for the fixed pair. The specialization test needed a further vector $(0,1,2)$ in the small list to exercise the second term. With $W$ generated by $(1,0,0)$ and $B$ by $(1,2,0)$, $\bar W+\bar B$ is a line and $\overline{W+B}$ is the full first coordinate plane modulo two. The new vector generates $D$ and is in the latter plane after reduction, outside the former line.

My first moment bound was the single power $z^m$, $z=1-v/w$, of b29ll:power, using the capacity $w$ of the parent and the fixed image increment per unit $v$. The error on the early directed loss then has coefficient $m$ whereas the tail error requires $m$ much larger than the total physical duration. A low translation used to reduce the early loss may itself increase that duration. I instead retained the positive part $(c-v)_+$ from the proof. For $g(z)=(c-w(1-z))_+$ the binomial polynomial has coefficients of absolute sum at most $w3^m$. Convexity gives the lower inequality for free, and the binomial variance gives upper error $w/(2\sqrt m)$. Asking the common first $m$ moments to accuracy $\xi$ transfers all these lower bounds, even for $c$ chosen afterwards. On the early list the cumulative inequality is now $\sum \delta_j(c-v_j)_+\ge cd-r_d(K,B)$, with coefficient one on the loss. This fixes the order of choices in b28:pslate. The physical duration is still paid in the price decrement and in the requested moment accuracy.

## Remaining difference from the original query

At a common probe in b20r:double with the same frequencies on each summand, the preceding proof supplies the full comass $I_q$ to arbitrary tolerance on the fixed physical list. It also uses the ordinary price and specialization hypotheses of the cover and two additional moments on $J_q$ and $Z$ explicitly isolated in b28:prsectionword and b28:pqmain. At the original total shift $b=I_q+M_q$ the arguments pay at least a possible $M_q|H|$ in the two error bounds taken together. In fact the individual losses can be reduced to $(b-\tau)|X|$ and $(b-\tau)[H:\mathcal G X]$ but these have the same sign. A zero-order cancellation by re-centering the strike alone would count the covariance twice. The old absolute moment of b20r:moment is a price on the top, and gives no local improvement of those sums. Neither the spread estimate based solely on the square sum of leaf parameters nor separate signed neutralities implies vanishing of $M_q$. Finally the old operator pencil may mix the low grades of this section. Its directed defect, or the defect on the particular returned competitor, is a separate rank measurement. I have no argument giving both missing estimates from the common weak ordinary hypotheses.

I also checked the extra-portion method of b20r:prefix against this issue. Equation (9.46) of the rank manuscript computes the pairing of a neutral projected cut with a fixed *clear* target. Substitution of the original unknown optimizer in that role would already require the missing comparison. In the one-vertex bound (8.12) the loss from an additional target involves its unshifted price times the prescribed focus constant. Taking a translated high frequency with that target fixed computes a different query. I did not use interchanges of these limits.

