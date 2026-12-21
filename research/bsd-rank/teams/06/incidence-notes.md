# Angular incidence and section choices

Working derivations, 20 December 2026. The article is the thirteen `incidence-*.tex` fragments. `incidence-review.md` gives the dependency and verification record. All lengths below are in the normalizations of the corresponding fragment.

## What information passes down to the old experiment?

I started with two places where a direct replacement of an infinite law by a finite table seemed too strong.

* On a vertical cut at a given frequency, its value on the intersection with an arbitrary earlier subobject is needed. Applying the diagonal estimate (6.8) separately to those intersections would require a different theorem. The estimate in I is for an ambient diagonal.
* On the short term, a cost picked by a label on one side is added over both labels. A proof by calibrating every pair of labels would require conditioning on cells of arbitrarily small relative length, preserving full experiments on both sides there. This also introduces an order problem. The tolerance for a first partition would depend on the complexity of the second partition, which would then need to work on a system containing the first.

Here is a small obstruction to the first shortcut. In a two-dimensional binary space take lines \(A,B,C\) with generators \((1,0),(0,1),(1,1)\). Cut the ambient first by \(A\) and then by \(B\). The grades have a unit in each opposite corner. For the subspace \(C\), its first grade at \(A\) vanishes and its last grade is the whole quotient. There it coincides with the image of \(B\). So its length is assigned to the last \(A\), first \(B\) corner. Reversing the order gives first \(A\), last \(B\). Even a perfect ambient rank calculation cannot justify interchanging the two induced filtrations. The workaround uses one filtration order for all lower estimates and only the trivial earlier filtration for a total upper bound. Comparing the sum of actual lower estimates against this total gives the missing relative estimates.

For a subband and age piece \(i\) of earlier filtration mass \(m_i\), choose \(c_i\) on a fine mesh by rounding up \(B/(a\nu_i^-)\). Use \(w_i=m_i/c_i\). Thus \(\sum w_ic_i\le1\) regardless of the length of the earlier flag. At threshold \(T\) take \(s_i=\lfloor(T-v_i)_+\rfloor_h\). In the comparison \(r=Lc_i\), the effective frequency \(B/(ac_i)\) is no larger than the true one. Lifting packet projections gives \(Y_{i,L}\ge |R_{Lc_i}(s_i)|\) on the grade. Summing the upper estimate at \(LB\) once gives

\[
 \sum_i w_i (Y_{i,L}-(1+Lc_i)s_i)\le 4(L+1)h .
\]

This is a signed estimate. For a usable upper bound on every earlier grade I need the negative part at \(L=1\) to be small in sum. Write \(D_r(s)=|R_r(s)|-(1+r)s\). At each individual piece select a numerical finite set of labels. Deleting any one good label loses at most \(h^2\) for every test. The estimate on the number of exceptions follows by summing the deletion losses in each join. Shortening followed by recovery of a single rectangle loses at most \(2h^2\) per step of \(D\). With \(q=1/n,d=q^2,h=d^4,M=d^{-2}\), the weighted downward variation up to \(Mc_i\) is at most \(2Mh\). The two endpoints now control the upward variation as well. Summing over at most \(1/d\) thresholds and averaging over \([U-1,U]\) gives a single interval of weighted variation at most \(8d\).

At the chosen interval the triangle at \(z=s+jd\) just below \(2s\) has intersection at least \(zs-s^2/2-d-2V_i\) with the large join, where \(V_i\) measures the piece's total variation there. Shortening to \(2s\) preserves this estimate. Reflect about four good fixed labels. Subtracting the triangle length from twice the lower estimate contributes at least \(s^2-3d-4V_i\) at each fixed label. Independently, \(1/h\) nonfixed labels contribute \(2(s-h)\) to the sum of the two reflected joins. Therefore

\[
 D_{2s}(s)\ge-7d-8V_i,\qquad
 L_i=(10+c_i)d+8V_i+2Mc_i h,\qquad
 \sum_i w_i L_i\le 200d .
\]

The error for the positive part of the ambient comparison is now \(201d\). To handle a sloping boundary, approximate its nonincreasing pure threshold separately on the age mesh. On the upper side the earlier filtration is trivial and different \(T\)'s can be added over their age pieces, charging \(201d\) once per distinct \(T\). On the lower side all earlier filtration pieces have the same error budget. The final change from \(B\) to \(C\) uses fresh labels over the difference and subtracts their kernel rank. All earlier cut tests can use one list of generators because their labels can be united and lower bounds increase. This is the point of retaining the packet lifts as actual intersections before projecting to a grade.

