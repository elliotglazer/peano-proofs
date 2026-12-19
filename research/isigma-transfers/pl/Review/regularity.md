# Strong second derivatives and the weighted curvature integral on the sphere

## Claim and sources

On the unit round two-sphere take a target-valued map into a compact smooth Riemannian three-manifold with the supplied finite smooth atlas, embedding and retraction. Assume a fast $W^{1,q}$ name in the ambient space, $q=2p$, $1<p\le1+2^{-11}$, a positive rational lower margin for $p-1$, and zero variation on the projected ambient polynomial fields. [The replacement proof](regularity.tex) constructs local $W^{2,4}$ names, a $C^1$ name and smooth target-valued approximations converging in both senses. It proves the tension identity. If $E_p>0$ it proves $\int aKJ^2/e\ge4\pi$, with the quotient continuously extended at zero. This is a local analytic implication in the set-parameter system of [the three-dimensional paper](../B.tex), with only the supplied names used in constructing norm limits. The application of conservation to the final arithmetic sentence is separate.

The fixed public input is [PL spheres v1.29.0, §§11–12](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.29.0/pl-spheres.tex#L2972-L3479) at 6edd00c8bd8b5f804e899241593ad09293353378, denoted PP. The following SHA-256 values identify the reading copies and the proposed proof.

| Text | SHA-256 |
| --- | --- |
| PP | 0f1edee9489e4cbb4ab3deb35902567e793f4118b4d8db639c57415195ce1090 |
| [B.tex](../B.tex) | b1b7c208098925566f050febd290fa25472c2724c9520741a9ea6184200b4a1f |
| B.tex lines 767–1454, UTF-8 with LF and final LF | c01e52eb348bdc6d7f41a6c599d75efe3027bcc4afe0536efbfba8f3b8b29145 |
| [B-notes.md](../B-notes.md) | 19bc1a577bd3af29042429dd3606def03c3697eab8b1575ae84b26a7dbbc5b22 |
| [FEASIBILITY.md](../FEASIBILITY.md) | 8edf670dd07d1822854915ea74524ced5b245cb5a7787e9fe999b8c569295c5e |
| [regularity.tex](regularity.tex) | 789420d678f02dd173a2d61c7135d9e3bc46fb73ec0057e00703b41390138a33 |

PP 2972–2994 gives the target realization and energy, 3028–3033 and 3062–3081 the norm conventions and planar estimates, 3096–3108 the projected derivative. These suffice for the initial hypotheses in B.tex 767–849. The radial estimates there follow by integrating on rays, then applying Hölder with the indicated integrable inverse-radius powers. They operate on smooth approximations with the same constants. The positive margin supplies the oscillation exponent on every chart. In a parametrization $F$, the field $DF(u)\psi$ lies in the ambient completion by the product and chain rules with uniform value control. Differentiating $\pi F=F$ identifies its projected variation with the desired coordinate test. Density therefore includes each fixed divided difference test.

## The difficulty with extraction

PP 3047–3060, 3081–3083 and 3303 extract or invoke weak limits. A bound on a sequence in a Hilbert space does not give the required Cauchy modulus. For example, given an injection $f$ of the natural numbers, take the partial sums of the orthonormal modes $e_{f(i)}$ with coefficients $2^{-f(i)-1}$. Each norm is bounded by one. A fast norm name for any weak subsequential limit would give the range of $f$ by testing its $k$th coefficient to error less than $2^{-k-3}$. This explains why the general extraction argument cannot simply be imported into this proof. There is no counterexample here to regularity of the stationary maps.

The local calculation up through PP 3302 instead gives $\|\tau_h Du-Du\|_2\le C|h|$. In the replacement proof, lines 101–148, $\omega=2^{-12}K^{-4}$ makes the coefficient of the returned squared difference term at most $2^{12}K^4\cdot256K^4\omega^2=1/16$. With cutoff width $d\le1$ and $\mathcal E=1+\int(1+|Du|)^q$, the weighted divided difference has squared norm at most $2^{30}K^8d^{-2}\mathcal E$. Uniform $L^{32}$ bounds on the mollified gradients follow by a fixed planar estimate. Interpolation gives an $L^{16}$ name without taking a weak limit. In particular the endpoint needed for the next step is strictly below the uniform bound.

## Two ways to commute the equation

Write $Z=(x,u,Du)$, $Z_r=(x,u_r,Du_r)$ for a mollification at radius $r$. Use $A,B$ of PP 3252–3267, and write $C(Z):D^2u+D_0(Z)$ for the formal expansion of $\operatorname{div} A$, where $C=A_\xi$. On smooth inputs the bounds for first derivatives of $A,B,C,D_0$ cost respectively at most the second, third, second and third powers of $1+|\xi|$. These follow by differentiating $pa\,g\xi_i$ and the metric derivative term explicitly. The comparison $1+e\asymp (1+|\xi|)^2$ is on the entire buffered chart.

The two-radius route in [B-notes](../B-notes.md) 15–27 works with inner radius $s=r^2$. The following details justify simultaneous precision choices. For $\varphi_r$ the outer kernel, the convolved divergence of $A(Z_s)-A(Z)$ costs $O(s/r)$ in $L^{4/3}$ by $L^2$ differences and the $L^8$ cost of the coefficient. After the smooth expansion of $\operatorname{div} A(Z_s)$, replacing $C(Z_s(x-h))$ by $C(Z_r(x))$ for $|h|\le r$ costs $O((r+s)^{1/7})$ in $L^4$. Indeed interpolate the $L^2$ translation estimate with $L^{16}$ at exponent eight, and use $1/8+1/8=1/4$. This multiplies only the bounded $L^2$ norm of $D^2u_s$. For the frozen term,
$$
 \|\varphi_r*D^2u_s-D^2u_r\|_2
    \le \|D\varphi_r\|_1\|Du_s-Du\|_2=O(s/r).
$$
The frozen coefficient has bounded $L^4$ norm. Lower terms cost $O(r+s)$ since $3/16+1/2<3/4$. This proves a strong residual bound without division by a variable coefficient until after convolution. The initial differentiated-kernel estimate alone would lose the gain at $s=r$.

A simpler proof uses Taylor cancellation at one radius in regularity.tex 150–194 and B.tex 1022–1064. The first moments of the differentiated kernel give the complete linear part of $\operatorname{div} A(Z_r)$, including the explicit $x$ derivative. For $|h|\le r$ the difference $Z(x-h)-Z_r(x)$ costs $O(r^{4/7})$ in $L^{16/5}$. All second partials of $A$ together cost a bounded $L^8$ norm. Thus the remainder after differentiating costs $O(r^{1/7})$ in $L^{4/3}$. Smooth approximations justify the estimates at each fixed $r$ before using the convolved stationary equation.

## Recovering strong names

The three-dimensional target gives twelve Hessian outputs. The periodic multiplier proof in regularity.tex 8–50 uses only finite direction partitions and the fourth moment of a conjugate polynomial. Its scalar bound is $6$, also at $4/3$, by the explicit cube-root test. For $I/2\le g\le2I$ as forms the normalized Hessian coefficient has norm at most $8(p-1)$ since $|Du|^2/\lambda^2\le4e$. The two operator products therefore have norm at most $72\cdot8\cdot2^{-11}=9/32$. This version gives the explicit exponent cap above.

B.tex 851–936 and 1066–1131 instead use the planar bound with a possibly smaller absolute cap. For the $4/3$ operator the dyadic ramp sum is finite. The low and high input bounds at a fixed value $z$ are geometric sums split at $2^j=|z|$, both $O(|z|^{4/3})$. The compact smooth output has the stated inverse-square tail. The compact cutoff cubic test gives the $4$ bound for the adjoint, and the same argument interchanges the operators. Compactly supported data in both norms admit common smooth approximations, so the two extensions agree on these inputs. Every term to which the planar operator is applied here has bounded support because of the cutoff and the coefficient extension.

In both proofs the limiting coefficient acts on a named function by first approximating the latter by a bounded smooth function and using a common sup bound on the coefficient approximations. In the subtraction estimate one uses $\|(L_r-L)F\|_{4/3}\le\|L_r-L\|_2\|F\|_4$ for the named Neumann solution $F$. No bound on $\|D^2u_r\|_4$ is needed to identify the distribution. Convolution of that identity at a new radius then gives a fast $W^{2,4}$ name by translation moduli. The local norm is at most $C(K)d^{-2}\mathcal E$ by regularity.tex 196–286. The oscillation estimate at exponent four gives uniform convergence of first derivatives. All patch operations use the same radius and norm formulas with the supplied finite list of chart constants, so no unrestricted simultaneous choice of limits is involved.

## The sole zero-set application

The supremum in PP 3339–3345 and the zero clustering at 3366–3373 are unnecessary at PP 3439–3442. At $r=e+\eta$, $G=\nabla e$ and $W=du^\top\tau$, the trace-free contraction satisfies $|T|^2\ge |G-W/2|^2/r$. The cross term cancels the one in the divergence expansion of $\Delta\log r$. After testing this identity on smooth approximants against the nonnegative round Green kernel and passing to the stationary map at fixed $\eta$, $\tau=-l\,du(G)$ bounds the two errors by $2l|G|$ in $L^4$ and $l^2|G|^2+2He$ in $L^2$. Here $H$ bounds target sectional curvature. The Green gradient is in $L^{4/3}$ and the kernel in $L^2$. A single point of positive energy density thus gives a bound independent of $\eta$ for $\int\log((1+\sup e)/(e+\eta))$. The pointwise split at $r=\sqrt\eta$ now proves the required vanishing of $\int\eta/r$. The curvature integrand itself has a uniform approximation error at most $\eta H\sup a$. These steps are written out in regularity.tex 288–388. They prove precisely the integral assertion, without a claim about isolated zeros in the weak system.

## Integration and limits of the check

The proposed change to PP is to keep the planar norm estimates where needed for stress, replace lines 3239–3374 by the first two lemmas of regularity.tex and use its last lemma in place of lines 3401–3442. In the working transfer the corresponding changes are already present in B.tex under the labels B:criticalreg, B:tension and B:gauss. The paper can keep the planar multiplier and its decreased cap. No duplicate insertion is needed.

At B.tex 1281–1335, 1412–1453 the terminal map has positive energy, vanishing projected tests and a fast norm name at the single exponent $q(t)$ on its path. Density passes the tests to all fields. The finite history supplies a lower margin for $p(t)-1$. Hence the result applies even if the history and the selected chart list have variable lengths. A bound on $du$ at this one map gives a finite upper clip for $(1+e)^{p(t)}\log(1+e)$, which is the required output for the contradiction. No uniform gradient bound as $p\downarrow1$ is used.

There is no remaining regularity or zero-set premise at these applications. This check does not establish the separate entropy or finite-history constructions, the conservation theorem, or the full three-dimensional PL assertion. No numerical experiment or external analytic theorem is needed for the replacement lemmas.
