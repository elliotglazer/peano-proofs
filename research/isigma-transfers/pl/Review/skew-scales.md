# A finite scale test for the moving exponent and entropy on three-dimensional histories

## S1. Claim and versions

On a supplied compact history the variable-exponent sweep estimate in [B](../B.tex) can be used with one pair $(J,\eta)$ and one time mesh bound, even when the number of smooth pieces is nonstandard. The entropy and soft-volume implications have universal numerical tests on that same history. The volume constant can be fixed before the canonical-neighborhood parameters, with a separate constant uniform over the closed doubles. These assertions use $\mathcal T=\mathsf{WKL}_0+\mathsf B\Sigma^0_2$ with set parameters. The distinction between a universal assertion on an existing table and a positive extension certificate is essential here.

Working texts used in this check have the following SHA-256 digests. The line numbers for B refer to the version with `B:entropy` through line 1947.

| Text | SHA-256 |
| --- | --- |
| [B](../B.tex), compact records, sweep, entropy and soft volume | `a466acb5bf154302bc2eaabf9c818f6eacf81525b7a3cb9b2154990f1b8e7c98` |
| [B notes](../B-notes.md), especially lines 5–13 and 33–58 | `19bc1a577bd3af29042429dd3606def03c3697eab8b1575ae84b26a7dbbc5b22` |
| [A](../A.tex), upper tests and pointed geometry, lines 1–29, 160–208, 297–405, 510–537 | `c850ad1f4906825803c1458abb7a2920e88f4529835bfa722038e41305e98283` |
| [A notes](../A-notes.md), lines 32–40 | `3ac3dbe5854910b5affd2826b5be13fdb0fac435ec236a56d01d5f25663e4b76` |
| [Finite forward step, averages and soft recurrence](extinction.tex) | `5783d45cb02573f1eb047a2ef01f977c8b8bf111652dba61e3675ccfd53ee0a8` |
| [Initial study](../FEASIBILITY.md), lines 50–74 | `8edf670dd07d1822854915ea74524ced5b245cb5a7787e9fe999b8c569295c5e` |
| [PS, v1.29.0][ps], §§7, 11–13, 16 and 19–23 | `0f1edee9489e4cbb4ab3deb35902567e793f4118b4d8db639c57415195ce1090` |

[ps]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.29.0/pl-spheres.tex

The principal local results are the explicit schedule for the closed tree in S3 and the rational two-radius test in S5. The latter has been incorporated at B 1931–1946. S6 gives the scale choices for use with the geometric constructions.

I rechecked B at `f66636191d7cf2599dd8dcd4ac3ef046699ed2864af0fb4472c6acf788f0f33a`. The planar, stress and moving-exponent passages agree. The entropy argument through line 1947 still uses the same distance test, now citing Lemma `A:polar`. The new lines 1949–2026 retain the stronger restriction $Dh^{-2}>16L_{\rm pin}$ and give the same stop count as S6 by strictly perturbing the initial value and reaction constant.

## S2. The planar endpoint and stress

B 851–936 replaces the distribution-function argument in PS 3180–3236. I checked the endpoint because it needs a bound independent of $p-1$. For any of the Hessian components or the complex multiplier $U$, the logarithmic potential gives the $L^2$ bound by two integrations by parts. Off the support the kernel has gradient $O(|z|^{-3})$. With finite dyadic step input $f$, split at height $s$ and apply the maximal-square replacement to the high part. The average on a selected square has modulus at most $4s$ by its parent, and the squared norm of all replacements is at most $4s$ times the high $L^1$ mass. Outside the triples, cancellation gives the cost
$$
 C\int_\ell^\infty \ell r^{-3}r\,dr=C
$$
per unit mass of the mean-zero remainder. All square selections use a bounded list of comparisons. For the output use only the continuous ramp $J_s(z)=\min(1,(|z|/s-4)_+)$. The two square bounds, the area of triples and the preceding integral give on each fixed output box
$$
 \int J_s(Uf)\le C s^{-2}\int_{|f|\le s}|f|^2+
                       C s^{-1}\int_{|f|>s}|f|.
$$

