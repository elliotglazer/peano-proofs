# Arithmetic bound. Finite differences for activation

16 December 2026. Working derivation for the ERH project, covering the role of §§10–12 of [the December 11 manuscript](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L5501-L6692). The pressure and prime inputs have separate proofs. This note concerns the construction of the arithmetic estimates under those inputs.

## A finite replacement for differentiation

The derivative in lines 5970–5991 and 6153–6158 assigns part of a chosen nearly optimal sector's activation to each facet. The assignment must work simultaneously at all primes. The same issue arises in the abstract derivative statement of [Activation/Gain/Variation.lean](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/Activation/Gain/Variation.lean). The propagation proof only needs a bound on the increment at the originally designed sensors. One can prove this directly at finite scale.

Fix the sensor group and vary **only** the added facet intercepts. Write $B_t(u)$ for the increase in geometric pressure less the dummy contributions at shift vector $u$. All data except $t$ are fixed. On a sufficiently small closed neighborhood of $0$ the same sensor conditions hold, the activity supports stay in their chosen neighborhoods and the nonnegative supports lie in a fixed compact horizontal band away from zero. Hence $B_t$ is increasing coordinatewise and $C$-Lipschitz there for a common $C$. These follow from the normalized envelope comparison. A facet inactive throughout this box has no effect.

Write $a_{vi}=n_i(v)d_p\log p$ for the gain on facet $i$ at place $v$, and $w_v$ for the normalized local degree. Choose all the neighborhoods and gains at $0$, making the box small enough that each positive gain has its certificate above every profile there on the corresponding neighborhood. Local comparison, applied to one sector per point $u$ within $1/t$ of the optimum, and the product formula give
\[
 \sum_v w_v[B_t(u)-B_t(u-ca_v)]
 \le c U_t(u)+o_t(1).
\]
Here $c>0$ is small and fixed, and $U_t$ is the total archimedean allowance in activation units. One may use this inequality on any finite set of $u$ by taking the maximum of the finitely many thresholds. No uniform choice over the real box is needed.

Choose a large integer $M$, take $A_{vi}=\lfloor M a_{vi}\rfloor$, then take a much larger integer $L$ and finally a small rational $h>0$ with $c=Mh$. Keep all shifts in the box. Monotonicity permits replacing $c a_v$ on the left by $h A_v$. Average over $u=h j$, $j\in\{0,\ldots,L-1\}^{F}$, with $F$ the finite facet set. Put
\[
 b_i=\operatorname{avg}_u\frac{B_t(u)-B_t(u-h e_i)}h\in[0,C].
\]
For any nonnegative integer list $A$, a coordinate path of length $d=\sum_i A_i$ gives
\[
 \left|\operatorname{avg}_u\frac{B_t(u)-B_t(u-hA)}h
                -\sum_i A_i b_i\right|\le 2C d^2/L .
\]
The forward difference has the same bound. Each path term shifts the averaging box by at most $d$ steps. At most a fraction $d/L$ of the box is lost from the intersection, by counting each coordinate's boundary. This controls the change in the average of any bounded first difference. It does not require continuity of a derivative or any comparison of maximizers at distinct grid points.

After division by $c$ this gives
\[
 \sum_i b_i\sum_v w_v a_{vi}
 \le \operatorname{avg}_u U_t(u)
 +\frac{C|F|}{M}\sum_vw_v
 +\frac{2C}{ML}\sum_v w_v\|A_v\|_1^2+o_t(1).
\]
The rounding is downward. Absolute first differences would lose the monotonicity and the use of the lower bound for the gains. For sensor $W$ use the forward difference in the direction of the indicator of its facets. The dummy is unchanged and the chosen sector gains $h k_W(u)$. Consequently
\[
 \sum_{i\in W}b_i\ge\operatorname{avg}_u k_W(u)-2C|F|^2/L-1/(ht).
\]
If every active gain is at least $h_W+r$ and $U$ bounds the contribution of the old sensors, the binomial allowance on the new sensors is at most
$\sum_W ((h_W+r/2)k_W+e^{-r/2}D_{f,W})$.
Subtract the common height and half the surplus. The resulting estimate bounds the average total activation by
$2(U+e^{-r/2}\sum_W s_{0,W}^{-1})/r$ to arbitrary accuracy. First choose $M$, then $L$, then $h$, then take $t$ sufficiently large. The $1/(ht)$ error is then harmless. The physical parameter of the local prices is $\lambda=c/t$.

Finally $B_t(0)$ is at most the grid average because all the sampled shifts are nonnegative. Lowering each entire sensor by its peak costs only peak times activation and yields zero normalized increase. Thus the estimate controls the original $B_t(0)$ with no need to select a new sensor family. This argument is insensitive to the number of facets and selected primes at a given $X$. It uses finitely many sectors for each $t$. Replacing an upper limit by inequalities for all sufficiently large integer $t$ allows addition over a variable finite number of groups by arithmetic induction.

## Directions and countability

For the virtual transfer retain the countable field of directions fixed for the fan and label sites. Include every horizontal point $V_i$. Take a positive rational mesh parameter $\eta$ immediately below $\exp(-(\log m)^{A_0})$ within a factor two, so that $(1+\eta)v_i\pm v_i/\eta$ belongs to this field. The low-tent center affects only the intercept. A larger countable ordered field can store such intercepts, with all their signs computed by a single arithmetic table. Slopes of a convex infimal convolution can be computed over the slope field alone. The feasible polytope is the set of two lists of weights summing to one with the same barycenter. The intercepts affect its objective and never its vertices. Maxima and minima use those same slopes. Thus failure sets use only the original compactification. A nonconstant held function requires its vertices among the finitely many label sites. Constants can be placed anywhere and have no nonzero spectrum beyond the origin.

Fix a strict rational ceiling above every target gap. In splitting by a list of affine functions $L_i$ choose constants above the ceiling with a common larger bound $C$. At finite stage $j$, a product failure has two witnesses for each summand. One witnesses failure of the next tag, the other is a finite momentum in a decomposition whose total read is below the ceiling. They have the same strict signs on every common cut. Include every nonzero rational threshold on every fixed normal eventually. Separate any two distinct putative limits by such a threshold. This also separates any nonzero limit from the origin. The same two factors therefore give both addition and the nonexceptional tag sum unless both limits vanish.

There is only one contraposition for a proposed finite request. The assertion that a desired program exists has an arithmetic form, using a sum of the explicit costs of the split masks and a finite-cover test for the strict certificate inequality on the target compact set. Its failure supplies a uniform list of failed systems for the diagonal argument. Once that contraposition has been proved, lists of requests use number choice, even at nonstandard list lengths. No induction is applied to existence or nonexistence of spectral algebras.
