# Research notes on ordinary motion, projected heights and mixed losses

These notes accompany the seven local article fragments beginning with `teams/16/transport.tex` and ending with `teams/16/mixed-loss.tex`. The purpose is to calculate the original width, low and high comparisons in a common arithmetic system. The exact hypotheses, source locations and verification record are in `teams/16/transport-review.md`.

## What to carry across specialization

A projected system has equations \(Cx+Dy=0\) with integral coefficients of log size \(O(n)\) over one fixed number field. The free variables, bound variables and equations each number \(O(l)\), with \(\log(2+l)=o(n)\). Denote the projection of the field kernel by \(V\). At a place with valuation ring \(O\) let \(V_O\) be the intersection of that projection with the integral lattice. The candidate local answer is \(V_O[B]\) for the coefficient module of the bar.

A literal computation after reduction can be arbitrarily wrong on a short bar. Even the equation \(p^k x=0\) has the entire literal kernel at exponent \(k\). The generic kernel is zero. This is also an error in treating elimination by a nonunit pivot as an isomorphism of the digit modules.

There are two finite index contributions in the comparison with the literal answer.

* The projection of the integral kernel can miss part of \(V_O\). Sending \(x\) to \(Cx\) modulo the image of \(D\) injects this lost quotient into the saturation quotient of \(D\).
* The reduced kernel can be larger than the image of the integral kernel. Its excess comes from the nonzero Smith factors of the stacked row \((C,D)\).

Each index contributes at most the number of generators of \(B\) times its valuation length. On the actual scalar or ramified station that number is bounded by branch degree times multiplicity. The bound is independent of the duration. Norms of nonzero maximal minors control the sum of the orders. One must distinguish the amount of arithmetic precision needed to find a frame from the size of the frame supplied as a test. The former can be \(O(nl)\) or larger in a fixed normalization. The latter uses only the digit precision of the bar, \(O(n)\) for fixed duration.

The image of the saturated arithmetic cut and the literal answer differ by the two isogeny losses of the stacked row followed by a projection. Those losses again have a fixed bound. On an \(mh\) bar the distance between the arithmetic cut and the direct summand dominates the sum of its graded distances on the \(m\) translated length-\(h\) intervals. Those grades are the original short answers on both sides, so \(m\Delta_h\le C\). The comparison holds to arbitrary precision with a finite \(m\) chosen after \(h\) and the cost bound. The literal intermediate kernel need not have translated grades. This proves the exact specialization and quotient formulas in **b16:tsaturation**. The argument also explains why equality of a joint score law requires more than individual saturation. Lines can coincide at a bad minor. There is a one-sided inequality on the two-flag hinges in **b16:tcommon**.

## Motion and the order of the tests

The high interpolation is chosen once for each pair of lists of integer nodes. For size \(nR\), relative span at most \(CnD/\lambda\), \(R\ge D\lambda\), the Lagrange row cost and the matching inverse cost are at most
\[
                   x_R=R\log(12C/\lambda^2).
\]
Integral inverses here follow from the binomial basis on consecutive nodes. There is no inverse of a general integral matrix hidden in this step. For the packet take \(d_{Rp}=R/(6p)\), \(Z_R=\sum_p d_{Rp}\log p\). The relevant contraction requires \(x_R/Z_R<1\), with the quantitative application using at most \(1/9\). A large count of primes alone gives no such bound.

The key reverse estimate uses one quotient \(X\to (EX+S_*Y)/S_*Y\), dividing out its kernel. The summed local cokernel lengths are bounded by the one degree loss of that map. The extra width \(x\) is represented by a single radix \(S_*\) away from the sampled packet. Its own lens calculates the increase of the target degree. Hence in the stable case the gain in the horizontal directed rank pays
\[
 (Z-x)\Lambda(EX:Y)
        \le \sum_p |E X_p:Y_p|+2D_0-d_0(X)-d_0(Y).
\]
The finite-error form retains the leakage of \(S_*Y\), horizontal partition and long-bar costs. The normalized hinge error is at most \(2A(2D_0+B_X+B_Y)/(\nu Z)\) and the square version uses \(8A^2\). This argument uses the same \(E\) at every prime. A family of unrelated good local choices would fail to give the single degree loss.

