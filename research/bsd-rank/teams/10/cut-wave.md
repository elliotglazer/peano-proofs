# Working notes on localization of the ordinary wave construction

## What can use the provisional index

I used a separated configuration in an ambient PA model. Let $p=\langle E,r,u\rangle$, with success at $r,u$ and failures at all lower indices at $v$, and let $I$ be a primitive recursively closed cut containing $p$ and lying below $v$. The earlier coefficients may be nonzero in the ambient model. Only their upper estimate $2^{1-v}$ and the lower estimate $2^{-u-1}$ on the indicated coefficient are available. A constant, error multiplier or reciprocal tolerance described below as bounded must have an integer majorant in $I$. The ambient witnesses need not have such a bound. In particular the times for arithmetic realization, selection among optimizers and simultaneous local comparisons can be taken in the ambient model after every use of the numerical coefficients.

The order in 26/wave-pairs works. For support in $[-d_0,d_0]$, take $N_U=2^{4d_0+2}+1$ rather than a cutoff for diameter $d_0$ alone. For $b_U\le B$ and $w-\mu_U\ge t$, put
\[
 k=\lfloor1+2B/t+4(C_A+12C_2+3N_U)B^2/\xi\rfloor+2 .
\]
The new wave on $(d_0+1,d_0+1+k^2)$ with $q_V=-q_U$ has mass at most $2B/k^2<t$. Its self error costs $(C_A+4C_2)B^2/k^2$, the mixed cutoff costs $3N_U B^2/k^2$, and polarization costs $8C_2\delta_U B/k$. Their sum is below $\xi/4$. Applying the two separate diagonal bounds instead of polarization leaves a fixed old error. With $d=2d_0+k^2+4$, $\eta_0=\min(1,\xi/(16(1+B)^2))$, the integer
\[
 u+2+6d+\ell(\lceil B_0/\eta_0\rceil)
\]
belongs to $I$. The extra coefficient losses are at most $\eta_0 b_U^2$ and $\eta_0(B^2+2b_U B)$. Each fits within $3\xi/16$. There is more than half the tolerance left for finite arithmetic slack. Outward approximations on numerical rectangles do not move the old kernel. Use the actual multipliers in the summation. The short tests needed by the rectangle argument use the uncalibrated comparison from zero and geometric nonnegativity. There is no recursion of additional opposite waves.

The one-sided estimate from zero is more flexible. An upper bound on the diameter suffices for
\[
 0\le E_w(U)\le r|q_U|^2+C_e\delta_U^2+\eta b_U^2.
\]
The error is homogeneous. Neither the total amplitude nor the absolute position nor the distance from the disappearing-width boundary needs to be controlled for that statement. One must bound any subsequent multiplier of the error, or estimate the multiplied error itself. I use this fact in the width trade, the small auxiliary widths in square-root comparisons and the deletion losses of the whole walk.

## A test at a bounded width

Simply taking the supremum of finite pressures over an internally unbounded range discards the separation. Instead, inside the old kernel $K$ use an arbitrary competing $X$, of deficiency $a$. Compute local savings against $K^\perp$ as before, but the actual image against $X^\perp$. The generic kernel rank increases by at most $a$ and the reduction savings lose at most twice the durations times $a$. The image in the lower semicontinuity argument must be the one for the actual competitor. This gives the error $Da$ in b10:cwrobust. In comparing with the combined lower energy, the penalty price $T\ge D+\nu_V$ absorbs it. The opposite-wave estimates therefore hold already at a bounded strike.

