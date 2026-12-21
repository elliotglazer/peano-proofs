# Research notes on folded rows and the two choices

These calculations extend the earlier [reserve notes](charged-reserve-notes.md). The obstruction at the end of `teams/24/reserve-factor.tex` concerns the full rate demanded of a sum on common rows. I investigated which signs are used when the array of rows has no independent identity wire common to its two branches. I kept the ordinary, marked and auxiliary stages distinct.

## A pair of terminal readings

The row parameter is \(j\). The original normalized price \(q_j\) is nonincreasing. Shortening gives \(q_j \le \widehat q_j \le q_j+E/j\) on a fixed finite list. A useful first mistake to avoid is to apply the row shear to the second term of \(\Sigma(a,b)\) and then try to reuse the same wire for the first term. The comparison to an ordinary tensor times the layout identity survives such a sum. An independent ordinary row identity need not survive.

For the rectangular upper bound separate the opposing variable by the finite strip bound for the mixed difference. The path endpoint is \(T=\Sigma(a,b-s)\). The numerator of a directed call only needs
\[
 \widehat q_Y(O,T)\le \widehat q_l(O,T)+E/Y,\qquad l<Y .
\]
The subtracted endpoint \(a\) has the wrong sign. It is a basic array, so its origin convergence does have a rate. Only a bounded piece of the mesh is needed here. The last exponentially small piece uses the actual \(Y\) and does not change the choice of \(l\).