A second issue is that a table of \(N\) varying spectator entries is one numerical operation. A proof by exchanging entries until every table is constant generally loses a factor of order \(\log N\). The entropy example in `teams/16/transport.tex` shows that qualitative pointwise exchange is insufficient for a varying length.

For actual submodules of \(M_0^N\) use one indeterminate matrix of spectator scalars. Put \(m=\dim_{\mathbb F_p}M/pM\). If \(r_X\) is the worst directed leakage by any scalar matrix, the image of that indeterminate matrix on \(X\) modulo \(X\) has length at most \(r_X+v_p(m!)\). The factorial comes from integral finite differences applied to the maximal minors. At this indeterminate point a perturbation by any matrix unit takes the kernel into that image. To prove this on a module over a valuation ring, take a column combination with zero value at the original matrix, then inspect the linear term of every maximal minor containing that combination. A minimum-order minor spans the full image lattice. This gives the inclusion by Cramer's rule without selecting eigenvectors in the ring. Matrix units applied to the kernel span all repeated copies of the sum of its projections. Thus both directed errors in replacing \(X\) by a repeated submodule are at most \(r_X+v_p(m!)\) after one scalar extension. The calculation uses rational functions over a localized polynomial ring. No descent is needed for this length comparison.

On a free depth-\(e\) lens the factorial term in the fraction is at most \(1/(e(p-1))\). On a nonfree module the relevant quantity is the actual number of generators divided by length. A shorter sublist can increase the relative error by the reciprocal of its fraction. A uniform repeated-module estimate supplies the varying-table comparison of **b16:ttable**. An arbitrary arithmetic predicate still needs a representative or a separate quantitative replacement theorem.

The adjacent-chunk iteration in **b16:tmotion** uses this estimate and the common residue representatives in the finite Cauchy interpolation of **b17:cauchy**. The power \(p^u\) clearing the short interpolation denominators can use \(u=O(\log n)\), and the width-\(d\) lens has exponent asymptotic to \(nd\) for fixed \(d>0\). The error \(2u/e\) disappears in the inner comparison. The dyadic list length and the packet must be fixed first. The remaining exogenous tests are the congruent-shift displacement and gate composition, the uniform input height and stability, and the full-depth shear predictions on one family. **b16:tpacket** then gives two-sided horizontal bounds. This conditional statement is stronger than a separate pointwise displacement assertion and weaker than constructing all the elliptic gates.

There is a simple restriction on what coefficient flags can do. If the same projected coefficient cuts and the same field action are used on every radial subband, the generic pair ranks are the same field ranks there. The two-flag statistic is constant along the subbands. A change of the desired prediction by \(c\) between two subbands costs at least \(c/2\) on one. Thus the saturation lemma by itself cannot give a radially varying angular law.

## Section ranks without a bounded inverse

A centered residue system of order \(N\) is not a finite additive model with all numerical arrows exact. The small-carry rule is essential. For a kernel lattice in rational coordinates, choose a basis with lengths \(h_j\) controlled by the successive minima. A natural short register for basis coordinate \(j\) has order \(\max(1,\lfloor N/h_j\rfloor)\). The inverse coordinate functionals can have very large entries. Bounding each separately introduces an inadmissible factor depending exponentially on the rank.