For a superset use the initial potential in the two-duration interpolation argument. On a low cell $W$ the long potential of a competitor $Y$ at the first step costs at most $b_1 |Y:K|$. At the end of the cell its remainder is discarded. The losses telescope, so no factor for the number of height steps enters the coefficient. A fixed low cell partition works on arbitrary wave lists with a bounded sum of amplitudes. Sum the Lipschitz bounds and boundary-strip errors of the individual summands before choosing the histogram accuracy. The number of original endpoints need not enter. The upper tail of the quotient then follows from the paired test on $Y\cap K_V$. Rotation invariance of a pressure on $K$ does not directly give invariance of a pressure on its quotient. For each rotation the old energy plus the corresponding unaveraged increment bound is nonnegative. The average is small, giving a factor 32 at the identity. This accounts for both true endpoint tails in the finite walk. The price bounds here can be very large but are fixed before any further use of the coefficient estimate.

## A uniform set of centered readings

The original argument for zero additions uses a focus with a constant depending on the old ordinary data. To take a finite descent it is necessary to have bounds on those constants before choosing the next range. Shrink the old incident heights with an inner neighborhood of size $s$ and a strict margin $s$. The mass omitted is dominated by a scalar sum of boxes on a log mesh of size $s$ with total heights bounded independently of $s$. The variation terms cost a constant times $s$ per cell and each endpoint charges a bounded number of cells. The intercept estimate from zero gives energy at most a constant times $s\log(2/s)$ plus the product of moments. The width trade pays the square root and the deletion secants pay both moments. This works at the end of the removal when the only remaining ambient widths are the original ones.

For the lifting direction of the focus comparison the mean suffices. For radius $\rho$, repeat the nine-vertex separator with score range bounded by $32/\rho^2$. The whole-padding contribution is at most linear in that range, and the raw prefix charge is quadratic. The resulting bound $2^{20}(1+C+C_1)(1+64/\rho^2)^2Nh^2$ together with core mass at least $(\rho/128)^4$ gives reciprocal focus mass bounds. Use the strict comparison with a fixed interior margin. No convergence rate for generic constrained capacities has been inserted.

For ranks on bounded boxes, partition once into finitely many cells. On successively more centered blocks every reading in a later block lies below the earlier cell infimum plus $\tau/4$. This uses the asymmetry of the comparison and only the earlier block's bound for the focus constant. If any cell has oscillation greater than $\tau$ its running minimum drops by at least $3\tau/4$, except for the first block. Summing the minima gives a block with uniform oscillation at most $\tau$. Include canonical representatives in every block for the full boxes. Take infima on the one ambient arithmetic family, using bisection. This allows a later response of primitive recursively bounded numerical complexity, and includes whole families of ordinary readings on $[A,B]$ with $B\ge F(A)$, or an interval of further separated gaps. It gives no uniformity claim for the ambient tail past $B$.

## The layer problem and the reset construction

A finite first moment of a layer is insufficient for selecting a truncation threshold in the cut. Even a tiny part of its rank can carry an entire first moment. Choosing the walk length after an uncontrolled truncation changes the probe windows by $2\log\epsilon$, which can exceed the available calibration. My replacement in b10:cwgrade maximizes degree minus $T$ times rank distance on the interval between the true ends of a flag. Its optimal values decrease by at least $(T/2)\sum_j\Delta_j$ on a doubling. A dyadic choice with $T\sum_j\Delta_j\le\zeta$ follows from the initial costs. Every interior grade then has its two slope tails beyond $T$ controlled, except for errors from the two unchanged endpoints, bounded earlier. The sum of the clipped second moments is at most $2CT$.

The new flag no longer consists of actual evaluation kernels. A rank error alone would not control the positive call of a leaked projection. For the added whole mask $F_j$, the projection of $B_{j-1}\cap K(F_j)$ to $J_j=B_{j-1}/B_j$ has rank at most $\Delta_{j-1}+\Delta_j$. Project first to $J_j\otimes Y$, then to $J_j\otimes (Y/Y_j^*)$. The second image lies in the tensor of that specific error space with $Y/Y_j^*$. This is where the strict rectangle with zero old mask on the probe is used. The extra cost after multiplication by $\epsilon^{n-1}$ is bounded by
\[
  2\zeta(D_1+(D_1^2+D_2)(D+1)/(tc)).
\]
Here $\epsilon=tc/N$ and $N=\lceil DT\rceil$. The second moment permits $D$ to be chosen before $\zeta$, and then $T,N$. Choosing $N$ proportional to $T^2$ without another argument would invalidate the rank allowance. The endpoint clipping cost uses the effective deletion rank $P_0(H+1)^{n-1}$, since the actual widths are not bounded yet when selecting the original endpoint tolerance.

