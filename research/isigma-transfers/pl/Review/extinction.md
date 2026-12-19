# Finite extinction with a uniform step and positive entropy tests

## Claim and scope

For the dimension-three predicate of [the project](../PROJECT.md), the analytic implication needed here is that the proposed compact history cannot reach a specified rational time. The time depends only on the initial metric, a starting sweepout and a scalar lower-barrier constant. The size of a time step in the proof may depend on the entire supplied history. The step must work on **every incoming sweepout** on that history, regardless of the degrees of its polynomials. A separate entropy bound must give a noncollapse constant before the surgery scales are selected.

[The accompanying proof](extinction.tex) gives three lemmas under the compact-name conventions of [B](../B.tex), lines 1–53, 93–148 and 222–254. These are estimates in $\mathsf{WKL}_0+\mathsf B\Sigma^0_2$ with the given tables as parameters. The successor induction in the first lemma is existential numerical induction. The other two lemmas use closed tests on given finite lists. This does not assert an independent conservation theorem or an existence theorem for the proposed histories.

* **B:forward** proves the finite-horizon implication from the uniform clipped slope in B:uniform. The proof checks the one-sided time error, the choices of descent fields, polynomial replacement, grid and jump.
* **B:average** proves smooth propagation of the entropy bound by finite positive averages. It needs no existence or convergence assertion for solutions of a conjugate heat equation.
* **B:softrec** supplies a lower bound for a continuous volume test by reverse induction, without finding the first scale with a nonstrict comparison between real numbers.

## Versions and application boundaries

The public references are [PL spheres v1.29.0](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.29.0/pl-spheres.tex), abbreviated PS, and its [earlier slope review](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/width-review/SLOPE.md), WR-07–09. Hashes below are SHA-256 of file bytes. Where working sections are extended, the bytes through the indicated line include its line ending.

| Text examined | SHA-256 |
| --- | --- |
| PS | `0f1edee9489e4cbb4ab3deb35902567e793f4118b4d8db639c57415195ce1090` |
| WR | `09a8c5924a084531a0853c14e223f26f2a83f38f59973840f89d55df230489df` |
| [B.tex](../B.tex) through 1581, 77866 bytes | `b1b7c208098925566f050febd290fa25472c2724c9520741a9ea6184200b4a1f` |
| [B.tex](../B.tex) through 1947, 93593 bytes | `a466acb5bf154302bc2eaabf9c818f6eacf81525b7a3cb9b2154990f1b8e7c98` |
| [B-notes.md](../B-notes.md) | `19bc1a577bd3af29042429dd3606def03c3697eab8b1575ae84b26a7dbbc5b22` |
| [A.tex](../A.tex) through 338, 17672 bytes, only the volume interface | `a23541f336ce2b2b0b5b936ac28dda248a1a972b4c4235756e670287e075df46` |
| [FEASIBILITY.md](../FEASIBILITY.md), dimension three | `8edf670dd07d1822854915ea74524ced5b245cb5a7787e9fe999b8c569295c5e` |
| [PROJECT.md](../PROJECT.md) | `6c6f4f22eb544198e84751fe90d24f4b60ee65646706f04a436945bf8e5a9e3f` |
| [extinction.tex](extinction.tex) | `5783d45cb02573f1eb047a2ef01f977c8b8bf111652dba61e3675ccfd53ee0a8` |

The checks below use the mathematical arguments at the listed locations. They require no external numerical experiment. The first B version ended at its finite-horizon theorem. The second incorporates the smooth propagation and volume proofs. I checked the extension and verified that the first 77866 bytes were unchanged.

## A real obstruction to a path-independent Taylor estimate

The signed truncation in PS 3543–3555 has a stronger role when a common step is needed. WR-08 describes a concentrated gradient with small $L^{2p}$ cost. Here is an application on a genuine Ricci flow, with a high-energy almost stationary slice belonging to a degree-one family. It rules out the tempting upper estimate
$$
 E(t+h,u)\le E(t,u)+h\,\partial_t E(t,u)+C h^2
$$
with the **full** derivative for uniformly small positive $h$ on the bounded-energy nearly stationary class. Both the coefficient $C$ and the upper step in this proposed estimate would have to be independent of the incoming family.

Take the unit round $S^3$ with $g(t)=(1-4t)g(0)$ up to $1/8$. Indeed the Ricci tensor of a constant rescaling in fixed coordinates is unchanged, and $\operatorname{Ric}(g(0))=2g(0)$. Choose $A>0$, an integer $b$ sufficiently large, $p(0)=1+1/b$, and $p'(0)=-A/b$ as in B. The equator $u_0(x)=(x,0)$ has $e=1$ and is stationary. In fact its second fundamental form vanishes, the intrinsic map is an isometry, and the first variation is the integral of a divergence times a constant.