The correction in **b16:skernel** projects orthogonally onto the kernel and rounds the coordinates of the projection in the lattice basis. The residual is unchanged on a lattice coset, so it factors through the exact integer row image. The wrap quotients are counted jointly in unit cells after rescaling each coefficient by its corresponding basis length divided by the box width. A maximal row minor of the normalized basis has volume at least the covolume divided by the product of the basis lengths and the square root of the number of row minors. This bounds the number of cells by a volume comparison. The loss in the total logarithm is \(O(D\log(2+D))\) in \(D=dl\) integer coordinates, harmless after division by \(nD\). This gives a retraction in the neutral chart and the exact truncated rank
\[
              \lim\frac1{nD}\sum_j(\log N-\log h_j)_+ .
\]
When all directions have generators of cost at most \(c_-\), a width \(W\ge c_-\) sees the full logarithmic covolume as the rank deficit. Equations of cost \(c_+\) and \(T\ge W+c_+\) identify this kernel with the actual high preimage. The further condition \(W\ge\sum m_i+c_-\) lifts the whole product of the low center images. Arbitrary additional masks restrict that product independently at this stage.

A separate argument computes the slot degree. Choose field-independent shortest vectors \(b_j\) in the kernel with lengths \(h_j\). The lower price estimate orders the generators by their costs. The upper one uses integral rows \(L\) satisfying
\[
                Lb_j\equiv0\pmod {p^{\lfloor(nc+\log h_j)/\log p\rfloor}} .
\]
In the projection off the annihilator the covolume of these rows is at most \(\exp(ncdk+O(l\log l))\), because the dual denominator is precisely the covolume of the kernel up to fixed trace-coordinate factors. Every nonzero projected row has length at least \(\exp(nc)/(C_Klp)\). Thus rows of cost \(c+\eta\) recover all but \(O_K(l\log(2+l)/(n\eta))\) field directions. The local index of the generator arrow is negligible in the same normalization. The composed arrow loses the prescribed radix amounts, which can consequently be charged on the second arrow. Both sides of the price identity are now obtained on the actual slots.

This also produces the neutral row deficit for a commuting pencil in **b16:spencil**. The lattice of the integer kernel of \(R=(U,V)\) has covolume \(\sqrt{\det RR^{\mathsf t}}/[\mathbb Z^D:R\mathbb Z^{2D}]\). Its columns from \((-V,U)^{\mathsf t}\) give the last minimum bound. Two local spectral estimates bound the archimedean volume expansion and the saturation index of this column. This suffices for **b16:sspectral** with error at most \(2\delta\). The proof of **b14:gpencil** can apply this row cost before taking simultaneous inverse images, whereas **b14:gcolumn** calculates a related height change on the lower-sign subspace itself. Both require the stated spectral basis and finite-place estimates.

## Projected systems and the order of the widths

The line \((1,m,\ldots,m^{l-1})\), \(\log m/n\to c>0\), has rank fraction tending to zero and raw normalized height tending to \(c\). Its equations have bounded cost. No rank-zero generic subobject has that positive price. This is an explicit failure of unregularized height on all projected systems.

For each penalty \(c\), minimize \(h(W)+c\partial(V,W)\) and take the largest minimizer \(V_c\). Both terms are submodular on pairs of arguments. The choice is order preserving in \(V\). Comparison with smaller subspaces bounds every quotient covolume by an exponential with exponent \(nc\) times the deleted rational dimension. Repeatedly take a short vector in an orthogonal projection, lift and reduce by previously chosen integral multiples in reverse order of orthogonalization. The rational dual with the transposed field action gives equations with the same bound. Polynomial factors in \(dl\) suffice. Thus the two short presentations required for the tape and slot arguments are automatic on \(V_c\). Testing with the same minimizer at penalty \(c/2\) gives
\[
        c\partial(V,V_c)\le2\{h_c(V)-h_{c/2}(V)\}.
\]
The right side tends to zero on each fixed family with bounded raw heights. Supermodularity of degree and short arrows in both directions give the upper price for the original \(V\). Upper semicontinuity of degree in rank gives the lower price. Consequently the exact slot formula has the relaxed height \(\sup_c\lim h_c\), and the signed rank intercept on widths of order \(c\) tends to the same answer.