At one input magnitude $x$, summing after multiplication by $s$ for $s=1,2,\ldots,2^n$ in powers of two costs at most
$$
 Cx^2/\max(1,x)+Cx(1+\log^+ x)\le C' x\log(2+x).
$$
For any output $y\ge10$ with $y\le5\cdot2^n$, some such $s$ satisfies $y/10<s\le y/5$ and then $J_s(y)=1$. The remaining small outputs cost a fixed constant on the unit disk. At a fixed truncation the left side is continuous in the $L^2$ input on the output disk. Pass from step functions to bounded smooth compact data **after summing the right side into the continuous cost**. Now a bound for the smooth output on the disk permits one finite $n$. Finally use bounded $L^1\cap L^2$ approximants for the actual data. The cost is Lipschitz on any fixed bounded range. This ordering avoids measuring superlevel sets of a named $L^2$ function or taking an increasing supremum. The analogous sums with $s^{4/3}$ are geometric on each side of $s=x$ and cost $O(x^{4/3})$, consistent with the separate regularity proof.

In B 1242–1277 and PS 3444–3478 let $S=a(M-eI)$ and $f=((1+e)^p-1)/p-ae$. Stationarity and symmetry of the Hessian give $\operatorname{div}(aM)=a\,de$, so $\operatorname{div}S=df$ and $f'=-ea'$. Integration gives $|f|\le(p-1)ae$. In covariant conformal components, the two real equations for $S_{11},S_{12}$ combine to $\partial_{\bar z}(S_{11}-iS_{12})=\lambda^2\partial_z f$. Moving the derivative onto the input $\lambda^2 f$ leaves the Cauchy potential of $(\partial_z\lambda^2)f$ with a minus sign. A cutoff at radius $N$ produces errors on the unit disk bounded by a map-dependent constant times $N^{-4}$ from area $O(N^2)$, kernel $O(N^{-1})$, cutoff derivative $O(N^{-1})$ and decay $O(N^{-4})$. The Cauchy potential term costs at most $C\int\lambda^2|f|$ by local integrability of $1/|z|$. Apply the endpoint estimate to $\lambda^2 f/(p-1)$, bounded in absolute value by $\lambda^2(1+e)^p$. Its logarithmic factor is at most $C+p\log(1+e)$. For $e\le1$ use the round area and for $e>1$ absorb the constant into the logarithm. Consequently the bound for $\int |S|$ on the two disks is $C(p-1)(1+\partial_p E_p)$ with absolute $C$. Bounds on $\sup e$ from the regularity lemma enter only the approximations at one stationary map.

## S3. A schedule for the full moving exponent

The initial degree-one sweepout gives a maximum at exponent $11/10$. Use this, the scalar lower barrier parameter $c$ and B 1456–1467 to choose $D_0,T$ before the history. On a supplied history bound sectional curvature by $H$ on all pieces using the one table of compact controls. In principal axes $|b|$ in the squared lengths $e\pm b$ is bounded by $|M-eI|$. The identity $\operatorname{Ric}_1+\operatorname{Ric}_2=R/2+K$ on the image plane and $e-J_{\rm area}^2/e=b^2/e$ give the stated trace error $CH|M-eI|$, also at rank one by completing the plane. With the curvature lower estimate in B 1133–1240 this yields at a positive-energy stationary map
$$
 \frac{dE}{dt}\le -4\pi p+\frac{3pE}{4(t+c)}
  +C_1 H(p-1)(1+\partial_p E_p)-A(p-1)\partial_p E_p .
$$
Choose $A\ge C_1H$ and $0<\alpha<\min(\varepsilon_*,1/10,1/A)$. The residual error is at most one. Thus the full slope is at most $-2\pi+\beta E/(t+c)$ for $\beta=9/10$. With $p(t)=1+\alpha e^{-At}$, a common positive rational margin for $p-1$ is $\alpha 3^{-1-\lceil AT\rceil}$. It gives a common Morrey exponent $\gamma>0$ and a lower bound $m$ on sweepout maxima by the tube contraction in B 1479–1488. Both can depend on the entire history.

