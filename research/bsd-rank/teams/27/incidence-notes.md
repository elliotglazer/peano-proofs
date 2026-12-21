# Ordinary coefficients, scalar projections and signs

## The two routes through the source

I kept the evaluation on its original parent. Its zero-strike estimate in `teams/27/graph-coordinate.tex` uses one price on the actual source and a separate price for the graph. Rebuilding a target with the same total degrees can fail the joint test, as the explicit example in `teams/27/record-budget.tex` shows. My first route searches for ordinary indicators of the pure inputs and uses the older divisor argument. My second route estimates a projection inside the measured category. It only uses ordinary columns on the scalar positions. The two approaches have different open comparisons.

The first route gives a quantitative obstruction on the shifted tape itself. The second gives a conditional one-point result, an explicit signed residual at any rank, a bound on the average over independent point signs, and a finite identity for the remaining common-sign comparison. I do not have the simultaneous realization of the last comparisons in weak arithmetic.

## Optimizing an indicator after the local measurements

Let \(S\) be one pure input cut in a neutral register. The cost of the position \(S\) alone puts no incidence condition on an ordinary flag. A useful objective for an ordinary rational subspace \(Z\) is
\[
 s|Z|-h_0(Z)-\sum [\bar Z:D_i].
\]
The ordinary comparison uses the **actual** residue modules \(D_i\), with one charge per prime. In particular the strike after expanding the displayed directed lengths is \(s-\sum a_i\), where \(a_i\) are the durations. The pressure test compares the value at \(S\) against the ordinary maximum. The reverse error \([Z:S]\) can be estimated by applying determinant excess to \(Z\) and each of a list of conditions \(K_i\) cutting out \(S\). Once this error is charged, the near-maximum property estimates the ordinary fee and \([S:Z]\) together. See `teams/27/incidence-optimization.tex`.

The first loss estimate charged \(h_0(Z)\) for each mask. Replace the operands by the successive partial intersections and order the durations increasingly. Every new intersection is the next input. Thus the coefficient on each intermediate cost in the sum is \(a_{i+1}^{-1}-a_i^{-1}\le0\). Only the starting price is needed with coefficient \(1/\min a_i\). If a block uses a single duration at one prime, the same argument also telescopes the discrepancies against a single module \(D\) through
\[
 [W:K]\le [W:D]-[W\cap K:D]+[D:K].
\]
This matters when the number of near-minimizing mask conditions is chosen late. No separate generic meet is introduced into the optimization. The proof is in `teams/27/incidence-serial.tex`. The cost of an actual sum of two mask cylinders and the losses from using approximate operands at low placements are in `teams/27/incidence-sections.tex`.

A local way to look for \(D\) is to compare two independent copies with the ordinary factor held fixed. Over a valuation quotient let \(U_i\le C\otimes H_i\) be the actual submodule. The second comparison keeps \(C\) and uses a fresh \(H_j\). Call the mean distance between these two cylinders \(\sigma\), dividing by the two repeated ranks. I obtain
\[
 \sigma/2\le\min_{D\le C}{\mathbb E}_i\Delta(U_i,D\otimes H_i)
             \le \sigma .
\]
In the upper bound the only candidates needed are graded pieces in one extra coordinate flag. The filtration of an intersection maps into the intersection of the filtrations. Equality here would be false for general pairs, but inclusion gives the correct direction for distance. The argument applies to nonfree submodules over the truncated ring. See `teams/27/incidence-copies.tex`. It requires actual residue positions or the same grading tests. Merely copying an outcome and comparing a cut with itself does not measure \(\sigma\).

## Why the shifted parent matters

Let \(v=w+c\) be the actual tape width after the second shift, \(A,B\) the two section preimages, and \(K\) the evaluation kernel of a fixed profile of mass \(m\ge\rho\). The quotient rank is close to \(\rho\) and the image rank is at least \(\rho\) up to the old errors. Every coefficient-only complementary cylinder sees just \(m/v\) of its own rank. Therefore
\[
 \Delta(A,A')+\Delta(B,B')\ge
 \rho-\eta_y-(m/v)(\rho+\eta_x).
\]
For \(v\ge4m\) and \(\eta_x,\eta_y\le\rho/16\) one endpoint has error at least \(43\rho/128\). No choice of ordinary coefficients, even at unbounded height, can repair this loss on the whole parent. This uses the large width allowed by the actual PA shift. `teams/27/incidence-width.tex` also gives the sharp \(n^2m/v\) visibility bound for a general row on \(n\) equal scalar blocks.

There is a way to reduce the parent. Take a second disjoint low profile of complementary mass. Its kernel \(L\) is complementary to \(K\). The projection of a cut \(Y\) to \(L\) is \((Y+K)\cap L\). The original coefficient arrows commute with this projection. The rank killed on the quotient is the difference of the two section calls at \(v-m\), small by the choice of the second shift. To recover an image on the original graph, pull back by adding the kernel on the output and intersect with the original upper endpoint. The old target and the graph are untouched. See `teams/27/incidence-compression.tex`.