Using the full mask at each step requires changing the placements between whole coordinates. Insert in forward order, cancel in reverse. Both choices leave every other currently active coordinate before the changed one. Keep the old waves on $(0,L_0)$ and the new addition on a far right interval of length $L_1$. Shrink the induced translate by a fraction $32 b_i e^{-s/2}/(c_0 L_1)$ for a patch at $s$. The shrink must vary with the patch. A fixed shrink would be multiplied by the very large comass of the far end. Its integrated width cost is at most $48 b_i^2/(c_0 L_1)$ times the corresponding old mass. The identities for the endpoint degrees and the mixed entries now telescope. Resetting makes no change in the mixed column or the effective widths.

The reset payment has sign $L_T^A(k)-L_T^B(k)$ with $A$ after the change and $B$ before it. For its upper estimate use a separate width $U'=2^{20a'}$ and shift $\sigma'=2^{1-5a'}$. Use one uniform offset in $0,\ldots,J-1$ times $\sigma'$ for the entire walk, independent of all steps and of the stopping indicator. The upper comparison with fresh waves at the next grid point and the lower comparison with the old waves at the current one use the same centered table. The difference telescopes to an endpoint difference divided by $J$. The loss has a bound independent of $U'$ by the square-root estimate from zero. This permits choosing $J$ before $a'$. Applying a width Lipschitz estimate directly at $U'$ would leave a term of order $U'\sigma'$. Only the primary fixed width uses this continuity estimate. For monotonicity fix a finite auxiliary grid of segment points before the primary walk length is known.

The determinant, repeated pivot and spreading arguments now use ordinary finite tests with slack. In the critical kernel comparison, place the original vertices first. Only then is the actual product multiplier $|B'|$ bounded. Use a second, finer empty-background determinant calculation to accuracy $\omega/(2(1+|B'|))$ for the internal kernel. Include the demand for this entire calculation in the first centering range. There is no dependence of the first widths on that later accuracy.

## Which upper price suffices

On an orthogonal query, write $D^*(X)=D(X)+(I_q+M)|X|$, $H^*(p)=\sup_X(D^*(X)+p|X|)$ and $B_p=p|J|-H^*(p)$. One can obtain $H^*(0),B_p\le e$ at every designated bounded price. Use a small fixed positive test at the orthogonal last vertex for the first. For the second, after the spread counts are known, use the comparison at the named width $M+p$, a fresh ordinary star and a fixed-width forward secant. The required accuracy is divided by the fixed test width, independently of $p$. Thus a price for a later rank tolerance may be much larger than one for the first placement.

Trim the source to an optimizer $J^{[p]}$. It loses at most $2e/p$ in rank, retains shifted degree between $-e$ and $e$ and has shifted absolute first moment at most $3e$. For an unrestricted rank objective of Lipschitz constant at most $p$, intersection with the optimizer preserves the optimum by supermodularity. Keep equation targets whole to preserve the maps. Compute the kernel and the image of the actual trimmed source before the integral estimates, and cancel the whole comass using the exact rank identity. Only the subsequent bounded penalties multiply rank errors. This is important even at a fixed ordinary placement. A mass $1/L$ at slope $-L$ costs one in absolute moment and only $p/L$ in the upper-price test. Testing finitely many prices on the original whole source cannot exclude that possibility.

## The two exit calculation