On a source coordinate disk let $\phi$ be smooth, supported in the unit disk, agreeing with the first coordinate on the half disk. Write
$$
 a_n=2^{bn^2},\qquad r_n=2^{-(b+1)n^2}/\sqrt n,\qquad
 f_n(y)=a_n r_n\phi(y/r_n).
$$
Extend by zero. At latitude $f_n$ let $u_n(x)=(\cos(f_n)x,\sin(f_n))$. Then
$$
 e_n=\cos^2 f_n+\tfrac12|df_n|^2,\qquad
 \|f_n\|_\infty\le C 2^{-n^2}/\sqrt n,\qquad
 \int |df_n|^{2p(0)}\le C a_n^{2p(0)}r_n^2=C/n.
$$
Metric comparisons on the fixed disk are bounded. Consequently the energies approach the positive value at the equator and the first variations approach zero by B 833–849. On the inner half disk the logarithmic exponent derivative has integral at least $c_1 r_n^2 a_n^{2p(0)}\log(a_n^2)\ge c_2 n$. The metric part of the derivative is bounded by a constant times the energy, whereas the full derivative tends to $-\infty$. At any fixed positive step within the proposed range the right side becomes negative, contradicting $E(h,u_n)\ge0$.

For the family use latitude $\pi(s-1/2)+\chi(s)f_n(x)$ where $\chi$ is smooth, equals one at $1/2$ and vanishes near the ends. Decreasing the bump to zero gives the usual suspension and the degree is one with compatible orientation. The energy perturbation is uniformly small in $s$ by the same norm estimates. Thus a single strict starting barrier with slack works, and the middle slice approaches the family maximum. This test also applies to projected polynomial sweepouts. For each given $n$ use B 742–764 with enough first spatial derivative accuracy to keep the energies and the logarithmic integral within $1/n$ of the smooth ones. All gradients for that one approximation have a supplied bound depending on $a_n$. There is no need for a uniform approximation degree. The obstruction concerns the untruncated proposal. Both the PA argument and the current B proof use the favorable sign to avoid it.

## Checking the surviving step

1. **Order of choices.** PS 3481–3521, 3580–3585 and B 1279–1335, 1456–1489 use $R\ge-3/(2(t+c))$. The absolute stress estimate gives a slope loss $C_1 H(p-1)(1+\partial_pE_p)$ after taking the sectional bound $H$ on the supplied history. With $A\ge C_1H$ and $A\alpha\le1$ the full exponent term cancels the logarithmic part and leaves loss at most one. This yields the strict spare margin between $-2\pi$ and $-3\pi/2$. Choose $D_0$ strictly above the initial weighted maximum tested at $11/10$ and choose $T$ with $10\pi(T+c)^{1/10}\ge D_0$. Only now use $H,A,\alpha$. An explicit positive rational lower bound for $p(t)-1$ is $\alpha\,4^{-\lceil AT\rceil-1}$. Its reciprocal can enter all later meshes and does not enter $T$.

2. **The uniform stationary input.** B 1337–1454 tests both first variations on $u-v$ in the same exponent, then takes $v$ a rotation. The monotonicity estimate and Morrey give polynomial lists with $W^{1,q(t)}$ error $d_i$ at small residual. One can choose $d_i$ from the worst exponent for $(\eta+\rho^\gamma)^{1/q}$, decreasing both $\eta$ and $\rho$ at that level. There is no comparison of unbounded gradients in two different exponents. More explicitly, for each fixed clip $j$ the function $\lambda\mapsto F_j(p,\lambda)$ in B:forward is $8(1+j)^2$-Lipschitz. Since $\lambda=\log(1+e)$, its $L^1$ error for two maps is bounded by the $L^1$ error of $e$, at most $C\|u-v\|_{1,q}$ on the energy range by Hölder and the value bound. The metric slope term obeys the same continuity estimate without the clip factor. Thus at level $i$ one may budget a factor $C(1+i)^2$ plus the finite norms of the first $i$ test fields. The list errors can meet the requested $2^{-i-2}$ simultaneously. A counterexample at clip $N$ and the smallest of the first $N$ tolerances supplies all the choices for that prefix because $L_j\ge L_N$ for $j\le N$. One path through the closed tests has a single piece, time and full exponent. Passing each fixed clip to its stationary limit is justified. Removing the clip uses bounded gradient from B:criticalreg at that limit only.

