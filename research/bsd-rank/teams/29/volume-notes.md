# Working notes on identifying physical volumes

## Why I changed the question

The graphic model of a paid probe determines many grade calls and all ranks on one or two flags. It does not by itself locate an arbitrary old joint cut on that graph. The example `b29dl:gap` has two lines meeting exactly the same prescribed flag in equal ranks and different whole calls. A useful test therefore needs an actual degree upper bound on subcuts and a witnessed price in the other direction. The two conclusions I wanted were

\[
 {\cal H}_{j,L}(K\cap S,b) \simeq (b-v)_+ |S|,
 \qquad \text{and}\qquad
 |S|\simeq \sup_U \{w|U|-\sum_i b_i |U:A_i|\}
\]

for sections defined before the competitors. In the first expression the mark means the appropriate cylinder. A fixed shift \(v\) is significant only when it can stay positive as the rank error goes to zero. In the second expression I wanted disjoint portions with total length exceeding the width, since short disjoint rows can give a split rank argument.

The old charge is \(c_j=-d_j\). Every time a new degree difference is used below, it is taken at the same \(j\). A negative height bound on a subspace does not give a usable bound on an unrelated quotient. The local measurements in these calculations are actual scalar stations in the language of `ordinary-closed.tex`. The new shift on the rational comparison is a generic intersection bonus. No identification of its reduction at a prime is inferred.

## A possible incidence-only model and its limitation

One initial construction used \(W=\mathbb Q[X]_{<N}\), \(E=\mathbb Q[Y]_{<r}\). Imposing at many distinct integer pairs \((a,a)\) all rectangles corresponding to total order at least \(d\) forces divisibility by \((X-Y)^d\) once interpolation on the diagonal is injective in each derivative order. This gives dimension \((N-d)_+(r-d)_+\). Evaluation at a large integer \(M\) on the second family gives the actual lattice with columns \((Y-M)^d Y^i\). Its columns are uniformly comparable, up to a constant independent of \(M\), to columns of size \(M^d\). The monic triangular minor gives saturation. This provides the matching pressure with standard heights, including both dimensions truncated. The concern is the identity of those rows. There is no given map from the original digit quotients to these polynomial roots. I left this example out of the proof and used the actual digit crossing instead.

Another tempting replacement is to bound a mixed pressure using an arbitrary number of tilted local flags. The estimate for deleting flags in `discrepancy.tex` L147–184 and L821–879 makes such a reduction useful only when the discarded and splitting terms have small weight. It is not legitimate simply to merge those places. In `28/transport-reference.tex` the splitting cost includes the degree lost in the components. I do not set that cost to zero unless there is an actual rational direct sum in the stated coordinates. The joint proof below does not require this multi-flag local inequality.

## Derivation of the exchange

I first tried a generic matrix \(H\) of section coordinates and a generic list of linear forms \(v_r\). Each condition reads \(H v_r\in A_r\). The usual count over a finite field, grouping matrices by their images \(U\), suggests the objective \(N|U|-\sum n_i|U:A_i|\). The loss from counting subspaces scales with the square of the ambient coefficient dimension. There is no ordinary dimension bound for the old measured coefficient. A determinant argument differentiating a maximal-rank system has the same difficulty when controlling a moving image.

The successful idea is to exchange laws at a single row, with the other marks fixed. Each row chooses one color or is vacant. Initially it is zero with probability \(N/M\), finally color \(i\) with probability \(n_i/M\). If \(J\) is the image of the common section on this one row, then the conditional gain is precisely

\[
       \big(N|J|-\sum_i n_i|J:A_i|\big)/M .
\]

This solves a sign problem with a deterministic walk. Removing zero rows in one direction and then adding positive constraints gives the two marginal losses on different sections. Interpolating the law uses exactly the same image in both readings. The initial deficit and the final correction to the integer counts cost \(m d (\sqrt N+\sum\sqrt{n_i})\). Sampling with replacement is only in the color assignments. The rows themselves are fixed, can be highly structured, and need the uniform kernel rank only at the initial zero count.

For a coefficient on one tape, use ordinary polynomial evaluation rows and old image witnesses. For a physical central tape, use its quotient rows and rational coefficients. In the second case the fresh \(J\) can be an arbitrary subobject of \(Q\otimes\mathbb Q^d\), with \(Q\) a scalar quotient. The supermodular rank \(U\mapsto |J\cap(Q\otimes U)|\) has approximate increasing flag increments majorized by decreasing slopes in \([0,|Q|]\). Partial summation gives the ordinary coefficient bound. The pressure on the old side has a finite family of competitors even without solving an unrestricted subspace optimization.

