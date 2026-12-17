# PS-GP. Second review of the register argument in §9

This review of 16 December 2026 tests the arithmetic and external inputs of *Arithmetic of the register and grid constructions*. I checked the fixed-data constructions X1–X4, their use in the mask and the cusp comparison, and the recentering and jet arguments through Y3. I also checked selected later passages on composition of the tables, finite order estimates, heat and the rank-two application. The locations below are module lines. The companion author record PS-G gives the map to the combined manuscript.

| Text | SHA-256 |
|---|---|
| §9, `registers.tex` including its final blank line | `4db61462a2e5a14baee6b53b83c85afcb6ac63f968bc336cebd596b86f176217` |
| `logic.tex` | `a382815870207a3f0f5241eb6bc55894a24ee93a3c582932f2549f47827b20cf` |
| `energy.tex` | `a15b747f0fa305e01085df1cd7d36939ae97eda0798b5f8e5a7c4945cee1eb04` |
| `cover.tex` | `34379402ac103d13c2e6107e2994e692e2d8e5077e1d4050dd3f5eb1ba7a460e` |
| [V, v30](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex) | `7c1efc131171eb39159f5b874516e597a1581bb73b8d4954b64fa7f533b403d7` |
| [A, Adelic comparison](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex) | `d64a5cd89ef50873c2619a3e85d5bc05fe3cc1f5b1ad7ab1a95e39b751949f9c` |

I found no blocking gap in this scope. PS-GP02 and PS-GP08 spell out two checks that can be helpful when reproducing the estimates. The review assumes the preceding price, cloud, signed energy, hole and heat theorems with their stated hypotheses. It does not rederive all numerical choices in C3–C4, audit the entire later flag construction or constitute a formal verification.

## PS-GP01. Limits, projections and grades

In lines 45–134 the relaxed infima $m_j$ increase. For $h\ge j$ the midpoint of the two approximate minimizers passes the earlier strict finite tests and can be approximated on the dense list. Thus

$$
 d(y_j,y_h)^2\le 2(d(x,y_j)^2+d(x,y_h)^2-2m_j).
$$

Approximation of any exact feasible point bounds the increasing infima from above. The limit is feasible by continuity of each fixed constraint. This avoids a hidden assumption that exact solutions are dense in the chosen list. The same midpoint argument works for finite maxima of squared distances. A strict failure of an inequality on old data may be retained on refining a subsequence. A projection in a new larger space need not preserve the old minimizer.

In lines 135–579 the zero-center test uses squared distances of the point and of its tensor square before the replica completion. The joint encoding has conditional information of mean $o(B)$ because the error flag costs at most a bit and resending the full word costs $O(B)$ times the error probability. Cutting at $\sqrt{B(1+\text{mean})}$ leaves a list of subexponential overhead and vanishing error. At maximum rate the singleton partition works. This gives the reading comparison on a common refinement. In the parallel-set proof the function $d(x_0,y_s)^2-s^2$ is convex, and its values at $s,-s$ sum to at most twice its central value. It is affine with zero slope for matched end coordinates. Submean on both end coordinates now proves the translation rule for disk centers. This stronger conclusion is used in PS-GP06.

In grading, projection at time $t\ge s$ gives
$d(p_s,p_t)^2\le\Phi_t(p_s)-m_t\le m_s-m_t$.
One tail predicate gives all the limits on the dense product lists for all sizes. Contraction gives their extensions. This is the distinction between composing a previously constructed grade any finite number of times and constructing a new sequence of limits at every step.

## PS-GP02. Small support, localization and Maxwell states

In lines 580–1039 and 3177–3277 count visits to a vertex at each step **from one endpoint side**. The two halves of a matched path share the same random midpoint. Combining them as independent visits would invalidate the exponential moment bound. Orient each pair once and use the other side in reverse time. At side-step $t$ there are at most $2^t$ admissible starts at a given vertex, each with probability $2^{-t}$, on distinct pairs. Hence $\mathbb E e^N\le\exp(e-1)$ for this side-step. Even $2(d+1)2^d$ tests have total failure probability below one at threshold $8(d+1)$. Across all steps a vertex lies on at most $16(d+1)^2$ paths. Each simple path uses at most $2d+1$ vertices. The resulting greedy bound fits $128(d+1)^3$ colors and the two involutions, lengths, stages, bits and toggle costs fit $2^{20}(d+1)^6 q^{1/4}$. Schedules can be padded separately for each control value.

I checked that the bit matching can include the cold control in the capped register. In the prediction argument, composition with the inverse restores a uniform output before estimating new boundary errors. The integer correction bound follows by conditioning on the nonzero event and comparing with weights $(1+j^2)^{-1}$, giving $H(Z)\le(5+2\sqrt A)\sqrt q$. These are bounds in the retained depth. They introduce no factor proportional to the width of the full register. The localization constraints have continuous tests on a countable list. The finite-prefix action and the summable tails give an extension on that locus. The rotation tests can be made on the dense algebraic matrices and then extended by the orbit bounds. Finite orbit centers and closed constraints suffice for the Maxwell projection.

