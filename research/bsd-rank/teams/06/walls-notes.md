# Joint wall research notes

These notes treat the first recovered comparison needed in `incidence-frame.tex`. The source is `openai/math` at `82134501e62799757b9ca899d24403885c3dd1bf`, companion I, §§7.4–7.7. The local inputs are `../09/original-source.tex` and `../25/weak-supply.tex` with the older scalar results named in the review. No external source or program is needed for the arguments here.

## The question on a finite list

Write \(A_0\le\cdots\le A_m\) for a universally nested flag on a carrier, \(w_E\) for the mass of a step and \(w_\pi\) for a lane mass. The lane scores \(C_\pi^i(v)\) are quadratic. The step labels \(f_E^i(v)\) may have been retained from another table. The desired change in mixed second moments is
\[
    \mathbb E f^1(v)f^2(w)-\mathbb E C^1(v)C^2(w)
                  =\beta(v^tw)^2 .
\]
Within each block there is no change. On one intermediate term in each step the degree less the step score times the intervening rank should have sum at most the requested tolerance. The terms used for the projected lane sets are especially simple. At \(S\) they are \(A_{i-1}+(A_i\cap L_S)\) modulo \(A_{i-1}\). Their differences telescope on the same presentations at every centre. This gives the one-sided estimate
\[
 \sum_{\pi\in S}w_\pi C_\pi^j(v)
       \le\sum_E r_E(S)f_E^j(v)+\eta .
\]
The reverse sign on the same coefficients is generally unavailable.

The principal positive result of this investigation is `b06:wbjoint` with `b06:wyvariation`. It gives the mixed moment change with \(\beta=2\) and the intermediate upper tests for an explicit simultaneous family, including all signed coordinate pairs in arbitrary dimension. The old equations are fixed rational equations on a prescribed partition. A further result permits later choices of rational cuts with a bound on nominal variation. The family is insufficient for the full wall theorem. Below I give the construction first and then explain the obstructions and where a materially different realization would have to enter.

## Two ordinary ways of reading the systems

Use one log band of length \(1/5\). Fix rational heights \(h_j\) and homogeneous equations \(Cx+By=0\) with visible coordinates \(x\) and witnesses \(y\). At level \(s\), activate \(J=\{j:h_j\ge s\}\). The projected dimension is
\[
        |J_x|-\operatorname{rank}(C_{J_x}\ B_{J_y})
                        +\operatorname{rank} B_{J_y}.
\]
Thus two ordinary readings of transposed matrices suffice after clearing denominators. On the rational charged geometry the inputs are fresh boxes of log sides between \(n\) and \(2n\), and independent wide output masks of orders \(nh_j\). Every marginal rank increment has size at most \(n/5\), so no fresh column clips. The common mean lower bound and pointwise upper bound in `b09:orbounds` are enough for simultaneous signed readings. If the deviation is \(Z\), the upper bound \(Z\le U\) and the lower mean \(\mathbb E Z\ge-L\) give \(\mathbb E|Z|\le L+2U\). Sum with actual nonnegative absolute multipliers before selecting any member. This does not select a member with every individual upper mean charge.

On the neutral mass tape, put the actual height prefix on each coordinate. For any rational matrix \(M\), the image consists of the sum of the column lines tensored with their respective prefixes. An adapted basis of the increasing chain of spans of active columns computes its rank by the same integral. Subtract the kernel with visible coordinates zero after computing the whole kernel. For the price, lift a basis of each new visible dimension using its actual rational witnesses at its first active level. The sum of these prefix rectangles lies in the projected term and has exactly its rank. Zero distance suffices at each finite pressure. If the nominal visible space is \(U_0\), the restricted term lies in \(T\otimes U_0\) and the loss of rank bounds its price at index \(q\) after multiplication by \(q\).

I used a common shift \(h_j=1+\lambda(c_j-B)\) with \(|c_j|\le B\). All heights are at most one and exceed zero for \(2\lambda B<1\). Correct the secant by adding \(B r_0(U)\). The normalized price increase of a projected term is at most \(2q\lambda B r_0(U)\). Dividing by the displacement consumes the factor \(\lambda\). The resulting controlled amount must be kept in any comparison at that precision.

## A positive factorization on signed directions

