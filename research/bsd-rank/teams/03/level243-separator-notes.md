# Common base for the level-243 charts

## Avoiding extra poles

Weak approximation at the vertical valuations gives an element with any prescribed separating reductions at the components. That alone leaves a serious defect. A horizontal pole in a smooth disk can be cancelled on reduction by a nearby zero. In the ratio \((s-a)/(s-b)\) with \(a,b\) distinct of positive valuation, the reduced function is one although the characteristic-zero pole remains. Composing the ratio with a fixed Möbius transformation still leaves a whole nonconstant disk over that missing value. A degree calculation based only on the reductions would fail.

I instead prescribe every horizontal pole at the outset, using ordinary sections with disjoint specializations. The coefficient of the pole has to be a unit. If one imposes arbitrary first-order principal parts at a large list of points, the finite obstruction matrix could have columns at different valuations. A relation over the generic field need not have all its entries units. The repair is to choose the points on a single component at a time, after adapting the finite list of obstruction functions to that vertical valuation.

## Trace interpolation

Choose a function \(X\) with separating reduction on the component in question. Let \(f_i\) be a basis over \(K(X)\), regular over finite \(X\), with trace dual \(f_i^*\). On an unramified fiber the numerator \(\sum_i f_i^*(P) f_i\) is exactly the delta function of \(P\). Dividing by \(X-X(P)\) gives a local simple pole at \(P\) and no other finite pole. At infinity the poles are controlled by the rows \(f_i^*X^j\) for \(0\le j<a\), where \(a\) bounds the pole order of \(f_i\) relative to \(X\). Those rows are linearly independent over constants. Killing all of them by an evaluation relation makes the combined function regular at every point at infinity. These conditions can be redundant as restrictions on allowable principal parts, but their row independence as functions is enough.

To normalize a list at one vertical valuation, first choose a fixed set of ordinary sections giving an invertible evaluation determinant. If the reductions are dependent, replace a row by a primitive lifted relation divided by the uniformizer. Integrality on those sections persists because their original denominators were units after vertical normalization. The determinant valuation decreases by one, so eventually the rows are independent on reduction. Moving to a new list of one more section than rows in general position now gives unit maximal minors. Their signed relation has the desired pole coefficients.

Summing the functions for the individual components preserves the principal parts. If the minimum vertical valuation is negative, scaling it to zero kills all simple principal parts on reduction. The scaled function is regular on every component and the constants coincide through the node rings. Subtracting their common lift improves the minimum. Once all valuations are nonnegative, the simple poles survive and the degree equality is exact. This uses only the disk and annulus factorization calculus, without a special-fiber genus comparison.

## A two-component test in residue characteristic three

Take \(UV=3\) and the two ordinary coordinates \(U,V\). Use the unramified extension with \(i^2=-1\), \(X=U^2\), \(f_1=1,f_2=U\), and the three sections \(U=1,i,1+i\). Their squares are distinct modulo three. The dual is \(1/2,1/(2U)\). The coefficients \(c_j=\alpha_j(\alpha_{j+1}-\alpha_{j+2})\) cyclically are units, summing to zero together with their quotients by \(\alpha_j\). Combining the kernels gives
\[
 H(U)=\sum_j\frac{c_j}{2\alpha_j(U-\alpha_j)}
         =\frac{C}{\prod_j(U-\alpha_j)}
\]
for a unit \(C\). The common function \(H(U)+H(V)\) has six distinct simple poles and two reductions of degree three, both separating. At the node the value is \(2H(0)\). Starting instead with the basis \(1,1+3^kU\) forces repeated determinant normalization, recovering the same independent rows. The accompanying exact diagnostic checks the rational Gaussian arithmetic and the determinant descent through \(k=19\).

This example tests the general construction. The actual modular curve requires its ordinary-section and chart hypotheses to be verified in the modular coordinates.
