# Maxwell states in the pad completion

17 December 2026 UTC. Independent check of the [Maxwell supplement](../schanuel/maxwell-supplement.md), denoted by M. I contributed the unfolded alternative, the reduction to orthogonal orbit families, and explicit errors in its final paragraph. This is a mathematical assessment of that step, conditional on the earlier register and pad constructions. The proposed manuscript remains unchanged.

## MX-01. Question and versions

The [review questions](../../isigma1/REVIEW.md) ask specifically about logical strength and the pad in the sampling and geometry argument. The portion covered here is [S-04 and the Maxwell consequences in S-05](../../isigma1/CHECKS.md#L39-L40). For the finite plane, signs and logic see the earlier [shared review](../erh/README.md), I-01 to I-06. The source abbreviations S, A, V and PA in this note follow M.

| Source and lines | SHA-256 |
|---|---|
| [S](../../isigma1/schanuel-isigma1.tex#L9303-L9420), especially 9403–20 | `65de1535b2516f7de44c7e2b4fa46ebc923881169331d4c3bca2d01c6b3498e3` |
| [A](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L9598-L9649), especially 9608 | `d64a5cd89ef50873c2619a3e85d5bc05fe3cc1f5b1ad7ab1a95e39b751949f9c` |
| [V](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L16047-L16088), especially 16056 | `7c1efc131171eb39159f5b874516e597a1581bb73b8d4954b64fa7f533b403d7` |
| [PA](../../../verification/r32/earlier/schanuel-review.tex.txt#L8700-L8749), also 10805–25 | `4426c86f02ac009d1aa1f0544477612e5ddae2ad84778ec172dd98fdd74d99e3` |
| M, original through SI-X8, lines 1–209 incl. final empty line | `ee00539209d1e6c381dae7b9f59ddfd9fc157ced4f566be133d4da703ac1c93b` |
| M, SI-X9 added, lines 1–224 incl. final empty line | `dcecc0a80aedb124a0879f9842ccdf4b5cbc4d3080c0d42497cf012b8eeccbab` |
| M, reread with orthogonal simplification and explicit errors | `14cc04f30c9ec9cbd64e2755fcd888d21394e2ad6fea6fdcd2983a18e74dba09` |

**Finding.** S 9403–09 has a justification gap if it asserts the displayed equality on the entire fixed locus in the completion. The preceding construction of one localized fixed state and the projection onto the locus supply no density of localized fixed states there. Even density would give only the upper bound by the indicated semicontinuity. The full formula follows from M using SI-X9 in place of the refolding of SI-X4. I recommend that reading. For the localized version the original argument suffices. The checks below do not decide any other outstanding items or give release status to S.

## MX-02. Hypotheses and the shorter argument

Work throughout at one current cut with the metric and lists of S 4689–4789, the finite optimizer at 4886–5006, and the following preceding rules.

* S 8430–44, 8472–93, 8529–69 supply splitting by fresh swaps, the entropy price of comparing positive rays from the same point, arbitrary permutations of a fresh cold target controlled by a lower-capped point, and translations into an upper-capped point from a fresh hot control. Use the dyadic alphabet convention A 7671. Products use the squared sum metric.
* S 8900–15, 8966–9009 identify the quotient length with the negative reading and give grading monotonicity of nonnegative shear defects. Under grading a homomorphism compatible with flags induces the two graded maps. For upper bounds each of the two terms is therefore bounded by the initial defect.
* S 9013–9104 use the specific successive digit grades for a restriction. A finite-band presentation extends isometrically in the ambient space by putting cold bits below and hot bits above. Capping need only hold on the retained band in its own groups. A restriction is contracting, fixes an already supported presentation, and preserves products. Composing arbitrary restrictions need not give direct restriction. Relative length is available on localized inputs, where consecutive reference-subtracted lengths have a summable error. At a general point only the finite tests for a nonnegative defect are used.
* S 9142–9238 give the physical grid action, convergence to capped outputs for localized inputs at fixed dimension, the determinant law in label units, integral unimodular actions on common bands and equivariance of coordinate flags. A 9256–65 specify the shift on the literal presentations. S 9276–9301 give the size rule and retraction onto split products.

Write $T=u-l$, $k=mT$ with $m$ the real dimension, and $g_s=e^s\,\mathrm{Id}$ in label coordinates. For an orthogonally invariant tensor square, the difference quotient of $(g_s x,g_t x)$ is $g_{\log \sigma}x$ with $\sigma^2=e^{2s}+e^{2t}$. Rotate the row on the source of the map. Changing the complement afterward leaves its quotient grade fixed. For a localized state $x$ the signed difference of lengths is defined and is
$$
 \ell(g_s x)-\ell(g_{\log \sigma}x)=k(\log\sigma-s).
$$
The sign matches the defect with first component as target. A 9608 and V 16056 specify localization. PA uses the same length computation. None of these arguments subtracts two finite numbers for general $x$ unless separate control of its lengths is supplied. At S 9099–9104 a supremum of continuous lower tests satisfies $D(x)\le\liminf D(x_i)$, which does not bound it from below by the common limiting value. No counterexample to the asserted equality is needed to identify this gap.

## MX-03. Uniform localization needed by SI-X9

The arbitrary localized input $z$ need not be Maxwell. The nontrivial extension beyond A 9695–9790 is to use *caps* in place of the structure of the generating statistic.

First fix a capped state on $V$ with an independent cold $U$. A permutation $\pi$ changes $v$ to $v+\Delta(v,u)$. For a gate fixing the product when an extra $Z$ is cold, after heating $Z$ by $T$ its displacement is at most $2T\sqrt{H(E)}$ if $Z$ changes by $E$. Each conditional entropy between the two $Z$ readings is at most $H(E)$, since knowing one value and the increment determines the other. The flows start at the same point. In SI-X2 append $Z=V$. The first gate increments $z$ by $\Delta(v,u)$ and the middle hot shear forms $w=v+z+\Delta(v,u)$. The last gate retains $w$ and returns
$$
 \big(\pi_U(w-z',u),\ w-\pi_V(w-z',u)\big)
$$
in its other two slots, with $z'=z+\Delta(v,u)$. This is invertible for each $w$, controls just a cold pair before heating, and has $Z$-increment of the same entropy as the first gate. The outputs are those of $\pi$ followed by the hot shear. Cancel the shear, use the triangle inequality and remove the identical fresh factor. The resulting cost $4T\sqrt{H(\Delta)}$ ignores changes to $U$. This last feature is essential on the fine digits, where the permutation can completely scramble the cold coordinates.

For $z^{\otimes N}$ and a mixing matrix in $O(N)$ normalize metric squares and label entropies by $N$. Fix $N$ and tail depth $i$ and let the implementing radius $n$ increase first. S 9142–77 and the piece count in A 9704–08 give a vanishing entropy allowance for flags and the actual words on all bad pieces. For example the fraction near a fixed boundary is bounded by the grid count in one coordinate times the width of the crossing layer divided by $2^n$, with a fixed dimension constant. Even a width of order $2^i$ causes exponentially small loss for these fixed parameters. A full word takes $O(mN n)$ bits. In taking second moments assign zero correction on failures and code their words separately. Large displacements there need no moment bound.

Put $j=\lfloor i/2\rfloor$. Off the failures, the two scalar root mean square error to block-size ratios for SI-X3 are
$$
 \frac{2^j+o(1)}{2^i},\qquad
 \frac{2^{-i}+o(1)}{2^{-j}}.
$$
For the first, compare to the lower corner of the old cube and use orthogonality of the linear part. For the second, two new positions in the same fine cube have inverse images that differ by at most the cube diameter plus mesh error. Both computations divide the squared Euclidean error by $mN$. They do not require a dimension-independent maximum in each coordinate. The comparison position is uniform before discarding failures. At ratio $\theta\le1$, the fraction of nonzero corrections for a uniformly drawn scalar is bounded by $2\sqrt\theta+\theta+o(1)$, by separating a boundary layer of relative width $\sqrt\theta$ and applying the square bound off it. The index correction has second moment at most $2+2\theta^2+o(1)$. Comparing a nonzero integer to the weights $1/(5(1+j^2))$ uses only finite sums since $2\sum_{j=1}^J j^{-2}\le4$ by telescoping after the first term. Thus the entropy is $O(\sqrt v)$ for nonzero probability $v$, by the elementary logarithm bound in M. Subadditivity and mixing the coordinates bound vector entropy divided by $N$ by $m$ times this bound. After the square root in the displacement estimate this costs $O_{m,T}(2^{-i/16})$ apart from the original exponential tails.

For the high part, a translation predicted by high old digits controls a fresh hot factor from a hot factor on the split approximation. Compare by isometry twice to the actual input. The residual translation is priced on the genuine capped input by heating the fresh target. The reverse translation into the high digits adds a multiple of the block size to the entire cyclic group. It therefore fixes a capped representative of the rotated output. Three shears exchange the two high blocks up to an anchor-preserving sign. On the low side pull back the fresh cold exchange. Split the low old digits below $-j$ with the retained part capped in its own groups by the appropriate grading, losing at most twice the fixed approximation error. The old low digits **together with** the fresh digits serve as $U$ in SI-X2. Only the change on the retained block indices is priced.

Passing the swap bounds to any fixed restriction uses contraction and tensorization. One can first pass on a band containing both inner endpoints $-i,i$ and compare there with a split product. Split one tail by the fresh swap estimate. Applying the cap-preserving grade for its retained block costs at most another copy of the error and carries the other split-product comparison along. Repeat on the second side. This gives capped core witnesses with bounds uniform in $N$ and in the rotation. The required larger implementing band can depend on $N$. In particular nothing asserts a common converged permutation model for arbitrarily large dimensions at fixed $n$.

There is a minor logical convention about the hull in SI-X3–4 and 9. Even if the optimizer uses a nonstandard number of segment steps, replace all its orbit leaves on a common core by their capped approximations. Replay exactly its segment choices and weights. Capped core points are convex by the isometric fixed tests. The distance of the two outputs is bounded by the largest leaf error, by segment comparison with slack allocated over the recorded tree. This is a finite inequality on numerical records and survives the Cauchy approximation of the center. No induction on the predicate of belonging to an externally defined closed hull is needed.

## MX-04. Unfolded block test

**Earlier reservation.** In SI-X4 an insertion after the birth of an approximant would require a bounded birth in the current cut. S 8389–8405 give the rule for finite presentations and S 9063–89 retain certified terms under explicit bounds. For an inherited point an old bound alone would not imply an arbitrarily late permitted insertion after shrinking the cut. Deciding whether a separate density statement suffices there is avoidable. Use only the unfolded construction at SI-X9. This observation concerns the additional proof for arbitrary $x$, separately from the earlier construction at S 9331–78 for the specific starting state.

Let $x$ be fixed on every required finite tensor power at the current cut. Use a single certified localized $z$ within $\epsilon$ of $x$. In the $N$-fold list write $d_N=d_{\rm raw}/\sqrt N$. Let $w_N$ minimize the maximum distance squared to the orbit of $z^{\otimes N}$, with value $r_N^2$. The maximum may be read by nets. Strong convexity gives
$$
   r_N^2+d_N(w_N,x^{\otimes N})^2\le\epsilon^2.
$$
Indeed the objective at the competitor is at most $\epsilon^2$ by invariance and the product metric. Compare on a segment from the minimizer to the competitor and divide by its positive fraction before letting the fraction decrease. This proves uniqueness and invariance of the minimizer as well.

In $d$ blocks the subgroup $O(N)^d$ has squared radius $r_N^2$ and center $w_N^{\otimes d}$ in $d_{dN}$. The split retraction decreases the distance to each orbit point. On a split product the supremum of the mean is the mean of the separate suprema because one may use the separate finite nets at a common accuracy and take their product. The full center is a competitor, so
$$
 d_{dN}(w_N^{\otimes d},w_{dN})^2\le r_{dN}^2-r_N^2 .
$$
Choose $N=d^j$ with increment at most $\delta^2$ as in M. For any $O\in O(d)$, invariance of $w_{dN}$ under $O\otimes 1_N$ bounds the displacement of $w_N^{\otimes d}$ by $2\sqrt d\,\delta$ in the metric divided by $\sqrt N$. This accounts for the change from $d_{dN}$ back to $d_N$.

Fix one common finite band $I$ and an integral row $R$ with $R_0=1$, padding with zeros as needed. The only required sizes are $d=2,4$. On a localized input, compare the defect on $I$ first with a larger common band by grading the large representatives. At each of the two cuts the induced shear adds this same integer row on the retained cyclic groups. The large representatives converge after grading to the fixed restrictions, because direct restriction is contracting and the representatives approximate the input. This argument uses no transitivity of restriction. The large-band difference is the target length less its first quotient length after the unimodular shear. Passing to relative lengths uses the same exterior reference on the two outputs and the summable error of S 9091–98.

Put $\sigma^2=\sum R_i^2 e^{2s_i}$ and choose $O$ with first row $(R_i e^{s_i}/\sigma)_i$. On $w_N$ the quotient is $g_{\log\sigma}q_N$ for $q_N$ the first block grade of $(O\otimes1_N)w_N^{\otimes d}$. This is equality of quotient maps by the flag rule, allowing a different kernel basis and section. Cancel the dilations by the determinant rule at this fixed $N$. The large-band limiting upper bound divided by $N$ is
$$
 k\log(\sigma/e^{s_0})+\frac{\ell(w_N)-\ell(q_N)}{N}.
$$
Both lengths in the remainder have uniform tail estimates in these units. The subgroup center is a limit of segment expressions on its orbit by the optimizer. Applying the block rotation takes their leaves into the full orbit of $z^{\otimes dN}$. Thus MX-03 before and after first-coordinate grading suffices. The grading preserves the comparison with the supported core by contraction and product exterior anchors. For $q_N$ one allows the fixed $\sqrt d$ conversion. No uniform tail estimate for a family of ill-conditioned row reductions is required.

On a core of radius $n$, $d_N(q_N,w_N)\le2\sqrt d\,\delta$ and the normalized relative length discrepancy is at most $2\sqrt{2nmd\log2}\,\delta$ plus both tail errors. On $I$ the normalized test on $x^{\otimes N}$ equals the original test on $x$ by the product rule and permutation of corresponding factors. The cost of changing the test input from $x^{\otimes N}$ to $w_N$ is at most $2\sqrt{dm|I|\log2}\,\epsilon$, by the two reading speeds. Choose $\epsilon$ first at the fixed test, then $z$, then $n$ by the uniform tails, then $\delta$ and the finite center trials. This proves (4) at each band. The resulting bound uses no limit of a signed difference of lengths at $x$.

## MX-05. Negative velocity and the second row

The lower bound cannot simply be obtained from the lengths of the first row and a real orthogonal complement. SI-X6 instead uses finite uniform labels. Let $L=2n$, $c=\lfloor n/2\rfloor$, $p,q>0$ odd with $p+q=2^b$, $n$ sufficiently large, and take all operations in $\mathbb Z/2^L$ per scalar. Write $U=X-Y,\ V=pX+qY$. For the four-coordinate chart of SI-X6, prescribing $(A,B,C,D)$ first gives
$$
 U=A+2^bB,\qquad V=(pA\bmod 2^b)+2^b C .
$$
Reduce $(V-pU)/2^b$ modulo $2^{L-b}$ and append $D$ to recover $Y$, then add $U$ for $X$. The division is of an ordinary integer divisible by $2^b$ and is well-defined modulo $2^{L-b}$. Oddness of $p$ makes the first $b$ bits of $V$ an invertible relabeling of $A$. Thus the positive velocities of $U,V$ are $AB,AC$. Their sum plus the velocity $-A$ and the positive velocity of $D$ is the full positive velocity. In the common flat, subtracting the common quadratic from the squared-distance function makes it convex by the squared segment inequality. Scaling by $1/(2t)$ along rays and letting $t$ increase gives the positively homogeneous convex reading. Subadditivity therefore gives
$$
 h(X)+h(Y)\le h(U)+h(V)+h(-A)+h(D).
$$
Here $h(-A)$ refers to the opposite ray in *this chart*. In particular a cold anchor contributes $+lmb\log2$ on it, while the hot $D$ contributes $-umb\log2$. Negation of a label in a positive reading would have the wrong meaning.

To check the complement dependence, hold $B,C,D$ fixed. For two values of $A$, the ordinary changes of $U,V$ have magnitude less than $2^b$ per scalar. Hence the low part of $Y$ changes by at most $1+p$ modulo $2^{L-b}$. The high part $D$ is fixed. Away from that modulus boundary the ordinary change has the same bound, and the change in $X$ modulo $2^L$ has magnitude at most $1+p+2^b$. With $c\ge b$ and $c\le L-b$, a point farther than $2(1+p+2^b)$ from every multiple of $2^c$ in the original scalar coordinates forces the entire column to be in one cell (all original digits above the bottom $c$ fixed). The bad columns therefore occupy at most $C_{p,b,m}2^{-c}$ of all labels by the union bound. The argument is about membership of the whole column and uses no independence of $U$ and $V$.

Within each cell $A$ is uniform. Each good column uses one position for every $A$. Retain the good columns, enumerate the bad column names and distribute them to cells in the remaining common multiplicities. In each cell and for each $A$, fill the vacancies in enumeration order. This chart change fixes every originally good position. On the original capped product its displacement is at most
$$
 4T\sqrt{H_2(\theta)+\theta(2mL)\log2}
$$
for actual support fraction $\theta=O_{p,b,m}(2^{-c})$, using the bound in MX-03 with trivial $U$. It costs $o(1)$ even after testing against the fixed speed $\sqrt{mb\log 2}$. Relabel the modified complement by cell and internal column number. This last change is independent of $A$ and preserves the negative ray. The remaining $A$ and column-index coordinates within a cell differ from the original low digits by a cell-controlled permutation.

The approximation by a state with those low bits cold does not require a fast convergence rate for $x$. In each of the shifted bands $I_j=[-n-j,n-j)$, $0\le j\le n/2$, the band with the bottom $c$ removed still contains a growing symmetric core. Approximate the original state to a fixed accuracy by one presentation in the core. Both the full and reduced canonical restrictions agree on this presentation including the exterior product anchors. Thus comparing the restrictions costs at most twice the approximation error uniformly in $j$. The retained state is capped in its own groups. It may control all permutations of the fresh cold digits, even though enlargement to the original cyclic group need not preserve its cap. This proves the asserted negative reading at fixed speed. The analogous top estimate only needs a product approximation with $D$ hot. The order here matters. The exceptional chart change was priced before replacing the input by its split approximation.

For $V-Z,V+Z$ one must keep a complement to $V$ throughout. Bézout gives $pa-qr=1$ since every common divisor of $p,q$ is an odd divisor of $2^b$. Use $K=rX+aY$ with velocity zero. The inverse is
$$
 X=aV-qK,\qquad Y=-rV+pK.
$$
In the two-row chart for $V,Z$ with $p=q=1,b=1$, variation of the shared bit gives bounded changes of $V,Z$ modulo the respective moduli as above. Holding $K$ fixed now bounds the changes of $X,Y$ as well, away from the boundary layers in the original $(X,Y,Z)$ cells. The shared bit is uniform in those cells by varying $Z$. Apply the same repair on the original three capped factors. The positive total direction with $K$ at rest reads $h(V,Z)=h(V)+h(Z)$ because $Z$ is a separate tensor factor. Nothing identifies $V$ with a product factor independent of $K$. This yields both inequalities (5) of M.

## MX-06. Exact return and sliding bands

Set $e^{2w}=p^2e^{2s}+q^2 e^{2t}$ so the pivot test with $Z$ at $w$ gives $h(V\pm Z)\le h(Z)+k\log(2)/2$. The second line of (5) gives $h(V)\le h(Z)+o(1)$, including the cancellation of $k\log2$. The first then gives
$$
 D_I(s,t)\ge\ell_I(w)-\ell_I(t)+kb\log2-o(1).
$$
With $F_I(t)=\ell_I(t)+kt$, $r=e^{2(s-t)}$, $a=p/2^b$, and $U(s,t)=k\log(1+1/r)/2$, this becomes
$$
 D_I(s,t)\ge U(s,t)+F_I(w)-F_I(t)-E-o(1),\qquad
 E=\frac{k}{2}\log\left(1+\frac{(1+r)^2}{r}
     \left(a-\frac1{1+r}\right)^2\right).
$$
This is completion of the square in $(1+1/r)(a^2r+(1-a)^2)$. Since (4) bounds $D_I$ above by $U$, for every fixed row one obtains $F_I(w)\le F_I(t)+E+o(1)$. In the return row write $z_0=e^{t-w}$, which satisfies $0<z_0<1$, and $\alpha=q'/2^{b'}$ with $q'$ odd. With $t'=w$ choose $r'=(z_0^2-\alpha^2)/(1-\alpha)^2$. Then
$$
 (1-\alpha)^2r'+\alpha^2=z_0^2,\qquad
 (1+1/r')z_0^2=1+\frac{(\alpha-z_0^2)^2}{z_0^2-\alpha^2}.
$$
Thus the new output scale is exactly $t+b'\log2$. Both error allowances can be prescribed first. Take an odd dyadic strictly inside $(0,1)$ near $1/(1+r)$, then compute $w,z_0$ and take a second strictly inside $(0,z_0)$ near $z_0^2$. For example requiring $|\alpha-z_0^2|<(z_0^2-z_0^4)/4$ bounds $z_0^2-\alpha^2$ below by $(z_0^2-z_0^4)/2$. The logarithms are bounded by their increments. All margins are strict after using rough bounds on the original scales. A small error of return *scale* would not suffice if multiplied by an uncontrolled length modulus. The identity is exact.

For $P$ the step and $B_j=\ell_{I_j}(t)-\ell(\rho_{I_j}P)$ the literal shift gives
$$
 F_{I_j}(t+b'\log2)-F_{I_j}(t)= B_{j+b'}-B_j .
$$
Indeed the step on shifting $I_j$ to $I_{j+b'}$ exchanges $b'$ hot bits for cold on each scalar, a change of $-kb'\log2$. All these bands straddle zero once $n>2b'+2$. Also $|B_j|\le\sqrt{2nm\log2}\,d(g_t x,P)$, using the ambient step. Extend this estimate to the last $b'$ endpoint terms. The average of the differences is bounded by $2b'\sqrt{2nm\log2}\,d(g_t x,P)/(1+\lfloor n/2\rfloor)$. Thus one finite test reaches the required lower bound up to both row errors and arbitrary slack. The definition by a supremum of nonnegative tests accepts this one witness. There has been no comparison of two unrepresented suprema.

## MX-07. Audit of the quantifiers

The relevant challenge in the Outstanding Questions is variable *internal* size. I used the following implementation of M within the comparison rules of S.

1. At the current cut, the full-locus hypothesis supplies all finite mixing tests there. Pointwise membership in an older fixed set is neither necessary nor by itself the justification for a new projection. For a finite test at $x$ use one certified $z$ at the chosen accuracy. The powering map with metric divided by $\sqrt N$ is an isometry, so this accuracy is simultaneous in the trials. The center constructions use only $z$, with $x$ a competitor. No search over the whole fixed locus or over a net of fixed states is needed.
2. At prescribed $\epsilon,\delta,d$ the number of trials can be the first integer greater than $4\epsilon^2/\delta^2+2$, and every dimension is bounded by $d$ to that power. Each orbit net is finite. Orthogonal elimination uses at most $N(N-1)/2$ plane rotations in a fixed order and diagonal signs, allowing identity rotations at zero entries. On algebraic input this uses a finite list of algebraic arithmetic and sign tests. For the continuous conclusion, approximate an orthogonal matrix by a nearby rational matrix and orthonormalize using principal Gram determinants. With entrywise approximation error $\eta\le1$, each Gram entry changes by $\le3N\eta$. Requiring $3N\eta\le1$, expansion bounds the change of every leading determinant from $1$ by $N!\,N2^N(3N\eta)$. Choose this below $1/2$. The formulas for triangular orthonormalization use these determinants and square roots with protected denominators, so have primitive recursive moduli by finite products and sums. The rational circle on $[-1,1]$ and its negative give nets for each plane rotation. Operator errors add in a product of orthogonal matrices. S 9179–83 provide the resulting action modulus at $z^{\otimes N}$ using the grid bounds. Dimension dependence here is permissible because this net is chosen **after** $\delta$ and the dimension bound. Only the earlier origin of the length truncation radius requires MX-03.
3. Around the identity image use a ball of radius greater than $2\epsilon$ containing the entire orbit, the competitor and all segment calculations. Nets approximate squared radii uniformly there by the distance error times a bound for the sum of the two distances. The tree at S 4958–88 includes all nearly active choices, and one can evaluate it at the requested precision by rational distance records with slack. Approximating each radius square to $\delta^2/16$ is enough. Indeed if the smallest observed increment is selected, its true value is at most $\epsilon^2$ divided by the number of trials plus $4\delta^2/16$ by telescoping. A still finer precision leaves slack for all segment and center errors. Exact-center notation abbreviates these calculations by the strong convexity bound S 4990–98. There is a common precision on the entire predetermined bounded array, with no sequence of nested choices of sets or of infimum names. The finite programs can be evaluated through the earlier operation tables at S 4791–4884 and 9276–91. For the hull comparisons one evaluates the same finite branch on the capped core witnesses, as explained at MX-03.
4. For the lower estimate choose the two rows and the associated scales first. Only finitely many scalar dilations, in fact a fixed standard number, enter the column argument. For each, one presentation at a specified inner core accuracy controls all shifts $0\le j\le n/2$ once $n$ is large. The errors in $h(-A)$ and $h(D)$ multiply only fixed speeds. No error from such an approximation gets multiplied by $\sqrt n$. The growing speed in $B_j$ is handled by the explicit $O(b'/\sqrt n)$ endpoint estimate. At the now fixed $n$, approximate the readings in the sum with a finer common accuracy on the whole list. If simultaneous upper tests (4) are desired, apply the preceding construction with $|I|=2n$ and a single sufficiently small $\epsilon$, using the maximum of the finitely many accuracy requirements. Numerical witnesses and slacks then allow ordinary finite summation as at S 4713–20. The lower estimate needs no induction asserting existence of a completed point for each prefix and no choice of moduli for a nonstandard list of unnamed points.
5. A literal list of arbitrary external completed states without common representatives is outside this argument. For the simultaneous diagrams specified in S 14411–72 there are input bounds and joint representatives. The maximum numerical error argument applies to the recorded lists. One can also apply the pointwise formula to a putative offending member after selecting a largest numerical violation with slack. This does not replace a joint family of realizations by unrelated choices.

These steps use the existing comparison arithmetic in $\mathsf{WKL}_0+\mathsf B\Sigma^0_2$ with its external model construction. The identity on the completed pad is an argument within that construction. It is not a second-order conclusion to which conservation is applied.

## MX-08. Checks on use of the formula

* S 9410–20 and 10991–11068. Already (4) on every band gives the shear estimate $d_{\rm disp}^2\le mT^2\log(1+|z|^2)$ by the factor $2T$ at S 8975–79, scaling and undoing the source for $z\ne0$. The sign or phase fixes the input. At $z=0$ the shear is the identity. At $|z|=2|\sinh t|$ the two singular values are $e^t,e^{-t}$ up to order. The two rotations fix the tensor square. Hence $d(x,g_t x)$ is bounded by the shear displacement and has the required linear small-parameter and square-root large-parameter bounds. For a matrix near the identity mixing any fixed number of copies, the singular logs are bounded by a constant times its distance to the identity. Adding the squared displacements on the product gives the local orbit estimate. The minimizer comparison S 11059–68 uses the current secant inequalities separately.
* S 11138–66. This reasoning controls identical copies. A pair of unrelated Maxwell states does not acquire a common shear speed by this proof. Lemma 16.4 expressly assumes the two endpoint orbits Lipschitz. The diagonal orbit uses the preceding calculation. The other endpoint needs its separate bound, consistent with the lifting estimates S 11118–32. S 11433–65 explicitly uses localized pairs. With $m=2$, $T\le1$, and the sweep length $k_{\rm sw}\ge1$, the defects in label units are bounded by $1$ and $2k_{\rm sw}+1$ in their respective directions, and the signed self-defect by $1$. Thus $6(2k_{\rm sw}+4)\le36k_{\rm sw}$ as needed.
* S 11966–12018, 12406–45 and V 24668–97. Clamping supplies localization where used, and the repeated-node comparison takes place on the full nodes first. For a scalar complex pair and a shear of modulus $|z|$, the reciprocal singular values $\lambda,\lambda^{-1}$ satisfy $(1+\lambda^2)(1+\lambda^{-2})=4+|z|^2$. The two full defects are $T\log(4+|z|^2)$ before dividing by $r$. On a finite or restricted band one uses the upper estimate by grading, with the common presenting band chosen by compact approximation. No equality for arbitrary restrictions is inferred.
* S 13634–58. Wire action on label coordinates is inverse transpose. Applying the formula at $s=-\log|z|,\ t=0,\ m=2d$ and dividing by $TNr$ gives $d\log(1+|z|^2)/(Nr)$ for $z\ne0$. Diagonal addition is on actual tensor factors. Copy mixing alone would not establish the corresponding entrywise formula for arbitrary correlated components.

**Assessment after rereading.** I found no remaining obstruction in M for this scope when using SI-X9 with the last paragraph and the numerical interpretation in MX-07. The paper should either include the additional argument for the full-locus assertion or restrict its length calculation to localized Maxwell states and separately supply the required orbit estimates. This review does not reprove the entire surface theory, prove the main Schanuel assertion independently, or assess the exceptional constant.