The first attempt used \(P_{ij}(v)=v_i v_j\). These forms have Gram sum \((v^tw)^2\). On the positive orthant the monotonicity needed for the flag construction holds. It fails for negative products. In place of these forms take the least power \(L\) of four at least the dimension. For each \(i\) use distinct nonconstant sign characters \(\chi_{ij}\) of the binary group of order \(L\), one for each \(j\ne i\). Put
\[
    P_{i,s}(v)=L^{-1/2}
       \left(v_i^2+v_i\sum_{j\ne i}\chi_{ij}(s)v_j\right).
\]
Summing first over \(s\) gives \(v_i^2 w_i^2+\sum_{j\ne i} v_i v_j w_i w_j\). The full Gram sum is unchanged. Every form is nonnegative at all the \(e_i,e_i+e_j,e_i-e_j\), where it takes values \(0,1/\sqrt L,2/\sqrt L\). A different asymmetric construction takes the rational dual to an independent first list of outer products and their own outer products on the second side. This allows every second-block direction, with the actual dual coefficient moment bounds. For the standard unsigned basis I verified the required moments when \(d\le16\).

Index the forms by \(b=1,\ldots,m\). Use a uniform sign lane \(\sigma\) and the two rates \(\sum\sigma_bP_b\) and \(-\sum\sigma_b P_b\). They are literal restrictions of the same permutation pairing by putting a swapped pair of slots at each bit. The prefix flag on the rational space uses the tensor basis \(u_-=(1,1),u_+=(0,1)\) ordered lexicographically. Every bit flip preserves this flag. On an upper set of the cube the active coordinate space has as basis just those tensor columns indexed by the upper set. Thus the step scores are \(\sum\tau_bP_b\) for both blocks. Within-block products are unchanged and the mixed product gains \(2(v^tw)^2\). In a rational intermediate term the surviving visible quotient injects at each level into the nominal quotient and is zero beyond the step prefix. This gives zero positive excess, even with arbitrary finite multiplicities and existential rational witnesses.

### Why the first one-band version fails

For the two separate probes at \(e_i\) the lane rates add to zero. In the single-height model the common movement therefore leaves every corrected step rate zero. Adding the two separately measured slopes gives a function with squared norm four. Their disagreement is first order. More precision at the same heights cannot remove it. The signed example also fails the single-block product between \(e_1\) and \(e_1+2e_2\). Triangularity lets one change every negative coefficient to its absolute value when computing the rank of the step. The true product one then becomes two.

## Distributing the first variation

Subdivide every original band into \(2m\) equal fine bands indexed by \((b,j)\). On the positive cone generated by the signed probes denote evaluation of the \(b\)-th form against the block matrix \(X_j\) by \(p_{bj}(X_j)\). Use the rates
\[
  z_{\sigma,bj}=2m\,s_j\sigma_b p_{bj}(X_j),\qquad
  s_1=1,\quad s_2=-1,\qquad B=2m\sum_{b,j}p_{bj}(X_j).
\]
Repeat each old rational equation unchanged through all fine bands of its original interval. The rate ordering within each fine band is fixed for every allowed combination. The layer ranks of every kernel and projected term are therefore affine throughout the allowed part of the cone. The full-height components add independently in generic rank by scalar interpolation on disjoint bands. This realizes every restriction and projection simultaneously in one mass tape. The central point has exactly the original coarse rational ranks. The cost for the original term uses its original boundaries alone. The extra cost is bounded by \(2q\lambda B r_0\) because every finer restricted system contains the entire nominal system on the bottom fraction \(1-2\lambda B\).

Averaging the bit rates gives the same lane and step forms as before. For each step the nominal rank taken by an intermediate cut is independent of the finer label inside the old cell. Thus its measured rank increase is bounded above by its nominal rank times the averaged step score. Each rank is linear to first order on all the combinations in this cone, including the aggregate intersection and witness kernels. A common positive factor \(1+\lambda B+R\lambda^2\) permits the exact product of the two lane determinants, with the actual quadratic remainders added to the numerator heights and \(R\) bounding their coefficient sums. Changing one height by \(a\) changes a projected rank by at most \(|a|\). Hence the new layer ranks differ from their linear targets by an explicitly bounded quadratic amount, even if the determinant correction breaks a tie of rates.

### Later representatives and an exact failure

Repeating the full pattern in \(L\) equal periods yields a uniform bound for later choices, without controlling the locations of their endpoints. The normalized nominal amount \(u_\tau(t)\) of a step taken by an intermediate has values in \([0,1]\). Its measured excess is at most
\[
  w_\tau\int (Z_\tau(t)-F_\tau)u_\tau(t)\,dt.
\]
The first factor in the integral has zero mean on each period and absolute value at most \(2B\). Subtract one value of \(u_\tau\) on each period and sum the interior jumps. The total positive excess is at most \(2B\sum_\tau w_\tau\operatorname{Var}(u_\tau)/L\), with \(\operatorname{Var}\) here total variation in position. A bound on the number of boundaries suffices. A prescribed finite code bound permits including all these rational test systems before the ordinary measurement. This is useful when an earlier competitor list has a genuine bound of this type.