## PS-GP03. The mismatched gate and the cyclic crossing

For lines 1040–1357 compare [V, X3](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L16483-L16948) and [A, F4](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L10665-L10722). The Casimir eigenvalues $s(s+2)$ separate the types and rational interpolation gives the projections. Round the damping down with prescribed logarithmic accuracy. The coefficient comparison uses a rational contraction. The circle estimate contributes $\epsilon^{-j/2}$ against $\epsilon^j$ at evaluation, leaving $-jp$ for $p=ak/(2\sqrt B)$. In the $b$ active factors the determinant selects $Bb-j$ targets, so the score less $p$ per color has exactly that sign. The single planar sample for all columns yields the gain bound

$$
 \frac{512\Delta^2}{h}e^{-p/(4|\Delta|)}
 \le 2^{14}\frac{k^2}{Bh}e^{-a/32}
$$

for $0<|\Delta|\le4k/\sqrt B$, with zero gain for $\Delta=0$. The order is power first, hub next, block count last. The commutator of the $21$ and $13$ elementary shears gives the $23$ shear with positive product. Adjacent modes eliminate the intervening exterior sign.

Less significant bits receive larger positive offsets at the upper joint and more negative offsets at the lower one. Thus the needed controls persist throughout the target interval. Finite comparison proves geodesicity across the joint and then the offsets can decrease to zero. In the symmetric Fourier list the two half-endpoints represent one residue together. Each residue occurs twice. No formal crossing result from V is needed.

## PS-GP04. Disk inverses and stopped records

In lines 1358–1686 the full inverse-image domains give a finite algebraic description of the nearest omitted points over one coefficient list. For the inverse branches, formal reversion determines all coefficients at the prescribed lifts. The assertion for induction comprises the composition identities and $|a_n|\le R^{-n}$ on all smaller rational radii. One analytic square root on the disk and Cauchy's inequality prove the step. This predicate is arithmetical even when the ladder length is an arbitrary integer of a model of PA.

The product of $2\sqrt{r_i}/(1+r_i)$ stays above $r_0$, forcing the inradii past any prescribed $b<1$. Orthogonality then supplies a strict small-derivative test. For the record tree, the mean increment in squared parameter modulus is $\lambda^2/(4M^2)$ while walking. Since modulus stays bounded by one, $Q\ge4M^2\lambda^{-3}$ gives probability at most $\lambda$ of using the entire allowance. The harmonic mesh error is $\delta/Q$ per step. All powers through $N$ have exact terminal mean zero under the root-of-unity choices. The exceptional mass $N\lambda+e^{-N/(5k)}$ and Fejér approximation suffice for the boundary tests. Integrating the tail gives $32^4(1+5\cdot4!\cdot5^4)<2^{40}$. In the coupling, $4/\pi$ on the radius-$3/2$ disk is less than $128\gamma$ there, so the replacement density is positive and normalized. Dyadic approximation follows at fixed dimension from the displayed tails. These steps avoid choosing a law on infinite paths or a continuous family of disk witnesses.

## PS-GP05. Theta signs and cusps

In lines 1688–2020 compare [V, X4](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L17425-L17680). The bounded reciprocals in the finite product calculation are those of $(q;q)_d$. The factor $1-X$ must be retained separately. Its derivative gives $\theta'(0)=-2\pi\eta^3$ with the stated convention. In the two-row determinant the variables $(n+m)/2,(n-m)/2$ run independently over half-integers and $(-1)^n$ supplies the two half-phases. Gaussian periodization with Fejér approximation gives the inversion identities. The derivative fixes the cube of the eta multiplier and the value at $i$ fixes the branch.

For $w\mapsto w+h$ the factors involving $f$ cancel by antisymmetry and $P_h=P_{-h}$. For $f\mapsto f+t$ the two factors involving $\sigma w$ multiply to $e([t,\sigma p])$. With the stated Fourier kernel this is output translation by $-t$, consistent with $f'=Lf-t,\ a'=La+t$. The Pauli commutant is scalar and a fixed determinant leaves at most two such lifts. Thus finite actions and the extra denominator condition give one finite cover before changing the bottom. At the cusp, $D(t+1/2)=1/2-D(t)$ makes the minima attainable in opposite rows. Cancellation of their determinant term would require $2f$ or $2w$ integral. The gaps exclude both for $p\ne0$ and $p=0$ uses the identity.

The gauge comparison uses stopped rays and inverse images only on compact changes of chart, with a common deep end. Equality of sums yields finiteness before taking the difference. The omitted-digit changes in velocity sum to at most $64/k$ for the two coordinates. Summing the widths after division by degree gives the stated uniform bound.

## PS-GP06. Knots and the one common motion