## Reading the signed entries

For ordered clauses \(A_k\) increasing and \(W_k\) decreasing, the intersection of the new summand \(A_k\cap W_k\) with the previous sum is exactly \(A_{k-1}\cap W_k\). The inclusion from above uses containment of every previous summand in \(A_{k-1}\), and the reverse inclusion uses the preceding summand. This explains why telescoping the flag works in a modular lattice. Arbitrary distributivity would already fail for the three lines above. Compare the lengths with the rectangles using the same earlier filtration. Induction on the number of axes now gives the conditional product of the threshold uniforms, retaining common time and age. The separate extension to pencil labels uses the two-arrow complete cover on each old grade, then the two independent affine evaluations. For an additional active trial both signs are evaluated on the same extension with its principal and pencil tests. Factoring the unmarked cone alone would leave the mixed line rank unidentified.

The contraction used to read the signed pair takes three large integral multiples of a signed sum of two axes. At one intermediate line the integral instance of (6.8), with subbands retained, bounds growth by a linear polynomial. The second difference divided by the square of the spacing can therefore be made as small as desired. This is done after increasing the starting diagonal to dominate all the indicated perturbations. At a trial \(i\) put \(D_i=(e_i-\lambda_i u)_+/\nu\), \(b_i=\delta^2/(64\sqrt{a_i C_i})\). The difference of the two signed indicators divided by \(-4b_i\) reads the component of \(V_i\) against a quaternion basis element in the stated sign convention. For the references use \(X_i=V_i/(\sqrt\nu D_i)\). The lower thickness bound is imposed on the references. Dividing by the corresponding factor for a fresh test would be invalid if its cone touches the edge. Instead use the mixed identity

\[
       \int_J X_i\cdot V_*=\int_J\sqrt\nu D_* .
\]

The pair and four-distinct-position tests for the reference averages continue to use the normalized variables. This distinction is also needed when the same empirical law is used for several active cones.

## Restrict all witnesses, then sum

Let \(F=pK\subset X\) with \(K\subset X\oplus Z\). For a list \(A_i\) on each sort set \(o_X=\sum|A_i^X|-|\sum A_i^X|\) and \(b_X(V)=|V|-\sum|V\cap A_i^X|+o_X\). The overlap is the rank of the addition kernel. Restricting that kernel proves \(b\ge0\). With the same notation on the witness sort,
\[
 F_i=p(K\cap(A_i^X\oplus A_i^Z)),\qquad
 \sum|F_i|=|F|+o_X-b(K)+b_Z(K\cap Z).
\]
This proves the useful one-sided bound and also \(b_X(F)\le b(K)\). Restricting only the retained variables can enlarge the measured total. For instance with two independent coordinate axes in \(X=Z\), restrict the graph of the coordinate swap. Both resulting graphs vanish whereas the original projection is \(X\). This is why the deficit test is on the system with witnesses. For an implication the same argument uses the joint system with retained variables identified and both witness lists present.

Write \(C_{ij}=A_i\cap B_j\). Factor the addition through \(B_j\). The resulting bound is
\[
 b^C(V)\le b^B(V)+\sum_j b^A(V\cap B_j).
\]
For the marginal with \(i\) fixed, the sum over \(j\) cannot exceed \(|F_i^A|+o_X^B\). Compare totals to bound the negative part after summing over \(i\). The absolute discrepancy is at most \(b^C(K)+o_X^A+2s o_X^B\), \(s\) the first label count. The opposite marginal bound follows by its own sum. The label counts can be bounded before the empirical block lengths are chosen by grouping possible fine representatives in a fixed shifted cube mesh. Thus select \(B\) first to work on original systems, then \(A\) on those systems and their restrictions to \(B_j\). The bound for the opposite marginal needs no extra compatibility of \(B\) with the newly selected \(A\). Realizing this order requires fresh positions and the old crossing comparisons in the article.

There are two further ordering issues.