The test selecting the entire second-block half of the bands on each negative step in the first-block direction \(e_i\) violates the upper comparison. The derivative there is zero with the scalar correction. The nominal fraction taken is \(1/2\). The total excess is \(\mathbb E|f|/4\ge1/18\) by the second and fourth moments. This is a real measured failure if the later support has access to the fine tags. There is no proof that the later pencil terms in the original wall have a bounded variation description on these bands.

## A finite obstruction in the original rank language

For the two coordinate directions write \(x=C^1(e_1)\), \(y=C^2(e_1)\), \(c=x+y\), \(F=f^1(e_1)+f^2(e_1)\). The mixed tests imply \(\mathbb E F^2-\mathbb E c^2\ge2\beta-4\epsilon\). On each block sort lanes by its own score. Prefix rank increments give a coupling to steps. Clipping the lane test to \([-M,M]\) and summing by parts costs at most \(3M\eta\), including the possible mean error. The clipped computation bounds the step tail in second norm by \(\sqrt{\epsilon+6M\eta}+3T\), where \(T\) controls the corresponding lane tail. It uses no higher step moments.

Integrate the difference of the two calls on \([-2M,2M]\). The identity
\[
  \int_{-A}^A(z-t)_+\,dt=((z+A)^2-(|z|-A)_+^2)/2
\]
and a midpoint grid force a positive difference at one rational strike, uniform in the number of steps. On a high lift \(U\) the original lane fraction estimate bounds \(d(U)-t r(U)\) by the lane call. On a proposed low lift \(V\), projection to the steps bounds \(d(V)-t r(V)\) by the low-step total, up to the actual misclassification error and the two upper tests. For nominal complements with exact low grades it follows that a quotient \(P/(U+V)\) of nominal rank zero gains a positive first-order length. The intersection \(U\cap V\), also of nominal rank zero, has zero variation because it is a subterm of the full carrier and the lane fraction estimate applies to it. This distinguishes the two possible causes of a loss. At a specified small-enough displacement the missing quotient rank is at least \(h\beta_0/(8A)\) under the numerical tolerances in `b06:wltest`.

On a rational restriction flag an adapted basis supplies the nominal lifts. If \(Q\) projects to the low part along the high part, the missing dimension on active coordinates \(J\) equals the rank of the off-diagonal block \(Q[J^c,J]\). Its integral gives the rank loss directly as a sum of ordinary matrix readings. No choice of an idempotent in a general wall category is presumed.

## One four-point failure with witnesses