Lines 2021–2344 and [A, F12](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L11876-L12015) distinguish the pointwise and center assertions. The reciprocal derivative at a node has Gaussian decay in the vertical lattice index. Dividing the modified first column by $\theta(2z)$ is legitimate at every node by its vanishing and the simple zero. In the perturbation quotient the row subtraction and division by $\|w\|$ act on **both** matrices. This cancels the small factor in the determinant while leaving the quotient unchanged. There is no factor $N$ from inverting a small row difference. First take the outer failure tail at fixed levels and then reduce the interior tolerance.

Writing $Y=a+n(f)$ and $X=Vb'+n(f)-\alpha(f)$ makes $Y-X$ independent of the record. The lower crossing takes time $1+D$. For the opposite end, the factorization for $x=2^{d-1}b+x'$, $y=\epsilon+2y'$ gives the phase
$(-1)^{b\epsilon}e(x'\epsilon/2^d)e(x'y'/2^{d-1})$.
Staggering the Hadamards keeps the fixed temperature $1$ in all intervals. Raising $f$ temporarily to this temperature removes the extra phases at bounded cost independent of the continuation time. Both ends are now common, so translation commutes with disk centers by PS-GP01. An arbitrary contraction toward one end alone would not establish that assertion. On each sheet $a-b'$ becomes $a'-t(f)-Lb'$ up to an invertible relabeling. Motion of the whole field precedes the bottom limit, recovery and deck averaging.

## PS-GP07. Repeated operations and simultaneous realization

In lines 2410–2453, 2591–2610, 2811–2826, 2890–2906 and 5242–5313, the pointed limits proving a pair inequality are separate from the algorithm generating a path. Heat on dense clamped inputs extends by contraction back into the same closed domain. One can generate the finite traces first and test their energies and bounds together afterward. The maximum successful reciprocal is a bounded search with a numerical predicate. It requires no test for membership in the outer cut. For the pure-clip calculation in lines 2924–3176 I also compared [A, D](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L8630-L8676). In unit caps with $x\ge y$, purity of $x$ gives $(1-s)\ell(x)-\ell(y\wedge c_{1-s})$ for the shifted defect. Purity of $y$ gives $\ell(x\vee c_s)-\ell(y\vee c_s)$ by clipping $y+s$ at the upper cap. Both formulas test the remaining endpoint by its chord.

In lines 3542–3728 use one fixed recentering time. The unique maximal drop gives disk compatibility. Choose the same representative for repeated occurrences and its actual permutations on the lifts. Joint spectators stay in the label dimension. Literal template factors remain external. Double the entire centered diagram from one common level, then choose a fresh finite old bottom at the selected $n$, and only then take the block limit. This gives $\lambda=(nB)^{-1/2}$ with energy divisor $n$. A jet need not commute with doubling.

## PS-GP08. The modular coordinate and the intermediate jet bound

For lines 3729–3990 and 4165–4223 compare [V, Y3](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L19527-L19934). The elliptic sum has a single double pole. The three half-period values are distinct by the derivative test and total multiplicity two. The cross ratio has simple cusp values $0,1,\infty$. A rotated derivative with positive real part bounds the local zero count by its order via the simplex formula for divided differences. This legitimizes the compact separated-tuple search before logarithmic integration. The degree-four cover has exponent two and the two meridians form a basis, so adjoining the two roots gives the required conic.

The one-pole proof in `cover.tex` 71–167 uses the bounded gradient functional, local convolution and $b+1$ principal parts to annihilate $b$ periods. This analytic part applies after affine normalization without requiring the new puncture coordinates to be algebraic. The finite trace pairing detects all fraction-field relations because the generators separate the ordinary fiber. Polynomial elimination and averaging therefore produce the group-algebra frame. The sums of coefficient moduli bound its evaluations independently of multiplicities.

There is a separate norm hypothesis on the meromorphic map **before** the scalar postprocessing in `energy.tex` 2162–2191. Undoing the input change $\rho^{j-D}$ contracts for $\rho<1$. On $|z-q|\le\rho$ the disjoint disks give $|z-p|\ge\rho$. If $\|\Phi\|\le K^2 C^D$ there, coefficient extraction on the normalized circle gives

$$
 \|T_{\rm mer}\|\le\sqrt{C_1D}\,K^2(C/\rho)^D.
$$

Here $C=12B_0$ suffices on the short patch. Separate compact patches give another fixed $C$ by the same binomial estimate. Thus $\lambda\log^+\|T_{\rm mer}\|$ stays bounded when $\lambda D$ stays in its prescribed compact range. The cover and its pole divisor are fixed. Restoring the output coordinates uses $\rho^{-i}$, multiplication by $(z-p)^D$, translation and truncation. The ratio of modes is at most $2C_1$, giving the scalar charge $64C_1^2 C'k\lambda D$ in addition to $J_*/(2\pi\lambda D)$. The short-patch error is bounded by $2K^2(96B_0^2 2^{-C_1})^D$ in Hilbert operator norm by testing unit functionals. None of these bounds requires a factor equal to the label dimension. The three shear factors and the signed exchange have determinant one, as required for the conversion to the first absolute moment.