The next difficulty is that a principal filtration of weighted intersections can have many values on a growing field space. Choosing one width after a fine grid, then demanding that the width times the mesh be tiny, is circular. The first repair is the area bound **b16:parea**. Write \(Y(b)\) for the largest maximizer of \(\sum_i w_i r(U\cap Z_i)-b r(U)\). On a grade of slope \(b\) the weighted restriction to each subspace has rank at most \(b\) times its rank, with equality on the full grade. The relative height on that grade is submodular and can be negative. Taking successive minimum incremental slopes gives a lower bound on each relative height by a nondecreasing linear combination of chain grades. Summing by parts against the weighted restrictions uses the rank inequality with the correct sign. Over all grades the result is
\[
                     \int h(Y(b))\,db\le\sum_iw_i h(Z_i).
\]
For rational weights of common denominator \(q\) the breakpoints are separated by at least \((ql)^{-2}\), so even the exact optimizer can be found by a finite lattice enumeration. This avoids deciding an unbounded field feasibility problem.

For the second repair choose a short penalty \(u\) by the integrated area of the relaxed optimizers. Only then choose the coarse score mesh \(s\). With a single shift shared across thresholds the sampled cuts at a large cost \(c\) have small integrated height difference at penalties \(c,u\), and the sum of their rank movements times \(T=2qc\) is small. The latter average uses the most recent dyadic increment divided by \(s\). It is here that \(c\) must be chosen after \(s\). The raw optimizing spaces are used only as numerical witnesses. Every required chart arrow comes from a bounded presentation.

## The extra subdivision inside a global change

On one coarse change \(P\subseteq Q\), the high objective is the expected charged degree plus the comparator reward. Add a scalar tilt \(\alpha\) times the length above \(P\). The two extreme tilts correspond to the two sampled rank objectives. The high scalar perturbation and generic comparison give deterministic near maximizers. They also give an array bound against the same deterministic supremum after paying the resampling allowance. For the latter choose a near maximizer of the array objective less its allowance, then replace the draw at a slot only for that slot's charge. A quadratic rank perturbation controls the two leakage terms for the old and replaced cuts and their meet. This is the step using **b14:smax** and the earlier high repetition calculation.

Subdivide the tilt interval into \(N\) equal parts of size \(v\). Use nested deterministic near maximizers \(P=J_0,\ldots,J_N=Q\) selected independently of the actual draw. Intermediate low lifts are unnecessary. With all masks fixed in this one step, the global quotient estimate applies on each interval. Its rank term is an exact summation by parts. Put \(D_M(J)=W|J|/T-|K(J,M)|\) and \(U_j=J_{j-1}+fK(J_j,M)\). Then
\[
 \sum_j (j-1)v\big\{|U_j|-|J_{j-1}|-(W/T)(|J_j|-|J_{j-1}|)\big\}
       = v\sum_{j=1}^{N-1}\{D_M(J_j)-D_M(Q)\}.
\]
A bound by the whole width on the right would reintroduce the original circular choice. Instead include the radix of width \(u\) among the scalar tests. Its almost-invariance gives the lower chord between widths \(u,T\) for the unmasked preimage deficit at \(W\). At \(u\) the clipped length computed with the original equations bounds the penalty-height \(h_u(Q)\) below the deficit, regardless of the last minimum of \(Q\). The smaller endpoint \(P\) supplies the common product of mask images. Thus each term on the right costs at most a height difference, a \(1/q\) share of the height, \(u(|Q|-|P|)/T\), the actual change of mask ranks, and the fixed scalar error.

The result after summing the coarse changes has errors bounded by the following quantities with constants fixed by the original targets.

* The total endpoint error is controlled by \(T\sum_z d_z+Tg d_*\) for \(g\) coarse steps, plus the last high errors. The distances refer to the penalties on the optimizing cuts and the fixed original cuts respectively.
* The interpolation error consists of the sampled integrated height difference at \(c,u\), the area divided by \(q\), and a term proportional to \(s(u+2m)\) for total ordinary length \(m\). The remaining term is \(WKs/N\), with \(K\) the sum of the objective weights.
* Resampling uses the same replaced slot throughout the sweep and all substeps. The change of the image at that slot bounds the directed change of each \(U_j\) because the kernels of its own evaluation agree on both draws. These changes telescope. The cost is \(\sum_i p_i n_i m_i\), with no factor \(N\).
* Only the coarse thresholds are used to tighten the ordinary masks. The grid includes the outside tails where the global cut is constant but the masks can change. Omitting those tails would give a wrong trace correction.

