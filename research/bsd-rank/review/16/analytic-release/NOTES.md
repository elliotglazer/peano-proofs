# Signed intervals and the arithmetic wave comparison

## Separating the two tests

There are two uses of central coefficients. For an upper bound, a single successful rational witness of any index \(j\) supplies a positive lower bound on its true coefficient. If earlier coefficients are too large compared with a selected length \(T\), the new index is smaller. The test may change its length and signed function along that finite descent. This is enough for the score because the surviving index \(m\) satisfies \(r-m\ge1\) when \(r=j+1\).

For the ordinary energies one needs a constant independent of the next interval. Choosing a short-interval error once and carrying it to every later diameter would leave a term of order \(B_0\epsilon e^{3d}\). Even \(\epsilon\) very small at the original list need not suffice after adjoining a long opposite band. At the least witnessed index the lower coefficients vanish, in the numerical sense that every prescribed positive upper bound holds. This permits the new accuracy to depend on the requested diameter without changing the old energy, order or constant.

The extension in the accompanying proof makes the distinction explicit. For just one diameter, the two polynomial comparisons follow from success at \(u\), failure at all earlier indices at the single precision \(25H+1\), and a bounded list of growth inequalities all at \(b_*\). For unbounded later supports one can instead fix the actual lower bound \(\min(1,|d_{m,u}|-2^{-u})\) and use radius eight to compare each new polynomial to the same central coefficients. The bounds on the displacement sums are independent of that polynomial's degree.

## The finite contour

Write \(F\) for a rational approximation about \(3\) to \(L^D(E,1+z)\), and \(J\) for the result of deleting degrees below \(m\) at zero. The three factors in the integral with Gaussian multiplier are
\[
                 J/z^m,\qquad -J'/z^m,\qquad J/z^{m+1}.
\]
The residue of the second factor divided by the leading coefficient is \(-m\). The last factor has residue one and its transform \(w\) has derivative \(p\), the transform of the first factor. Differentiating the Gaussian as well would add \(128zJ\) to the right-edge error. The product identity there supplies only the derivative of the Dirichlet series.

A finite contour produces a small horizontal error only on a prescribed range. Using the integral of \(p\) over the entire line to normalize would need control beyond that range. The replacement
\[
       p(x)1_{x<d}+(1-w(d))1_{[d,d+1)}(x)
\]
has exactly unit mass. For \(x\le d\) and every prime-power displacement \(y\), one has \(x-y<d\). This proves equality of the two convolutions up to and including \(d\). The adjustment has size \(O(B e^{-3d})\). Its first absolute moment is absorbed by the same constant used in the averaging inequality.

The smoothed elliptic measure alone already has the term \(-m1_{x\ge0}\). Integrating it over \(x\in J\), \(v\in I\) at argument \(x-v\) gives \(-m A(I,J)\) directly. In this proof the measure used for short differences stays the original elliptic measure. The calculation in SR also works after adding \(m1_{x\ge0}\,dx\) before smoothing, provided one pays
\[
 m\|1_{x\ge0}*p-1_{x\ge0}\|_1
        \le m\int |v|\,|p(v)|\,dv .
\]
Neither calculation requires dividing by an unknown value of the elliptic series on the contour.

## Where positivity and both signs enter

At the tested lengths \(1\) through \(9/8\) a pair in forward order has only one angular cross term. Restoring the full measures first gives
\[
       2|T(I,J)|\le64(D_0(I,J)+8)+N_0 .
\]
The scalar cross term is bounded below, and an upper bound still has to be proved. An average of translated pairs that splits the interval \(I\) into arbitrary pieces would use bounds at unproved lengths. Instead the auxiliary interval \(U_0=[a-12,a+12]\) has enough room to retain \(I=[a,a+b]\) on every translate \(U_0+v\), \(0\le v\le1\). Each remaining component has length at least eight. Its subdivision into the floor of its length in equal pieces uses only the tested lengths. The positive scalar density has fixed mass on this set of translates. The lower bounds on the other pieces then give the necessary upper bound on the retained summand.

Replacing the two signs by their average loses \(T(I,J)\). A lower scalar bound survives but gives no bound on an arbitrary angular discrepancy by itself. Conversely one sign can couple an arbitrarily large discrepancy of the allowed sign to a fixed scalar cost. The two signs may use different omission patterns because restoration is paid first. In the later mixed difference the weights have to agree. With different weights the two copies of the old quadratic form leave an error independent of the length of the added band.

## Width and the lower energy

The width of a new comparison is the old width. A strict slack \(t\le w-\mu_U\) and an upper bound \(B_1\ge b_U\) are fixed first. The band of length \(k^2\) to the right uses \(q_V=-q_U\), \(b_V=B_1\), and has mass at most \(2B_1/k^2\). Its own residual is \(O(B_1^2/k^2)\). The polarized residual is \(O(\delta_U B_1/k)\). Using the absolute error of the combined list instead would leave \(O(\delta_U^2)\) on the lower side. For the scalar plus four angular coordinates the symmetric scalar form averages the directions and the angular form adds them. Thus a common bound for both raw kernels costs \(2C_2\). For the wave calculation the angular coefficients gain a factor \(1/64\), so \(C_2\) suffices in the two displayed bounds of the rectangle paper.

The opposite interval is constructed separately after reversal. Its admissible slack uses the reversed mass, which equals the original moment. No equality between two energies at equal numerical widths on arbitrarily reversed supports is used.
