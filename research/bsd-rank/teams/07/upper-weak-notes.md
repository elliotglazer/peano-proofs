# Mathematical working notes on a single upper-rank comparison

The target is the universal exclusion of a length \(j+1\) independent tuple together with a witnessed coefficient of index \(j\). Work at the least witnessed \(m\le j\). The input includes that witness and an arbitrary independent tuple of length \(r>m\). This avoids having to compute either the Mordell–Weil rank or the least witness by bounded search. Lower failures are read at one later precision. The rank gap is at least one and is used quantitatively at the last step.

## Real evaluation

The only desired long correlation is a real, decaying average. The general triangle argument obtains independent control of rectangles and of the continuation of a logarithmic derivative. At first I tried to use the full balanced-probe result. That introduces triples at additional positions and a varying bandwidth. In the upper inequality a single sign is enough. The two-interval case of b10:iwthree is a convenient source of it if that comparison is already available.

For a direct route with constant age polynomials choose \(\psi(s)=e^{-s/2}1_{[0,L]}(s)\), \(0<L\le1/16\). Its autocorrelation \(R\) is compact, and its bilateral Laplace transform \(H\) dominates \(L^2/4\) on the real axis. At a short pair with exponential cell normalization the overlap at the lag \(y\) is exactly \(R(x-y)\). With signs \(+,-\) the quadratic loss therefore has the required negative sign. At \(L=1\), using the flat pulse gives the ordinary tent version. The support restriction \(L<\log 5\) keeps all good translates on the positive half-line. The identity after convolution is clean for this reason.

For the shifted sum \(V\) take the minimum of \(e^{-\delta x}V(x)\) on a bounded rational mesh with \(\delta=\rho/8\). The deliberately large additive scalar \(A e^{\delta x}\) absorbs all near-zero terms and the mesh error. A single lower test at the minimizing mesh point makes the shifted density nonnegative on the whole finite horizon. The mesh uses the elementary bound \(|V(x)|\le32e^x\). Positivity to infinity would be a much stronger requirement. Add the unit density as insurance against the unknown signed tail of each moment through order \(n\), putting the horizon \(Z\) so far out that the worst tail is at most \(3^{-n-1}\). The additive unit has the known reciprocal transform \(1/(3-t)\).

Write \(p(t)\) for the truncation of the true Euler series at \(3-t\). The sign in
\[
 p(t)Y(t)=\left(\frac{A}{3-\delta-t}+\frac{1}{3-t}\right)p(t)
                      +H(3-t)p'(t)
\]
follows from \(p'(t)=-F'(3-t)\) to the needed order. The input row must include the next coefficient. Work at \(X_*=3-\rho/2\) and bound the power series on the larger real radius \(R_*=3-\rho/4\). The finite weighted coefficient inequality b30:polya first controls the sign of the right side on any initial segment where \(p\) stays above a fixed small bound. Then the real mesh argument b30:march prevents \(p\) falling below that bound. A second use of the same weights bounds the positive sum through \(J_0\ge 6T\) at \(X_*\). The resulting bound \(W\) is independent of \(T\). Truncating this positive sum at an earlier order \(s\) costs \(((3-\rho)/X_*)^s W\) at \(3-\rho\). This is the key to evaluating the finite Laplace integral without dividing power series on a complex disk.

Order matters. Choose \(s\) from \(W\), then \(T\) to control the direct and reflected tails, then \(J_0,n,Z\), then the coefficient precision and the mesh minimizer. The \(3^s e^{-T}\) estimate is used only for the first \(s\) moments. If the entire moment horizon \(n\) were used here, its dependence on \(T\) could break the choice. The reflected term of the autocorrelation is controlled by the same positive measure at \(\rho/2\). The lower bound for the witnessed coefficient uses row \(u\) only for the witness itself. All analytic coefficient bounds come from row \(v\).

In fact the comparison can be chosen by evaluating the mesh minimum one more time to error \(1/4\). At a reading below \(-A+3\) the pair comparison alone is impossible. At all other readings the analytic lower bound is already certified. In the latter case only the mixed experiment is needed. A pair price \(C_{\rm pair}e^{\rho x/8}\) is allowed, with length and constant chosen after the scale. An unrestricted price chosen after the comparison at the lag would destroy this test.

## Freezing a layout before the geometry

The profile \(J\) is an exponential truncated at \(T\), convolved with the pulse and normalized by \(\sqrt{H(\rho)}\). It is unimodal, as is \(e^{x/2}J\), with possibly different maximizing positions. For the latter the integral under the exponential is increasing up to the old cutoff. After that point the derivative of its logarithm is negative because
\[
 (1/2-\rho)\int_z^L e^{(\rho-c)(t-z)}\,dt <1.
\]
Thus a uniform level of \(e^{(x-b_i)/2}J/M_i\) in each cell gives an interval, even across the end of the support. The resulting exponential on a selected interval has \(e^{x/2} f_i(x)\) constant. This is why a fixed rational polynomial in age and the signed coordinate suffices for the whole list.

The expectation reproduces the desired elliptic quadratic form since positive prime-power lags never connect points of one cell. The same argument works on the discrete part of the scalar form. On its continuous part, only individual cell squares contribute errors, with total cost \(O(\sum M_i^2)\). There is a problem if one simply picks a layout by the signed expectation. Its scalar coefficient \(a^2\) is only learned during the price comparison. A bound on the signed mean of the scalar form gives no bound on its absolute value at the chosen layout.