I then tried to determine the compressed cut by its cell images. Those are accessible with the old mask and reverse-call estimates. The remaining part encodes interpolation between the cells. For an example take evaluations of \(a+bt\) at the two ordered lists \(0,1,2,3\) and \(0,1,2,4\). Every subset has the same rank, and the two planes have arbitrarily small scaled height. They remain different even after independent rescalings of the coordinates modulo 11. The issue is the ordered fourth projective point. The resulting independent gap is at least one at unit duration. This is an example for the cell data, with no claim about the full elliptic pencils. See `teams/27/incidence-cells.tex`.

Radices give a common identification of each scalar cell with the same interval \(T(a)\). Under this identification one can put the independent tests entirely on the coefficient masks and the scalar equations for further cells. Their total prices pay for the specialization defects with one telescoping sum. The extra scalar equations need not be coordinate projections. This is exactly where the unproved comparison on \(T(a)\) still enters `teams/27/incidence-radix.tex`.

## Direct projection with a scalar height

There is a way around the ordinary flags for a single point. Let \(Y\le V^d\) be a measured cut with \(b=|V|\). An ordinary primitive row \(g\) has log length \(t\gamma\). Write \(I=\ker(g^{\mathsf T})\otimes V\), \(X=g^{\mathsf T}Y\), \(W=Y\cap I\). Assume a lower bound \(ts\) on the log lengths of the nonzero integral relations on \(g\).

To lower-bound the price of \(W\), take the ordinary lattice reducing into the scalar hyperplane modulo \(p^k\). A vector outside the hyperplane pairs with \(g\) to a nonzero multiple of \(p^k\). Thus \(k\log p\ge t(s+\gamma)\) gives the same minimum. Choose short independent columns in that lattice and append an identity block and a diagonal block with entries \(q^{m_i}\) just below their lengths. The cost of the congruence part of this graph cancels against the excess at \(p\) when restricting the first block to \(W\). The last two blocks then specialize into the first of their axes at \(q\) through \(s-\log q/t\). Their generic intersection with that axis is zero. This costs at least \(s|W|\), up to the explicit errors. The axis argument requires only the order and length of the measured cuts.

The dual projection requires care. The annihilator of \(Y+I\) is the line of \(g\) tensored with \(X^\perp\). Tag this line by one more scalar power of \(q\) of comparable size. At the final axis comparison its join with the axis retains the cost of \(X^\perp\). Dropping the join would lose the whole output price. At the previous comparison its join has price \(c(I)\), which cancels the original term from submodularity. This gives
\[
 c(X)\le c(Y)+\gamma |X|-s(|Y|-|X|)+\text{errors}.
\]
`teams/27/incidence-scalar.tex` carries out the two arguments without any basis on \(V\).

On \(E:y^2=x^3+Ax+B\), write \(P=(X/Z^2,Y/Z^3)\), \(H=\log\max(Z,\sqrt{|X|})\). The pole basis has weights \(0,2,3,\ldots,d\). Multiplying evaluation by \(Z^d\) gives a primitive column of log length \(dH+O_E(1+\log d)\). Every nonzero integral relation has log length at least \(H-O_E(1)\). Indeed the leading coefficient is divisible by \(Z\) and for large \(|x|\) the preceding powers form a geometric series. For growing \(d\) I also use overlapping blocks of fixed length. Each new block has just one monomial in common with the preceding union. Its evaluation is nonzero, so the spaces of relations add independently. This eliminates the unwanted \(d\log d\) term from the congruence fee, as shown in `teams/27/incidence-poles.tex`.

At fixed common division level \(l_0\), take \(\kappa=l_0^2,\ d=\kappa u,\ t=D_*^2,\ P=[D_*/(d_0l_0)]Q\). Then \(g_*=\kappa\widehat h(P)/t=\widehat h(Q)/d_0^2\). Keep the earlier vertical contact multiplier separate. The free-marker multiplication only uses fixed rational coefficients at this level. The two ranks
\[
 |X|\le w+\xi,\qquad |Y|\ge d(w-\xi)-\kappa a
\]
give a price increment at most \(g_*(a+2u\xi+(w+\xi)/\kappa)\) before errors. On the actual split positions \(a=v_i+wb_i\). With one literal point the cost of \(Y\) uses only the fixed vertical graphs and these scalar operations. `teams/27/incidence-marker.tex` checks the constants. It is important that an external horizontal link still has to supply the asserted action or its equivalent. A diagonal height does not provide that identification.

## Preserving previously activated arguments

Using the last inequality successively and dropping the input price in each kernel is too expensive. Even for a constant image \(A\) in the current coordinate the price of the free family is \(d c(A)\). A basis \(M\) of the relation space can retain the price of the preimage \(Q_M\) of \(W\) under \(M\). Tag the columns of \(M\) by a common scalar of log height about \(H\). The join has price \(c(I)\), bounded below on the dual scalar line. The price inequality now has \(c(X)+c(Q_M)\) on the left. At a constant image the additional term is exactly \((d-1)c(A)\).