For B 1337–1454 the following schedule makes explicit what is chosen at finite depth. At fixed $t$ test the two residuals on $u-v$, using polynomial density. The difference of projected gradient fields from $du-dv$ is bounded by $C\|u-v\|_\infty(|du|+|dv|)$. Freezing the ambient positive metric costs $C(1+|dv|)^{q-1}|u-v|$ before pairing, $q=2p$. The Hessian on the gradient segment dominates $c|\xi-\xi'|^q$ in the monotonicity pairing. Indeed, on at least half the segment the projection on the difference direction has magnitude at least $|\xi-\xi'|/4$. These errors integrate to give `B:rotation`. Rotating the source preserves the field norms. Averaging with a smooth quaternion kernel then gives $W^{1,q}$ error at most $C_*(\eta+\rho^\gamma)^{1/q}$ after projection for small errors. Derivatives through order two of the average are bounded by differentiating the translated kernel, whose unnormalized mass is bounded below by $c\rho^3$. This uses short rotations only.

Enlarge $C_*\ge1$ for all pieces and for the energy and derivative estimates of B 833–849. For a clip $j\le i$ the scalar function $\min(j,\lambda e^{p\lambda})$, $\lambda=\log(1+e)$, is $8(1+i)^2$-Lipschitz in the two variables. For $\lambda>1$ below the clip use $\lambda^2e^{p\lambda}\le i\lambda\le i^2$ and $(1+p\lambda)e^{p\lambda}\le(1+p)i$. The $L^1$ variation of $e$ is bounded by $C_*$ times the $W^{1,q}$ displacement on the slightly enlarged energy range. Let $F_i\ge1$ bound the first $i$ polynomial test-field norms in all ambient dimensions on the finite piece list, using their coefficient sums and degrees. Choose
$$
 d_i\le\frac{2^{-i-6}}{C_* F_i(1+i)^2},\quad
 z_i=\frac{d_i}{8C_*},\quad
 k\ge 1/\gamma,\quad \rho_i=z_i^{3k},\quad
 \eta_i=\min(z_i^3,2^{-i-4}/F_i).
$$
Here $k$ is integral, $C_*$ may include the factor $\beta/c$ and the common tube margins, and all bounds can be rounded outward to rationals. Since $q\le3$, this gives an averaging error at most $d_i/4$. The remaining tolerance suffices for the finite Bernstein mesh, rational rounding and projection. Test the raw polynomial tube distances with the fixed margin of B 1401–1405. The index $i$ and the supplied compact controls determine all choices before any bad example is used.

At depth $n$ use just one bad example at clip $n$ with residual below $\min_{i\le n}\eta_i$. Since $L_j$ decreases with $j$, failure at $n$ implies failure at all earlier clips. Its approximants give successive distances at most $d_i+d_{i+1}\le2^{-i}$ in its own exponent and the closed conditions B 1415–1424. For fixed smooth candidates these tests are continuous in time with moduli. Near zero, $x^q|\log x|$ and $x^{1/q}|\log x|$ are bounded uniformly for $2\le q\le3$, so even zero norms cause no problem. The single compact tree uses a finite choice of piece, a nested time interval and the bounded list indices. Every finite prefix is satisfiable without a sequence of bad maps. The path supplies a fast name at one time in the full exponent there. The limit is stationary, with energy at least $m/2$. Its continuous gradient bounds the entropy integrand, so one integer clip gives the full slope, contradicting the gap $\pi/2$. This avoids any conclusion about uniform logarithmic integrability from strong Sobolev convergence.

B 1491–1581 uses the slope in the correct direction. The exponent increment is negative, so the convex tangent at the later exponent gives an upper bound even after clipping. At fixed map $|\dot e|+|\ddot e|\le C e$, giving a uniform second-order error for the metric part, and $|\partial_t\log(1+e)|\le C$. The common forward step can use $d=\min(m/2,a_0\eta/4)$ and $w_*=(T+c)^{-\beta}$ as in [the finite successor](extinction.tex), lines 118–150. If $C_4,C_5\ge1$ bound the quadratic and crude linear errors in the weighted estimates, take $b_*\le\min(1,w_*d/(2C_5),\pi w_* /(4C_4))$. A subdivision for descent fields can depend on the incoming path. The time grid does not. Every grid assertion asks only for a polynomial with strict barrier, tube and degree certificates. This is existential induction on the given history, independent of polynomial degree growth.