A later observation removes the rationality restriction on the coefficient if the generic tensor already exists. Compute an unpriced pressure on \(E\) by the first kind of rows. The exact functor \(Q\otimes-\) preserves the whole system of finite row equations. The same average after extension is therefore \(|Q|\) times the original average. The elementary lower cylinder inequality applies to every competitor in \(Q\otimes E\), including new ones. This proves `b29va:amplify` and removes an assumed convolution from the independent-product comparison.

## The signed determinant subtraction

For \(F\) on the old tape and a low evaluation with kernel \(B\), write \(Z\) for the bottom in its two-coordinate lift. A useful form of the station estimate is

\[
 T|F:B|-\sum_p\ell_p(\bar F:N_p)
 \le D_*+c_j(F)-c_j(F\cap B)+(T/j)c_j(F)+\epsilon .
\]

Here \(N_p\) is the actual local kernel and \(D_*\) the elementary full slot bound. The point is that \(-c_j(F\cap B)\) survives. The image of \(F\) in the slot has degree at most that of the slot because every quotient of this slot is a quotient image of the neutral tape. This uses only generic surjectivity at width at least mass and the clear lift on preimages. For the whole tape the displayed estimate gives the discrepancy at the low station with the stronger subtraction \(-c_j(B)\).

The first attempt at a strictly positive example used one pair of bands separated by \(\log p\). At a low height \(h\), requesting that the width be active at \(p\) imposes \(h\log p<w\). This can absorb the entire expected gain in the upper cost of the low test. The two-coordinate actual station solves the problem. It can be inactive at the requested prime. Its full discrepancy has a finite upper bound from a single fixed offset. The index is chosen after the offset. One does not silently substitute the actual kernel for the saturated reduction.

For a high band \((x,x+a)\), put a low band at \((y,y+l)\). On the first crossing a prime with \(x<y+\log p<x+a-l\) permits duration \((\log p)e^y(H-h)\). The sum tends from below to the comass \(H e^x(e^a-1)\) when \(l,h\) are small. The reverse crossing uses \(x+a-l<y+\log p<x\), and the smaller valid duration \((\log p)e^y(h-H)\). Both sums use \((\log p)/p\) against the exponential of \(y+\log p\). The orientation in the scalar prime test is reversed by reflecting the minorant. The strict margins are imposed before the common offset.

Use enough disjoint low rows of width \(hl\) to cover the tape. For \(X_r=X_{r-1}\cap B_r\), repeated use of the signed estimate gives the whole term \(c_j(X)\) only once. For a competitor outside \(K\) the leakage to \(K\) pays for the lost length at each row. This yields a finite penalty depending on the earlier count. An unbounded height for the competitor does not prevent choosing \(j\), since one can first discard the case \(c_j(X)\ge v w\). The same observation works on a product at threshold \((v_1+v_2)w_1w_2\).

## Two orders for buying the marked section

In the first order the low masks are coarse relative to the high station. A row of low mass \(m\) implies vanishing in the high station over duration \(t\) close to \(vm/\mu\), where \(\mu\) is the small high mass. Suppose \(S\) is the section on a chosen coefficient \(U\) and \(F=S\cap K^u\). At a window for row \(r\) of target codimension \(q_r\), the image of \(S\) modulo \(K^u\) on those \(q_r\) coordinates is bounded by the high discrepancy. Thus the excess is at least \(t(\mu q_r-\alpha)\) minus the discrepancy, with \(\alpha=\mu u-|S:F|\). This is charged against the final pair \(S,K^u\) once over the disjoint windows. It is essential to use that final pair. Charging successive rank drops instead introduces the error in the low rank formula multiplied by \(t\).

The quantity requiring control is the ratio \(\alpha/\mu\). The mesh error \(e\) is of order \(\sqrt m\), while \(\mu\) can be much smaller even than \(m\). I choose \(J=n^8\) disjoint candidate bands of equal mass \(n^{-9}\). They occupy one short band of total mass \(\tau=n^{-1}\). Compute the same section at width \(w-\tau\) inside the intersection of their kernels. If \(U\) maximizes the rational formula at \(w-\tau\), the sum of the individual \(\alpha\)'s is at most the error in this second rank. Hence on a selected band \(\alpha/\mu\) costs only \(e/\tau\), which is \(O(1/n)\) for \(m=n^{-4}\). The common choice works for a finite list by adding its errors. The cost upper is for the actual large subcut \(F\), sufficient for the lower pressure.

