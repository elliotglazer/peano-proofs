# Cyclotomic truncations and fixed tests

Mathematical review under Protocol A, section scope, 17 December 2026 UTC. This appends a check to [HP-0 through HP-6](null-and-primes.md), SHA256 `fc487f2fcc43326ffa1f4accc72131e0843a8791d0b105d1001c01e88092888a`, and [HI-0 through HI-3](prime-interface.md), SHA256 `055c2b3fb163b7f6699da83cd37fa276791329ae96f7ed9a9a894f7cfee1bd24`. The question is whether the tail proof applies to a test varying within a cyclotomic fiber and whether the Artin construction would require it uniformly over growing primes. I find no open issue in these two applications. This author-side check does not certify the rest of the volume comparison.

## HU-0. Texts compared

Module | SHA256
--- | ---
[Null rule](../modules/null.tex) | `ad5ee284b017333ca4a990e7cc8a532609797ddb7effd369aaaac1ce8cfcea0e`
[Relative different](../modules/cheb.tex) | `143057b27a515e12b393aa4821f60d7f6e266e64ae23b4fce7cb474142c8f633`
[Joint kernel](../modules/joint.tex) | `770b4512c5b5a31c5f216e8d54d0a2ab17c45e4f0976332f8faf5f1483bdd8fc`
[Local contacts](../modules/jets.tex) | `c524acad2d059692de2c83908484e3261862c397519bfdf21945a980ba69ef62`
[Volume conventions](../modules/energy.tex) | `17ee75c24cf7d2ae1601088dc4724165425f403e38393e120877ec63a56ee089`
[Order rule](../modules/sort.tex) | `599851bdb9984ecc6d308859ba11c09879af549c432049db84d6ce75aa4e4df2`

The assembled working manuscript SHA256 `c26c4261ac8efb0b6f1c1456f298932aa94e04a96688cd62ab0037535538b781` contains these modules, ignoring outer whitespace only, starting on lines 13781, 7418, 5419, 7677, 12298 and 13694 respectively. The Artin application is `ap:interval` at `interval.tex` SHA256 `7e0fa753f0a4e842ea3926a5d10ab95f62285905c1910ff6e1615205648de937`. We use the revisions of the OpenAI height preprint H and the Peano ERH proof E identified in HP-0. H §9.2 gives the construction. Its estimates for zeros possibly off the line, the references to Weil, Neukirch and zero-free regions, and an external Plancherel theorem are unnecessary. E §§2–5 applied to the cyclotomic field give the line assertion on the same tables. The remaining analytic steps are in `null.tex`, including the theta functional equation for primitive nontrivial characters. This proof uses no Artin holomorphy input.

## HU-1. Periods, shifts and the sign

For a prime \(M\), the normal restriction map onto \(H_M=(\mathbf Z/M)^\times\) need not be injective on inertia. The proof at `null.tex` 106–146 uses only surjectivity at \(M\), obtained from total ramification in the cyclotomic subfield and multiplication of ramification indices. In particular the coefficient of equal-frequency pairs with nontrivial cyclotomic action uses exactly \(\log M/|I_v|\) for every such element. The discriminant subtraction cancels all remaining equal-frequency pairs with trivial cyclotomic action. Thus one obtains \(\tfrac12\log M\) for each nontrivial character and zero for the principal character, regardless of extra wild ramification.

A check that detects a wrong choice between \(\chi\) and \(\bar\chi\) uses \(M=5\), \(\chi(2)=i\), and \(p=2\). If the lower value of \(f\) is \(i\) and the higher one is \(1\), the component \(\bar\chi f\) has lower value times conjugate upper value \(i\chi(2)=-1\) for one step of Frobenius. The reciprocal orientation would give \(+1\). For the floor shift \(c=2\), the residue \(m=1\) of a jump comes from \(h=2\), giving weight \(i/4\). This is precisely \(\chi((-c)^{-1})\chi(m)/4\). At \(M=2\) the sole character is principal, so the finite contact uses primitive value one also at \(p=2\), while shifted jumps with odd \(c\) use only odd integers. The multiplier \(2^s(1-2^{-s})\) equals one at \(s=1\), as required for pole cancellation.