1. The pure probe proof with a reserve of \(m\) copies appeared to require restoring a list whose size depends on \(m\). On a frame where \({\bf E}\overline U_m^2\le\lambda^2\) and \(|U|\le20\), exchangeability gives \({\bf E}U_1U_2\le2\lambda^2\). For \(l\) disjoint positions \({\bf E}\overline U_l^2\le400/l+2\lambda^2\). Hence the tests use a second reserve of size \(l\ge2^{15}/\omega^2\), fixed before the larger block. The forward comparison followed by positivity in the returned measurements permits arbitrary bounded signs on the cells. Their summed absolute errors are therefore bounded. The old coefficient representing the selected frame must be present in the restored tests.
2. For the active mixed reading at a fixed high diagonal, start with \(U(W)\) obtained from the old principal rectangles and the active condition on each mixed line \(W\). The old principal and pencil filtration calculations determine these ranks, and exactness of the extension identifies their images with the mixed evaluations of the old condition on the active cone. A diagonal equality at one line would leave open whether a different positive image had been used. The derivative identity \(u(y)e(y,x)=0\) gives constancy of the mixed entry along the vertical segment, so only the original fixed trial diagonal is needed.

Now take \(T=\sum_i g_i1_{A_i}\), \(|g_i|=1\). On the good event it differs from the unit reference \(g\) by at most \(\rho\), otherwise by at most \(s+1\). If \({\bf E}|Z-g|^2\le b\), \(|V_*|\le R\), then \({\bf E} T\cdot V_*\ge\int\sqrt\nu D_*-\theta-R(\rho+(s+1)\alpha+\sqrt b)\). Enlarge the chosen set of joint cells to the whole list using positivity of the row costs. The two pure terms now cost exactly their totals, \(\int\nu D_*\) and \(r^2\int D_*\), up to the old transfer errors. For the mixed term use the marginal with only \(i\) retained. Completing the square leaves the principal term \(\int D_*(\sqrt\nu-r)^2\). Arbitrary conditional covariances on tiny cells have disappeared. The graph outcome still has to be held fixed in this calculation. Restoring nonnegative overlap and deficit expressions across outcomes controls the total error without multiplying it by the possible number of outcomes.

## Edges and the square

At each vertex retain a list with overlap \(o_r\). If \(T\) contains all allowed successors of \(S\), the directed discrepancy of \(\sum_{i\in S}A_i^r\) in \(\sum_{j\in T}A_j^{r+1}\) is at most \(o_r+m_r+b_r\). Indeed the adjacent intersections miss \(m_r\) in the whole ambient, the part discarded at a forbidden edge costs at most \(b_r\), and overlap accounts for the possible borrowing from the complement of \(S\). Iterate with the actual sets of successors, then bound the intersection with a disjoint terminal set by terminal overlap. This propagates separated rank tests through a chain without a joint measurement of the entire chain.

For three unit vectors and two good edges, expand \(|v+z-2\kappa w|^2\) to get \(v\cdot z\ge2\kappa^2-1-4\eta\). Bad endpoint pairs have no path and hence rank at most the total defect per pair. This gives the lower square bound even if the two experiments use separate graph batches. The old middle list and its restored edges must agree. A common direction on the full list needs the additional simultaneous grading hypothesis below. With exact scalar first and square values the recurrence \(g_{i+2}-2\kappa g_{i+1}+g_i=0\) holds in mean square. For errors \(d_i,e_i\), the square norm of the residual has integral at most \(2e_i+4|\kappa|(d_i+d_{i+1})\). The homogeneous propagation factors are bounded by their index plus one using the finite geometric sum in a unit complex number. This remains valid at \(|\kappa|=1\).

## Preserve enough data to use the selector

A finite experiment may use a different realization for each precision. There is no reason for a rank table previously selected in isolation to extend. Use one numbering of all old terms, including all finite projected equations and all repetitions of each trial. Demand availability of every internal finite union of elementary requests to the prescribed errors. The closed problem is then on bounded coordinates, with weak inequalities for all the tests. Binary prefixes are excluded only by completed positive calculations witnessing an actual violation with a rational margin. At any finite prefix level the union of its tests has a finite realization with smaller errors than all the margins. Thus the numerical tree has nodes at all levels, including nonstandard levels. Applying `cc:selector` gives one set of readings. Searches with rational strict margins on this set are positive in the expanded model and are \(D(A)\) decisions in the original one. This applies to a fixed selected solution and the uniform numerical operations on it. It supplies neither a nonemptiness test nor a solution of arbitrarily added constraints on that solution.