For positive calls on large powers, the late first value of \(Z=\Sigma(r^b,z^b-s)\) can be moved to the matched \(x^b\) before estimating. The matched price vanishes there. Now
\[
 \widehat q_{l'}(x^b,Z)\le\widehat q_Y(x^b,Z)+E_Z/l',\qquad Y<l' .
\]
The factor \(E_Z\) can grow with \(b\). Taking \(l'\) after \(b\) handles this. Reversing either comparison would reintroduce the missing rate. The same intermediate \(Y\) controls prices on both sides.

## Why the loss is bounded in the useful units

I first tried to show that all the projected values approximately agreed between the early and late tables. Moving the early separation after the large power would create a cycle of size requirements. Instead let \(L,R\) be the two squares of the centered left distance to the origin and the centered right distance to the target. Set \(D=L+R\), \(P=2Y^2(\widehat Q_Y-1)\). The earlier rectangle and the two lower power tests give
\[
 R^+-e\le P(x,z),\quad L^+-e\le P(O,r),\quad
 P(x,z)+P(O,r)\le D^-+C_z+e .
\]
Here \(C_z\) bounds the opposite origin against the target. It can be fixed before the opposing ray time \(S\), or before the depth \(t\) of a scalar axis. No identification of the left and right metrics is needed.

Thus \(g=D^- - D^+ + C_z+3e\) is nonnegative, and \(P(x,z)-R^+\le g\). A common transition keeps the sum of the expected \(g\)'s below the sum of the \(C_z\)'s plus small errors. Take enough transitions for the initial \(D\)'s, even if they are quadratic in \(S\). The extra upper charge is divided by \(2S\). This avoids a convergence threshold or a lower bound on sample masses. The expectation is taken with a fixed marginal across transitions. Re-selecting the law separately at each radius would lose the cancellation of \(D\).

The same estimates for a point mass give an error constant independent of axis depth. The coefficient of the desired projection value on an axis is \(2tp\), where \(p\) is the retained row fraction. Thus it is sufficient to control a conditional square up to this fixed additive constant.

## A constituent with denominator at least one

The step functionals \(U,U'\) sum to the valuation \(V\) and have rates \(\beta,1-\beta\). Dividing by \(\beta\) and treating small weights separately was an awkward preliminary route. The positive call proof already allows a factor in front of a powered tail. I used
\[
 W=\frac{V+F}{1+\gamma}, \qquad
 (F,\gamma)=(U,\beta)\ \text{or}\ (U',1-\beta).
\]
Its shifts have rate one, its calls are bounded by twice those for \(V\), and its interchange cost is controlled by the corresponding cost for \(V\). A factor two in the positive tails costs only a constant divided by the large power in logarithmic units. The mean of an unprojected centered entry for \(W\) is small by concentration of that basic entry at a further separation. This needs no rate on a folded join.

The finite order argument has a subtlety here. A valuation known to meet modular identities with small errors cannot just be substituted in an exact metric theorem. The finite flag grids turn the relevant identities into linear constraints. The elimination in `teams/24/folded-axes.tex` uses an extra copy of the coordinates with a proximity bound. With no proximity term in a false projected row, its deficit is fixed. With a positive coefficient of a proximity term, the allowed error gains that coefficient times the proximity. All scalar shifts used in this calculation can be on finite rational grids. The still unknown row fractions never multiply unknown variables in these repair constraints.

The independent check in `teams/24/folded-constants.tex` uses the additional ungraded powers in `teams/29/ordinary-products.tex`. There one can center a temporary sum at its earlier price, use the later power, and then bound the conditional later square directly by the earlier auxiliary square times the rate. A separate finite telescoping on each sample gives an arbitrarily small discrepancy. This route needs the additional arrays as ungraded tensor factors. The first route only asks for folds in the first comparisons and their usual witnesses.

## Fixed grades when terminal separations differ

The next concern was the scalar correction on a grade of a rational comparison tensor. The inner choice on each sample has no reason to pick a common separation or a common auxiliary. The ordinary constants agree at a fixed separation, including on the extra fixed mesh sums. I used this as a one-sided comparison between samples.

For a fixed basic pair the early auxiliary has distance at most \(K\) to its origin. Choose an \(m\)-cube of the pair so \(2K/\sqrt m\) is small. Its first mean opposite square divided by \(m\) is at most the early auxiliary square plus a small error. On another sample at a later separation the corresponding first mean can only increase by a small error, since the signed bound for each mesh call uses fixedness at the earlier separation and monotonicity afterwards. On that later table the product polarization and domination bound the actual auxiliary square from above by this first average.

For each possible early table one can use a different cube size. Include all the corresponding product tests in every table of the next group. This gives \(u_{p+1}\le l_p+e\), where \(u,l\) are the maximum and minimum over all the samples, places and scales of one group. The spreads telescope. One group has small spread on every fixed pair. A fixed scalar axis gives common projection values, then common graded corrections, on every sample. This strengthens the per-sample version in `teams/29/ordinary-selection.tex` on its fixed rational domain. Its use only requires the fees for the actual finite block words.

## Two checks on the physical calculations

For a repeated record or box the ordinary coefficient at ray time \(a\) is known from the half perimeter or the fresh branch integral. The normalized error is bounded by a constant depending on \(n\) divided by the number \(N\) of repetitions. I used an ordinary comparison on either side of one terminal table to read the two squares, without changing the valuation between the squares. On \(l^2\) groups the calls at separation \(a/(16l)\) give a bound on \(\mathbb E e^{8l|X_j|}\) for the clipped group displacement in unit time. Taylor expansion and summing the logarithms then give the only exponential test needed at \(aJ\), to error bounded by a constant times \(1/(lJ^3)\) plus the variance remainder. This avoids identifying an exact limiting law. The incoming parameter can already be fixed when choosing \(l\).

I also checked the passage from the clipped block comparisons to finite pairings. Equal distances to the two targets only cancel the distance terms of the pairings. The target norms themselves need not be equal in a modular lattice. For the two-row unipotent lattice over a discrete valuation ring in the proof, the direct sum of its two grades is the unit lattice. Their squared norms differ by \(h^2\) even when the distances to a shifted block point agree. The extra cost at finite time is at most \(B^2/(2S)\) and is chosen small after the target window. The original argument using the difference of squared distances and a limiting Busemann function has no such finite pairing issue.

## Numerical scope

I used the retained-decision results from the assembled reserve paper (`reserve.tex`), section 8. A complete finite law with its rounded price entries is already numerical. The later samplewise choices need no further decisions of an external function. For graph-linked inputs use the bounded key budget on one committed run, with repeated keys for repeated choices. When appropriate a rational dependence among sample columns reduces the support to the number of required means plus one. All selected columns must be included before that reduction. An arbitrary new later observable could distinguish the discarded rows.

The positive programs of `teams/09/window.tex` require a named initial history, actual one-step feasibility and uniformly covered evidence. The numerical work on the folded comparisons gives such a finite procedure once its inputs have been obtained. It does not create the initial affine feasibility, additional charged word tests on unnamed physical arrays, or a register interpretation for arbitrary later flags.
