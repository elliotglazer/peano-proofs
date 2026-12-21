# Research notes on initialization by a single crossing

Article (`teams/11/weak-initial.tex`) · Author review (`teams/11/initial-review.md`) · Finite calculations (`teams/11/initial-check.py`)

## Where the preliminary inequality entered

On the ordinary incidence tape (`teams/11/weak-incidence.tex`) the determinant price of a family of rows is at least its full local index. For a saturated wave this index is \(D(P)=\mu(P)\nu(P)-S(P)\). Sending the available width to the mass would already give \(S(P)\ge-C_A\delta(P)^2\) from the desired upper price. Thus fitting these rows at their required price by the rectangle estimate and proving that estimate by the same rows would be circular. A preliminary test should use a less restrictive family. In particular there is no reason for a separate challenge in the analytics to preserve the old wave witnesses.

Use two log intervals of the same length \(h=1/64\), starting at \(0\) and \(x\ge1\). There are no internal prime lags. A frequency on the low station is \(e^t\), and the companion on its prime translate is \(p e^t\). Set \(\sigma=e^{-x/2}\). Both heights can be constant in the raw age coordinate, one at scale one and one at scale \(\sigma\). The rate calculation gives
\[
  \sigma\log p\int_{[0,h)\cap[x-\log p,x+h-\log p)} e^t\,dt
     =\frac{\log p}{\sqrt p}L(x-\log p),
  \qquad L(y)=2e^{h/2}\sinh((h-|y|)_+/2).
\]
With these heights even the full upper station can be kept for the generic rank. If \(J=e^h-1\), the charged moment is \(J(\theta_0+\theta_1/\sigma)\). Replacing the upper fraction by one for the width adds at most \(h\sigma J(\theta_0+\theta_1/\sigma)\), which stays bounded. Replacing the lower fraction by one instead would cost order \(1/\sigma\).

There is a corresponding signed-station calculation. Two translated copies of the decreasing pulse with opposite signs have exactly zero integral. The linear alignment term vanishes. Reflect both intervals in their midpoints and the overlap is \(e^{-h}L\). This is a numerical use of the signed inequality (`teams/26/signed-stations.tex`), conditional on that inequality, including its error bound. Its PA proof uses a positive number of points. Changing the number to zero would need a proof. The determinant calculation in the article uses no point count.

## Why the elementary test has just one sign

The main prime sum is \(Z=\sum W_p\), with \(W_p=(\log p)L(x-\log p)/\sqrt p\). The trace sum is \(V=\sum W_p a_p/\sqrt p\). If a scalar rectangle bound is already available, an upper bound for \(Z-\lambda V\) at its expected leading value gives a lower bound for \(V\). This first route is **b11q:one**. Higher prime powers are summable on the relevant tests. In the Laplace variable they are regular throughout the open right half plane.

There are two hazards with using an affine pulse and dispensing with the scalar estimate. First the multiplier
\[
  T(z)=\prod_{\pm}\frac{e^{(1/2\pm z)h}-1}{1/2\pm z}
\]
has nonreal zeros on the line \(\Re z=1/2\). A zero there could survive since the transform would conceal its pole. On this line Cauchy–Schwarz with the modular second moment gives a quantitative repair. The coefficient of \(\log(1/d)\) in the square sum of the normalized traces is at most one. The corresponding coefficient with \(\cos^2(t\log p)\) is at most \(1/2\) at a fixed \(t\ne0\). Using \(2|uv|\le u^2+v^2\) gives the lower bound \(c_t d^{3/4}\) against a derivative upper bound \(O_t(d)\). This also provides uniform bounds when \(t\) ranges away from zero on a compact interval.