The order is therefore \(q,u,s,c,N\), then the high parameters, then the inner measurements with the original numerical records retained. The companion price and packing formula in **b16:qmain** keeps the whole signed trace contribution of **b18:trcor**. The sign of the additional common shift costs at most its size times \(m\), because the unmasked endpoint heights telescope to zero.

## Endogenous increments and a one-chain alternative

The affine denial comparison is only used on \(Q/P\). A strict literal displacement by less than the radius ensures the target scores on this grade fall inside the two tested extremes. Outside grades are irrelevant. After restriction only partial masks need an arbitrary join bound. Equal restricted masks share one charge once their fixed specialization errors are paid. This is the form of the smallness requirement in **b16:krho**.

A different argument is available with one chain \(P=R_0\le\cdots\le R_d=Q\). For an arbitrary high maximizer \(U\) put \(A_j=U\cap R_j\), \(B_j=A_j+R_{j-1}\). At one prime the missing part in the projected join of \(A_j,R_{j-1}\) gives the defect of a graded pivot. The sum over grades and all those primes is bounded by
\[
 d_B(P)-d_B(U)+\sum_j(d_B(B_j)-d_B(R_{j-1})).
\]
The last sum has an arbitrarily small upper bound at fixed \(d\). At each prime the coefficient of any one defect is at most the probability of activation of its sole slot. This pays all pivots with one degree of \(U\). The remaining test is the positive part of the scalar objective on each grade, with a stated error for any indicators treating partly present cuts as absent. On a common apartment the pure scalar maximum is attained on the positive cells. The needed prefixes are sums of intersections obtained by ordering the positive membership lists by reverse inclusion. Their number depends only on the original labels. The same argument tolerates the rank changes of the sampled cuts, even if penalty minimization destroys the apartment. It removes the smallness condition on the total activation probabilities for this case.

For the prescription of **b18:agprincipal**, start with centered \(J,G_i\), \(\|G_i\|_\infty\le D_i-\gamma\). Select the raw principal filtration of
\[
        R(U)=\langle J,\mathbf1_U\rangle+
                     \sum_i t_i\langle G_i,\mathbf1_U\rangle .
\]
At \(z\) use a common shifted level \(\lambda z-\theta\), then the penalty. The resulting center \(Y\) determines the actual targets \(F_i=Y+G_i\) using pair apartments. Their cuts are finite projected systems even if no uniform short equations are supplied for the sums. The actual returns equal \(Y\) because the low evaluations are jointly onto its copies and the literal radii hold. For the high objective the denial at grade \(y=z-s\) of an increment \(v\) has probability \(a_i(D_i+s-v)\). Thus the needed correction in the comparator is \(\theta+(\sum_i t_i-\lambda)s\), with tilt range \(\lambda s\). The correction can have either sign. The same subdivision works.

Keep the comparator and target pairing graded by \(Y\) in the slot gain. The first comparison in **b16:kinc** includes the nonnegative sorting drop \(\mathcal D_i=H(Y)+H(G_i)-H(Y+G_i)\). A direct sum of local join losses on a disjoint family of ordinary readings is bounded by the drop of the same relaxed height, by the slot degree formula. Sorting and then applying the two-direction comparison of **b18:agpolarize** absorbs its cost when \(d_*\max_i p_i\le1\). The second comparison then only uses the original saturated node pairs of the increments. The whole-degree term and the resampling and thinning costs remain explicit.

The sampled center can be removed from a lower test by retaining finitely many windows of the raw filtration and a fixed penalty observation of its integrated height. The ungraded pairing is always a valid lower bound for the graded one. No uniform avoidance of atoms is necessary for the window version since it pays the actual rank drops across the windows.