In the opposite order the high profile is already chosen. Take the low rows much thinner and narrower still. Now the high condition implies the actual low condition at each window. Starting from the full high kernel on the coefficient, the excess on adding each low row is at least the total matched duration times the rank lost at that row, up to the low discrepancy. The whole price of \(K\) occurs once. Summing proves the actual price of every intersection to the defect \(d e(P)\) under `b29vh:all`. For a small-mass profile of fixed positive comass, \(e(P)\) goes to zero on a fixed finite shape translated upward with adjusted thickness. This proof is preferable when the low mesh can be chosen last.

An ordinary model for the price on the marked subspace uses \(q\) rational copies and the zero-sum hyperplane. Every subspace of it intersects each coordinate axis trivially. The price \(a(|X|-\sum |X\cap E_i|)\) is exactly \(a|X|\) there, and is zero on every repeated unmarked term. An arbitrary leaking competitor can use each axis to gain at most its leakage modulo the hyperplane. The leakage calculation gives the sufficient coefficient \(b+a(q-1)\). Exact removal of the amplitude shifts the strike down by \(a\), with the extra factor \(1-1/q\). This is the reason the penalty can be chosen with no dependence on the actual unknown competitor.

## Additional generic tilts

A second exchange on an auxiliary amplitude treats penalties against other low sections. The actual physical price may be large on the maximizing rank subspace. The fresh image of a lift of a whole section is different. Before taking its row, choose the physical marked witness \(F\) with residual price \(c_j(F)-v|F|\) arbitrarily small and nearly full rank in the unmarked section. For every rational row the price projection inequality subtracts the kernel price. The slope lower bound applies to that kernel since it lies in the marked object. This leaves a small residual price on the image itself. The same argument applies to each auxiliary assignment. The pressure is recovered using original competitors.

When a comparison uses two independent old factors, the number of coordinates on the opposite rational model can be very large. After normalizing by its multiplicity, its dimension in each error bound becomes precisely its width. The control on the auxiliary rank error involves the strike \(t\) times that width. The number of distinct original portion cells, as opposed to the number of micro rows, is fixed. Thus both rational base meshes can be chosen first. One can remove every rational hyperplane amplitude before this calculation. Expanding its price into a large positive rank term without cancelling that term first could produce a circular dependence.

## A genuine scalar wave

A short box does not meet the definition of a wave of the rank paper, which requires length at least one. I used a full interval of length \(l\ge1\) and quaternion zero. For any prescribed comass \(v\), the height is \(C e^{-x}e^{-s/2}\) at \(x+s\) with \(C=v/(2(e^{l/2}-1))\). The forward mass is \(v e^{-x-l/2}\). The reverse step heights remain bounded while the reverse frequencies tend to zero. This gives the two prices from scalar bounds alone.

Take a low row on the leaf of narrow width \(\gamma\) and thickness \(g\), use \(n\) such rows to fill the leaf exactly, and give every one a disjoint central restriction just inside the reverse profile. The strict inequality at every corner follows from \(s+t\in(0,l)\) and \(g<\beta H e^{-l/2}/2\). The rank formula follows on passing to the direct sum of the actual leaf quotients. Its generic kernel is zero and total rank is full. The section splits as the sum of central row kernels with the corresponding leaf quotient. This works for every subset of the leaf masks and for a disjoint central background mask. Integrating from the center uses the full positive high price even after the selected leaf restrictions. Integrating from the leaf uses the cheap reverse profile. The two answers agree with the computed volume. One may use several distinct leaves with the same central tape, and the direct sum formula still applies.

This finite intersection can require very many rows for a single high profile. In particular \(\sum |G_j|\) equals the whole leaf width. A fixed number of extra strict rectangles has total possible rank loss at most its count times \(v\mu(P)\). This estimate does not control a growing set of tests at that fixed wave. This first calculation verifies the specified finite edge section. I still needed a uniform lower bound for unrestricted refinements at this point. The last two sections below address that bound in a given product and a separate normalized comparison for nonzero mixed quaternion.

