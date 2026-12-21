# Research notes on common sections and mixed coefficient prices

The derivations are in `teams/19/mixed.tex`. The review (`teams/19/mixed-review.md`) records hypotheses and checks. Here I describe why the coefficient system takes its present form and where it falls short.

## First trial with neutral sections

For a band \(I=(s_0,s_1)\) let \(m=t\log(s_1/s_0)\), \(n=t(1/s_0-1/s_1)\). The old radial coordinate in `teams/19/realization.tex` is the reciprocal of \(s\). A vertical radix of width \(a\) costs \(an\) on the whole slot. If it is used on one tape and an independent radix at another prime on a second tape, the column from width \(w-a\) into the pair at \(w\) has no loss into its saturated image. At the first prime the second coordinate already identifies that image, so first projection pays the whole first-radix loss. Consequently the paired price of a binary line has a nonzero slope in \(n\). Its coefficient is the same across all bands.

The important rank correction appears already on the tape. Cutting the two tapes at a high read by the line leaves rank \(W-a\). Replacing it by \(W\) would ignore the generic preimage of the row equation. More generally a product of the binary matrices has an exact formula for each down set. On ordering the labels by a linear extension the grades have widths \(W-g(z)\). One can split the tape filtration at the particular width by solving triangular equations. A subtlety is that an arbitrary right inverse on one large down set need not preserve earlier down sets. The proof of b19m:tape obtains sections on the individual increases and assembles the splitting only afterwards.

For the auxiliary negative shift there is a simpler observation. Choosing thickness one, log length \(1/4\), and lower reciprocal frequency \(b/(\exp(1/4)-1)\) makes the comass \(b\). The kernel pays at most \(wb+Cb\log 8\), and every subcut has original degree at most \(-b\) times its rank by b19r:separation. After division by \(w\) the shifted first absolute moment is at most \(b(1/4+C\log 8)/w\). This gives the trial in b24:jaux directly at the requested frequency.

## Why an affine price was insufficient

For an ordinary slot, the paired charge of a candidate is its leakage into an assigned mask plus \(W/T\) times the mask length. The scalar incidence inequalities give, at the actual grade width \(v\),
\[
 L(X)\le (|N|+\mathrm{leak})/T + E +(F(v)-d_v(X))/T,\qquad
 d_v(X)\le B+vL(X).
\]
Bringing \(v d_v(X)/T\) to the left removes a tempting circular step of assuming a lower bound for the competitor degree. After paying the charge, the remaining upper term is \((v-W)|N|/T\) plus an error bounded before choosing the mask. Grading the pair by the chain of a compatible center then handles challengers mixing all coordinates.

This predicts a failure in the purely vertical construction. With \(g\) the vertical score coefficient, the ordinary gain is controlled by
\(-\sum_i t_i\langle g,u_i\rangle\), where \(u_i\) is the projected node increment and \(t_i\) the horizontal sweep weight. When the high read is aligned and the imbalance is zero this pays exactly the corresponding anchor difference. If the comparator equals the center, the additional quadratic penalty is nonpositive. One cannot get the desired surplus just by making the two-radix prices large.

## Keeping the scalar direction independent

One possible second direction would tensor every slot with an auxiliary slot. This would change the section and require an independent high grade calculation for that auxiliary bundle. A smaller construction is available. Use a calibrated scalar column on the unit with coordinates \(1,\lambda^{\lfloor Kb/\log\lambda\rfloor}\) and all other monomials of the same horizontal logarithmic budget. The extra coordinate \(1\) gives the generic point of view. Projection to the displayed power is zero through length \(b\) at \(\lambda\), forcing the stacked graph degree \(-b\) from the coordinate bound. All the equal-budget monomials now act from that one rank-one bundle.

Vertical and horizontal occurrences of a prime are distinct operations. The former has loss \(a n\) and the latter \(b m\). Both are available on the original neutral section after the common source twist. A diagonal change by their ratios is only generic and would generally be expensive if used as an integral change of coordinates.

## Computing the mixed price without an auxiliary determinant hypothesis