Using one intermediate image \(X_i\) after changing each argument gives a sufficient signed comparison
\[
 {\mathbb E}\left[\sum_i(c(Y_i)-c(Q_{M_i}))
     -\sum_{i<r}c(X_i)+n\delta_0+\sum_i E_i\right]\le1/2 .
\]
There is no final output price in this condition. A cheap relation on the direct sum of the indicated terms would suffice. The proof in `teams/27/incidence-residual.tex` charges only the rank error of its projected output and gives a triangular case. The construction of such a relation in general is open.

A further simplification uses the two fibres \(P,-P\) together. Their scalar kernel is multiplication by \(Z^2x-X\). Its preimage on the section contains the marker of width \(d-2\), with rank deficit at most \(2d\xi\). The even and odd evaluation rows have slightly different norms. The powers in the auxiliary dual graph must use their **common smaller exponent**. Otherwise the last join rescales the two parts of the output differently, and its price is unknown. The gain now leaves precisely half the increment \(c(Y_d)-c(Y_{d-2})\), since we average the two signs.

I bounded this increment without an error growing like \(n/u\). On a containing column use the elementary pair equations on the high split, followed by another injection to split coordinates. The image of the generating composite is their joint kernel by successive lifts and injectivity. Write \(f\) for a bound on their additional pole degree. At \(d\) fixed scalar evaluations the image lies in the sum of the old point images. The containment alone would lose \(n\kappa a\) when comparing prices. Instead use just \(f\) further evaluation equations to test the whole polynomial. Their cost is bounded independently of \(d\) before choosing the last physical scale. Finally multiplication by \(1,x\) gives an approximate concavity inequality in steps of two. The last increment is at most twice the total price divided by \(d-h_0\) plus the sum of the actual defects. This is `teams/27/incidence-expansion.tex`.

In `teams/27/incidence-pair.tex` the argument iterates with the later fixed arguments themselves averaged over the interpolation sets. Every previous charge then occurs with coefficient one up to the explicitly controlled boundary. It proves the mean bound \(r+33/128\) for independent signs on the point arguments under the listed realization hypotheses.

## A finite common-sign comparison

The independent signs cannot just be substituted in the receiver. Its projected linear term uses the **same** sign on every point and on the scalar station. Choosing the common sign after seeing the individual ones can give only \(\mathbb E|\sum_i\epsilon_i|\le\sqrt r\) in the unit-weight test. There is also a scalar obstruction to promoting even all real rank-one second differences to the full sign comparison. For real matrices put
\[
 \Phi(M)=(\operatorname{tr}M)^2+\|M\|_{\rm F}^2-\operatorname{tr}(M^2).
\]
This nonnegative form is exact on every real rank-one direction. Its independent diagonal mean is \(r\), its common mean \(r^2\). Summing the form over four real components even gives invariance under all common quaternionic rotations. A genuine mixed identity is needed.

In `teams/27/incidence-signs.tex` I use only a finite collection of second differences, without a polynomial model for the price. Put \(X=t(A+\rho B)\) on one diagonal of a two-by-two block and \(Y=u(C+\eta D)\) on the other, where \(t,u\) are among \(1,\mathbf i,\mathbf j\). Use \(\eta=\rho\) for equal labels and \(-\rho\) otherwise. Then \(X\pm Y\) have rank one over the quaternions. Set \(T=u(C-\eta D)\). Averaging the two rank-one differences at the centers \(Z\pm T\) gives
\[
 \partial_X F(Z)-\partial_T F(Z)+
   \tfrac14\sum_{\sigma=\pm1}
      (\partial_{2uC}F(Z+\sigma X)+\partial_{2uD}F(Z+\sigma X)).
\]
Indeed the four displacements on the opposite diagonal are supported on single entries. Repeat this comparison along the changes of labels \(1,1,\mathbf i,\mathbf j,1\), exchanging the two diagonals each time. There is a single switch of the relative sign. With the four common horizontal frame readings the product terms in the four comparisons cancel except for \(8(\operatorname{Re}V_{ij})G_{ij}\). Coupling one point sign at a time telescopes to
\[
 B_{\rm com}=B_{\rm ind}+2\sum_{i<j}(\operatorname{Re}V_{ij})G_{ij}+\mathcal S .
\]
Here \(\mathcal S\) adds the four actual differences of the calibrated prices, with a factor \(1/4\) and the stated finite average on later signs. The off-diagonal term is below \(1/64\) in absolute value. An upper bound \(1/4\) for \(\mathcal S\) suffices with the retained allowances.

This identity specifies the missing directions. The coupled rank-one terms need upper tests, while the terms involving one entry at a time need **lower** tests at their actual mixed centers. The latter do not follow by discarding a nonnegative price of a kernel. The orientations \(t\ne u\) also need genuine products of linked rows on one family. The unlinked scalar argument does not provide these. I have kept the comparisons separate so that verifying the lower row estimate, or bypassing it with the signed residual, would have a precise target.

For a bound away from the central positions I also recorded an exact summation with triangular weights. An upper bound on the unchanged center, together with upper second differences except at that center and a lower sum at the two displacements of length \(N\), bounds the central deficit by the endpoint loss divided by \(N\) and the intervening errors. Here the endpoint main term grows like \(N^2\), so a fixed relative accuracy would not suffice. This is useful only with a sufficiently accurate lower contact at those two displaced positions.