There is also an upper test. The area lemma applies to \(h_u\) itself by submodularity. Thus the limiting height of the raw principal chain is at most \(H(J)+\sum t_i H(G_i)\). On each sampled raw grade use upper optimality on the induced successive \(G_i\) cuts and lower optimality on the whole grade for its bottom score. Grading increases all \(G_i,G_l\) pairings. It follows that the signed gain in **b16:kgain** is bounded above, to arbitrary precision, by
\[
                    -\sum_{i,l} q_i t_l\langle G_i,G_l\rangle.
\]
In particular independent centered generic increments have the wrong sign for the positive gain test. The conclusion is specific to this prescription. A motion in several interacting registers need not have this form.

## Exact mixed arithmetic loss

A mixed column at one prime has vertical costs \(a_j\) and horizontal costs \(b_j\). At a radius \(s\), write \(z_j=s b_j,\ x_j=a_j,\ u=t\log p\) for thickness \(t\). There is a direct exact calculation of its joint kernel.

Start at the finite bar \(O[T]/(T^N,(p-T^d)^q)\). On an end interval of length \(c_j\) the kernel of the horizontal piece is the ideal \(T^{N-c_j}\). Thus the joint kernel is the annihilator of all \(p^{e_j}T^{c_j}\). The pairing by the top coefficient of \(xy/(p-T^d)^q\) modulo \(O\) is perfect and identifies its length with the quotient by this monomial ideal. Group the degrees modulo \(d\). In each group the variable \(Y=T^d\) has the single relation \((p-Y)^q\), a cutoff \(Y^m\) and the monomial ideal. The cutoff is another point of vertical cost zero.

In the basis \(1,Y-p,\ldots,(Y-p)^{q-1}\), the relevant column at position \(i\) is the expansion of \(p^{w_i}Y^i\), \(w_i=\min_{j:b_j\le i}e_j\) with \(b_j\) now the integer start of that residue. The maximal minors give a minimum of the cost sum \(\sum (i+w_i)-\binom q2\) plus the order of a Vandermonde determinant divided by \(\prod_{j<q}j!\). Choose the \(q\) least costs. The chosen indices form at most one initial run per plateau of \(w_i\). Each earlier run contributes at most one extra congruence for every prime power to the factorial count. Thus the order term is at most \(kq\lfloor\log_p L\rfloor\) with \(k\) points and the explicit finite index cutoff \(L\). This removes a possible order \(q^2\) error that a crude product-of-differences bound would incur.

After scaling, sort the ramps of \(y+\min_{z_j\le y}x_j\). Select the least \(u\) units of length and subtract \(u^2/2\) from the integral of their values. Denote the result by \(\mathcal R_u(z,x)\). There is one scalar level at which to cut each ramp. In the discrete version the continuous allocation differs by at most \(k/2\) in the cost, because all fractional endpoints have the same derivative and the sum of the rounding changes is zero. The analytic loss per unit of ordinary mass is exactly \(\mathcal R_u/(su)\). A finite duration adds one further point \((sH,0)\). For a stabilized bar the gap below \(\min_j(a_j/s+b_j)\) is at most \((1-1/k)u/(2s)\). This pointwise bound is sharp.

For a single vertical cost \(x\) through duration \(b\), the only starts are \(0,z=bs\), with costs \(x,0\). The answer before division by \(su\) is
\[
       u\min(x,z)-\tfrac14\{(u-|x-z|)_+^2-(u-x-z)_+^2\}.
\]
When the three lengths are sides of a triangle this is a quadratic in the three variables. Otherwise it is the product of the two smaller lengths. In particular the result varies continuously across the thickness transition and coincides with the concentrated loss in **b19m:sharp**.

For arbitrary transported subcuts it would be incorrect to assign the loss proportionally. On the first outer grade the kernel retained on an end interval of duration \(c\le b\) has length \(R_p(c)=K_p(x,c)\). On the last grade use instead the projection of the long-bar cokernel to the short one. The corresponding contribution of a subinterval of rank \(r\) is at most \(rc\), and the complementary total is bounded by \(R_p(b)-R_p(c)\). At \(c=R_p(b)/m\) this improves the proportional error bound to \(R_p(b)-R_p(R_p(b)/m)\). The identities on shorter bars only use the scalar filtration and the unit changes at the other factor primes. Full degree measurement is used at the long bars.