An early approach compared the first projection with the opposite row separately at every place. Factoring a fully paid projection gives more. Suppose that \(rf\) is an isogeny with equality in the local loss bound on a list of bars. For each bar the difference between the sum of the two kernel lengths and the length of the kernel of the product is \(|\ker r:\operatorname{im} f|\). The two degree losses also sum to the original loss. Every local difference and every global slack is therefore zero. Factor a coordinate projection through the saturation of the entire column. The increase from the column source to its saturation is now exactly the length of the joint kernels, measured once at each prime.

For the column
\[
        (p_{\rm v}^a q_{\rm h}^b,\ r_{\rm v}^a p_{\rm h}^b)
\]
the subtraction at \(p\) is the kernel of \(p_{\rm v}^a\) through horizontal duration \(b\). If \(r=q\) there is a second subtraction at \(q\). The rest of the price is \(an+bm\). In the thin limit these give respectively the radial integrals of \(\max(a/s,b)\) and \(|a/s-b|\). The error on the first is at most \(tn\log p\). The two-prime case adds the corresponding term at \(q\). At an individual prime it is localized at \(|bs-a|\le t\log p\).

There is a useful check at the section itself. The original column has degree \(-b(W-a)\) on its image inside \(\mathcal T(W)^2\), since the opposite row forces a first-coordinate zero through duration \(b\) and the other term there acts injectively. The quotient maps to the positive twist of the tape of width \(W+a\). Its loss is exactly \(2ab\). Erasing this term by declaring both projected quotient changes isometric would destroy the calculation.

## The many-coordinate attempt and its limitation

Use \(k\) primes. Coordinate \(j\) carries horizontal width \(b\) at prime \(j\) and vertical width \(x\) at every other prime. Apply this diagonal to a Vandermonde flag. At a prime \(j\), any \(r\le k-1\) nonexceptional rows give independent equations. The exceptional row applies a scalar shift to a single nonzero linear combination of the \(r\) incoming coordinates. The joint kernel has length
\[
                  (r-1)xn+K_{\lambda_j}(x,b).
\]
Thus the nonlinear subtraction \(R=\sum_j K_{\lambda_j}(x,b)\) is constant on every proper nonempty prefix. At the level of marginal prices it occurs only on the first and last grade with opposite signs.

For the first line alone, if all short kernels attained their ideal radial minima at a single frequency \(c=1/s\), the price divided by \(m\) would be
\[
  (k-1)xc+b-k\min(xc,b)
       =\max(b-xc,(k-1)(xc-b)).
\]
This allows a zero at a frequency where \((k-1)xc\) is much larger than \(b\). The two-coordinate estimate by twice the minimum of the endpoint contributions does not extend to this line.

Product flags suggested a way of avoiding the rarity of the two exceptional grades. For \(k\) independent factors of the same size, set \(x=b=b_*/k\) in each. The endpoint scores are \(b_*(N_1-1)\) and \(b_*(1-N_k)\), with \(N_j\) the count of occurrences of \(j\). Their mean product is \(b_*^2/k\). The ideal nonlinear term would be \(b_*\min(c,1)(N_1-N_k)\), which is large on a substantial fraction of the labels. All constructions are simultaneous on one section. In particular the complementary row tests use pairwise coprime remainders, with the same sample kept across masks.

The obstruction appears on the actual station. Its truncated ring at a scalar prime is described by \(Z^N=0\) and \((p-Z^d)^q=0\). The quotient by a vertical amount \(p^e\) has length at most \(eN\), with equality when \(e+\lceil N/d\rceil\le q+1\). After normalization this is
\[
 K_p(x,b)/m\le xb/(t\log p).
\]
In particular at fixed thickness, the ideal minimum can overstate the effect by an arbitrarily large factor. The integration of the three caps under the sweep weights is treated in `teams/14/sweep.tex`, b14:smanyloss and b14:scubetrace. The product computation supplies the actual coefficients needed by that comparison.

Replacing the primes by many places of one split prime also has a cost. Averaging over all colors selects a pair of vertical and horizontal places with weights \(n_w n_v\). Only equal exceptional labels give a common kernel. For equal total budgets per label this limits the entire common-prime rebate to \(\min(nx,mb)\), even though the identity color by itself may give a factor \(k\) more. At the remote hits the color changes by Frobenius. Choosing a single favorable color requires a different compatible read law. See `teams/11/assembly.tex`, b11d:colors.