3. **Time and displacement.** PS 3094–3108, 3141–3178 and B 1491–1569 use different meshes in the sweepout and in time. In B:forward, convexity at the later exponent and $p_h-p\le0$ give the correct upper inequality even for the preceding concentrated gradients. The explicit quadratic error uses $|\dot\lambda|\le C$ and $\dot p=-A(p-1)$. Descent fields are selected by strict polynomial tests. Failure of $|DE(v_s)|\le\eta$ is witnessed by a polynomial and rational rescaling keeping a strict margin. For the interpolated displacement each neighboring derivative loses at most $\eta/8$ from varying the parameter, and at most another $\eta/8$ from the displacement or retraction. Consequently a failed final test forces loss at least $a_0\eta/4$. This uses the original ambient derivative on the displaced argument along the path, and its value on the projected map for the final test. B 833–849 controls both.

4. **Induction.** In the notation of B 1456–1581 a permissible boundary step is
$$
 0<h_*\le
 \min\left\{1,\ \frac{(T+c)^{-\beta}\min(m/2,a_0\eta/4)}{2C_5},
                 \ \frac{\pi(T+c)^{-\beta}}{4C_4}\right\},
$$
where $C_4,C_5\ge1$ are the uniform quadratic and linear constants for the weighted increment in B:forward. The sole successor predicate is existence of a polynomial path, tube, degree and strict barrier certificates. PS 2887–2916 and B 647–668, 742–764 give the suspension convention and approximation at parameter corners. At a jump the entire degree-one contraction is used at the unchanged exponent. A separate fine approximation for every successor is harmless because no such error governs $h_*$. The finite case decisions for choosing fields are used in proving progress, never appended as universal requirements on the next witness. Thus $\Sigma^0_1$ induction relative to the supplied table reaches the impossible final inequality. B already implements this argument. No revision of B:horizon is required.

## Entropy, collars and the stop bound

**Smooth evolution.** PS 3614–3649 is replaced in B 1609–1736 by the finite argument B:average, lines 152–283 of the accompanying proof. The sign convention and scalar evolution are those in PS 1019–1043, 1073–1086. The proof uses the pointwise assigned density velocity only to evaluate a first derivative. Under $d\mu=e^{-f}dV_g$ the integration identity $\int\Delta w\,d\mu=\int\langle dw,df\rangle\,d\mu$ makes the integrated Bochner formula give
$$
 \int\langle df,d(-2\Delta f+|df|^2)\rangle\,d\mu
     =2\int(|\nabla^2 f|^2+\operatorname{Ric}(\nabla f,\nabla f))\,d\mu .
$$
The contracted Bianchi identity supplies the cross term after one integration by parts. The trace integral of $\operatorname{Ric}+\nabla^2f$ is $I$ since $\int\Delta f\,d\mu=\int|df|^2d\mu$. Consequently the completed square in PS 3643–3646 holds also for the nonunit densities at intermediate steps. Positivity of the averaging weights and a paired **dual** jet estimate give bounds independent of the mesh. The first input derivative order in the consistency error is four. The coefficient bounds can use higher fixed metric jets on the buffered boxes. The scalar mass error and the unwanted entropy increment cost at most $C(b-a)\sqrt{s}$ over a slab, with $s=(b-a)/N$. For error tolerance $\varepsilon$ take $s$ below the numerical positivity and buffer bounds and $C(b-a)\sqrt{s}<\varepsilon$. The constant may depend on the terminal positive density and the requested scale. It never appears in the resulting lower bound or in the surgery parameters. No simultaneous choice of a mesh for every terminal test is used.

**Density and charts.** B 1591–1607 and 1875–1887 take the homogeneous inequalities over a dense family. For an upper scale represented by a real, it suffices to test rational scales strictly below it, passing to equality by continuity. This gives $\Pi^0_1$ tests even when order comparison with the endpoint is undecided. In B 1740–1819 a certified finite system of supported patches with margin is used. The comparisons of a finite list of radii and distances need only finitely many strict numerical decisions. At one point of overlap of the fivefold balls the scalar bounds make all selected radii comparable within a factor $A_0$. Relative to a largest radius $l$ the centers lie within $10l$ and the disjoint balls within $11l$. The given $100l$ chart therefore suffices for packing. Each ball contains a coordinate ball of radius at least $l/(2A_0^2)$, by the lower radius bound and a first exit test in the same chart. The Euclidean packing ratio is independent of the number of pieces. The weighted logarithm limit in B 1812–1814 also follows from $x\log(1+d/x^2)\le2\sqrt d$ at $x=v^2>0$, with extension at zero.

