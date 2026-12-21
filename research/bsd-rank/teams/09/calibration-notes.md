# Working notes on arithmetic calibration by one failed comparison

The proof is in `teams/09/calibration-descent.tex`. I use CA for `calibration.tex`, FC for `flag-costs.tex`, RS for `working/reserve.tex`, and the original source `rank.tex`.

## Which induction actually fails

For an internal rank a conventional induction hypothesis about convergence for every center, time, and competitor can quantify over indefinitely many traces of upper computations. Even when each upper target is a positive class predicate, a lower bound is an exclusion of all upper witnesses. Quantifying through the stages a second time can raise the required induction further. The truth of one positive class predicate on a bounded list is available from RS. This does not provide truth on every unbounded list.

The main improvement is to precompute tests for *low values*, with one fixed slack. At each address use time $\lambda$, model price $V$ and error $e$. A counterexample by more than $e$ is detectable at a rational threshold approximately $V-25e/32$. An accepted certificate only needs to yield a competitor at most $V-e/2$. The local estimate gives an objective greater than $V-e/8$ when the next lower test succeeds. So it is enough to choose the last accepted certificate among the prescribed addresses, assuming any exists.

The radius and regularity requirements suggested a second difficulty. Requiring that a proposed flag be regular includes invariance under every moderate scalar. The much simpler choice is to test a grid flag after the shift at the shifted center. At that flag the clipping price is a maximum of sums of positive degree options and signed lengths, plus a constant. Existence of one option above a threshold witnesses the low objective. Optimize and regularize only once, after the last failure is known. A near-minimal leakage trial at a sufficiently high coefficient recovers a common finite basic bound and increases the objective by less than $e/64$. The trial must be for the shifted center on the same measured space. A statement about an optimizer chosen on another representation is inadequate.

## Shrinking the number of law invocations

Averaging the local estimates over all rows uses the same external competitor and many internally large law witnesses. One might choose a row with small chord on average, but prescribing such a row can involve a sum of unknown moved-law costs. Instead choose the row before any law by maximizing
\[
 f_Z(T_m)-64H^2t K^{-1}\sum_i(m_i-(K-1)/2)^2 .
\]
The largest possible one-step gain in $f_Z$ is $9H^2t$. Moving inward from any boundary gains more than $32H^2t$ in the penalty. Thus even an approximate optimizer of error $t/K$ is interior. The opposite-neighbor inequalities give every chord simultaneously. A signed rank expression for distance is enough for this extra optimization. There is no interaction with any later height or interpolation choice.

The midpoint calculation now needs the law at just one row. Both inequalities at the midpoint use the same physical class, but they can be read on different representatives. A successful coordinate upper test on an unrelated flag with equal marginal readings would not be sufficient. The selected input includes the displaced atom, obtained by ordered interpolation of the nominal and regularized competitors. Every geometric ingredient internal to this law is still needed jointly.

## Why stop using the reverse two-point law

Applying the preceding argument with FC's pointwise theorem would leave many additional uses of the opposite-point law, in its proof of quadratic interpolation. A pointwise upper estimate on a finite family should require less. The forward pencil gives
\[
 d(A+X)+d(A-X)\ge 2d(A),\quad
 d(A)=v\operatorname{tr}(ACA^\top)-H(A)
\]
on the coordinate lines and the two signs of a common point in two positions. Nonnegativity of $H$ bounds $d$ above by the model cost. Near zero unshifted cost, compare $A=0$ to the endpoints $-X/m,X$ to get an upper estimate for $H(X)$. This covers all nominal shifts in the auxiliary one-position comparison. A requested lower estimate at the base itself then follows by using the time-one center displaced by the model gradient. The penalty at the base cancels its contribution in the model value.

Separate convexity alone does not settle two positions. A determinant error on two columns is affine in every rank-one direction. In a two by two problem with $v=1,C=I$, $\|P\|^2+\det P$ is nonnegative, has the same rank-one second differences, and differs by one at the identity. A comparison varying the parameter matrix is essential. The original FC proof kills the mixed term by exact polarization. I first tried a perturbative version of that argument, but the resulting quadratic identities would still have required reverse laws. The following finite construction uses a single backward difference instead.

## Removing the mixed term with a short backward step

Put $P=z e_i^\top+w e_j^\top$. With $a=C_{ii}$ and $c=C_{ij}/a$, split
\[
  X=(z+c'w)e_i^\top,\qquad Y=w(e_j-c'e_i)^\top
\]
using a nearby dyadic $c'$. A lower bound at a pure axis and an upper bound at the appropriate sign give $H(Y)\le\phi(Y)+o(1)$ by the secant inequality. For $0<|c'|\le1$ use the point at fraction $|c'|$ from the pure $i$ part to $Y$. For $|c'|>1$ start at the pure $j$ part and use fraction $1/|c'|$. The grid with denominator $m^2$ bounds the inverse of the first fraction and handles a true or rounded zero separately.

