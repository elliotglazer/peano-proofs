# Independent read of the six-shell Corollary 18

17 December 2026. The [23-page assembly](../editor/six/double.pdf) has SHA-256 `ac079bbc7f1846644e818bce33a428353414857e7addc868c3cc51101eb25770`. I reviewed the [TeX](../editor/six/double.tex) `fc333e89ddb5484c3b87eb81d19ac718e2d6c373150bda1bdefd1c9a276fe819`, [insert](../editor/six/cor18.tex) `83030f68d8ea23bc3943c135b6c54c452bbab022f7186258d7da0f6f04ed55f0`, its six-shell calculation and the upstream sources. The [patch](../editor/six/cor18.patch) has SHA-256 `0fd8b29bda1df1b0514e2fae15a632663221a9c43099fd87d0aaae18c126c2a5`.

The proof passes this review. I prefer this version to the longer linear version. Both reach $2d+2$ and the common order bound. This one has a shorter three-dimensional passage and a substantially smaller certificate. The statement keeps the dimension as its only variable. The exponent inside the proof gives an additional count before deletion. The article's title, abstract, original planar Corollary 2 and full Corollary 17 stay intact. Only the introduction points ahead to the new corollary. At dimension two it specializes literally to the headline, including the strict inequality. I checked the new pages 22–23 in the rebuilt PDF.

## S1. The precise input

The source is Ali Uyar's [Unit-Distance Avoidance in Three-Space](https://doi.org/10.5281/zenodo.25132596), v2, 12 December 2026. In Part I, §2, internal [item 3.1, lines 201–237](https://github.com/aliuyar1234/verified-math-bounds/blob/446dcfe64dc98fa6cf2015844a116bbc12b0162e/175-chromatic-number-r3/PAPER.tex#L201-L237), the historical bound $7/50$ belongs to [harmonics.json](https://github.com/aliuyar1234/verified-math-bounds/blob/446dcfe64dc98fa6cf2015844a116bbc12b0162e/175-chromatic-number-r3/harmonics.json). The witness has six ordinary radii $(250,370,480,560,675,830)/1000$, an additional unit shell, cutoff 60 and $D=10^{11}$. There are 543 angular and 98 linear rows. The separate seven-radius Stage 1 calculation through degree 72 concerns `strong.json` and $279/2000$. The Stage 2 certificate `record.json` for Theorem A has derivative and background tests that are absent here. No part of the ten-colour result enters. The preprint, its separate Lean assertions and solver output are not accepted as external theorems. The required finite test is a calculation from the integers with the argument in [SIX.md](../editor/six/SIX.md).