For the nontrivial characters the residue progression \(\Theta_\chi\) has period \(M\) in the character data. Fourier periodization has weight \(e^{2\pi i am/M}/M\) on the \(m\)th Gaussian transform, giving the conjugate character in the transformed theta function. The integral substitution \(t\mapsto1/t\) thus gives reflection at \(1-\bar s\). No periodicity in the real slopes \(U,V\) is assumed. The log-derivative shift in `nu:contour` uses \(F(s^\dagger)=\overline{F(s)}\) and \((\Lambda'/\Lambda)(s^\dagger)=-\overline{(\Lambda'/\Lambda)(s)}\). The horizontal integrals tend to zero at rate \(O_{M,f}(\log(2+|t|)/(1+|t|))\) by `nu:horizontal`. This applies separately to every fixed step input, including a truncation of a carry at a fixed \(X\). It is used only to derive an exact identity.

In `hjc:kernel` the mixed terms are for *unordered* pairs. Two copies of the constant term in \(A_\Gamma\) combine \(1-\gamma\) and \(-\log(2\pi\exp(1))\) into \(-\gamma-\log(2\pi)\). The integral over \(z<z'\) of the difference kernel counts each distinct pair on the same label once. For the sum kernel the full square gives twice the triangle after taking the real part. The number of unordered conjugate pairs divided by \(e\) is \(1/2\). These two factors cancel. The single-interval term and integrable adjacent-interval corner follow as in HP-3. Combining the finite, archimedean and pole terms leaves \(1/2\) of the sum of transform squares, by the two vertical lines.

## HU-2. Uniform estimate against a fixed step profile

Let \(w\) be bounded by \(W\) on a fixed partition of its support into intervals \([a_j,b_j)\), \(0<a_j<b_j<\infty\), common to the labels. Right translation by the kernel of restriction leaves a carry fixed. It leaves the pairing invariant because the criterion in `hj:contactvalue` depends on \(g'g^{-1}\), and at equal frequencies the weight is independent of the uniformizer by the two integral polynomial expressions of HP-1. Each left complex conjugation commutes with right translation. We may therefore replace \(w\) by its average on fibers and decompose into characters. This does not enlarge the bound or add endpoints. In particular, for its \(\chi\)-component \(w_\chi\),
\[
 |H_{w_\chi}(\omega)|
 =\left|\sum_j w_{\chi,j}
             \frac{a_j^{-\omega}-b_j^{-\omega}}{\omega}\right|
 \le \frac{3W}{T}\sum_j(a_j^{-1/2}+b_j^{-1/2})
       \qquad(T\le1+|\Im\omega|<2T,\quad T=2^k).
\]
Indeed \(\Re\omega=1/2\) and \(|\omega|\ge T/3\), including \(T=1\). This is independent of the number of labels, even for a test supported on a single label in a large fiber. By the unit counts `nu:count`, the squared sum over a dyadic band costs \(O_{M,w}((1+k)2^{-k})\). The constants for unshifted first arguments use only the principal sector, with the zero count taken over \(\mathbf Q\).

For one carry write the normalized integral on a dyadic block \([Y,2Y)\) as in `nu:sample`. At a nearest integer \(m\) to the zero ordinate \(\lambda\), expand the residual phase on \([0,\log2]\). Absolute convergence there permits the Cauchy estimate with weights \(2^{-j}/j!\) on the integer Fourier integrals of \(t^j b_Y(t)\). The zero extension to a period of length \(2\pi\) can jump. The nonnegative square calculation uses only a finite set of exponentials, so these jumps do not affect the estimate. Its bound \(2\pi\) is independent of \(j,Y\) because \(\log2<1\). Any one \(m\) is used at most \(O_M(1+k)\) times, including repeated zeros. Summation of the Taylor weights therefore gives the first branch \(O_M(1+k)\). The second uses the endpoint formula in the preceding display on the normalized block, collecting differences of successive step values. The variation of each floor there is at most one plus its slope times \(Y\). Averaging characters and taking the three signed floors costs \(O(1+Y)\) for bounded slopes. Squaring the resulting \(O(Y/T)\) bound and multiplying by the band count gives \(O_M((1+k)Y^2/2^k)\).

After including \(Y^{-\omega}\), the squared norm is at most
\[
 \frac{C_M}{Y}\sum_{k\ge0}(1+k)\min(1,Y^2/2^k)
       \ll_M (1+\log Y)^2/Y .
\]
The constants also allow the fixed slope bound. Take the triangle inequality on a finite list of zeros, summing the norms over \(Y=2^j X\). The resulting upper bound uses \(\sum_{j\ge0}(1+j)2^{-j/2}<\infty\). Vanishing of the untruncated transform at each zero holds by the jump identity, irrespective of multiplicity. Thus the norm of the truncated transform is \(O_M((1+\log X)/\sqrt X)\) on every finite list. Exhaustion and Cauchy with either a second such estimate or the fixed-step bound now give `nu:two` and `nu:one`. No exchange of two infinite summations in different \(L^2\) spaces is required.

The proofs use a single table for every input list. A real cutoff and given real slopes give a finite jump list by comparing with successive integer levels, using arithmetic comparison for coincident jumps and interval endpoints. The compact zero lists are simultaneous by E §2.5. At any fixed finite list of ordinates the exponential Taylor series converges by the common absolute bound, and the truncation tails on the geometric blocks have the displayed numerical majorants. All inductions just described are on numbers with the original data and function tables as parameters.

## HU-3. Limits in the interval theorem

Write \(\ell\) for the prime used as \(M\) above. With the original intervals fixed, first take any admissible \(\ell\), then the integer height scale \(N\), common power of two \(Z\), and descent length \(J\). At these fixed values the discarded line \(a_jD_X+\Delta_jS\) contributes
\[
 \mathcal W(a_jD_X+\Delta_j S)
    =\Delta_j^2\mathcal W(S)
       +a_j^2\mathcal W(D_X)+
                   2a_j\Delta_j\langle D_X,S\rangle_{\mathcal W}.
\]
Here \(S\) is the one-label interval indicator. The last two terms vanish with \(X\to\infty\) by HU-2. Likewise the dispersion \(a_j(Z-a_j)\mathcal W(D_X)\) vanishes. The common \(X\) is available by taking the maximum of the cutoffs over the entire finite list including the lifts of all labels. No such cutoff is fixed before \(\ell,N,J\).

The surviving separate archimedean cost at this operation requires a different bound. In `ap:comparison` the same and conjugate label interactions of \(S\) with \(D_X-S\) start only at \((\ell-1)u_->2u_+\). In measures \(du/u,dv/v\) their combined absolute kernel is at most \(2/v\) for \(v>2u\). Each embedding has a single conjugate label. Thus the total per lift over the \(J\) operations is at most \(2\beta Z^2/((\ell-1)u_-)\), since \(\sum_j a_j\Delta_j\le Z^2\). This estimate holds for all cutoffs beyond the core and is independent of the vertical zero estimates. It avoids the loss of replacing a prescribed order by the largest order on all labels.

After division by \([E:M_{\rm base}]N^2\), the order-comparison error is \(O_{\ell,J}(1/N)\), the diagonal discarded energies are bounded by \(O_\ell(J(1/N+1/J)^2)\), and the separated archimedean loss is \(O(1/\ell)\), with the original interval data fixed. Consequently first \(N\), then \(J\), then \(\ell\) can go to infinity after the cutoff limit. This proves the required uniformity independently of the growth with \(\ell\) of the constants in `nu:count`. A diagonal choice such as \(X=\ell\) would require additional estimates and is never used.