To avoid a discontinuity at zero, encode the separated comparisons by raw averages \(Z_n\), rather than directions of those averages. A fixed disjoint register \(m_n=2^{2n+10}R^4\) makes the first two and fourth distinct-trial tests give the Lipschitz modulus \(L\,{\rm Lip}(f)2^{-n}\) for lengths weighted by \(f(Z_n)\). Take \(f(x)=\min(1,d(x,U)/d)\). The rank of a separated intersection \(F\cap G\) is bounded by the sum of two such one-sided weights plus \((L+L')2^{-n}/d\). The finite verification may use normalized fresh trials at a much finer mesh. They do not enter the syntax of the final inequalities. On the selected table use nested continuous faces avoiding atoms on the specified coordinate boundaries. Opposite formulas on positions unused by a projected system give two complementary parts up to arbitrarily small missing rank, and their limiting cuts split that system. This proves commutation where the explicit unused-position comparisons are available. Passing the separation test to the continuity cells gives scalar support by actual intersections.

For a common graph experiment at a fixed \(p\), one can save a stronger datum. On its outcome \(a\) let \(x_{a,i}\) be the measured homogeneous rank entries. Their sums return \(x_i\) to the tolerances, with old bounds \(x_i\le B_i\). Use
\[
 c_i=2^{-i-1}/(1+B_i),\quad t_a=\sum_{i<N}c_i x_{a,i},\quad
       \rho_{a,i}=x_{a,i}/t_a\quad(t_a>0,\ i<N).
\]
A zero \(t_a\) contributes nothing to any required entry. The new masses \(t_a\) have tail control and \(\rho_{a,i}\le1/c_i\). Require a law on digit cylinders with coordinates \(h,\rho\) and moments \(\int\rho_i=x_i\). Each homogeneous identity holds on its positive support by zero integral of the absolute defect. For a box of directions with a uniform forbidden-edge margin, insert a tent in \(h\) and use the restored total separation bound. This avoids choosing any one finite outcome that would have to preserve all the old means. The support entries need only obey the homogeneous rank laws on the measured sorts.

A remaining difficulty is that old Cauchy cuts are controlled in mean distance. Small cylinders can have arbitrarily bad conditional errors. Given the countable numerical list of required cuts, subsample their representatives to successive distances with means \(\le2^{-2i-3n-6}\). Denote the corresponding conditional distances by \(D_{i,n}\). Clip the law with
\[
       \left(1-\epsilon\sum_{i,n<q}2^{i+n}D_{i,n}\right)_+ .
\]
Its loss is at most \(\epsilon\) and the tail has a geometric modulus even on every cylinder. At a positive-prefix point of the resulting law, \(D_{i,n}\le\epsilon^{-1}2^{-i-n}\), since a strict violation on one cylinder annihilates its mass. This yields numerical conditional rank limits. Restored zero defects of the old limits still vanish. A tent supported around \(h\) and a box pair away from the graph \(g'=gh\) now prove exact support at the chosen observation. There is a single \(h\) for the indicated first steps at that prime in that observation. Positive prefix masses can be continued by testing both children for a strict smaller positive bound. Finite quadrature then recovers the requested means to any accuracy, using the ambient bounds for the lost mass. This procedure makes no assertion that each observation has the original prices.

## The arity problem

An early thought was to take the optimizer for the four-curve score and then maximize scalar volumes successively on it. This would still require the correct order of section infima and arbitrary arity projections. A bounded decision table of \(\Sigma_1\) questions would also fail to authorize a recursion whose next such table depended on a previous infinite infimum. The useful observation is that the two conditioned scalar sections in the product audit can be replaced by complementary pieces of just the parent section. This also changes the role of the extremal argument. An explicit score increase at each failure suffices.

Use a bare table of point and curve relations with the grid axioms, numerical tail thresholds and finite determining tests. On a list of decreasing original systems \(K_{i,n}\) obtain a simultaneous upper representative and lower bound from a rational mesh and the bounded questions \(\exists n\ |K_{i,n}|<q\). The first positive mesh point and its witness suffice. For fixed finite subsequent expressions use contraction in each argument. Even on an internal interval, a recurrence with coefficients bounded by \(B\) telescopes using one simultaneous approximation of all its entries at error \(\delta\), paying at most \(\delta(3+B)^{m+2}\) over length \(m\). This is why one layer of decreasing intersections of original systems is acceptable.

At a split critical point the separately imposed section cuts \(U,W\) give all split values by commuting the finite paths in the two groups. To pass to nonsplit values extend down one kind of column first. For an unsatisfied transition at another row, doubling each of its \(s\) wall thicknesses \(k\) times multiplies the discrepancy by at least \(2^{ks}\). The enlarged width \(A+(2^k-1)H\) has determinant at most \(2^{ks}\det(A+H)\). A tail deficit at index \(j\), with \(k\) large enough for its numerical threshold, gives \(q\le m\det(A+H)\det(B)2^{-j}\) on the original discrepancy. Repeat for the other kind of column. Each enlargement uses only finite matrix actions on copies of \(U\cap W\), with a common original determining system for the target. This is the part of the argument which has to remain on original section cuts. In the grid identities the subgrid comparisons, the componentwise image of the pencil and the quotient can now be used at that point.

Freeze a spare group of capacity \(B\). Let \(S\) be its compatible cut or the sum of the two pencil images on it. It is a subgrid of the full critical-point grid, of relative mass \(m\). For the last scalar pair of relative thickness \(t\), the parent has cut \(W_t\) of length \(Bp(t)\) on this same point. Write
\[
       h_t=p(t)/t,\quad
       u_t=|W_t\cap S|/(Bt),\quad v_t=h_t-u_t .
\]
The first quantity \(u_t/m\) on a positive factor is a lower test on every finite determining kernel there. Follow the compatible entries of the parent inside \(S\). Projection modulo \(S\) proves the same assertion for \(v_t/(1-m)\). Hence \(0\le u_t\le m\), \(0\le v_t\le1-m\), and both weighted tests still add to \(h_t\). Comparing an actual quotient section space would require another infimum and might introduce surplus solutions. The tail at \(j+k\) passes to the factor at \(j\) whenever its mass is at least \(2^{-k}\). The four-curve score satisfies \(mJ_1+(1-m)J_2\ge J\) by intersecting and projecting its finite kernel. The score axes are left in place. The last scalar pair is retained as one spare pair in the next demand.

If all discrepancies \(|u_t-mh_t|\) are small, the compatible cut produces the product comparison on every prefix of the demanded diagonal products. For the pencil image \(U_-\) it controls \(K_x=W_t\cap U_-\). The image \(N_x\) of the two actual full-section arrows has length prescribed by the pencil kernel. Thus \(|K_x/N_x|\le4st\eta\). If both \(y\)-multiples of a section are in the new \(x\)-image, evaluate their equations at the original critical point. The \(y\)-column on the quotient by \(U_-\) is monic there. The original value is in \(K_x\), as required. This repairs a tempting use of exactness after taking quotient sections, which is unavailable. The two rotations use \(5(4/5)^2>2\) and \(40(3/5)^2>10\). The two successive errors \(4s^2\eta\) bound the rank of each of two final arrows modulo \(N_x\). Including their starting kernel and the starting length error gives \(24s^2\eta\) for the curvature bound.

For the alternative, use the whole finite mesh \(\mathcal T\) and the score
\[
 F(J,h)=J-\tfrac14T(1-h_T)-\gamma\sum_{t\in\mathcal T}(1-h_t^2),
 \qquad \gamma=\beta/(16|\mathcal T|).
\]
It is monotone in the lower tests. Failure by more than \(\eta\) implies \(m,1-m>\eta\). The gain in the weighted score at that width alone is at least
\[
       \gamma (u_t-mh_t)^2 (1/m+1/(1-m))>4\gamma\eta^2.
\]
There is no loss at any other width, since the two weighted lower tests add exactly and the square is convex. Put \(\theta=\gamma\eta^2/8\), \(z_j=\beta/8+j\theta\), \(D=\lfloor J_+/\theta\rfloor+1\). At most \(D\) changes are possible. Use arity \(2+\max(b,2)+(D-j)\max(1,b-1)\) at step \(j\) and shift the tail index by \(jk\) with \(2^{-k}\le\eta/2\). Fixed margins permit the test “pass within \(2\eta\) or fail by more than \(\eta\)” by numerical brackets. The scalar tolerances are chosen for \(2\eta\).

The finite proof runs backwards. If every finite box search fails, include in the closed problem the weak failure of every strict candidate program. At each finite prefix accuracy a bad box of sufficiently high level supplies a center avoiding all recorded exclusions. A selected solution contradicts the exact single-step argument. Thus one finite demand forces a passing program or a substitution satisfying the next finite demand strictly. Start from the impossible score \(z_D>J_+\). Existence of a coded finite sequence of successful searches is \(\Sigma_1\) in the original input table. Its induction only needs the uniform one-step result for an arbitrary given next demand. Composing programs forward on the original projected systems keeps the endpoints of subquotients and the unscaled padding terms. No arity-dependent chain of truth predicates is iterated.

The last step leaves an earlier arithmetic problem. The initial mixed grid with the appropriate score, separating data and numerical thresholds must actually be available at this arity on the old presentation. The finite test reduction gives an explicit target for that problem. This account does not claim that the earlier construction in `b14:gselect` has been lowered to the same theory.

## Closing the numerical input to the descent

The next four fragments address the finite extraction left open by the descent alone. The arity does not depend on later choices of determinant or kernel lists. The argument still starts from a joint rank presentation and a recovered frame on it.

### Actual widths and shifted samples

I initially considered selecting a sequence of bad shifted grids and taking its quotient. This would require collecting threshold or limit decisions across a variable number of coordinates. Instead, on a bounded region, each entry of a shifted diagram belongs to a fixed compact numerical box up to the mean errors in its domain lengths. The exact grid hypotheses are closed, including the first-law comparison at strictly large completions. For that implication use
\[
  \min(R-r,\ \min(\text{largeness slack}-\sigma),\
           B_G(w+g)-K_D)\le0.
\]
At a strictly large completion one can use a larger rational \(R\) and smaller positive \(\sigma\). The mean positive part is bounded by a lower-test error on the corresponding prescribed region. The closed-alternative result now shows that a finite set of hypotheses forces any verified strict alternative. Violators of one of the required finitely many inequalities or bounds cost arbitrarily small total mass by Markov. This gives a direct finite version of bounded selection.

In an exact shifted table, the determining test kernels through a given large point can be enlarged by paths from that point so that their maps into it are monic. The successive images are the one original decreasing family. To approximate capacity, use a rational upper approximation of the tangent matrix with a small positive scalar margin, diagonalize by rational congruence and replace any nonpositive diagonal entries by sufficiently small positive ones. This works even at the cone boundary. Positive-cone determinant continuity is obtained by telescoping over the rank-one basis of coordinate and pair-sum directions. Arbitrary displacements off the tangent can be bounded above and below by adding an arbitrarily small positive diagonal on the tangent and a sufficiently large one on its complement. Volume variation then tends to zero by the tangent determinant bound.

For a maximum of deficits over a finite list, the direction of the comparison is essential. The mean inequality is available for one full kernel. Form a larger test that includes all those tests and also the auxiliary completing points of the near-capacity cover, with paths from a common point of thickness \(Cm^2\). Include reverse paths from each designated point when it is large. Then \(K_*\le K_D\) on the region where \(D\) is active and \(K_*\le B+\zeta\) in the original bounded box. Beyond radius \(R\) up to \(m\) the intermediate points of thickness \(Cj\) give \(K_*\le C_1\lceil r\rceil^q\), costing \(C_1 2^q M_{q+1}/R\) independently of the list. For \(r>m\) the domain costs \(C_2 m^{2q+1} r\), and using the \(2q+3\) moment costs \(C_2M_{2q+3}/m\). Here \(C_2\) can depend on the full earlier list. This explains the order of choices. The lane lower comparison for \(K_*\) makes the maximum deficit cost at most \(\Delta_E B\), with arbitrary slack. For a transferred width, the infimum of the comparator tests on an exact shifted table rules out an active excess, so the bounded alternative selects finitely many comparator kernels. The same single-kernel construction handles their union.

### The numerical thresholds and score

The determinant factors use \(P=\left(\begin{smallmatrix}1&1\\1&-\rho\end{smallmatrix}\right)\), \(Q=\left(\begin{smallmatrix}-1&1\\1&\rho\end{smallmatrix}\right)\), \(\rho=1/20\). The central matrices \(\ell_2 e_{22}+P,\ell_1 e_{11}+Q\) and their complements in \(\ell=\operatorname{diag}(22,11/10)\) have determinant \(1/20\) and trace below \(23\). Radius \(2^{-13}\) with a factor of two for perturbation is safe. On this window the first-law kernel has \(s\ge b'h+ic+aj-ij=T(U,V)\). The three explicit subspaces of the kernel have overlap measured by \(ABCH\). Bounding that last intersection from above uses separate convexity at the diagonal, then joint monicity of the pencil on the excess quotient along a finite path to the diagonal. This last upper sign matters.

The mixed part of \(\Delta_E T_2\), where \(T_2\) denotes the Taylor polynomial through order two, is \(-\beta(1-\rho^2)/(L\det\ell)^2\). Normalizing by \((L\ell_1)^2\) gives \(399\beta/484\) in the favorable order. A third moment bound absorbs both the Taylor remainder in the window and the degree-two and kernel tails outside it. With a choice of \(L\) independent of arity there remains at least \(3\beta/4\). For the scalar face the truncated product differs from \((t+X_{11})(t+Y'_{11})\) by at most \(4z^3/t\) per sample. This costs at most \(\beta+\beta_0/16\) after the full-kernel comparison and sufficiently large \(t\).

On a small-block shift net at accuracy \(2^{-j-3}\), use comparator widths \((2^{-j-1}I-f,uI)\). In the net region the effective comparator has determinant at least \(2^{-(j+2)m}(u/2)^n\). Replacing the large normalized determinant by one leaves a single-block test and costs at most \(C_{m,n}/u\) for the normalized product. The failure probability per net point for relative deficit \(2^{-j-1}\) is bounded by \(2^{j+1+(j+2)m+n}C_{m,n}/u\). Taking
\[
 u>\xi^{-1}N_j\,2^{2j+3+(j+2)m+n}C_{m,n}
\]
suffices for the union, where \(N_j\) is the total size of the six nets and \(C_{m,n}=4n(R+2)^m2^{n-1}M_{m+n}\). These thresholds really are numerical before seeing the future lists. Form one demand for every menu label from the descent and take the union, with the score tests conditional on the eligible label. At most \(3\xi\) mass is lost from the score window. The average of the translated score minus the largest scalar deficit divided by four still exceeds \(3\beta_0/8\). One step therefore works on the chosen demand with the required lower score. There is no need to fix a label that works at arbitrarily fine future precisions.

### Why the call supremum can be dropped from the conclusion

For a kernel length \(v\) at centre \(A\), the secants \(f(P,h)=(v(A-hP)-v(A))/h\) decrease as \(h\) decreases. They have finite bounds from the source and target Lipschitz bounds. Test \(\exists n\ f(P,2^{-n})<q\) over a finite mesh for all the indicated kernels at once. At the smallest affirmative mesh value retain the witness. Taking the common smallest witness scale suffices at all later widths by convexity. This is a finite decision lemma on original ranks, with no derivative oracle. On the two raised widths the mass at index \(j\) is exactly \(jNr(K)+s r(K)+f_K([c],1/(s+jN))\). Thus even the diverging affine contributions have a common explicit residual bound on this finite list.

For a matrix kernel with \(s>0\), stabilize with \(p=c,h=s\), take \(a_*=-1/(1+s)\) and use all degree \(m\) monomials in two labels from \(a_*\) back to offset zero. The presentation kernel is \(m\) adjacent copies at \(a_-=a_*+a_*/m\). Since \(-ms(1+(1+s)a_-)=s\) and \(a_-/(1+a_-)=-(m+1)/(ms-1)\), the competitor misses the original kernel value by at most \(L(s+1)\|[c]\|_{\max}/(ms-1)\). Take this below \(\delta\).

For a general term or quotient a spare axis with \(p=0\) makes the pencil cokernel on a chosen matrix kernel at offset one small. Its excess over the affine constant is \(2(f_K([c],1/s')-\ell_K([c]))\) with \(s'=s+h^2/2\). The secant witness chooses \(h\) before the large common \(N\). For a term use the preimage kernel of the two spare multiples modulo the witness map. The projection costs two small cokernels, and removing the extra part in the image costs at most \(3\delta\) in the affine difference. Projecting the matrix competitor costs at most \(12\delta\) in total. For an interval repeat via embedding in the cokernel of its bottom presentation and pulling back the term case. The total is at most \(25\delta\). There are two successive rounds of spare-axis brackets and one final common round of affine error tests after forming the matrix competitors. This fixed depth avoids a recursion in a truth predicate for derivative cuts.

The resulting test is simply
\[
           \max(0,\chi(E))-\epsilon
            \le k_N(E)\le\chi(U_E)+\epsilon .
\]
Only this particular competitor, and zero substitutions on subsets of steps, are used in the upper excess test. No assertion about existence or definability of the supremum of all such \(\chi(U)\) is required.

### Projected lane indicators

On a recovered universally nested chain take actual slopes \(g_E^i(v)=d_{Z_iv}(E)/w_E\). For a lane subset \(S\), the projection \(U_E(S)\) has mass given by the difference of two intersections with the lane sum \(L_S\), at every old centre. Telescoping works also for the first variation. Hence
\[
       \sum_{\pi\in S}w_\pi C_\pi^i(v)-
                  \sum_E g_E^i(v)r(U_E(S))\le\epsilon
\]
by the single-intermediate excess test. A tempting reverse inequality by applying it to the complement fails. For the two coordinate lanes of a binary plane and a chain through the third line, both coordinate lines project to the entire last grade and neither to the first. The two projected indicators are not complementary there.

Sort the lanes by decreasing score \(c\) and take successive differences of these projected prefix masses. These differences give a positive coupling with the right marginals. In the truncated score \(c^M\in[-M,M]\) each prefix coefficient is nonnegative and their sum is at most \(2M\). The constant part cancels. Thus
\[
 \mathbb E C^i(v)c-\mathbb E g^i(v)c
       \le 2M\epsilon+(2B_v+1)B^2/M
\]
for \(\|c\|_4\le B\) and \(\|C^i(v)\|_2\le B_v\). For the lane score \(c=\sum a_l C^{i_l}(v_l)\) with nonnegative coefficients and orthogonal spans in the two blocks, the mixed change in the second moment of \(G=\sum a_l g^{i_l}(v_l)\) vanishes. The preceding sign is exactly what is needed to bound \(\mathbb E|G-c|^2\). Coordinates and pair sums individually give step labels \(H_E\) by conditional means and polarization. Only \(H_E\) and the lanes are raised to high powers, so no high moment bound on the raw scores is necessary. Interpolation on the nonnegative coefficient grid gives the finite mixed moment comparisons on orthogonal tangents. The character calculation yields the positive-cone determinant comparisons. The fixed-actual-width kernel transfer follows from exactness through the middle at both raised levels on splitting an interval and from the two-sided estimate above, with the separate normalized masses cancelled by averaging.

The remaining input in this form is the old numerical wall presentation with the actual joint recovered chain, the indicator comparisons for these intermediate choices, the mixed second change and the original lane moment bounds. An arbitrary approximate equality of ranks at a single centre cannot justify telescoping first variations at different centres. The projection and competitor terms in the comparison must belong to the same original numerical language with the asserted point and curve operations.

### Retaining scores from before recovery

The last corollary removes equality between the individual supplied step slopes \(f_E(v)\) and the actual slopes after recovery. For each evaluation write \(e_E=d_q(E)-w_E f_E(v)\). By the independent endpoint choices in the excess test, \(\sum(e_E)_+\le\epsilon\). One extra mean comparison \(\sum w_E f_E\le\sum w_\pi C_\pi+\epsilon\) bounds the negative part by \(2\epsilon\), since the actual degrees telescope. Thus clipping the projected indicators costs \(3M\epsilon\) in place of \(2M\epsilon\), and the total missing portion at the fresh pencil endpoint is at most \(2\epsilon\), even when one individual ratio \(e_E/w_E\) is huge.

The supplied step scores can also fail the exact quadratic identity. Include within-block second products on the finite list. For any linear dependence \([v]=\sum\lambda_u[u]\) on the coordinate and pair-sum basis, the squared \(L^2\) norm of the corresponding step-score defect is at most \(\epsilon(1+\sum|\lambda_u|)^2\), since the lane expression vanishes. This preserves the comparison on every requested evaluation. A mass perturbation can be budgeted after seeing the finite scores by weighting \(|w_E-w_E^0|\) with \((1+\sum_{i,v}|f_E^i(v)|)^2\). The outstanding upper comparisons on the recovered intermediate terms cannot be obtained just by bounding this scalar weight change.