The desired upper bound at $P$ follows from
\[
 H(P)\le(m+1)H(Y)-mH(Y-X/m)+(1+1/m)\phi(X).
\]
The missing term is a lower estimate at the short backward step $R=Y-X/m$. The original coordinate $i$ is shrunk along $C_s=C+(s-1)C e_i e_i^\top C/a$. At $s=\rho$ any insertion in that coordinate has very small model cost. The pencil and the lower bound on $w e_j^\top$ control the loss there. At $s=\rho^n$ a crude upper bound costs only $1/n$ in the convex upper bound at $s=\rho$ from the endpoints. Solving this last bound for the cost at $s=1$ supplies precisely the needed lower estimate. Taking $n=m^2$ is sufficient. Only a common actual segment inequality for $R$ and the stated fixed prices are used.

An attempted shortcut failed for approximate isometries. A point at small metric distance from the desired center need not have close leakage. Leakage on actual representatives can have a large Lipschitz factor at the upper scale. One could ask for the additional coordinate upper price at the interpolated point. There is a way around that requirement using translation. Write $R=w e_j^\top+U$ with $U$ supported in the $i$ position. Translate a one-dimensional parameter family by $g_U$, with only the $j$ coordinate active. Its unshifted cost is small by the forward pencil in $i$ at its nominal flags. The lower comparison on this family now tests $H_R$ at the interpolated competitor by isometry, even though its leakage is unknown. It is important to choose the one-dimensional comparison first. Using all the coordinates in the size bound would charge the inverse of the shrinking eigenvalue and could make the required unshifted budget smaller than the achievable gain. The lower bound on $(C_\rho)_{jj}$ by the Schur complement is independent of $\rho$. This makes it possible to choose its numerical comparison scales first and then $\rho$.

## The induction for arbitrary support

Three columns have a useful property absent in two. Choose $L$ large and scale the first three columns in succession, with a comparison at each zero-column face. A bound on $d$ on each projected face gives an upper bound at $P$, plus $L^{-3}d(P_3)$. The latter is at most $A/L$ by the quadratic growth bound. Negating the first column and using the midpoint at the zero-column face gives the reverse estimate. The auxiliary requests on the projected faces can be enlarged by a factor $L$ in some positions, so one must compute new growth bounds at each depth. This produces a primitive recursive tree of at most six children per step. The proof uses one joint fixed-precision bracket table on its entries and a bounded first violation on that table.

There are three parts to the final list. First put the original lower comparisons. Reduce their nominal upper estimates to matrices supported on at most two positions by the preceding extrapolation. Next put one supporting tree for each required two-position lower estimate, processing the active positions only. Its own nominal upper estimates still involve at most two positions. Last put the supporting trees on single positions required by the two-column proof, including any translated lines. Every nominal upper estimate in this last part is an axis estimate from the forward pencil. At the last marked vertex all later parts have zero bits. This gives the nominal prices needed at that vertex without any additional interpolation. The count of parts is fixed, even when the support and all three tree lengths are nonstandard.

## The full tree alternative

If actual responses are desired, record each competitor in its shifted component with a cap grid representative and basic leakage bounds. An inverse shift produces a regular unshifted class. The output of the geometric law preserves the common basic price by the mean inequality on the deterministic optimizer. Thus a proposed complete prefix can be checked on the same representative at every later use. Compatibility is encoded by ordinary squared distance zero on the inverse images. The law test asks only for the actual price inequalities and distances. It does not verify global optimality of the proposed response.

To test scalar invariance, maximize directed rank leakage over cuts of the flag and a full box of integral digits. Select the maximizing option with a catalogue entry for the proposed flag. Its vanishing to all powers of $f$ is a positive test on the selected index and signed ranks. Expand any moderate scalar numerator and denominator into a moderate number of digits. The total loss is bounded by $m(m+1)/2$ times the digit maximum. Testing an integral basis one element at a time would potentially multiply the loss by the degree of the number field, which need not be moderate.

## Arithmetic placement and order of choice

The root menu determines all the extra dyadic coefficients before measurement. The original insertion index can be part of the original labels, leaving all added coefficient denominators in the lower cut. Divide the original labels once by a common dyadic denominator in the master field. The combined allowance for the grid, denominator, packet level and torsion translations is well below the master level $M_*^{100}$. The heights and their pairings transform by the same matrix of dyadic coefficients. The distinct occurrence convention permits a common packet preparation even if the original support has many repeated zero entries. This covers the labels and the collision choice under their arithmetic inputs. Sampling thresholds and the sector comparisons using actual cuts are later operations.

At fixed requested accuracy the normalized unshifted bound on the thin slot is enough for every $h$ below one computable threshold. On the low slot the additional multiplier is infinitesimal at the precision of the lower cut. The time requested at a terminal leaf is tiny but positive in that cut. The identity for its scalar exponential minimum uses the tangent at $3t\Psi_l(T)$. Pointwise convergence of arbitrary lower claims does not supply a single stage for all leaves. A trace of fixed-price upper predicates or fixed-precision raw failure bits does allow the bounded collection argument in the chosen window model.

The remaining distinction is between a common system satisfying these geometric inputs and a collection of separately attainable finite diagrams. The proof requires the former even though the moved law is used only once.