The source directory is [175-chromatic-number-r3 at 446dcfe6](https://github.com/aliuyar1234/verified-math-bounds/tree/446dcfe64dc98fa6cf2015844a116bbc12b0162e/175-chromatic-number-r3). Its own manifest agrees with the [source pins](source.sha256). I reran both supplied verifiers at the explicit arguments `harmonics.json 7/50`. This matters because the no-argument default of `independent.py` tests different records. The [primary output](../editor/six/primary.txt) gives 2,494 certified intervals, maximum depth two, and an analytic tail from 2,182. The [second output](../editor/six/independent.txt) gives 3,588 intervals, maximum depth three, and a tail from 1,794. Both match byte for byte. The local [verification program](../editor/six/verify_six.py) `fc0a132e908d7cd140179cd9faae9124e3a6f81d43840137d4224b2934e19894` supplies a third calculation, reviewed in S4.

## S2. Positive unit agreement

For a single class $X$ of density $\rho>0$, define $\mathbb E_X$ by multiplication by $X(x)/\rho$ inside the uniform torus mean, and set $Y_i(x,u)=X(x+r_i u)$. Then $\eta=\mathbb E_X\int Y_*(x,u)\,du$. The spatial Fourier probability $\mu$ assigns each mode $\xi$ mass $|\widehat X(\xi)|^2/\rho$ at $2\pi|\xi|$. Parseval gives total mass one and the zero mass $\rho$. With probability area measure on the sphere, projection to degree $\ell$ has kernel $p_\ell P_\ell(u\cdot v)$, $p_\ell=2\ell+1$, with $|P_\ell|\le1$ by projector reproduction. Thus
\[
 Q_\ell(i,*)=p_\ell\mathbb E_X\iint Y_i(x,u)P_\ell(u\cdot v)Y_*(x,v)\,du\,dv,
 \qquad |Q_\ell(i,*)|\le p_\ell\eta.
\]
This uses one projector by idempotence. In the full Gram matrix $T_\ell$ the spatial mean is $\rho^{-1}\mathbb E_x$. Its domination of $Q_\ell$ is pointwise in the centre indicator before averaging. The occupied unit row may be nonzero. Upon replacing it and its column by zeros to form $\widetilde Q_\ell$, the trace with $V_\ell$ becomes
\[
 \langle V_\ell,T_\ell-Q_\ell\rangle
 +V_\ell(*,*)Q_\ell(*,*)+2\sum_{i\ne *}V_\ell(i,*)Q_\ell(i,*).
\]
The first two terms are nonnegative. No positive order is assumed between $T_\ell$ and the zero extension. The last term is bounded below by the negative absolute sum in Corollary 18.

The remaining allowance can be checked using the original unzeroed ordinary block. In the notation of [SIX.md](../editor/six/SIX.md), the omitted energy $g_i=\sum_{\ell>60}Q_\ell(i,i)$ lies in $[0,1-\sum_{\ell\le60}T_\ell(i,i)]$. The full projected sums are respectively $f(r_i)$ and one. By rotation and translation the normalized triple average lies in $[0,f(d)]$ even if $d=1$. Its omitted part is bounded by $b(g_i+g_j)/2$, using the Legendre tail bound and $2|Q_{ij}|\le Q_{ii}+Q_{jj}$. Uniform marginals allow joint $L^2$ approximation at the two exceptional angles as well. The two Boolean linear tests remain valid for arbitrary indicator bits. These steps require no independence of the class.

In stored units, assign angular weights $(p,m)$ to the upper and lower inequalities. Both incidences contribute $(p+m)b/2$ to their own omitted-energy budgets. Adding $z_i(1-\sum_{\ell\le60}T_\ell(i,i)-g_i)$ and then the nonnegative remaining multiple of $g_i$ gives net coefficient $G_i$, which may be negative. After substitution for $g_i$, the negative ordinary matrix is the negative of
\[
 V_\ell^-+\operatorname{diag}G-\mathbf1_{\ell=0}B^-
      +\sum(p-m)P_\ell(\cos\theta)E_{ij},
 \qquad E_{ij}=(e_i e_j^t+e_j e_i^t)/2.
\]
The constant entry of $B$ corresponds to the constant-one occupied field. The last entry of $V_\ell$ instead corresponds to the unit shell. In the spectral calculation the subtracted $z$ diagonal only affects ordinary shells. These facts fix both the cross-term normalization and the sign of the scalar charge.

Dropping the nonpositive ordinary contributions increases the sum. The resulting scalar-plus-full-trace expression $A$ therefore satisfies $DA\ge-2\eta\sum_{\ell,i\ne *}p_\ell|V_\ell(i,*)|$ with stored integer entries on the right. By construction the spectral profile integrates to $7/50+\lambda\eta-A$ for normalized $\lambda$. It is at least one at zero and nonnegative elsewhere. The exact stored numerator of $\lambda$ is $204895699003$. The combined numerator is $1269759383943$. Thus
\[
 \rho\le 7/50+12.69759383943\,\eta.
\]
Summing with weights $\rho_i$ over nonempty classes gives $\sum_i\rho_i^2\le7/50+12.69759383943P$, where $P=\sum_i\rho_i\eta_i$ is exactly the probability of agreement. Cauchy–Schwarz gives $\sum\rho_i^2\ge1/7$. Since $1/7-7/50=1/350$ and the coefficient is strictly less than 13, every table has $P>1/4550$. Its infimum is at least $1/4550$, as needed.

## S3. Independent exact angular calculation

I implemented [support.py](support.py) with [output](support.txt). It assembles the 61 lower-degree ordinary matrices with exact rational entries. No angle rounding enters those matrices. For each angle $a/b$ it evaluates
\[
 (2b)^\ell P_\ell(a/b)=
    \sum_{j=0}^\ell\binom{\ell}{j}^2(a-b)^{\ell-j}(a+b)^j
\]
through degree 60. This is Rodrigues' formula by the product rule on $(x-1)^\ell(x+1)^\ell$. Equivalently the polynomial so obtained satisfies the Legendre equation by differentiating $(x^2-1)((x^2-1)^\ell)'=2\ell x(x^2-1)^\ell$ exactly $\ell+1$ times and has value one at one.

For all 33,123 low entries the direct calculation and integer Bonnet recurrence agree. The recurrence then runs through 256. For each omitted bound take the maximum of the directly bounded magnitudes and the upper bound from
\[
 N_{255}^2=P_{255}^2+\frac{(P_{256}-xP_{255})^2}{1-x^2},\quad x=a/b,
\]
then cap at one. The expression is symmetric in the two successive values. On advancing by one, write it about the common value and use the Bonnet recurrence, which multiplies the square of the difference by $(256/257)^2$ on this first advance and similarly afterward. The sequence is nonincreasing. The exceptional endpoints $x=\pm1$ use one. The maxima round up on a grid of $10^{-32}$. The square-root upper bound is the integer square root of the scaled floor plus one. The minimum of the six remaining slacks in stored units exceeds $3397$. These bounds prove that the signed $G_i$ substitution in S2 has the right direction.

Each matrix is cleared by a positive common denominator and checked by exact fraction-free symmetric elimination. Initially the leading pivot is the first principal determinant. If the active trailing matrix is the Schur complement multiplied by the preceding principal determinant, its leading entry is the next principal determinant, by block elimination. Updating each entry by the two-by-two determinant divided by the preceding principal determinant preserves that invariant. The divisions are checked and all pivots are positive. This covers 61 full and 61 ordinary matrices and the constant augmentation $B$. The profile rebuilt from the angular, linear and omitted entries agrees exactly with the returned object from [independent.py](https://github.com/aliuyar1234/verified-math-bounds/blob/446dcfe64dc98fa6cf2015844a116bbc12b0162e/175-chromatic-number-r3/independent.py) over the 275 nonzero sinc coefficients, all 61 adjusted matrix blocks, all radii, scale, constant and absence of extra derivative or cosine terms. The constant and origin excess have stored values $252071075$ and $13184352$. Invalid pivot, angle, omitted allowance and origin controls were rejected.

## S4. Spectral proof coverage

I read [SIX.md](../editor/six/SIX.md) §§1–5 at SHA-256 `06d0804b2470dabc39c2711bc319e11ae1bf843ef56ab0e3bc329c877ef6aac4` alongside the local code and reran [its third verifier](../editor/six/verified.txt) and [negative tests](../editor/six/controls.txt). Neither previous source replay is needed as an axiom. The local harmonic projection argument gives the normalized shell bound in S2, the sphere mean representation at positive frequencies and the atom at zero. In the local matrix computation the angular entries are floored at $10^{23}$ with a reserve on both incident diagonals. The exact entries minus the tested entries give nonnegative quadratic forms by $2|xy|\le x^2+y^2$. My separate calculation in S3 avoids this reserve.

The energy bound $|j_\ell(y)|\le(y^2-\ell(\ell+1))^{-1/2}$ in its positive-denominator range follows by the differential equation and the degree-by-degree limit of the energy. At $t\ge2048$ all shell arguments are at least 512. The interval proof uses nodes from $0$ to $6152/3$ in steps of $1/3$. The largest trigonometric step is $1660/3000<.56$. The Taylor remainder after degree 256 costs below one scaled unit at the larger of the two precisions, and a geometric sum covers all complex Horner floors. With rotation error below six units the recurrence $e_{j+1}\le8+(1+6/P)e_j$ on integer scale $P$ bounds the input sine and cosine errors by $10^6$ units at every used node.

For the high-precision shell sequence, $y\ge1/12$ at positive nodes. The initial Bessel evaluations each have error below $10^9$ units. For the recurrence, $119\cdot12+2<1500$ and the tested powers give error below one final unit before the last floor. Thus at scale $F=10^{24}$ the errors are below $2/F$ and products below $5/F$. At zero the values are exact. The scalar sinc and ordered matrix weights in the node and interpolation error bounds have the correct powers of 1000. Parity permits reflection at negative nodes because both factors have the same degree.

The cardinal basis uses $z=6t-2j-1$ with nodes $2i-17$ and the Möbius substitution $z=(x-1)/(x+1)$. The central interval $|z|\le1$ is covered for $x\ge0$ with the right endpoint by the limit. Each entry in its error allowance uses the sum of absolute basis coefficients in that row for node uncertainty and the binomial coefficient times the common denominator for the Taylor remainder. The last evaluation index is $6143+9=6152$. The 6,144 intervals have all 110,592 resulting coefficients positive, including the leading coefficients. The floor of the smallest lower bound in trillionths is $98029650$. The analytic tail begins at the shared endpoint 2,048. I see no untested frequency or dependency on assuming exact avoidance.

## S5. Transfer and other dimensions

For three dimensions I rechecked [Rotations with squarefree norms and finite distance graphs in three dimensions](https://github.com/elliotglazer/astra-6-3-math/blob/hadwiger-nelson-v1.0.0/hadwiger-nelson/releases/v1.22.0/hopflight.tex), v1.22.0, Theorem 1(2)–(3), [project record](https://github.com/elliotglazer/astra-6-3-math/blob/hadwiger-nelson-v1.0.0/hadwiger-nelson/verification/hopflight.md) HF-C2, C4, A1–A2. The source read has SHA-256 `55c1e0837e176bf8583ef21ba8a3b72701f992d186a48baf9cfeaf346c45e57f`. For the singleton distance one, $a_s=b_0=1$ and $1024\cdot4550<2^{32}$. Hence $h=32$, $X=2^{32}$. The transfer applies to the same half-open grid tables and gives an induced graph of chromatic number exactly eight, quadratic defining polynomials and the order and height bound $2^{2^{448}}$. The use of this project argument is independent of the larger threshold for $d=3$ in Corollary 17.

The unchanged [original paper](https://github.com/elliotglazer/astra-6-3-math/blob/hadwiger-nelson-v1.0.0/hadwiger-nelson/releases/v1.21.0/double.tex) has SHA-256 `78e76bcd5abf9360fadc55a80f6eea899f4b11fc46824b24aed4689a7ab6918c`. For the plane use Corollary 2 as printed. For $d=4$ I checked the local constraints and ordered sum in (26). Centre the five coordinate vectors divided by $\sqrt2$ and use an algebraic orthonormal basis of the sum-zero subspace. There are 20 ordered unit terms and ten ordered radial terms. The remaining unit coefficient is $7/5-20/50=1$ and the radial coefficient is $10/50=1/5$. The centre label occurs $j$ times on the vertices, paying $j$ matches against at least $\binom j2\ge j-1$ internal pairs. The second set contributes $-7/16$ times its wave. Thus $H(0)=13/16$, $g=1/3600$, $g/a=1/5040$. In higher dimensions the zero-local-test choice gives $g=1/k^2$.

My Horner expansion cleared $(1+Z)^{23}$ and checked all 144 coefficients. Dividing each by its corresponding positive binomial factor gives minima with floors $242,20,1141,2452,6028,8822$ in millionths, consistent with [the dimension check](../editor/six/dimension.txt). For $H$, the coefficient multiplier for positive order lies between $9/16$ and $6/5$. This proves the stated alternation bound. Enclosing each component by its 22nd and 23rd truncations gives the five energy upper bounds recorded in [support.txt](support.txt). The wave equation gives decreasing energy. At $x\ge17$ the scaled arguments exceed the indicated thresholds and the combined loss $1911/40000$ is below $1/20$.

For the dimension induction, averaging plane waves gives the radial equation and coefficient comparison gives both first-order recurrences. With the change of variable in the paper one has $y''=(n^2/4-e^{2s})y$, while the initial sign is positive for both $y$ and $y'$. A negative interval can begin only past the turning point. There $y$ is convex and at its initial zero the derivative is $n e^{ns_0/2}f_n(e^{s_0})$. The tangent bound and the maximum at $u=2$ give a factor $2/\exp(1)<14/19$. The starting inequalities $11\cdot.09<1$, $.06q_6<1$, $.05q_7<1$ suffice because $q_{n+2}=19q_n/14$ and $k<q_n$. All integer ceilings in the proof can be decided by squaring positive candidates.

The first five counts are verified by the same squared comparisons. The increments increase and $q_7>q_6+2$. Deleting vertices one at a time must therefore hit exactly $2d+2$, without increasing order, degree or height. At $d=4$ the order and height logarithmic bound is $96\cdot2^{27}\cdot29<2^{39}$. For $d\ge5$, $r^2<2$ yields the stated gap and $32\lceil\log_2 d\rceil<2^{26+\lceil d/2\rceil+11}$, so adding that term costs less than one extra bit. Up to 127 the double logarithm is below $7+64+38<128$. From 128 onward use $\log_2 d\le d/8$ and $\lceil d/2\rceil\le(d+1)/2$. This proves the two branches of the displayed bound uniformly.

## S6. Reproduction and disposition

This is a local review and arithmetic handoff, dated 17 December 2026. It does not change any release tag. I checked the additions in the final paper, the retained corollaries as inputs and the linked proof passages named above. The prior author records still cover the original planar proof. There is no claim here to have independently reproved all the preceding rotation papers or to have formalized the argument.

The first editorial draft `e1d848f3b3da75796e65c50c15ca46e1ff7e8c0fb38418d27af8a3d022317b9f` used the wording “Stage 1”. Mentioning item 3.1 and the exact witness now resolves the risk of confusing it with the seven-shell record. The reference to de Oliveira Filho and Vallentin acknowledges the simplex idea only. The paper checks the simplex directly. The final six-shell script also correctly distinguishes checking the original programs from using a published theorem. I found no remaining mathematical objection from the reread, the source comparison or the three spectral replays.

The following commands describe the tested layout. Run from this directory. Set `SOURCE` to the absolute path of `175-chromatic-number-r3` at the pinned commit and `PLANAR` to the absolute path of the original v1.21.0 `double.tex`. CPython 3.9.6 in isolated mode and Tectonic 0.17.0 were used. The comparison script checks source hashes before executing the relevant source function and uses standard integer and rational arithmetic only. The auxiliary PDF was built from a clean release copy with an available Tectonic bundle. The [review manifest](SHA256SUMS) binds the record, source list, code and results.

~~~sh
set -eu
mkdir -p build
HERE="$PWD"
(cd "$SOURCE" && LC_ALL=C shasum -a 256 -c "$HERE/source.sha256")
(cd "$SOURCE" && python3 -I -B -X utf8 independent.py harmonics.json 7/50) > build/independent.txt
cmp build/independent.txt ../editor/six/independent.txt
(cd "$SOURCE" && python3 -I -B -X utf8 harmonic_check.py harmonics.json 7/50) > build/primary.txt
cmp build/primary.txt ../editor/six/primary.txt
python3 -I -B -X utf8 support.py "$SOURCE" > build/support.txt
cmp support.txt build/support.txt
python3 -I -B -X utf8 -O support.py "$SOURCE" > build/support-o.txt
cmp support.txt build/support-o.txt
python3 -I -B -X utf8 ../editor/six/verify_six.py "$SOURCE/harmonics.json" > build/verified.txt
cmp build/verified.txt ../editor/six/verified.txt
python3 -I -B -X utf8 ../editor/six/controls.py "$SOURCE/harmonics.json" > build/controls.txt
cmp build/controls.txt ../editor/six/controls.txt
python3 -I -B -X utf8 ../editor/six/dimension.py > build/dimension.txt
cmp build/dimension.txt ../editor/six/dimension.txt
cp ../editor/six/cor18.tex build/cor18.tex
(cd build && python3 -I -B -X utf8 ../../editor/six/assemble.py "$PLANAR")
cmp build/double.tex ../editor/six/double.tex
cmp build/cor18.patch ../editor/six/cor18.patch
(cd build && SOURCE_DATE_EPOCH=1797490800 tectonic --keep-logs --keep-intermediates double.tex)
cmp build/double.pdf ../editor/six/double.pdf
LC_ALL=C shasum -a 256 -c SHA256SUMS
~~~