Second, if the scalar and trace logarithmic derivatives enter with opposite signs, a common zero could disappear by cancellation. The leading scalar coefficient has a simple pole cancelled by subtracting \(hJ e^{x/2}\), since \(T(1/2)=hJ\). At any other candidate singularity the residue is \(T(\rho)(j-\lambda k)\), for the two orders \(j,k\). Taking \(\lambda=\sqrt2/16384\) prevents cancellation by the parity of the two-adic orders of \(2^{28}j^2\) and \(2k^2\). The scalar zeta function has no positive real zero in these coordinates by the positive paired alternating series. Every real obstruction therefore has negative residue, which contradicts positivity. A nonreal obstruction contradicts the Taylor majorization from the same positivity. This is **b11q:jointzero**.

One can tune the numerical mixture after fixing the candidate levels. For uniform independent directions of mean zero and second moment \(I_4/4\), change the density to \(1-\xi_*q\cdot r\). The scalar coefficient is \(\theta_0\theta_1\). The trace coefficient is \(\xi_* c^2/32\), \(c=1/8\). Hence \(\xi_*=\sqrt2\,\theta_0\theta_1/8\) gives the required ratio. The two marginals remain uniform, which is essential for the cost estimates. Rounding this number on the finite list with total error at most one is sufficient. In an implementation using the two matched signs instead, their excess probability is \(\sqrt2\,\theta_0\theta_1/32\). The needed bound on a mean error must apply to the new mixture. A control only off the diagonal in the old mixture is inadequate.

## The scalar contour and the precision schedule

The proof of **b11q:right** uses only the side of the critical line where zeros have been excluded. A contour at \(d=1/(2048(1+X))\) gives \(e^{dX}<2\). The elementary continuation in \(\Re s>0\) supplies polynomial bounds at fixed positive distance from zero real part. Divide out disk factors of modulus one on the boundary and bound the regular logarithmic derivative by applying Schwarz to the logarithm of the resulting quotient. These are local operations. The zero-list theorem as stated in the arithmetic Dedekind paper uses entire functions. The proof in the article replaces its count on the large disk by one on an intermediate disk and verifies the same enumerable maximum argument there.

