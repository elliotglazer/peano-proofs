# Reading signals and pricing powers

These are working notes for the arithmetic proof of §§6–8 of the Dedekind ERH argument. The source is OpenAI's December 11 text at revision d8a83e95f2784780115951f4e26343f0de305676. References to lines below use the source TeX with SHA256 7231eac3da04b6f8792231b635667fc9b011441e90845778a89990e4068f2916. The accompanying Lean sources at that revision are a second source of mathematical ideas. All claims used here require a proof in the project.

## PSR-N1. An elementary signed approximation at the one-row step

Source lines 4182–4246 extend a supporting functional to compactly supported functions on the punctured hemisphere. Lean files Pressure/Mask/ProofScalar, Pressure/Measure/Sandwich and Pressure/Measure/Unique use signs, positive extension and measure uniqueness. There is a direct approximation argument. It needs no representation theorem and only estimates of finite arrays and periodic or compact integrals.

Let $H_{x,b}=(x\cdot P-b)_+$ for a unit vector $x$, $b>0$. Wire value $F(b)=-\log(1-e^{-b})$. Let $K_b$ be the four axis hinges at offset $b$. Its value is $4F(b)$ and $K_b\ge |P|/4$ for $|P|\ge4b$. If $h$ is Lipschitz, vanishes near zero and has at most linear growth, then to any positive tolerance it admits
\[
        |h-D|\le E,\qquad
        D=\sum_i d_i H_{x_i,b_i},\quad E=\sum_j e_j H_{y_j,a_j},
\]
with signed $d_i$, nonnegative $e_j$ and $\sum_j e_j F(a_j)$ below tolerance. For a one-row pressure exact under addition of positive hinge sums, the two inequalities, after moving negative terms across, force the integral value. This works with real coefficients at arbitrary scales because a positive multiple of a hinge is a single translated layer. Global approximation in linear growth norm alone would have an obstruction from the odd angular part at infinity. An error at infinity can instead be very cheap under the wire price.

* Cut $h$ off beyond $4M$ by a Lipschitz taper reaching zero at $8M$. The error is at most $4\,\mathrm{Lip}(h)K_M$ of exponentially small cost. Smooth by convolution with a small compact $C^6$ polynomial density. The error is uniformly small, vanishes on a fixed ball and is absorbed by a small multiple of one fixed $K_b$. Write $\phi$ for the smooth result.
* The Fourier inversion of $\phi$ has finite second absolute moment of its coefficients, by integration by parts six times in the largest coordinate. Gaussian damping proves the inversion with ordinary finite box integrals. Use $\phi(0)=\nabla\phi(0)=0$ to subtract the constant and linear terms from each plane wave. For $\xi=\lambda\theta$ the remaining wave at $|P|\le R$ is
\[
   -\lambda^2 \sum_{\pm}\int_0^R
          e^{\pm i\lambda a}(\pm\theta\cdot P-a)_+\,da.
\]
  This compensated-exponential identity is also used in the cited uniqueness argument. Here discretize directly. Midpoints $a=(j+1/2)\delta$ give a finite signed hinge sum, uniformly accurate on $|P|\le R$ after truncating frequencies and refining. Require the quadrature sum of absolute Fourier coefficients weighted by $\lambda^2$ to be at most their integral plus one. Then the resulting $D$ obeys $|D|\le K\min(r^2,Rr)$ and is zero at $r\le\delta/2$, with $r=|P|$ and fixed $K$ independent of the mesh and $R$. Only the terms with $a<r$ can contribute, whose total step length is at most $2r$. This is the estimate needed at the puncture.
* Take $R$ past the support and so large that $4KR K_{R/4}$ has small cost. Take $b$ in the inner zero ball so small that $K b(1+|\log b|)$ is small. On $u/2\le r\le u$ with $u=b2^{-j}$ the error is bounded by $4Ku K_{u/8}$. Their costs sum to $O(Kb(1+|\log b|))$. Stop at $u\le\delta/2$. On $b\le r\le R$ the error is absorbed by $4\epsilon K_{b/4}/b$ for the quadrature tolerance $\epsilon$ chosen last. All envelopes are finite, even for an internal mesh.

An equivalent arithmetic implementation takes rational directions and offsets by small perturbation on the finite list, preserving a positive zero radius and controlling the perturbation by a corresponding fixed axis buffer. More simply, extend the table of real placements once to include the finite approximants. No arbitrary-length induction creates new sets.

## PSR-N2. Price normalization