## Why the restrictions need an extra error

The outer grade maps have full loss \(R\), and every middle grade admits a zero-loss identification. The last opposite row on a proper prefix forces its one surviving term at each horizontal prime to vanish through duration \(b\). This in turn permits division of every middle row by the product of the horizontal scalar powers. The resulting degree calculation is exact. Saturated restriction and quotient of either outer map inherit the short-depth cap because the whole loss was already charged on the fixed bar list. Grading each factor in turn is legitimate by the degree equality for the join and meet of any two down sets. This gives the two-sided estimate b19m:restrict and the lower support b19m:generalcut for arbitrary mixed competitors.

Proportional loss on unrestricted grades fails. Take a difference of thickness \(r<t\) in the first-column domain with \(x+b s_1\le r\log p\) at all its coefficient primes. The short kernel on the difference alone is already the entire short kernel of the slot. That fraction \(r/t\) of the original rank carries all of \(R\). This is the example b19m:sharp, which also explains why a trace on the whole flag does not determine the cost of arbitrary restrictions.

The remaining problem is to connect a genuinely elliptic family of moving masks to simultaneously measured section and node maps with a gain outside these bounds. The arguments here settle the pricing and availability of the specified systems. They do not establish the nonlinear gain for the elliptic family of the rank paper.

## Realizing the separated place profiles

The place computation initially left open how to produce the required prime multipliers in a single ordinary trial. A local description of the valuations is inadequate for the tape. The simultaneous tightening uses quotients of the actual tape in every coordinate, and the CRT argument needs the invertible two-radix map there.

For a vertical profile \(a_w\), use the balanced scalar of b25:smallscalar in the fixed field. Let \(\mathfrak a_D\) be the ideal of its prescribed rounded orders. At normalization \(D\) the scalar \(\alpha\) lies in it, with bounded extra index. At every infinite embedding its size is \(\exp(Da+O(1))\), where \(a=\sum_w n_w a_w\). The product formula and the one-sided bounds give the lower estimate at each embedding as well as the upper one. These estimates concern the vertical multiplier. The horizontal one is chosen separately at the scale of the coordinate charts.

Take a second vertical profile with disjoint support and multiplier \(\beta\) of rate \(b\). The chosen elements themselves can have small extra common divisors. The containment \(J\mathcal O_F\subseteq\alpha\mathcal O_F+\beta\mathcal O_F\) for a fixed \(J\) suffices. It follows by taking a common multiple of the bounded index orders and using coprimality of the prescribed ideals. Round the output \(z\) to \(z'\) in \(J\mathcal O_F\). Solve \(\alpha x+\beta y=z'\) in integers of the field and subtract a multiple of \(\beta\) from \(x\) so \(x/\beta\) has bounded coordinates. The adjusted \(y\) then has the required size by the lower bound on \(|\sigma\beta|\). The final source reductions involve subexponentially many carry vectors.

To recover the reverse composition and additivity, the forward map needs small fibers. In a fixed fiber with the same output carry, each difference satisfies \(\alpha\Delta x=-\beta\Delta y\). Thus \(J\Delta x/\beta\) and \(J\Delta y/\alpha\) are integral with subexponential size at every embedding, which bounds the possible differences. Pulling a subexponential error set back by the forward map preserves this property. This is why the reverse representative function is admissible in the same carry calculus. Once the two-radix operation is available, the previous section proof goes through at the place supports.

Different factors can now use the same rational prime with disjoint sets of places on each side. The extra local question occurs when a vertical shift from one factor meets a horizontal shift from another at a pair of places. The vertical matrix has one ordinary pivot row. The horizontal matrix has an ordinary block of size \(k-1\). Row operations and upper triangular column operations put each in diagonal form without changing the selected down set. The two operations commute across the distinct indices. Thus on a long bar these losses add on each selected entry, with no new common-kernel term. A nonzero short rebate requires the same factor and the same exceptional label. The full-color weights then give b19m:placeR.