A complete restriction flag gives a nonnegative array \(p_{i\pi}\) between the step masses and the lane masses. Sort by the common rates \(c\) and use successive differences of the dimension increments of the active restriction flag. They are nonnegative because the earlier step quotient injects into each later one as more coordinates become active. Thus the common measured score is a conditional mean of \(c\), which has too small a second moment for the mixed test. A general projected system may have negative differences. For any signed array with the right marginals and the sum \(F'\) of clipped step scores the identity
\[
 \mathbb E F^2-\mathbb E c^2
   =\mathbb E(F-F')^2+2\sum_i F'_i(w_iF_i-\sum_\pi p_{i\pi}c_\pi)
      -\sum_{i,\pi}p_{i\pi}(F'_i-c_\pi)^2
\]
records exactly what must be paid for those negative entries.

A better comparison uses \(A_i=U_i(\mathrm{all})\) on the visible coordinates of a projected flag. The natural map from the active step to the step of \(A_i\cap L_J\) has kernel \((U_i(J)\cap A_{i-1})/U_{i-1}(J)\), a legitimate intermediate with nominal rank zero. The two step-dimension sums are both \(|J|\). Therefore twice the sum of these actual kernel dimensions bounds the absolute step discrepancy summed over the chain. The two separate upper tests pay for the two separate kernel sums. What remains is the cost of additivity at the combined displacement.

For a fixed equation kernel \(K\), the corrected difference \(m_K(z)\) is the minimum of \(\sum_{j\in D}z_j/N\) over coordinate bases \(D\) on \(K\). Order the coordinates by \(kx+y\) with \(k\) large enough that the same order works for \((k+1)x+y\) and \(x\). The four profile readings give
\[
 R_K(k,1)+R_K(1,1)-R_K(k+1,1)-R_K(0,1)
     =\lambda\{m_K(x+y)-m_K(x)-m_K(y)\}\ge0 .
\]
For an actual wall kernel on affine centres the inequality has the opposite sign by I, (7.40). A bordered shift needs the explicitly computed quadratic remainder.

Let \(p_i,q_i,b_i\) be the expressions in braces for the full equation kernel, witness-only kernel and kernel with extra visible condition \(v\in A_{i-1}\). The sum of absolute step additivity errors is at most \(2\sum_i(p_i+q_i)\). Twice the signed sum of additivity errors of the nominal containment intervals is \(2\sum_i(b_i-p_i)\). The full kernel contributions cancel. One direct sum of the witness-only and augmented kernels is therefore sufficient. At small errors positive mixed gain forces a four-point loss at least \(\lambda\beta_0/(8M)\). On the simple diagonal with two coordinates and opposite signs the four ranks are \(2/5,2/5,3/10,1/5\), for a loss \(1/10\).

The projected-image convention has a separate obstruction. Choose nested coordinate bases of the flag, by extending an independent list of coordinate functionals. The complement of the chosen basis at each step is a projected lane set with nominal rank zero. Its displaced dimension is the difference of the full step increment and the same increment projected to the indicated basis. The upper test bounds the discrepancy from the same fixed partition of coordinates in both blocks. This rules out the mixed gain without using the common displacement.

## A fifth direction and arbitrary subband orders

For the first-block list \(e_1,e_2,e_1+e_2,e_1-e_2,e_1+2e_2\) and the first four in the second block, a separation inequality applies. Write \(a_0,a_1,a_2\) for the half trace, half diagonal difference and off-diagonal coefficient of a quadratic form \(P\), and \(b_i\) for those of \(Q\). If \(P,Q\) are nonnegative on their respective lists then
\[
 a_1b_1+a_2b_2-2a_0b_0+P(e_1)Q(e_1-e_2)/16\le0 .
\]
It suffices to test the four corners of \(|b_i|\le b_0\), using \(3a_1-4a_2\le5a_0\) from the fifth direction. On \((v^tw)^2\) the linear functional has value \(1/16\). If the first block is a constant plus positive quadratic gaps on lane subsets, with the same expression on step projections, the second-block indicator inequalities yield just such a positive sum of products. This is already an obstruction with arbitrary grouped steps. It does not use later cuts accessing the fine partition.

An attempt to evade this by allowing the orders to change encounters a separate measured defect. Put \(s_\pi=\sum_v z_\pi(v)\) on a subband and measure
\[
 I(\pi,\rho)=\min(s_\pi,s_\rho)-\sum_v\min(z_\pi(v),z_\rho(v)).
\]
It is the sum of the reversals relative to the order of \(s\). Average over independent lane pairs and the subbands to get \(e\). Binning lanes by \(s\), replacing large bins by their means and merging small ones absorbs this defect with bounds independent of the number of lanes. The useful observation is that the step rate map contracts both mean absolute distance and maximum distance, by monotonicity on each grade and preservation of the total. The total deficit of the successive gaps of the large-bin means is at most \(e/\mu^2\) for the prescribed minimum bin mass \(\mu\). Add this deficit times the squared norm to the gaps. This yields a positive decomposition and the bound in `b06:wdapprox`. The rate bound only needs the measured average range, obtained from the full space, the all-equal kernel and the kernel of the sum of coordinates. Four translated rectangles on the identical direct sum of pair diagonal kernels yield total loss \(\lambda e\). A uniform bound on the average range therefore rules out this model at small errors even when the support grows. These inter-lane kernel equations are genuine additional assumptions for unrelated old generators.

## A support bound without ordinary linear algebra

For a prescribed support size \(L\), take \(v_t=(1,t)\), \(u_t=(-t,1)\) and positive coefficients \(a\in[1,2)\) on an \(N\)-by-\(N\) rational grid. By orthogonality the second moment of \(Q=C^1(v_t)+a C^2(u_t)\) is preserved. Sorting lanes by \(Q\) and testing the prefixes gives a separate coupling at each grid point, with small second-norm discrepancy. For each fixed step and fixed representative lane pair the difference in scores is a polynomial of degree two in \(t\) and degree one in \(a\). Elementary interpolation bounds the number of grid points where its value times \(192N^2\) fails to dominate the difference of the two diagonal entry errors by \(5N\). A union over the support of one side followed by averaging in the other marginal costs only \(5L/N\). The signed diagonal variable \(X=C^1(e_1)-C^2(e_1)\) must therefore have nearly the step second moment. The mixed gain requires that second moment to fall by \(2\beta\). The resulting finite obstruction applies also to concentration near \(L\) pairs outside a small exceptional mass. It leaves open increasing both supports with the menu and accuracy, as allowed by the source.