## Keeping both measured systems

A proof on one physical tape and its opposite rational copy still leaves a question about a previously given product. The last two sections address that question in two steps. For the rank comparison, the amplification identity above applies to the actual quotient of any single fresh row. For the price, preserve the sum on the right side of the first determinant inequality. Write \(A_r\) for a low cylinder on the first side, \(X_r=X_{r-1}\cap A_r\) and \(Y_r=X_{r-1}+A_r\). The cost comparison is

\[
 c(X_{r-1})-c(X_r)\ge t_1(|X_{r-1}:A_r|-z)+c(Y_r)-c(A_r)-e_r.
\]

The last difference is the price of the image on the quotient. For that image repeat the argument between \(A_r\) and the whole, using \(A_r+C_s\) as low kernels. The common intersection is exactly \(A_r\) by generic tensor exactness. This gives \(t_2\) times the same image rank. Summing thus produces \(v_1+v_2\) up to arbitrary tolerance. Charging the two separate upper slope bounds on the ambient cut would only give their maximum.

The cross sum \(A_r+K_2^*\) may specialize to more than the sum of its specializations. I use many disjoint copies of the second auxiliary family before the common price index, rejecting families with large fixed excess. The selected list is for the proof of the slope upper bound and changes no original target. The estimate needs the actual one-factor contact on its cylinder and the determinant inequality. In the exact bundle setting tensoring with a bundle is exact on local objects and scales the lengths, giving that contact directly.

For the lower pressure, every condition on two measured factors may be written as intersections of sums containing a low row from each factor. Insert all rows of a missing position and intersect. Its rows have zero common kernel. This step makes both contact lists available on every added condition, even when the original condition only mentioned one factor. Use disjoint windows across the two positions at one step. Windows may be reused at later steps because the successive prices telescope. This realizes the actual price of the entire intersection in the given product.

The main arithmetic limitation remains the construction of a product with the additional specialization and price tests for two unrestricted predicate inputs. The rank-only identity and the price comparison prove what such a given product reads on the stated scalar menu. Neither creates the missing product by definition. For the scalar edge the independent one-factor pressure and rank computations already give a positive case without this extra assumption.

## Extending the comparison to every finite refinement

At first I had only the particular leaf filling. It gave the upper bound for the original diagonal, since each chosen rectangle is strict. The bound \(v\mu(P)\) for a further rectangle is of no use after taking the infimum over finite lists. An adversary can choose a number depending on both masses. What matters is a lower bound on the rank with a complete lack of uniformity in the auxiliary tests, but uniform in the final bound. For that assertion it is legitimate to choose the lifting height even after seeing every strict gap.

Reverse the edge and focus at the origin on the leaf. The initial paid term on the opposite factor is the kernel of a scalar step above the reverse profile. This kernel has mass near the desired fixed \(v\), and its own price tends to zero. There is no large penalty remaining to pay. If \(A\) is a small focus of colength \(m\), \(M\) the old low intersection and \(X\subset M\) the part within the paid kernel, initialize at \((A^*+X^*)\cap M^*\). Its price is bounded by
\[
 (|M|-|X|)c(A)+m c(X)+(w-m)c(M)
\]
at tape width \(w\). For actual bundles this is equality from the quotient \((W/A)\otimes(M/X)\). Using the entire ambient in the first coefficient loses the rank of the old conditions after division by \(m\). This is why I retained the nested formula. The focus is selected before asking for the old low price much smaller than \(m\).

The problem of fixed original positions has a simple solution for scalar cells. Enlarge each rectangle slightly inside its strict gap. A displacement close to zero carries the low translate back onto the fixed rectangle with a positive surplus in both heights. Use \(N\) low copies on disjoint lists, each of duration bounded away from zero. The determinant excess for the intersection of the low copies against the fixed rectangle sums to a bounded number independent of \(N\). The original output discrepancies on the two cells are also paid once over this union of lists. The remaining losses are the small prices of the low outputs and their cross sums. Dividing by the summed duration forces the original incidence, without any assumption of invariance of generic rank under moving a rectangle. The same copies can be used in the separate lifting windows.