## S4. Entropy needs only one test at a time

The scale $\sigma$ of B 1583–1607 is unrelated to $p(t)-1$. At a given event $t$ after $j$ cuts impose
$$
 \mathcal E_{\sigma,g(t)}(v)+L_j m+m\log m\ge0,\qquad
 m=\int v^2\,dV,\qquad 0<\sigma<1+T-t
$$
for rational scales and sums of chart polynomials times the fixed partition of unity. Failure has a numerical witness, including a strict deficit and scale comparison. The expression is continuous at zero mass by $|x\log x|\le2\sqrt x$ for $0<x\le1$. Approximation in $C^1$ and approaching the endpoint from within give the desired bound for any one smooth test and allowed scale. Keeping the mass correction avoids a test conditioned on equality of a real norm to one.

I checked B 1611–1736 against PS 3616–3649 and the finite replacement [here](extinction.tex), lines 152–283. At one density the assigned velocity $-\Delta\rho+R\rho$ cancels the variation of mass. With $f=-\log\rho$ and $d\mu=\rho\,dV$, integration gives $\int\Delta f\,d\mu=\int|\nabla f|^2d\mu$. Thus differentiating $\sigma I+\int f\,d\mu-\frac32 m\log\sigma$ at $\dot\sigma=-1$ gives
$$
 2\sigma\int|\operatorname{Ric}+\nabla^2 f|^2\,d\mu-2I+\frac{3m}{2\sigma}
   =2\sigma\int|\operatorname{Ric}+\nabla^2 f-g/(2\sigma)|^2\,d\mu.
$$
The backward increment of the averaged density has the opposite velocity, as required. Its factor $1-sR$ corrects the volume variation. The paired maps with $u^2=2ks$ have second derivative term $\nabla^2\rho(X_i,X_i)$, so averaging gives precisely $s\Delta\rho$. The $C^1$ Taylor error costs $C s^{3/2}\|\rho\|_{C^4}$.

The potentially unstable operation is composition over $N=(b-a)/s$ steps. In the fixed jet metric, apply a single dual unit vector to the paired pullbacks. The mean of the two squared dual lengths is $1+O(u^2)$ because their first variations cancel at zero. Cauchy bounds the mean of their lengths by $1+O(s)$, with constants allowed to depend on $k$ and the metric table. The input jets need no closeness at the two arguments. Multiplication by $1-sR$ also costs $1+O(s)$ on jets. Hence the bounds over the whole list are exponential in the duration and independent of $N$. The same applies to a positive lower bound for the density, since $1-s\sup|R|\ge e^{-2s\sup|R|}$ for $s\sup|R|\le1/2$. The mass error and backward entropy increase are $O((b-a)\sqrt s)$. For the one prescribed test and one tolerance, first add a small positive constant to its square and normalize, then fix $N$. The fourth-order constants may depend on that density and on the scale. B 95–121 and 222–241 allow the finite list of smooth compositions with the original table. This argument never has to adjoin a solution of a backwards equation to the history or take a limit of such solutions.

For the cap estimate B 1740–1819, take the cover of the controlled support as data. On the finite subcover of radius $\ell=b_0 R^{-1/2}$ balls, comparisons of distances and radii suffice to choose disjoint balls greedily. Triples cover and at a common point of fivefold balls the largest and smallest radii are comparable by the two scalar estimates. Inside the chart of the largest one their disjoint centers are packed in a fixed multiple of its radius with separation bounded below by a fixed fraction of it. Thus the local Sobolev estimates summed over the cover have a constant independent of the number of charts. For unit mass Jensen gives the upper bound $\frac32\log(\sigma\|v\|_6^2)$ on the logarithmic integral. The tangent line estimate $\tfrac32\log(C_0 z)\le z/2+C$ applied to $z=\sigma\int(|\nabla v|^2+Rv^2)$ leaves the required positive $\frac\sigma2\int Rv^2$.