For one probe at the matched pair trim the queried source $J$, keeping the whole targets. Write $T=LJ$, $K=L(J\cap\ker P)$ for the full active exit $L$ and the simultaneous permanent exit $P$. The image of the actual kernel avoids changing a degree by an estimate on rank. For $Y\le T$ its preimage $C$ satisfies
\[
 d(Y)\le d(C)-d(J)+d(T)+\iota .
\]
Use $P$ on $C$, then $L$ on the kernel of $P$ there. If the target call at $-c$ is at most $b$, this proves
\[
 d(Y)\le d(Y\cap K)+c|Y:K|+b+3e+3\iota+c|\ker L| .
\]
The rank correction comes from $|PC|-|Y:K|=|\ker L|-|C\cap\ker L\cap\ker P|$. Applied on $Y\ge K$ this bounds the positive slope excess at $c$. The negative slope excess at zero is at most $H(T,0)-d(T)$. Thus these are actual interval laws even without a completed visible chart.

For a unit probe $x$ take $x,(I-[x])e_1,(I-[x])e_2$. The square sum is $I$. Let $c_y^0=ry^*\Pi y$ and use $c_y=ry^*(S+A_2^{-1})^{-1}y$ at a sample. The discrepancy is at most $r\rho_0|y|^2$. The permanent-omitted target call is small because its Schur test ends in a zero pivot after eliminating the repeated groups. At a single high but bounded price $s$, the reverse secant at direction $I$ bounds the sum of the blank readings $F_s^y(\bar K)$ from below by $\overline m\sum c_y^0$ less the trace error. On the other hand, if $\Delta(K_y,\bar K)\le\kappa_y$,
\[
 F_s^y(\bar K)-s\kappa_y\le-d(K_y)
 \le c_y m_y+\beta_y+\chi_y .
\]
All intervening gaps are nonnegative. Their sum is therefore small, including the error $-d(K_y)-F_p^y(K_y)$ at every later ambient $p\ge s$. The same calculation with twice the upper tail gives concentration in first absolute moment. This does not bound an unrestricted second moment. For the latter test clip first. The lower-tail bound on each actual lower endpoint passes through the lower-face filtration of tensor products using rank-weighted sums, as does the concentration bound on the top quotient. For unrestricted pressures, clamp by joining with $K$ and intersecting with $T$. The two errors in this comparison are the lower tail of $K$ and the upper call minus degree of $T$. Only comparison with blank labels costs the designated finite price times the rank distance.

## How the small neutral normalization is handled

Use an outer empty-background comparison only on the retained residual boxes of at most $4r+1$ rows. The norm and positive pivot bounds precede the old background scale $b_0$. The critical scaled test and target test have a final zero pivot, so a net in the original parameters can keep these algebraic identities. Additional residual waves have the same order as the old windows and their combined $\delta+\nu$ can be made small in this first range. The error in the unscaled test is multiplied by $\sigma\det(S)^r$ when converted, so division by $\sigma c_*$ does not require guessing $1/\sigma$ at the start. After $b_0$ is known the $4r$ actual detached lengths and their reciprocals give an upper bound for $1/\sigma$. The finer fixed-background range can now pay every remaining cost, including the comparison price, the inner spread count and the step $u$ for the reverse inequality. The density calculation translates the actual sample rank at common mesh points, so its difference bounds at the much smaller $u$ do not divide the earlier determinant error by $u$. Keep the polynomial step $h$ separate. For products the full top in units $\sigma$ approaches $(r!)^4(3/35)^r$, hence its ratio to $\overline m$ is bounded in terms of $r$ before choosing $b_0$.

## Limit of this argument

A prescribed menu with bounds in a smaller cut can have all its displayed normalized errors smaller than every positive rational precision in that smaller cut by conducting these choices in a larger cut. This suffices for the finite uses written in the two fragments. It gives no trace argument for the whole collection of visible cuts. In particular a uniform bound on the complexity of the recovered presentations, their late price and singular-tilt choices, or an alternative estimate on their actual weighted errors, is still needed before using those operations in the mixed return inequalities. Exact centering at the ambient limit with coefficient $r$ has not been proved. The small-order coefficient test does not on its own justify that limit.