The fix is a bounded-difference estimate. Moving one interval changes the scalar value by at most \(512 C M_i\) because each scalar rectangle is bounded independently of lag. The variance then costs \(O(C^2\rho)\). Penalize the square of the scalar value and the squared mass displacement with factors \(1/\sqrt\rho\), and allow an additional \(\sqrt\rho\) in each penalty. The chosen layout has a lower score for every later coefficient of modulus at most 81 and height multiplier at most \(2(r+1)\). This selection needs no analogous elliptic variance estimate. The score is quartic in the independent choices. Its exact conditional averages are sums over at most four free labels at a time, with repeated indices sharing the same selection. The script compares these sums directly with exhaustive enumeration on a small table.

Two further choices aid the geometric application. A separate level \(a_i\in[8,8+\eta]\) in each slot is possible. This trades an integrated price factor \(1/\eta\) for an additive scalar error bounded by \(2C(16\eta+\eta^2)(\sum M_i)^2\). The first moment sum is bounded independently of \(T\). Also the final residual can simply be bounded by \(1/64\) on the selected list. A uniform price constant known before choosing the scale is a way to prove that assertion. If that constant depends on scale, the bound \(128\rho C_{\rm p}(\rho)\le 1/64\) still suffices.

## Square lags

Omitting all the higher powers starting at the third is harmless by absolute summability. For the preliminary pair the square lags contributing must all have \(p\in[Y,e^L Y]\), giving a uniformly bounded additional cost. In the long mixed comparison dropping all squares this way fails. The sum of weights at squares grows, and the scalar contribution is multiplied by \(a^2\). The two repairs below both retain the scalar term.

* If the actual endpoint coupling extends to unit readings \(u_0,u_1,u_2\) with adjacent means \(t_p\), nonnegativity of the mean square of \(u_0+u_2-2t_pu_1\) gives the required lower square product \(2t_p^2-1\). This works because all the mixed amplitudes are nonnegative. The middle slot can have zero imposed thickness. Two unrelated adjacent couplings are insufficient.
* If even the endpoint matchings vary with orientation, fixed marginal moments still give the worst angular coefficient \(-4\) in the averaged loss. The replacement \(\beta_{p2}\mapsto-2\) costs at most \(\rho\sum a_p^2(\log p)p^{-2-2\rho}\) on the smooth profile. Back on individual layouts the bound need not hold, so select with the modified quadratic form from the start.

For the second repair take a finite sequence \(s_j=2\rho_j\) with successive ratio \(a_0=(31/32)^2\). For a common prime bound \(X_R\), define \(D(s)=\sum a_p^2p^{-2-s}\) and \(L(s)=-sD'(s)\). The secant to the next smaller argument gives a lower bound \((1-a_0)L(s)\) for the increase of \(D\). A squarefree second moment estimate gives \(D(s)\le8+\log(6C_R/s)\). Only a bound through \(X_R^{64}\) is needed, since the mean of the logarithm of the index in the normalized finite Euler product is at most \(8\log X_R\). Some candidate scale then has \(L(2\rho)\le9/8\), leaving at most \(9/16\) loss. This uses no short-prime second moment asymptotic or distribution law. The length of the list of scales depends on \(C_R\), so a bound supplied only after the horizon \(X_R\) is determined cannot be used directly.

With both repairs of the mixed tolerances, the worst allowed budget is
\[
 1/8+1/32+9/16+1/4+1/128+1/64=127/128.
\]
The restoration term \(2^{21}\rho\) fits in the remaining \(1/128\).

## Point readings, prices and logical scope

The fixed prefix is cut by \(16\zeta+4\epsilon u_d<a\). The dual score \(v-4\zeta\) for \(v=-\epsilon u_d\) is obtained by adding the positive frequency for \(v\) in the upper batch and the one for \(-v\) in the lower batch. The age correction \(4-4B_*/(M_*\Delta)\) stays positive. The denominator \(S_*\) only enters the reconstruction as a multiplier. Requiring \(M_*\) to dominate a bound for \(S_*\) would needlessly exclude the earlier actual normalization \(M_*=2^{24}\), \(S_*\le2^{26}\). The required dominance concerns \(B_*\) and its variation alone. Sorting controls approximants. An additional argument must control their prices on genuine target quotients or measure all inequalities with the admitted approximation errors.

For a late common rotation \(\kappa\), I first considered a net of masks. This is unnecessary if the horizontal point rows can be combined rationally. With the original four masks fixed, use rows \(J_{td}\mu_i\) for a rational unit \(t\) close to \(\kappa\). Conjugating the average horizontal reading by \(t\) has no effect on its real part, while the target contraction is multiplied by \(\langle t,\kappa\rangle\). Only second-order error in the net spacing remains. This requires one common mixed family with the linear and polarized identities at these combinations. If the phase contains a separate coset-dependent multiplier, this argument absorbs only the common part. The fixed masks must still be constructed in the corresponding frame.

The scalar rectangle estimate, the finite-growth row and the good-prime trace majorants are analytic data. None gives a mixed source price. For the exclusion one needs the numerical consequence of the selected experiment in \(T=\mathsf{WKL}_0+\mathsf B\Sigma^0_2\), with the actual scalar width, phase laws, target degree and evaluation all compatible on that experiment. The unknown geometric readings disappear before applying conservation. In particular, a PA construction of the point family without a transfer of the relevant comparison to \(T\) does not establish the desired \(\mathrm I\Sigma_1\) exclusion.