**Cut.** In B 1821–1832 and 1857–1873, conditional on the chart and taper estimates PS 3651–3661 and 3700–3756, the mass normalization is exact. If $\int u^2=1$ and $m=\int u^2\sin^2\theta$, the sum of the two lower bounds on the split tests is
$$
 -L(1-m)-C m+H(m)+\tfrac{\tau}{2}\int R u^2\sin^2\theta,
 \qquad H(a)=-a\log a-(1-a)\log(1-a).
$$
The old test copies by zero since $\cos\theta$ vanishes on a cap neighborhood. Subtract the gradient and mixing costs in PS 3763–3779. Concavity gives $\int u^2 H(\sin^2\theta)\le H(m)$, including $m=0,1$ by continuity. The result is at least $-L-C_M\tau h^8$ for $L\ge C$. Scaling gives the homogeneous test in B:average. No multiplicity factor per cap appears. This checks use of the taper, conditional on constructing its supported chart data.

**Spacing.** The constants in PS 6653–6675 can be made numerical. In the notation of PS 4618–4637 let $L_{\rm pin}$ denote the sectional barrier parameter. For $R\ge16L_{\rm pin}$ the negative of the smallest sectional eigenvalue is at most $R$, since for $\nu\ge16L_{\rm pin}$ one has $\log(\nu/L_{\rm pin})>2$. The three sectional eigenvalues sum to $R/2$, so each belongs to $[-R,5R/2]$. The complementary Ricci eigenvalues $R/2-K_i$ therefore have absolute value at most $2R$, and $|\operatorname{Ric}|\le4R$. Take $Q=Dh^{-2}>16L_{\rm pin}$ with $D$ the surgery restart parameter, distinct from $D_0$ above. For elapsed $v<1/(64Q)$ compare to
$$
 y_\delta(v)=\frac{Q+\delta}{1-(32+\delta)(Q+\delta)v}.
$$
For a sufficiently small positive rational $\delta$ its denominator stays positive and $y_\delta(v)<2Q$. At a contact with this upper barrier the scalar reaction is at most $32y_\delta^2<y_\delta'$. The strict compact comparison B 53–91 therefore rules out a stop at $2Q$ or higher by this time. This gives spacing $h^2/(64D)$ on each qualifying slab, also from initial time. At most $1+64DT h^{-2}$ transitions need be budgeted. It suffices to impose
$$
 h\le1,\qquad C_M(1+T)(1+64DT)h^6\le1 .
$$
Here $M,D$ have already been fixed before $h$ is made small.

**Noncollapse.** PS 3782–3815 needs one lower entropy bound at all $0<\tau\le1+T-t$, with $L=\max(C,L_0)+1$ independent of $h,D,M$. Smooth transfer uses $\tau+b-a\le1+T-a$ and the cut estimate uses the preceding loss budget. At $s\le1$ every test at $r^2\le s^2$ is allowed. B:softrec, lines 285–342 of the accompanying proof, handles this interface with the smooth distance approximations justified by PS 1186–1204. The alternative $V(r/4)<V(r)/128$ gives $v(r)>2v(r/4)$ exactly. Reversing the closed inequality along one supplied finite scale grid avoids the first successful real comparison in PS 3805. The integral lower bound is supported strictly inside the ball and implies the three-dimensional use of [A:kappa](../A.tex), lines 327–338. In B 1889–1919 and 1931–1946 the compact weighted curvature maximum uses a cutoff equal to one through $s$ and vanishing from $u>s$ onwards. The test implies the curvature hypothesis on the smaller ball. Conversely $s<u<r$ leaves strict slack $1-s^2/r^2$ at a ball satisfying the weak bound at $r$. The soft integral passes by continuity to a dense center and time on the same piece and back to $r$. This order supplies $\kappa$ before the small collar and restart scales in PS 6603–6627.

## Verdict and limits

No uniformity gap remains in B 1279–1581 or in the smooth propagation and soft-volume applications in B 1583–1919, 1931–1947 given its stationary estimates, named compact data and finite sweepout and degree interfaces. The quantitative obstruction above explains why the signed clipped integral is essential to this time-step proof. B:forward gives the explicit common step. B:average and B:softrec are now incorporated in B as B:propagate and the volume argument of B:entropy. The accompanying proof preserves the derivation separately and should not be inserted a second time. No further manuscript edit is needed for these applications.

The claims are local to these applications. In particular they do not verify all stationary regularity estimates, the construction of the doubled caps or their initial uniform atlas in B 1921–1929, the evolution and geometric cut constructions, or the arithmetic existence of a history of the required length. The latter requires separate positive records for progress, in place of induction on program totality and absence of a PL identification at PS 6089–6106 and 6678–6693. These arguments neither decide $P_3$ on their own nor supply a general proof of conservation for the surrounding weak theory.