## An obstruction on the individual principal grades

The actual low charges can be bounded above without assuming a small sum of weights on the distinct masks if the *restrictions* of the original flags to each grade of their weighted principal filtration have a common apartment. This includes one-dimensional principal grades even if the original flags had no common basis. The ordinary high test is also available in this class. The two comparisons serve different purposes.

For the construction, write the rank objective as a bottom scalar plus \(\sum_a w_a r(U\cap C_a)\) with \(w_a>0\). On a principal tie of value \(v\), each coordinate in an apartment has weight at most \(v\) after the bottom scalar is restored. All these weights must equal \(v\) by equality on the whole tie. Thus the possible principal scores belong to a fixed finite list. Once \(P\) is the strict upper cut at \(v\), consider
\[
                         \bigcap_{a\in S}(P+C_a)
\]
for every membership list of total weight \(v\) including the bottom scalar. Every such intersection is itself optimal at \(v\), since its increment above \(P\) contributes fully to every term in the list. The sum therefore lies in the non-strict upper cut, and equality follows by the coordinate description on that grade. This reconstructs a finite chain of prefixes of all the individual cells. No basis satisfying global height bounds has been chosen.

Write \(L\) for the linear price assigning each successive cell the difference of the relaxed heights of its endpoints. For any input cut \(A\) constant on the cells, \(H(A)-L(A)\) is a sum of nonnegative defects of the pairs \(A\cap R_j,R_{j-1}\) over present cells. At one node the rank missing from a present cell under local grading is bounded by the local join defect of that pair. The sum of these defects over a disjoint list of reads is at most \(n_i(H(A)-L(A))\) by the relaxed slot price. The excess on the absent cells equals the amount missing on present cells, so the symmetric error has an extra factor of two. Integrate this estimate over the upper cuts of the input flags.

For the polarized charge use that estimate on the increments. For the actual charge before thinning first grade by the same chain and then use it on the targets themselves. On a node the center is constant on each grade and the displacement of the other end of either product is bounded by its radius \(D_l\). The cost multiplier at end \(i\) is bounded by \(d_*\max_l p_l\) by \(a_lD_l=p_l/2\). The sum of the nonlinear parts of the heights pays all these changes when that multiplier is at most one. This uses one chain regardless of the number of observed masks. The initial arithmetic center converges to the raw finite projected chain as the penalty increases on the chosen common grid. A lower bound on the limiting height of the targets suffices because it occurs with a minus sign.

The remaining quantity is computed on one Gram matrix \(M_{il}=\sum_h r_h g_{ih}g_{lh}\) of the constant increments on these grades. It is
\[
 \sum_{e=(i,l)}a_i a_l m_e(D_iD_l+M_{il})
                  -\sum_{i,l}q_i t_l M_{il}-HV.
\]
Under the two-band profile and scalar estimate of **b18:agordinarycap** it is bounded above by \(2^{60}h^2B^2/L\). At \(h=1\) the requested positive lower margin cannot hold for this class. This includes the actual continuous unthinned charge, putatively favorable sorting savings, and an unlimited finite list of masks. For the general noncommuting case **b18:agrelaxed** gives a different bound under its catalog, trimming and simultaneous numerical assumptions. Neither argument rules out arbitrary elliptic motion on noncoefficient registers.

## Remaining mathematical decisions

The seven fragments make several exact calculations on the arithmetic chart. The unresolved implication is the simultaneous use of an elliptic motion with the required signed gain and angular laws, at the scales of the original rank argument. The restrictions on generic pairings and radial dependence are useful checks before trying a proposed motion. General projected masks that lie outside both high conditions still need a successful chain test or another bound for the high shortfall. The mixed kernel formula gives precise scalar rebates in that search. Identifying them with the desired motion of a general non-scalar elliptic operator would require the actual maps and their factorization on the same intervals.