Taking absolute values immediately on the vertical line would produce a logarithmic loss in \(1/d\) at a nearby zero. On each triangular partition element extend the coefficient function \(f_j(t)\) by zero, subtract \(f_j(\operatorname{Im}\rho)\), and integrate symmetrically about that ordinate. The difference cancels the dangerous denominator. The remaining oscillatory integral is uniformly bounded by splitting at \(1/X\), integrating by parts on the rest, and using bounded variation of \(s/(a^2+s^2)\) on that rest. The two Taylor terms removed at zero have inverse transforms \(c_0 X\) and \(U'(0)(1-e^{-X})\). This keeps the error bounded for every \(X\), with zero exclusion only through scale \(1/(4096(1+X))\).

The resulting trial procedure uses a mesh of the whole finite horizon. Its residual test is decidable to prescribed slack because \(c_r\) has a witnessed lower bound even if some earlier coefficients are nonzero. If any mesh test fails, search for a smaller witness or a strict failure of the combined prime comparison. The two possibilities form an enumerable alternative proved total by numerical conservation. This allows the trial to precede all later choices of intervals in that horizon. It also allows a primitive recursive next precision by the witnessing argument in the arithmetic one-sided proof (`teams/02/w-input.tex`). This bound is existential at the metatheoretic level. The explicit two-sign finite schedule (`teams/26/wave-weak.tex`) still has a useful advantage when an actual small growth formula is required. The new result concerns symmetric rectangle bounds.

## A source of good rotations before the preliminary estimate

Use \((\sin(Rv)/(Rv))^2\) and its triangular Fourier transform. The transform of the logarithmic derivative at \(1/2+d+it\) needs a uniform bound in \(d\) on a compact segment in \(t\). The lower bound \(f(d)\ge c d\) on the real line allows a simple dichotomy. A value \(f(0)\) separated from zero gives an immediate disk. Otherwise the derivative is uniformly positive on a small disk, a single simple real zero \(u\le0\) can be divided out, and its contribution to the signed sinc-square integral is nonpositive. There is no zero decision in the computed threshold. Away from zero ordinate the \(d^{3/4}\) bound and comparison at one explicit \(d_0\) suffice.

On every sufficiently late interval of radius \(b\), **b11q:prime** then gives positive weight of primes with \(a_p/\sqrt p\le1\). The proof of **b11q:scalarwindow** supplies the ordinary prime input by the same Fourier kernel, using the positive pole at one. Both can be used before any scalar rectangle comparison. The scalar estimate needs a positive absolute accuracy for each bounded polygon, fixed before the position of the window.

For a single affine profile the starting angular deviation is a real linear form \(L\). Choose one sufficiently heavy step \(k\) in each difference window and a common finite color by the pair selection. With \(c=\Re k\le2/3\),
\[
  (1+3X/2+X^2)(1-2cX+X^2)
  =1+(3/2-2c)X+(2-3c)X^2+(3/2-2c)X^3+X^4.
\]
This kills \(k^{-1}\) and its coefficients are nonnegative. At least one of the five values \(L(gk^{-j})\) is nonnegative. Four stages of the distant-band argument therefore suffice. The scalar taper and padding give a mass lower bound. The upper bound follows from averaging all right translates of a slightly increased affine profile. A strict excess would persist in a ball of directions, while the integrated excess is arbitrarily small by the scalar age marginal. No independence of the phase and the age is used.

## Ordinary elliptic operators and limitations

The arithmetic two-site construction gives an exact way to put the eight simultaneous readings on point operators. On each prime sample choose fresh low sites with labels the signed basis \(g\), and high sites \(gk_{p,\pm}\), where the two steps have real part \(a_p/(2\sqrt p)\) and opposite imaginary parts. At fixed directions \(q,r=qv\) the mean product is \(\theta_0\theta_1+c^2\beta_p\Re(v)/8\). This keeps a true right step on every measured pair. Choose the high frequency exactly \(p\) times the rational low frequency. The two separated base degrees divide the pair price in the ratio \(1:p\). Additional singleton copies restore the nominal masses and moments. Left multiplication permutes the eight readings and all their point coefficients. The map between different readings is an isometry of labelled evaluations.

The low constant price is bounded by \(O(\sigma)\) given the scalar estimate. The high price minus its budget equals \(-b V(x)+O(1)\). In the initial algebraic check the term \(-hJ\theta_1^2\) in \(a^2\mu_x\nu_x-mM_1\) was assigned an extra factor \(\sigma\). Direct substitution and the finite examples give \(hJ((2+\sigma)a^2-\theta_1^2)\). The numerical bound is unchanged. The isometries and the pure point steps do not supply an independent bound on this high price.

Another possibility was to read the trace from torsion rather than prescribing a step. A four-permutation commutator recovers \(\operatorname{Tr}(yx^{-1})\) exactly using separate conditions on \(x\) and \(y\). The resulting common rank always falls at least \(3/50\) short of even the scalar product of the two ranks. A broader obstruction applies when lower-label subspaces admit the determinant certificate in **b11q:balance** and each determinant fiber is sampled uniformly with a nonscalar conjugacy average. The mean-zero operator has norm at most \(\sqrt{8l}/(l-1)\) by its Hilbert–Schmidt norm and independent left and right unipotent weights. At \(l>4\sqrt p\) this is too small to encode a fixed negative trace gain. This is an obstruction for a particular type of ordinary representation. It involves no claim about the true image of any curve, and it does not apply to valuation lengths by identifying them with ordinary intersections.

The main remaining problem is the common arithmetic system needed for the geometric response. It must support actual charged dual masks, the generic distant-loss and full-box comparisons, and the prime measurements on their original joint operators. An abstract prescription of their probabilities, or separate two-site evaluations at widths depending on the copies, leaves that problem open. In particular the later mixed point and return conditions have not been obtained.