The wire of a degree leg at separation $|x|$ gives $|x|\log\binom{N+d-1}d-ad$. The exact optimized rate uses the generating function and first moment of its positive coefficients. Summing geometric tails after a linear cutoff loses no exponential rate. Its integral law is twice the sum of the laws of $U/n$ with $U=\sqrt{2E}\,G$, $E$ exponential of mean one and $G$ a two-dimensional standard Gaussian. For the scalar projection use
\[
 g(s)=\frac1{\sqrt{4\pi}}\int_0^\infty w^{-1/2}e^{-w-s^2/(4w)}\,dw .
\]
For $s>0$ the substitution $w=s^2/(4z)$ in its derivative gives $g'=-g$. Its value at zero is $1/2$. The density of $u\cdot P$ off zero after scaling by $t$ is $[4|u|t^2\sinh^2(x/(2|u|t))]^{-1}\le |u|/x^2$. For $|u\cdot P|$, the two signs give a factor of two. In polar coordinates the same law on the plane has ratio increasing to one relative to $d\mu\,dr/r^2$, with $\mu$ **half** arc length. The normalization integral is $(4/\pi)\int_0^\infty\operatorname{sech}^3 a\,da=1$. At fixed $t$ the exponential tail controls unbounded tap profiles. Replacing that tail by the limiting measure before the band cutoff would generally make the error integral infinite.

## PSR-N3. Finite field interpolation and carries

For $G=\mathbb Z/q^e$ packing $G^n$ into a vector space with digitwise addition would ignore carries. In length $e$ use $W_i(z)=\sum_{a\le i}q^a z_a^{q^{i-a}}$ and solve recursively for the sum by adding these ghost polynomials. Let $\varphi$ raise indeterminates to $q$ and fix integer coefficients. The congruence $W_i\equiv\varphi(W_{i-1})\bmod q^i$ and $u\equiv v\bmod q\Rightarrow u^{q^j}\equiv v^{q^j}\bmod q^{j+1}$ prove integrality by induction. The same applies to negation. Scalar $q$ acts modulo $q$ on the coordinates by $z\mapsto(0,z_0^q,\ldots,z_{e-2}^q)$ since the ghost components agree with this prescription modulo $q^{i+1}$. Over $\mathbb F_{q^n}$ the quotient by this multiplication is the first coordinate, so arbitrary lifts of a basis generate. Counting gives the required isomorphism of additive groups. The external scaling $(z_i)\mapsto(\lambda^{q^i}z_i)$ is additive by the ghost identities over polynomial rings and thus commutes with integer linear forms, including over Laurent rings.

Packing old and fresh copies uses grids with $q^n$ and $q^{n+c}$ points. A common splitting field of the two polynomials $X^{q^d}-X$ suffices. No inclusion of the two grids in one another is required. Extra totals depend on the fixed polynomials, lists and Witt length. Choose $q^c$ larger than the sum of their per-coordinate degree bounds. Laurent extraction and restriction to the original field preserve prices by the preceding tensor arguments. No Zariski closure is needed.

## PSR-N4. Uniformity and interfaces

The module uses the prefix psr: on source labels t: and r:. The proof passes to finite abelian zero-sum baselines, a marginal cost for cyclic prime-power groups, then the one-row and all-row pressure formulas, the graphical mask formula, the shell probe inequalities and the recovery of finite copies by interpolation. Coordinate masks have a field-independent dummy because their bases and the graphical ones survive reduction. Formal powers of split variables remain polynomial variables even though genuine finite signals are Frobenius fixed.

All degree totals and marker exponents are bounded by a cap times the copy count within each limsup. Use the supremum over integer caps outside the upper limit. Padding gives individual sector bounds only without a marker, or with its exponent forced. Additivity is used only with at most one marked factor. Substitution via an available tap may change source row and marker totals. Group the entire power vector at each prescribed total by a single local matrix. Counting individual compositions could yield an exponential loss.

One real table of input coefficients with signs of rational field expressions suffices for variable-length piecewise linear operations, including intersections and infimal convolution. Fourier–Motzkin elimination on $u\ge(A_i-C_j)\cdot X+\dots$ yields barycentric matching formulas directly with no optimization over tables. Pressure cuts, real grid integrals and the two successive limits defining probe costs are arithmetical in such tables. Only induction on indices of finite traces with these tables fixed is used. Auxiliary masks cost exactly their dummy, even when genuine probes are added before them. The finite-depth loss factors are explicit, and the initial error can be chosen after the whole trace is known. For the shell proof send the implementation error to zero first, then the dilation cutoff to infinity at fixed $t$, and last $t$ to infinity.