At a cut set $w=u\cos\theta$, $v=u\sin\theta$ and now $m=\int v^2$ for a unit test $u$. The binary entropy term in the sum of the split functionals is at most $-m\log m-(1-m)\log(1-m)$ by concavity, including the two pure cases where one test vanishes. This cancels the mass corrections. The gradient cost is at most $\frac\sigma2\int Rv^2+C_M\sigma h^8$ by `B:taper`. Thus B 1857–1887 propagates the universal test with
$$
 L_j=L_{\rm base}+j C_M(1+T)h^8 .
$$
The earlier scale at time $a$ for a test at $b$ is $\sigma+b-a\le1+T-a$. Induction along the existing list has a $\Pi^0_1$ formula, and arbitrary intermediate times are handled on one shortened piece. No simultaneous list of test functions attached to different events is required.

## S5. Soft volume as a universal numerical assertion

Write $V(x,s)=\int\psi(d(x,y)/s)^2\,dV(y)$ as in B 1845–1849. On a compact presentation one can compute polygonal distances as in PS 1186–1204 using buffered chart segments, a common net and finite shortest paths, with metric oscillation at relative error $\varepsilon$ and endpoint errors $O(\varepsilon\rho)$ on $O(1+L/\rho)$ pieces of a bounded path. In particular one can name both $V$ and maxima of continuous functions of distance. For a given center put $v(r)=V(x,r)/r^3$. The cutoff of B 1890–1906 has mass $M$ between $V(x,r/4)$ and $V(x,r)$. When $V(x,r/4)\ge V(x,r)/128$ the gradient cost is at most $512C^2$, and the curvature cost at most nine. Relative to the probability density $\psi(d/r)^2/V(x,r)$, the cutoff density $a=\chi^2/M$ satisfies $\int a\log(a V(x,r))\ge0$ by the tangent inequality, since $\psi=1$ wherever $\chi\ne0$. Consequently $v(r)\ge e^{-L-9-512C^2}$. Otherwise $v(r)>2v(r/4)$. The coordinate cube in B 1913–1916 supplies the starting ratio $1/512$ at one sufficiently small radius. Reverse induction on the closed bound $v(s/4^j)\ge\kappa$ is sufficient. There is no need to name a first scale of favorable volume doubling.

The implication with a weak curvature antecedent alone is inconvenient for an upper diagram, since its failure combines a weak and a strict test. For rational $0<s<u\le1$ set $\gamma(d)=\min(1,\max(0,(u-d)/(u-s)))$. Require at dense centers and times
$$
 s^2\max_y \gamma(d(x,y))|\operatorname{Rm}(y)|<1
                \ \Longrightarrow\ V(x,s)\ge\kappa s^3 .
$$
Failure has two strict certificates and the antecedent suffices for the bound on $B(x,s)$. Conversely, if curvature on $B(x,r)$ is at most $r^{-2}$, then $s<u<r$ gives an upper bound $s^2/r^2<1$ on the tested maximum including its prefactor. Approximate the center and time on the given piece, then let $s$ tend up to $r$. This proves the original implication including radius one and either side of a jump. This is the numerical form used at B 1931–1946 and suitable for A 323–338.

For the doubles of PS 5564–5574 the initial atlas consists of the fixed end patches and translates of unit cylinder patches with bounded overlap, with smaller buffers if needed at $N=1$. The cylinder has $R=1$, and the cap has a uniform positive lower bound by $R=4a+2b$, $a\ge0$, $b>0$ including the round pole in PS 5429–5463. The initial Sobolev constant in S4 therefore works independently of $N$. There are no cuts. The same entropy and volume constants work on each actual smooth slab through time two, since the required initial scales are at most three. The proof takes a double and its achieved slab as inputs. It requires no family of existence times or flows indexed by $N$.