The delicate algebraic question in the lifting windows is what survives projection modulo a fixed cylinder. With \(R,T\) on one tape and \(Q\) on the opposite tape, an attempted shortcut replaces \((R+Q)\cap(T+Q)\) by \((R\cap T)+Q\). In an abstract modular lattice the difference has length
\[
  \ell((R+T)\cap Q)-\ell((R\cap Q)+(T\cap Q)).
\]
Three distinct lines in a plane already give loss one. The numerical checks find positive loss in 588 of the 4,096 triples in binary three-space. This is a real extra premise. In a bundle product one can instead take the quotient of the opposite whole bundle by the saturated reference. Reduction of that quotient is the required local quotient, and tensoring with it preserves the one-factor projection test. I used only that bound, `b29vk:pair`, in the lifting proof. In particular a calculation of two independent generic flags would not establish this comparison.

The remaining excess of the specialized sum at the initial cut can be screened over disjoint choices of the entire family, since this cut is fixed before the choices. For the previous low sums at each step the excess is paid directly from the two small costs. Within a cell, the long-interval potential drops by at least the loss on the short output, apart from the projected discrepancy. A common long interval therefore suffices for arbitrarily many short height increments. The exact station calculation is `b10:wscross`. A test using only one of the two heights would fail as soon as the requested final thickness exceeds the focus thickness.

## Returning to the Borel definition and to the centered widths

The original diagonal includes Borel rectangles, weak inequalities and all phases. For a scalar wave each pair of time cells can take its two suprema over phases independently. No joint phase field or measurable choice of a maximizing phase is needed. Remove small strips from the extremities of the time supports first, so every active difference stays in a compact interior interval. After a small height decrease the test becomes strict even on the closures of sufficiently small scalar cells. Enveloping heights may greatly increase. Only the directed error toward the original test matters, and that error uses the positive part of the original height minus the envelope. Taking a maximum converts it into the ordinary scalar mass estimate. This yields `b29vy:borel`. The rank of an arbitrary intersection uses completeness only in interpreting the original category.

For the star apply the lift backwards at each leaf. The new central condition subtracts at most its mass times the old leaf widths. Its price is at most its own scalar bound times those widths, plus the small old price. At each stage keep the intersection of the low copies rather than the smaller initial lifting term. The former has arbitrarily small price, which makes it eligible for the next step. The full return to the original tests can wait until the last step. The universal lower bound and the particular upper list now agree. This resolves the original diagonal comparison at scalar stars under the product assumptions of `volume-refinements.tex`. The one-register readings can be on a different numerical realization. They compare to the same elementary number without a transfer map on arbitrary predicates.

At fixed effective widths set \(w=k_0+\sum_i v_i\) and \(d_i=k_i+\mu(P_i)\). In the orientation from leaves to center all forward comasses tend to zero. The resulting volume tends to \(k_0\prod_i k_i\) and coincides with the corresponding limit of the separate one-register calculations. This is an explicit centering family. It leaves independence from other centering choices open.

A nonzero quaternion admits a further envelope calculation. For large amplitude \(b\) the phase correction has relative size at most \(4|q|/b\). A longer interval controls the wave error parameter, and a shift restores the requested comass. The mass may now be huge. Choose the leaf width even larger, after fixing both scalar envelopes and their step prices. The normalized rank and both normalized pressure brackets agree to arbitrary accuracy. The argument gives an error of order \(d|q|/b\) in absolute rank. It would be incorrect to use it at fixed effective widths for an unnormalized mixed correction.

## Matching the original source units

I checked the original side against the nine restriction rules rather than assuming the digit models and the exact category had been shown equivalent. In I Section 6.1 take the full phase projector and divide each factor by its actual positive multiplier. Rule 3 is the needed joint rank on disjoint bands. Rule 6 has the scalar upper price used here. At width at least the mass the quotient into the slot is generically invertible, so its kernel loss on all measured places is bounded by the difference between the slot degree and the price of the kernel. This is exactly the signed estimate on the whole tape, with no finite-index correction.

Rule 9 transports a one-height condition. I Lemma 6.5(2) gives the stronger two-height output on a common larger slot. The source states this in the dual orientation using prefixes. Return to the primal orientation and pull back along the actual evaluation, which need not be onto locally. For neighboring bands the lower frequency times \(\log p\) equals the upper frequency times \((\log p)/p\). Thus all projection durations agree, including when the old width is inactive. The scalar test of I Theorem 9.1 supplies the simultaneous prime sums. The original comparison consequently uses the given restriction system without appealing to its eventual diagonal integration theorem or the central energy estimate.
