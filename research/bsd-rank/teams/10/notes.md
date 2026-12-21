# Research notes on finite common lifts

## Which problem needed changing

I, 27124–27228, stabilizes the heights of all selected objects in a union of size larger than its initial geometry. The union is complete, so one can argue with projections onto an infinite intersection and with exact minimizers. The bare act of repeating a point is easy in arithmetic. Proving that new competitors did not lower a minimum was the hard part. There is a second issue in the proof of (4.24). To compute the height of a threshold one uses proximal minimizers for each \(t=1/j\), passes to zero, integrates, then upgrades an almost-everywhere identity by lower semicontinuity. Neither a rate for lower semicontinuity nor a uniform test norm occurs in that argument.

I kept the problem in probability units. In particular a centered flag doubles to two copies of itself. A cut in the doubled system is different from the image of its indicator. This distinction controls the last power of \(N\) in the local limit calculation.

## Why a finite list alone does not settle it

A bounded decreasing sequence can be treated at a chosen precision without any rate. Ask on a finite mesh which levels it ever crosses strictly. In \(I\Sigma_1\) one can answer a coded finite array of such questions by maximizing the number of affirmative answers with simultaneous finite witnesses. A single index after the last witnessed crossings works. But in the original problem the value to minimize involves a still unknown height. Testing that a proposed extra bound is compatible with all other bounds is universal. Searching over arbitrary points with such a price is a second-level existential problem. In particular, putting absolute values or rational endpoints on all the entries does not push the search back to the first level.

There are two ways around part of this.

* For genuine optimization against arbitrary admissible prices, take \(I\Sigma_2\). Optimize the sum for the entire list and compare by replacing one component at a time. That forces every selected mutation to be checked in the same background family. Optimizing separately and concatenating the resulting families would not justify their joint admissibility.
* For comparisons with bounds obtainable from the same data, optimize a single certified tensor price and divide it afterwards by the finite game in the article. This uses \(I\Sigma_1\). The quantifier on offered bounds is genuinely different.

## Rejected first version of the projection argument

Let \(x\) be on \(AB\). Place many copies of \(x\) on disjoint \(A_iB_i\). A partial swap turns \(x[A,B]\otimes x[A_i,B_i]\) into a split point for the partition \((A,B_1,\ldots,B_r)\) and \((B,A_1,\ldots,A_r)\). Average over \(i\) by successive geodesic means. The extras in the first description have norm \(\|x\|/\sqrt r\). This is the right metric estimate, including for local points without a dilation action.

The cost argument fails if one simply keeps the price of the split expression. It gives \(2c_x\). This can actually happen in the elementary case \(x=u\otimes v\). For the first approximate factor one gets \(u\) together with \(r\) copies of \(v/r\). Their total height is \(h(v)\) although their distance to zero is \(\|v\|/\sqrt r\). The other factor has the opposite error. This example even has exact swap invariance. The calculation explains why neither metric convergence nor upper estimates on individual spectator entries suffice.

