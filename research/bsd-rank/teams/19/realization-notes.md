# Working notes on slot heights and mixed degrees

The proofs are in `teams/19/realization.tex`. The notation here uses positive cost \(f=-d\), where \(d\) is degree. A tape of width \(w\) has rank \(w\) per coordinate unit. A box of height \(h\) on \(I=(x,x+\ell)\) has rank \(m=h\ell\), lower frequency \(N=e^x\), upper frequency \(N'=e^{x+\ell}\) and degree slope \(M=h(N'-N)\). The arithmetic question is to obtain positive heights and incidence in the same system, then remove dependence of the error on later widths.

## Why two obvious presentations fail

I first tried assigning the new restrictions inside the completion of a category with zero degrees on all cuts. There is a numerical obstruction even if the new cut is allowed to be the limit of a different family of cheap approximants at every accuracy. Let \(K=K_w(B)\). Intersect \(X\) with low translated thin bands, one by one. When the summed mass reaches \(w\) the final intersection is zero. The map to each new band kills the part of \(X\) inside \(K\) locally at many primes. The total of these durations approaches \(M\), while the price of all the low targets can be made arbitrarily small by moving the bands left. If \(J\) thin bands suffice, the filtered losses give

\[
 f(X)\ \ge\ (M-\eta)(|X|-J|X:K|)-\eta .
\]

Here \(|X:K|\) is the image rank modulo \(K\). It follows that a positive-rank \(K\) has positive distance from the zero-cost cuts. The proof is independent of angular information.

The second attempt used the generic polynomial tapes of b09:tapes. Evaluation at distinct symbols gives the right ranks. Could one add different integral bases at different widths to fit the local degrees? For three scalar radices with common exponent \(a\), the ratios on eigenlines are \(((x_i-p_j)/(x_i-p_k))^a\). Even allowing rational functions \(x_i=A_i/B_i\) and arbitrary lattices at every point of the projective line does not resolve the problem. Restrict to eigenlines with positive valuation of the ratio. The first determinant order dominates their whole positive contribution. A function of degree \(d\) has total order \(d\) over each one of the three values. The three distinguished fiber orders have sum at most \(2d+1\) by the Wronskian \(A_i'B_i-A_iB_i'\). Off-place losses therefore pay for the excess \(d-1\). The constant functions are controlled separately by the lower vanishing duration. Together these tests force the common step \(\lambda a\) to approach \(sM/m\), which differs on distinct frequency bands. This argument assumes the specified eigenvalue ratios and a common valuation step. It leaves open systems with different local digit coordinates.

## How little of a predicate has to be constructed

An interval \([X_0,X]\) in a neutral chart already has degree \(d(X)-d(X_0)\). Take the relation \(G\) of a map to \([Y_0,Y]\). The price test for integrality is equality \(d(G)=d(X)+d(Y_0)\). Pairing this graph with \(X\oplus Y_0\) in the excess inequality gives precisely the determinant loss on an isogeny. Restriction, descent and composition are equalities in the same projection comparisons. This permits decreasing the old positive prices first, provided the excess law and the local cuts remain in place.

The crucial test on a box can be made one-sided. A trial cut \(A\) has codimension at most \(m+\alpha\), bounded cost, and local image length at most \(u\) outside the required kernel. At one prime of sufficiently small log, the station projection is onto. The local kernel has length \(D(r-m)\) when the ambient has rank \(r\). For two trials on this same interval,

