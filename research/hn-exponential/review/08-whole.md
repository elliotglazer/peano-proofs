# Independent review of the high-dimensional graph bounds

**Version reviewed.** `double.tex`, §§10.1–10.7, SHA-256
`6a71921dbd605ea93b79f211c231714f20e6c1410329afccd03f13c21e895062`.

**Verdict.** The stated constant loss and the finite rational witness bounds follow. I found no blocking error. In particular, the one-sided zero count has the correct direction at a zero, the logarithmic product estimate is uniform at both ends of the interval, and the extra spatial derivative needed for the agreement bound is available. The twenty numerical applications also pass an independent calculation.

## What improves

[Davies, Theorem 1.4 and §8](https://arxiv.org/abs/2610.12301v1) gives the base-two rate with an $o(d)$ term in the exponent. The convergence of root measures and the subsequent truncation of the logarithm in that argument give no stated absolute bound on this error. A loss of $\sqrt d$ in the exponent, for example, would be compatible with that rate.

Here $D=4\lfloor d/4\rfloor$, $\nu=D/2-1$, and the radial multiplier is bounded below by $-B$ with $B=60\cdot 2^{-2\nu}=240\cdot 2^{-D}$. This also gives the density estimate $B/(1+B)$ in dimension $D$ by Davies's derivative criterion. The manuscript's own quantitative argument leaves room for a strictly positive agreement estimate at $k=2^D/256$ and produces a finite induced rational graph of chromatic number $k+1$. Thus the loss relative to $2^d$ is at most a factor $2048$, with the worst rounding at $d\equiv3\bmod4$. The improvement concerns the uniform strength of the asymptotic guarantee. The exponential base remains two. In individual dimensions the numerical results can be much stronger.

## Testing the root construction in §10.3

### The half-unit margin in the zero count

The dangerous case is a Bessel zero earlier than its assigned midpoint permits. An estimate of the correct order of magnitude for the number of zeros would be insufficient.

Write $a^2=\nu^2-1/4$ and $Y=\sqrt{x}J_\nu(x)$. Positivity and convexity on $(0,a]$ follow by continuation from the series. Integrating $Y''(a-h)\ge (2h/a)(Y(a)-hY'(a))$ to $h=a^{1/3}$ gives $Y'(a)\ge(3/5)a^{-1/3}Y(a)$, including the nonnegative derivative at the left endpoint. With $x_0^2=a^2+a^{4/3}$ and $p=\sqrt{1-a^2/x^2}$, one has $p_0(x_0-a)<1/2$ and $p_0\le a^{-1/3}$. The constant-frequency solution starting at $a$ therefore has positive derivative up to $x_0$, since $\tan(1/2)<3/5$. The correction to the derivative is an integral with a nonnegative cosine kernel until a first zero. This rules out such a zero and proves positivity of the derivative at $x_0$ without assuming it in advance.

For $t=\sqrt{x^2-a^2}$, $w=I_a(x)$ and $V=\sqrt p\,Y$, direct differentiation gives

$$
b=\frac{a^2}{2t^3},\qquad
V_{ww}+(1+q)V=0,\qquad
q=-b_w-b^2=\frac{3a^2}{2t^4}+\frac{5a^4}{4t^6}.
$$

Hence $0\le\int_{w_0}^w q\le b(w_0)=1/2$. Already at $\nu=7$ we have $a^2>27$, so $w_0\ge 1/(3(1+a^{-2/3}))>1/4$. The initial angle of $V_w+iV$ is below $\pi/2-1/3$ since its cotangent exceeds $1/2$. Its derivative is $1+q\sin^2\theta$. The net upper margin after integration is $1/3+1/4-1/2=1/12$. Replacing $I_a(s)$ with $I_\nu(s)$ costs at most $\pi/[8(\nu+a)]<1/12$, since the parameter derivative is $-\arccos(a/s)$. These inequalities improve as $\nu$ increases.

The angle increases from the first quadrant. Its floor after division by $\pi$ counts crossings **including** the current endpoint. Consequently, at the $i$th zero $j_i\le2\nu$,

$$
i-\tfrac12 < I_\nu(j_i)/\pi
             =\nu(1-F(\nu/j_i)).
$$

As the tail of $F$ decreases, $r_i>\nu/j_i\ge1/2$. The count at $2\nu$ is below $(\nu-1)/2$ even at $\nu=7$, since $\sqrt3/\pi-1/3<1/4$. The prescribed moves therefore decrease every affected factor $|x^2-b_i^2|$ for $0\le x\le1/2$. Unused roots clipped at $1/2$ can only add zeros at the cutoff. Simplicity of the Bessel zeros ensures sign agreement in the open interval. The boundary case $j_i=2\nu$ gives product zero, regardless of multiplicity caused by clipping.

### Why discretization costs a constant

After scaling the uniform midpoint sum to unit cells, the nearest integer places the singularity at $0\le h<1/2$, apart from a node where the product vanishes. Adding cells for symmetry only increases the midpoint error, by concavity on each added cell. At an endpoint the added logarithmic singularity is integrable. The central pair loses at least $4h^2$ in error while the outer pairs gain at most $\int_1^\infty(4/3)h^2t^{-2}\,dt$. At zero displacement the bound is $2(1-\ln2)+1/6<5/6$. This includes a single original cell.

For the transport by $F$, averaging the arcsine laws gives the stated potential $1-3\ln2$ throughout $[0,1/2]$. The secant slope $g$ of $F$ stays above $3/7$ even at the extreme tails because their half-unit masses exceed $3/14$. For $t\le0$ the slope is at most $3/4$ by splitting at zero. On the positive side it is at most $9/8$. The derivative of $(t-x)w(t)-F(t)+F(x)$ has sign given by $(t-x)w'(t)$ on each smooth piece. This permits one maximum on the negative side and one on the positive side. Continuity gives the same variation control at the cusp $x=1/2$ and at $x=0$. Thus half the variation of $\ln g$ is at most $\ln(147/32)$. The uniform midpoint error and this variation bound add in the logarithm. Neither grows with the number of nodes.

The exact parity choice matters. At $x=\nu/s$, the Bessel prefactor and polynomial leave $x^{\nu-2m}=x$, supplying the central quantile in the symmetric product. Dividing by that node would spoil uniform control as $s\to\infty$. For $s\ge2\nu$, the deleted interval of radius $1/\sqrt\nu<\pi/6$ lies where the sine is at least $1/2$. Integration by parts on both remaining intervals gives $\pi |J_\nu(s)|\le 2/\sqrt\nu+8\sqrt\nu/s\le6/\sqrt\nu$. This cancels the $\sqrt\nu$ from the factorial estimate. The final constant is bounded by $2(11/4)(7/3)(147/32)<60$.

## From a single radius to a finite graph in §§10.1–10.4

The line estimate avoids a possible circularity. Small overlap at radius one supplies no vacant annulus. On each segment the bad occupied starting points lie within its last $\alpha r$ of occupied length. Translation averaging therefore bounds their measure by $\alpha$. On the complement one can select $\ell+1$ separated points after discarding the large values of $h$. The factor $\ell!$ from Rolle's theorem cancels against the divided-difference denominators up to the binomial sum $2^\ell$. Integrating the resulting pointwise inequality needs no measurable choice of nodes.

Apply this only to real finite Fourier projections. The sphere transform satisfies $s^a|\phi(s)|\le\nu^a$ up to $a=\nu$, and $2m+1=\nu$ gives exactly the required endpoint. The coefficient costs follow from $mD/\nu^2=1-1/\nu^2$ and $\sqrt{c_{2j}}/c_j\le 2^j$. The nonzero-mode loss is at most $B(\rho-\rho^2)$ even under projection. With $\rho\ge1/k$ and $kB=15/16$, the signed pairing is at least $2^{-2D-4}$. If $\eta\le2^{-6D^2}$, the two upper terms are at most $2^{-D^2+6D+3}$ and $2^{1-5D/2}$. Both are below $2^{-2D-5}$ for $D\ge16$. Mean-square convergence suffices for the occupied-set norm. No derivatives of an unsmoothed indicator are taken.

Taking the infimum gives $\mu_k\ge1/u$ even if the strict pointwise inequality loses strictness. [The lattice theorem, Theorem 1 and §5](https://github.com/elliotglazer/peano-proofs/blob/public-v1.39.0/releases/v1.17.0/lattice.pdf) applies at $B_{\rm lengths}=1$ and $u=2^{6D^2}$ independently of any chromatic lower bound. Its upper comparison for $\mu_k$ implies $m_k\ge31/(32u)$. I checked the explicit denominator against the recursion starting at $P_0^6$ and refining at indices $1$ through $M-1$. This accounts for the floor with numerator $M-1$. The exponent $DL$ is less than $2^{7d^2}$ since $\log_2 D+27<D^2$. Padding with zeros and taking a vertex-minimal obstruction preserve the bounds. No theorem on an infinite colouring or assumption of the desired finite graph enters this implication.

The uniformity argument is credible in the stated classical $\mathsf{ACA}_0$ framework. Grid crossing estimates give a modulus for mean-square approximation at each mesh. Power series with bounded-interval remainders and a positive lower bound on the phase vector norm give a coded continuous angle. Crossings and quantiles can be tabulated simultaneously by rational bracketing and arithmetical comparisons, including equality at the right endpoint. The mixture's logarithmic truncation error is at most $9\delta/4$ by the density bound. No iterated choice of an increasing hierarchy of sets with dimension is needed. Exact real equality here is a matter of comprehension. The graph algorithm itself is integer enumeration determined by $d$. The [conservation argument AC-1](https://github.com/elliotglazer/peano-proofs/blob/public-v1.39.0/verification/conservation.md) applies to the resulting first-order graph assertion. This is an assessment of a written proof, with no machine formalization claimed.

## The other conclusions in §§10.5–10.7

The cut has nonnegative mean because $Z$ is integer, including for negative $Z$. Keeping $L$ in all modes preserves that fact. For odd $j$, the factor $-i(v\cdot\xi/s)\phi'(s)$ from the occupied vector average makes the spherical moment $c_{(j+1)/2}$, with sign $(-1)^{(j-1)/2}$. Removing the unit terms only above $R$ is valid because $L>0$ there. In the first transfer case $\beta-j/2\ge d/4$ for every retained term. In the second, the band is selected by the mass of $X$ alone, simultaneously for all directions and derivatives. The two tail factors sum to at most $2/C=1/(EA)$. Thus the choice of $u$ can cover the largest candidate cutoff before the band is selected. The table parameters give $\log_2 u\le9852$ for the first case and $\log_2 u<2^{9822}$ for the second. With $dL_0<2^{32}u$ these give the advertised two respective height and order bounds.

For dimension three I used [Uyar, Part I, §2, item 3.1](https://aliuyar.dev/papers/math/chromatic-number-r3-at-least-10.pdf?v=6196c968) as the six-shell certificate. The full occupied Gram matrix satisfies $Q\preceq T$. In the comparison with the zero-extended principal block, the missing diagonal contributes with favourable sign and each off-diagonal term occurs twice. The projection kernel has absolute value at most $2\ell+1$, hence each cross term costs at most $(2\ell+1)\eta$. The other Stage 1 tests remain valid for a general indicator. With the computed penalty below $13$, weighting by class density gives agreement greater than $(1/7-7/50)/13=1/4550$. This use does not require an empty shell or the later derivative constraints. The three-dimensional graph size follows from [the squarefree rotation theorem](https://github.com/elliotglazer/peano-proofs/blob/public-v1.39.0/releases/v1.22.0/hopflight.pdf).

In dimension four the ordered simplex pairs contribute $-2/5$ at unit distance and $+1/5$ at the circumradius. Thus $H(0)=13/16$ and the gap is $1/3600$. Above dimension four the negative-interval tangent argument contracts the loss by $2/\mathrm e<14/19$ every two dimensions. The exceptional start at $d=5$ uses $11(0.09)<1$ before continuing from dimensions six and seven. The two-step recurrence and the increase of $q_d$ by more than two from six onward give the second requested threshold by vertex deletion. The bounds for dimensions two to four rely on the earlier planar result and the cited finite transfers, which I have treated as inputs.

## Reproducible arithmetic

The companion `08-audit.py` version 1 has SHA-256 `e6e0bb0f7426bde42cc7e3273619b93b5296d5467af8a25920f3e06e82785c2f`. It uses standard-library Python with assertions enabled. The invocation under CPython 3.14.7, with the two data files supplied as arguments, was

```text
python -I -B 08-audit.py coefficients.json harmonics.json
```

The script checks both input hashes. The first is the manuscript supplement `notes/coefficients.json`. The second is [the six-shell array](https://github.com/aliuyar1234/verified-math-bounds/blob/446dcfe64dc98fa6cf2015844a116bbc12b0162e/175-chromatic-number-r3/harmonics.json).

The calculation recovers the unit coefficients by matching the first $m+1$ sphere-series coefficients. After division by the base series coefficient at index $n$, column $j$ is a polynomial in $n$ of degree $j$, and both input bases give polynomials of degree at most $m$. Thus the interpolation is exact. It forms the cuts directly, propagates degree-68 polynomials with rounding to nearest in units of $2^{-288}$, and charges the full residual using $1/\sqrt q\le1024$. For each interval it bounds the negative power coefficients after dyadic subdivisions. The tail uses the decreasing energy and a separate polynomial comparison at $x=T/s$ including zero.

All twenty rational specifications, **9,608 unit intervals and twenty entire tails passed**. The maximum subdivision depths for this power-basis method were 12 and 4 respectively. These counts concern this independent test. The manuscript uses Bernstein coefficients. The six-shell penalty was $1269759383943/10^{11}$. All 144 coefficient inequalities and five starting energy inequalities in §10.7 passed. The calculation establishes the stated applications from the supplied data. It does not certify the provenance of the optimizations, replay Uyar's underlying spectral verification, or establish a priority claim.