Under dilation $\tilde g=Q g$, $V_{\tilde g}(x,r)=Q^{3/2}V_g(x,r/\sqrt Q)$ and $|\operatorname{Rm}|_{\tilde g}=Q^{-1}|\operatorname{Rm}|_g$. Thus the same $\kappa$ works through radius $\sqrt Q$. For passage to a pointed limit first use $s<u<r$ and the strict curvature margin. Include a buffer containing the full upper support of the cutoff and the paths to it. This is essential since integrating just over part of the upper ball would lose a lower bound. A 372–405 and 510–537 give the distance comparison and coverage by larger buffered balls. On fixed cap coordinates under a common curvature bound the same containment follows from the positive lower metric comparison with the initial slice. Pass the soft integral on those compact patches, then take $s$ up to $r$. The ordinary volume lower bound follows by $\psi^2\le1$ and the support restriction. This justifies the noncollapse input to the double argument of [A notes](../A-notes.md), including its use on running-maximum dilations.

## S6. Order of the scales and overlap certificates

For the transition hypotheses of PS 3698–3756 and 5989–6041 there is a single formula on the retained union of the annuli,
$$
 \theta=\tfrac{\pi}2\chi(R/M)\zeta(h^2 R).
$$
Take $\chi$ zero through $5/4$, one from $2$ on, and $\zeta(s)=s^2$ near zero, one from $2/3$ on, with $s|\zeta'|\le C\zeta$ for $s>0$. On overlaps the same old scalar is used. Store buffered boxes marked zero, formula or $\pi/2$. Require $R/M<5/4$ on formula and zero overlaps, $h^2R>2/3$ on formula and $\pi/2$ overlaps, and disjointness of the two constant types. The collar inequalities at $1$ and $3/4$ give room to choose these boxes. At additional boundaries from other cuts use their own constant inner collars. The nonzero boxes must have the controlled chart cover. This is an open finite certificate of exact gluing without classifying the support of an arbitrary function.

On $R\ge2M$ one has $|\nabla\theta|\le C\delta_*\sqrt R\,\theta$ by the annulus gradient hypothesis. Use $\sin\theta\ge2\theta/\pi$. On $R\le2M$ choose $2Mh^2$ in the quadratic region of $\zeta$ and differentiate directly to get $|\nabla\theta|\le C M^{5/2}h^4$ for $\delta_*\le1$. Thus one absolute choice of $\delta_*$ and $C_M=O(1+M^5)$ gives `B:taper` independently of any overlap count. The one-cut geometry supplying the collars remains a separate input.

Finally fix the initial scalar constants and $T$ as in S3, the absolute chart controls and $\delta_*$. Use $L_{\rm base}+1$ for a rational $\kappa$ by S5. Only now choose the canonical tolerances, $r,\delta,m$, crossing parameters $D,h_0$, and $M=2h_0^{-2}$ in the order of PS 6599–6626. For the pinching bound of PS 4618–4637 write $L_{\rm pin}$ for its sectional constant. When $R\ge9L_{\rm pin}$, $\nu>R$ would give $\nu(\log(\nu/L_{\rm pin})-1)>R$. Thus the sectional eigenvalues lie in $[-R,5R/2]$, and the Ricci eigenvalues $R/2-k_i$ lie in $[-2R,3R/2]$. In particular $|\operatorname{Ric}|\le4R$. Take $P=Dh^{-2}>9L_{\rm pin}$. Above $P$ the scalar reaction is at most $32R^2$. Starting at maximum at most $P$, comparison with $P/(1-32Pt)$ prevents a stop above $2P$ before time $1/(64P)$. One can first use a slightly larger initial value and reaction coefficient for strict contact, then decrease both. Hence $B_0=64DT$ suffices for the bound $1+B_0 h^{-2}$. It is fixed before $h$. For $h<1$ it suffices to impose $C_M(1+T)(1+B_0)h^6\le1$ together with the earlier geometric smallness tests. The scalar and entropy bounds on a prefix therefore precede the canonical test at its last event. The history-dependent constants of S3 never feed back into these choices.

**Scope.** No additional analytic collection principle or amendment to the checked B estimates is required. The argument assumes the compact record evaluator, the stationary regularity and curvature lemma, and the indicated geometric certificates. It does not establish existence of the cut histories, the full pointed-limit theorem or the final PL conversion. Those are separate obligations of the dimension-three transfer.