\[
 \Delta(A,A')\le\alpha+\alpha'
           +2(f(A)+f(A')+u+u')/D .
\]

The reason is that the local sum is at most \(D(r-m)+u+u'\), and the excess in the local intersection is bounded by the two prices. This completely determines any finite-price solution. At stage \(j\) use \(D_j\ge 2^{j+6}(B+2)\), where \(B\) bounds the prices. At the fixed prime the same test at a longer duration implies the earlier test by suffix projection. A witness also meeting any one new request converges to the same limit as the witnesses chosen using the fixed prime alone. Thus on one joint chart, two primes at a time suffice. Two unrelated charts with the same scalar numbers would not give the distance estimate.

## Ramification in polynomial coordinates

Put \(P=\log p\). A row has \(e^{-x}=p^j r\), \(1<r<p\), digit exponent \(k\sim nw/P\), order \(q\sim nh\) and horizontal depth \(d\sim nrD/\tau\). In the aggregate use

\[
 C=(\mathbb Z/p^k)[X]/X^d,\qquad
 B=\mathbb Z[X]/((p-X^{e_j})^q,X^d),
 \quad e_j=Pp^{-j}/\tau.
\]

Expanding \(p^k\) gives vanishing at \(d\le e_j(k-q+1)\). Expanding \(X^{e_j(k+q)}\) shows that truncation at or beyond this depth leaves the full length \(ke_jq\) of \(B/p^k\). On moving by \(iP\) one replaces \(j\) by \(j-i\). The difference of the two station factors has order at least the smaller of the two exponents, giving crossing. Integration against \(\tau\,dr/(n^2r^2)\) yields the required \(Dm\) and \(sM\). The weight in the first calculation is \(dr/r\), while in the second it is \(p^{-j}dr/r^2=e^x|dx|\).

The tempting extension using \(e\)-th roots of \(p\) only works in special ramified fields. Instead, fix a horizontal uniformizer \(\pi\) of ramification degree \(e\), with Eisenstein polynomial \(E\) over the unramified ring \(U\). Take \(e_j=e b_j\). On row \(j\) use \(E^{\phi^{-j}}(X^{b_j})\). Its constant coefficient divided by \(p\) is a unit, hence after dividing by a unit of the truncated polynomial ring the expression is \(p+X^{e_j}/u_j\). All the aggregate length and crossing arguments persist. The vertical factor for \(g\) is \(X^{b_j}-\theta_g^{-1}(\pi)\) on the component whose horizontal embedding is \(\theta_g^{-1}\phi^j\). This placement forces the inverse Frobenius under the shift \(j\mapsto j-i\).

One subtlety was equality at a fixed long duration for ramified clusters. The colength of the common image can grow quadratically in \(q\). Killing a module by the order bound alone would ask for quadratic horizontal depth and lose the fixed-duration assertion. For one factor \(B\) and the remaining product \(C\), let the order of \(C\) modulo \(B\) in uniformizer units be \(a\). Then \(X^{b_j a}\in (B,C)\) and \(X^{b_j a(2q-1)}\in(B^q,C^q)\). This is linear in the multiplicity. One coordinate at a time it kills the cokernel. Each pair contributes \(b_jq^2 e c_v/P\) in residue lengths. After integrating and summing with the weights at \(p\), the contact sum over the extensions of one color is half their number times the difference of the log root discriminants. Factoring the determinant of the embedding basis through a relative basis gives this directly. Subtracting the local kernel loss saves the entire discriminant term for the full aggregate, provided the primes dividing the discriminant were retained.

## Why polynomial calculations apply in the Witt ring

Equality of the lengths of the separate station quotients misses the mixed tests. An independent lift of the different factors could change the length of their intersection. The ring map can be required to be the same even for a family of powered products.

Choose \(J\) above all the indices, \(b_j=p^{J-j}\), \(\tau=P/(ep^J)\), and the horizontal Teichmüller lift \(x\) of compatible roots of \(\pi^{1/p^J}\). Then \(\vartheta_j(x^{b_j})=\pi\), and evaluation on unramified constants acts by \(\phi^j\). At enclosing precisions put

\[
 A=(U/p^k)[X]/X^d,\qquad B=W/(p^k,x^d),\qquad X\longmapsto x.
\]

For any finite presentation \(V\) over \(A\) the composition series gives \(\ell(V_B)\le \tau\ell_A(V)\). The simple module goes to length \(\tau\), since the depth is exactly one step after reduction modulo \(p\). Now take the kernel \(K\) of a free presentation \(A^s\to V\). Right exactness says that \(\ell(K_B)+\ell(V_B)\ge skd\tau\). The two upper bounds sum to exactly the same number. This forces equality for all \(V\) and injectivity on every first term of a short exact sequence. In particular all projected kernels have their correct lengths on a common enlargement.

The polynomial \(E^{\phi^{-j}}(x^{b_j})\) evaluates to zero and its leading value modulo \(p\) is \(Pp^{-j}\). This equals that of a generator of the evaluation kernel. Compare at a deeper rectangle, so equality of the values forces the quotient to be a unit, then truncate. The vertical equation \(x^{b_j}=\theta_g^{-1}\pi\) fixes the embedding too. Agreement of the simple ideals before truncation gives all the required products and powers. This identifies the polynomial calculations inside the arithmetic Witt diagrams. Additional Witt submodules may lie outside the polynomial calculation. Global generic trial witnesses are still needed.

## Widths before and after completion

A box with a finite-price kernel has a quotient \(U_w\). Write \(e(w)=d(U_w)-Mw\). The determinant comparison gains \(sM\) at a prime where the width changes by \(s\). Dividing the interval into enough equal substeps and using the long-duration comparison gives monotonicity of \(e\). Two independent radices bound \(e\) above. Let \(e_*\) be the supremum.

I wanted a statement for *every* restricted test at all larger offsets, without selecting an optimizer for each new restriction. The object
\[
 V(w,a)=\ker\big((l^a,-r^a):U_{w+a}^2\to U_{w+2a}\big)
\]
is useful because its determinant loss is bounded at both ends. After subtracting \(Mw\) the bounds are \(2e(w+a)-e(w+2a)\) and \(e(w+a)\). The change of offset is integral by using the opposite radix in each coordinate. Once \(e(w_0+a)>e_*-\eta\), every later offset loses at most \(2\eta\), even on an arbitrary subquotient. This survives a later choice of a large family of tests if their total multiplier is bounded.

There is a second uniformity issue with the local lengths of arbitrary masks. At fixed finite duration \(D\) the excess
\[
 E_w(P;D)=\ell(\text{local kernel})-D(w-\mu(P))_+
\]
is largest at \(w=\mu(P)\). Up to this width use the injection by the *other* radix. Above it use the slot isomorphism to increase local length by at most the added tape length. At the critical slot the generic kernel has rank zero and the sum of the local defects is charged to its slot price. This gives a single budget at every subsequent width. It is important to test the local durations before choosing the rank error of the approximants. An error \(\zeta\) costs \(D\zeta\) at just one of these tests. By choosing a prime with error below the prescribed threshold one obtains the slope lower bound \(h_{w+s}(P)\ge h_w(P)+s\nu(P)\) on the relaxed price.

## The same box bound on descendants and arbitrarily large widths

Scalar transposition is a strong joint input. Its numerical content here is equality of \(H(K_u(P),v)\) and \(H(K_v(\check P),u)\), with compatible translations. Set
\[
 g_v(u)=v(u-\mu(P))-H(K_u(P),v),\qquad D(u)=u\nu(P)+\xi(P).
\]
At fixed \(u>\mu(P)\), \(g_v\) increases to \(h_u(P)\) by lower semicontinuity. On the transposed side the slope of the pressure in \(u\) is at most \(v-\nu(P)\). Every secant of \(g_v\) therefore has slope at least \(\nu(P)\). First choose \(L\) making \(D(L)-h_L\) small. Next choose \(v\) making \(h_L-g_v(L)\) small. All \(W\ge L\) now work at this same \(v\).

The practical consequence for a section against a further object \(Y\) is a loss of at most
\[
 2\eta |Y|+\frac{D(L)_+}{W-L}\int(-\lambda)_+\,d\sigma_Y .
\]
This follows by replacing \(g_v(W+\lambda)\) by the line \(D(W+\lambda)\), and using the negative first moment to estimate the mass below \(L\). The error is uniform over later \(Y\) subject to the indicated bounds. This is the width needed in b23:largeW. It differs from the unbounded witness width in the centering proof.

For hereditary use the danger is division by a small child rank. The actual and relaxed kernel costs need agree only on the initial box diagrams at arbitrarily large widths. Scalar pressure on the intermediate diagrams and additive accounting of the original degrees then force the *same* limiting intercept for every child. Once this is known the secant bound applies per unit multiplier with exactly the same \(L,v\). Merely bounding the parent's deficit by \(2\eta\) before passing to children would introduce an uncontrolled inverse multiplier. The proof in b19r:hered takes saturations at every vertex of the diagram and requires the pressure input on all the resulting intermediate diagrams.

## Which coefficient maps are already available

The centered coefficient hypothesis can be discharged on the finite-place lists used in b11c:initial. Include the triangular gates for \(C\) and its digit reductions among the prescribed actions. Write the map on representatives as
\[
 \widetilde{f_C(x)}=C\widetilde x-N' b_C(x).
\]
Two carries enter. The additive error only sees the source carry in \(\{-1,0,1\}^{dm}\). Its number of values has rate zero even if the matrix is large. The second carry \(b_C\) is needed when a map follows \(C\), or when one reads digits of its output. The width increment \(s\) absorbs the exponential factor of \(C\), so each entry of \(b_C\) has log size \(o(n)\). A later matrix \(D\) can magnify the size of this error but cannot increase its number of values. The product discrepancy is \(-N'Db_C\) after reduction and the digit discrepancy is \(-N'b_C\bmod p^k\). Thus both vanish in the register comparison by b16:mcarry. The step model identifies the resulting digit action with the actual coefficient action on the branch quotients. This proves the recognition required by b19r:rows on these lists, provided their ordinary simultaneous hypotheses hold.

## Getting the angular costs from three strict levels

The expensive part of the geometry appeared to require the full integrated additivity of I (6.58) for an unbounded collection of derived scores. For the angular grid there is a simpler question. We need a single torsion jet prefix of depth \(d\) on a short age interval \(0<u<h\), then a finite sum of these bounds. With row coordinate \(y\), consider
\[
 A=[u<h],\qquad B=[u+\beta y<\beta d],\qquad
 U=A\vee B,\quad J=A\wedge B,\quad \beta>h/d.
\]
The two cutoffs exchange order only at \(c=d-h/\beta\). In the source chart each down set contained in \(u<h,\ y<d\) costs at most
\[
 |D|\bar N\big(w+C_Ed\log(ea/d)+h(R_F/2+C\log(2/\ell))\big).
\]
Apply adapted jet rows to the slots of the *last age where each row occurs*. Charging every jet row the enclosing thickness \(\beta d\) would ruin the approximation.

To split the scalar radix on \(U\), project onto the jet prefix \(V\) at \(c\). A bare integral projection could have very large coefficients. For torsion order \(k\) round the row count to a multiple \(j\) of \(k\) and use a function \(b\) of divisor \(k[Q]-k[O]\). Columns of \(b^{j/k}S_{m_n-j}\) span the annihilator. They and the adapted rows can be taken integral with log size \(O(n)\) in a fixed field. The difference of an orthogonal and an integral projection takes values in \(V\) and vanishes on \(V\). Express the difference multiplied by \(z\) in the basis of outer products of these rows and columns. Round the coefficients in the full archimedean space of the field. Adding this correction to \(z\) times the integral projection gives \(L\) with image in \(V\) and restriction \(z\) there. Its error from the orthogonal solution has log size \(O(n)\), acceptable once \(\log z/n\) exceeds a fixed threshold. Below age \(h\) the image lands in \(B\) and the residual in \(A\). Above that age all available rows lie in \(V\), so the residual vanishes.

Split each component of the two-prime row this way. Adding an input \(j\in J_w\) with signs \(+,-\) makes the map onto \(A_w\oplus B_w\) generically, with a kernel admitting an integral isogeny to \(U_{w+2s}\). The price difference satisfies
\[
 0\le f_w(A)+f_w(B)-f_w(U)-f_w(J)
 \le 2f_{w+s}(U)-f_w(U)-f_{w+2s}(U).
\]
Sum with the desired nonnegative weights and let \(F_i\) be the resulting price of the unions at \(w+is\). For the finite nonnegative concave sequence through \(2k\), the first \(k\) defects sum to at most \(2F_1\). Thus \(k>2F_1/\eta\) suffices to pick a single width for the list. This works from an arbitrary initial width and permits a nonstandard number of summands.

Only \(f'_w(A)+f'_w(B)-f'_w(U)\le f_w(A)+f_w(B)-f_w(U)+\epsilon\) is needed on the receiving side. This explains the sign requirement on the union. A decrease of all three costs independently could *increase* the expression. After bounding the intersection, subtract the slope at its actual rank and transfer back to a fixed slot width. Now the omitted fraction is at most \(h/(\beta d)\) and we can send \(\beta\) to infinity without losing an error proportional to the auxiliary width.

The strict levels of the positive parts of the two affine scores and their maximum give exactly these three supports. The numerical pressure test in b19r:strict uses \(M_j(g-b)-j\), where the open strip just above \(b\) of width \(2j/M_j\) has mass below \(j^{-2}\). A competing cut \(V\) loses at least \(j\Delta(V,[g>b])-2/j\). Thus lower semicontinuity identifies the price from penalized infima even with an atom at the boundary. The law of the tested scores and the two trace comparisons must be supplied on the designated carrier. In particular a minimizing flag over the original space need not minimize after restricting to the carrier.

## From the grid to the mixed degree

For a wave list \(P\) write \(\delta(P)=\sum b_i/\sqrt{L_i}\) with lengths \(L_i\ge1\), amplitudes \(b_i\ge8|q_i|\), and \(q=\sum q_i\). The grid supplies a finite-cost seed concentrated near the identity. Sorting its translates and convolving with positive phase polynomials uses the homogeneous quantity \(\xi(\sqrt{U})+\int RU\). Sum the short-cell bounds and apply the square norm triangle inequality in the log variable. This gives a cost bounded by \(C_A\delta(P)^2\) independently of how the windows are placed.

The mixed saving in an increment is visible locally. At each retained prime power the two thicknesses give a rectangle with disjoint layers. Its cap by the normalized duration \(t\) is a triangle cut out by \(u+z/(Pe^x)\le t\). Integrate with the common row masks and charge the finite rank approximation errors after the prime and duration list is fixed. The real part of the Frobenius phase comes from averaging the four simultaneous quaternion translates. The analytic estimates on rectangles then give the upper bound
\[
 h_{\mu(P)+t}(P)-t\nu(P)\le r|q|^2+C_e\delta(P)^2.
\]

The lower bound needs the *same* price on the old kernel for different increments. Fix \(t>0\), append an opposite wave of degree \(-q\) to the right of all supports with length \(k^2\) and amplitude \(\sum b_i\). Its mass can be made smaller than \(t\). The mixed terms omitted at short prime lags are bounded by \(3N_P(\sum b_i)^2/k^2\), where \(N_P\) exceeds the exponential of the old log diameter. Positivity of the combined profile and polarization give the lower bound \(r|q|^2\) after increasing \(k\). The length \(k^2\) may depend on both \(t\) and the old placement. The constant in the final error does not. The geometric and analytic hypotheses on the Frobenius phases enter through the numerical library in team 07.

## The later witness in the star comparison

The centering problem uses \(L^A_T(k)=TV_B(k)-V^A_T(k)\) for a star \(A\) already chosen on an ordinary base. The selected wave lengths in \(A\) can be much smaller than \(\log T\) at a subsequent witness of a large loss. A direct application of the finite tail estimate would then be invalid.

Fix the comparison width \(U=2^{20a}\) and base increment \(\sigma=2^{1-5a}\) first. If the desired bound fails, choose the witness \(T\ge U\). Only now choose a fresh list \(F\) of column \(y\) long enough for the entire progression through \(T\) and for fixed-width centering at \(U\). Move these windows sufficiently far left. Take a mirror \(F'\) with opposite mixed column. The addition \(F+F'\) has zero degree on every edge, so the zero-degree comparison at \(T\) bounds the possible drop of the old loss. Starting at \(F\), the same final list has increment \(A+F'\), of column \(x-y\). Hence the square-root estimate and the finite tail for \(F\) give
\[
 \sqrt{\sup_T L^A_T(k)}
 \le \sqrt{\Lambda_U(B,k+\sigma\mathbf 1_S,y)+K_0/a}
   +\sqrt{PH^{d-1}}\left(\sqrt{C_e}\delta_A+
           \sqrt r\sum_{i\in S}|x_i-y_i|\right).
\]
This resolves the order of choices for the large-width step in team 20. The proof uses fixed-width centering, the width trade, the two-list inequality and the zero-degree comparison. Applying the resulting supremum at a receiving cut still needs the section and pressure identifications. Invoking large-width centering among the inputs would make the argument circular.