The repair is to retain the term \(t\|m\|^2\) in each admissibility test. A perturbation \(d\) costs \(w^2d^2/(t'-t)\) on passing to \(t'>t\). When there are \(k\) occurrences the charge change is bounded by \(2w\sqrt k\,d\,\|m\|\). The quadratic penalty pays once on the outside test and once proportionally to \(k\) on the inside prices. There is no dependence on the size of the auxiliary product. The repaired proof first prices the geometric mean as a convex combination, transfers to the split product, and only then decomposes the price of that product.

## The group and the lower comparison

The direct limit in I uses tails of commuting interchanges. In a finite array the corresponding group is the translation group on the binary indices of the repeated copies. Its diagonal action fixes every old input. Its action on the first component need not do so.

Write \(E_j\) for the mean square energy of an approximate barycenter under this last action after \(j\) doublings. Strong convexity between the lifted old mean and the new mean bounds the squared displacement by twice the energy gain plus a prescribed small error. Summing before selecting \(j\) handles any coded number of points. A single small displacement witnesses the approximate swap needed by the previous argument.

An auxiliary issue is the lower comparison with all split products in a later carrier. The group need not fix newly created split products. Take a near-best split point in advance from all finite spectator and copying choices together. That question is enumerable in the pure geometry. Allow the same group to permute the repeated spectator blocks in the comparison with this one point. The orbit of the bare input is unchanged, and the comparison point is now fixed. This is why one must use an orbit mean with a numerical near-minimality estimate valid in any later carrier. The finite running-mean argument has exactly this property. An arbitrary almost fixed point of the action need not have it.

## Moving a test without a Tits limit

I, 8094–8248, moves a test past the direction \(D\) by permuting a scalar staircase of slots. The proof compares rays in the cone at infinity. A useful shortcut is to compare the functions \(d(p,\cdot)^2/2+L b_X\) for the two arguments of the shear. If they nearly attain their theoretical lower values at the same point \(q\), then the increments from \(p\) to any point of a ball nearly agree. The four-point inequality cancels the large speed of the auxiliary coordinates. Applying the usual approximate-minimum inequality directly, without taking the four-point difference, produced an error proportional to the norm of the entire auxiliary product. That error could not be paid from the new bound.

The exact generic equality \(sD+x=sD+y\) is stronger than a tangent equality. At the local place use the specialization of the split side as \(q\). Contraction gives an upper estimate for the other Busemann function there. Admissibility at \(sD\) controls the unknown deficit at the base. These two inequalities suffice for the increment calculation.

A second obstruction appeared with large multiplicity. Using a single long cyclic staircase with slot weights given by the sum of \(k\) directions makes the new test norm grow as \(k\). Its squared penalty then grows as \(k^2\), while there are only \(k\) new fees. Use one independent staircase per occurrence. The auxiliary tests remain one test entangling the whole array, but the centers of the comparisons are product points. Their losses add and the squared extra test norm is \(O(k)\).

## Two kinds of slack

The coefficient \(t\) controls perturbations of points in a challenge of arbitrary norm. It does not by itself pay the price of replacing an unlimited list of auxiliaries when proving \(h(\lambda X)\le\lambda h(X)\) for \(\lambda>1\). That operation first divides all the auxiliary inputs by \(\lambda\). Any positive error per auxiliary occurrence would be an unbounded error in the proof for \(X\). Instead allow each explicitly listed old bound \(c_i\) the reserve \(t r_i\). The extra error in the individually scaled auxiliary bound is paid from the increase of this reserve. Implicit zero tests have no reserve and scale exactly. Weighted reserves are used when an early point and a later one live on carriers of different sizes.

For lower witnesses one selects on two nearby parameter levels, although their ratio can be arbitrarily large. If lowering a price by \(2\gamma\) fails already at the larger coefficient \(b\), but that price works at \(a\), then for a witness of multiplicity \(k\)
\[
                    \|m\|^2/k\le 2\gamma/(b-a).
\]
The number of auxiliary occurrences in the witness is immaterial. A sufficient starting level can be chosen backwards separately for every candidate \(b\).

## The product-grid calculation

The first target was the height of a level of a normalized sum. I initially used the rectangle formula of I, 26302–26337. That gives heights of cuts under a maximal-height hypothesis but does not directly give the formula for a full local reference. On a grid each augmented price \(H=h+B\) is approximately modular by submodularity together with equality in the tensor sum of the cylinder flags. Choose an extension of the order by the sum of all generator indicators and form the increments in this order. They define a linear functional on all cell functions. Nevertheless the values on the coordinate functions alone do not determine a signed functional on the product. An interaction term could remain.

For a down set \(D\), subtract all one-coordinate conditional means from its indicator and add the appropriate constant. The resulting \(K\) has zero conditional mean on every single axis. On \(r\) copies of each axis insert each possible combination of copy indices, dividing the resulting sum of \(K\)'s by \(r^{d-1}\). Its formal linear value is \(r\) times the unwanted interaction. Its norm is bounded independently of \(r\) because two index tuples must agree in at least two coordinates to give a nonzero covariance. A small multiple of this function can be added to or subtracted from the strictly monotone integer weight on the grid while preserving monotonicity. The old lower witness grows by \(r\) in value and by only \(\sqrt r\) in Lipschitz constant. The two signs now force the interaction to vanish up to the specified error. This works also for the signed charge using its Lipschitz bound. The inner calculation of approximate modularity needs a precision depending on \(r\). The two-parameter witness chosen before \(r\) resolves this order.

## Heights at atoms

For a score with consecutive *occupied* values \(v_{j-1}<v_j\), the relevant summand is
\[
 \sqrt N\, H(U_{v_j})\Pr(\sqrt N s-v_j\le S_{N-1}<\sqrt N s-v_{j-1}).
\]
The half-open interval is essential at equality. It contains \((v_j-v_{j-1})/h_0\) sites of the difference lattice of span \(h_0\), even if many of those sites have zero mass at small \(N\). A weak central limit theorem gives insufficient control after multiplying by \(\sqrt N\). Fourier inversion and a Bezout combination of the support differences give a uniform lattice estimate. The finite sum of the resulting coefficients is the layer price.

A bound on the second moment alone cannot determine the number of copies. For example a centered law with masses \(1-p,p/2,p/2\) at \(0,\pm p^{-1/2}\) has variance one. Until \(N p\) is large its normalized sum can retain mass almost one at zero. Take inverse-square \(p\) to make this a rational example. This is also why a single number of doublings chosen before selecting arbitrary flags would be incorrect.

## Removing an apparent circular dependence on the number of copies

There were three separate repairs.

1. For interpolation with inputs of known norm but unknown supports repeat the entire challenge and work in the metric divided by the square root of the copy count. This bounds fourth moments by a function of the norms. The original challenge follows by regrouping. Only the proof of the transfer uses a support-dependent number of copies.
2. For threshold control of a selected point, first clip a normalized sum, split the clipping into many thin ramps and average the different positions of the ramp inside a fixed coarse bin. One position costs at most the original price plus slack. Every bin of the final lattice has normal probability bounded below before one chooses the thin ramp width. One can decide the pricing tolerance for that final lattice first. Only then choose the ramp width to transfer the price to the exactly rounded flag. A direct transfer to a coarse grid by its mesh error would have required the squared mesh to be smaller than an admissibility tolerance depending on that same mesh.
3. If a cut of a near-minimizer becomes cheaper than predicted, use it throughout a short interval of length \(\ell\). The recovered flag loses \(O(\ell^{3/2})\) in metric accuracy, but saves order \(\ell\) in price. Outside this interval use much finer sampling. The price improvement contradicts the original comparison. This argument uses the stronger arbitrary-price version of minimization.

## Why the finite game uses joint prices

The choice of a joint tensor price precedes the division among positions. Reversing this order can lead to a universal feasibility search. A simple matrix of alternative differences has rows \((1,-3)\) and \((-3,1)\). Each alternative can be expensive in one row. A half-and-half mixture improves both rows by one. The finite game proof formalizes the full alternative by eliminating rational weights.

Soundness of a proposed cheaper bound must have a universal formulation for induction along a finite derivation. The only conclusion recorded at each line is admissibility of a single product bound. A proposed table can remove rows only by exhibited failures. If a mixture of attacks is cheaper in every surviving row it must work for at least one genuinely admissible row. A short empirical average of the proposed attacks suffices. The chosen final point is fixed independently of which row is valid. For each passing row a possibly different cheap sample is transferred to that same point with the squared perturbation cost. This is the use of the second moment of the empirical error. Replacing it by the squared mean error would be wrong.

The offer rule still matters. An arbitrary lower price on a new flag, known solely to pass every future admissibility challenge in one selected model, need not have a finite derivation. The game conclusion does not quantify over those prices. The proof with second-level induction does.

## Scope for the rank problem

The final estimates for the translated high Gaussian level retain an arbitrary rational multiple of the positive lower bound for the normal tail. They allow a finite list of tests whose lengths, score gaps and target ranks are all parameters. The high-level group argument completes the square with the additional normal variable and estimates its exceptional mass by the second moment of the change of density. This gives an error with explicit dependence on the number of bands. Needed inputs include a joint scoring tree in the common flat. Pairwise normal laws alone cannot supply ranks of an arbitrary multiple join.

The larger gap is an actual arithmetical model of the initial geometry with its admissible bounds, in particular the simultaneous digit and control data. The continuous argument also needs exact predicates and their lattice operations. An orbit mean close to a split point gives metric estimates, but this comparison alone cannot send a nearly satisfied equation of predicates to an exact kernel or cokernel. Those issues reach beyond the finite lift calculation.
