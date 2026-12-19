# A finite obstruction to a radial Hessian at a positive Ricci-flow scalar

## Claim and scope

For the dimension-three branch of [the project](../PROJECT.md) work in
\(\mathcal T=\mathsf{WKL}_0+\mathsf B\Sigma^0_2\), on the supplied smooth
names and compact buffers of [A](../A.tex), lines 272–331. The same local
calculation applies in dimension two. The manuscript insertion
[rigidity.tex](rigidity.tex), included at A line 719, proves the two lemmas
A:anchored and A:radialtest. They replace the passage to a smooth patch and
a limiting radial potential in the finite positive case of
[PS §15](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.29.0/pl-spheres.tex#L4250-L4302) and the last contradiction of
[PS §18](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.29.0/pl-spheres.tex#L5216-L5251). Below I give the accompanying finite choices in
§18, extending [A-notes](../A-notes.md), lines 32–34, and an alternative
flux proof of both comparison estimates on the annular side.

The earlier [LS-12](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/low-second/limits.md#L15-L27) and [LS-14–15](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/low-second/models.md#L5-L29)
arguments concern the original stronger setting. The difficulty here is
logical. Even smooth constant functions with values
\(\sum_{i<j}2\cdot4^{-f(i)-1}\) for an injection \(f\) have the property
that a named uniform subsequential limit computes the range of \(f\), by
the gaps between possible digits. See [Feasibility](../FEASIBILITY.md),
line 50. This checks the obstacle for a **general** compactness theorem.
It gives no counterexample to either geometric conclusion. The argument
here never asks for a subsequence, a name for the first zero of a limit,
or simultaneous choices of minimizing radii at every point.

## Proof checks and finite data

Fix positive rational data for radius, prehistory, curvature bound,
lower terminal ball ratio, lower terminal scalar and Lipschitz bound.
[PS §7](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.29.0/pl-spheres.tex#L1308-L1540) and [evolution](evolution.tex), A:polar,
give a smaller normal box with controlled ellipticity. First decrease
the radius until the rescaled curvature bound is at most one, retaining
a lower ratio by relative comparison. [PS §8](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.29.0/pl-spheres.tex#L1549-L1636),
[PS §9](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.29.0/pl-spheres.tex#L1784-L1868) and A:shi at evolution lines 680–694 supply
fixed-order bounds there. Four covariant spatial derivatives of curvature
suffice for two time derivatives of the Ricci tensor on the final half
interval. The time-zero metric needs just three coordinate derivatives.
Shrink the box by the scalar gradient bound so \(R\ge\sigma/2\).
These operations use no uniform information about the rest of a history.

Write \(X=\nabla u_\lambda\) for ordinary coordinate mollification of
the Lipschitz function at time zero, \(D=\nabla X-I\) and \(S=\mathrm{Ric}(0)\).
Testing the coordinate distribution \(g-\nabla^2u\) against translates
of \(\lambda^2\theta(\cdot/\lambda)/B\) controls
\(\|D\|_\infty\le C(\lambda+\delta\lambda^{-m-2})=\eta\) when the listed
pairings have magnitude at most \(\delta\). The second derivative on
the normalized kernel accounts for the extra two powers. For the connection
term subtract the constant \(u(x)\) before moving one derivative onto
the coefficient difference and kernel. This gives \(O(\lambda)\) for
that commutator using only Lipschitz control. A rational mesh of size
\(c\lambda\delta\) suffices for the centers because the translated tests
have \(C^2\) variation \(O(|x-y|/\lambda)\). Thus all weak inequalities
needed at this step are a finite list of absolute integral bounds, each
universal over the accuracies of quadrature with supplied moduli.
No weak topology on an unbounded space of tests is being coded.

The key cancellation is \(S(X,\cdot)=\mathrm{div}\,D-d\,\mathrm{tr}D\).
With a compactly supported smooth probability bump \(\phi\) in the
inner box this gives both
\[
 \int\phi S(X,X)=O(\eta),\qquad
 \int\phi(\Delta S)(X,X)=2\int\phi R+O(\eta).
\]
For the second equality the two integrations in the insertion leave
\(\int\Delta\phi\, S(X,X)+4\int S(\nabla\phi,X)\) besides the trace.
Both terms are controlled by the first-order identity. This avoids
differentiating a small error pointwise. For
\(F(t)=\int\phi\,\mathrm{Ric}(t)(X+tS^\sharp X,X+tS^\sharp X)\,dV_0\)
the fixed volume and linear motion at zero give exactly the sign of
the [moving-frame reaction](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.29.0/pl-spheres.tex#L1073-L1119). Both contracted forms
are bounded and bounded below by \(-C\delta g\), so the reaction is
at least \(-C\delta\). Thus \(F'(0)\ge\sigma-C(\delta+\eta)\) while
\(F(-h)\ge-C\delta\) and \(|F''|\le C\). Taylor on the preceding interval
contradicts these estimates by choosing \(h\), then \(\lambda\), then
\(\delta\) with rational slack as in A:anchored. This uses the past
sectional bound. No assumption about the size of \(\nabla u\) from below
or its direction is needed.

For \(s\) distance and \(u=s^2/2\) on an annulus, [PS](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.29.0/pl-spheres.tex#L1351-L1398)
gives upper supports with differential of length \(s\) and Hessian at
most \((1+e)g\), with \(e=0\) for nonnegative sectional curvature and
\(e=s^2\) for sectional curvature at least \(-1\) along the minimizing
segments. Indeed \((1+s^2)\sinh s-s\cosh s\) starts at zero and has
nonnegative derivative. The length variations have bounded third
derivatives near contact on compact subannuli by the compact segment
data. A:radialtest uses symmetric coordinate shifts with the same
quadratic connection correction at both ends. The linear term left
after cancellation is bounded independently of the support chosen.
Similarly the two one-sided difference quotients trap both a support
differential and the smoothed derivative up to \(O(t+\lambda/t)\).
Their integrated gap is \(O(t+\lambda/t)\) by endpoint strips on each
coordinate line. Taking \(t=\sqrt\lambda\) controls the squared-gradient
error in integral norm, without selecting a field of differentials.
This proves the trace test
\[
 D_\beta=\int[m(1+e)\beta(s)+s\beta'(s)]\,dV\ge0
\]
and the local control of the finite pairings by
\(C_Q(c^{-1}D_\beta+\sup_Q|e|)\) when \(\beta\ge c>0\) near the box.
Smoothing errors here may depend on the particular annulus. They are
made arbitrarily small on that one input before applying the uniform
lower bound on the box.

## The finite positive case in §15

[A](../A.tex), lines 1012–1044, applies the test after the bound on
\(r^2R\) has been obtained. Put \(\ell=r(x)\), rescale the metric by
\(\ell^{-2}\) and set \(s=r/\ell\). A positive lower bound on
\(\ell^2 R(x)\) supplies \(\sigma\). The terminal annular scalar bound
on \(1/2<s<2\) persists on the fixed product through a preceding unit
of rescaled time by trace monotonicity. Nonnegative sectional curvature
controls the full curvature. The terminal ball of radius \(1/16\) at
\(x\) has positive lower ratio by comparison, even if only the ratio at
the origin was given, since \(B(x,2)\supset B(o,1)\). The Lipschitz
bound two holds for \(s^2/2\) there. Take \(\beta\) supported in
\((1/2,2)\), equal to one on \([3/4,5/4]\). The two lemmas give
\(D_\beta\ge d_0>0\) uniformly. Write \(G=m\beta+s\beta'\).
Summing against radial volumes by parts, the constant-ratio contribution
is zero because \(s^{m-1}G=(s^m\beta)'\). Consequently
\[
 d_0\le 2^m\!\int |G'|\,ds\,(\Theta_o(\ell/2)-\Theta_o(2\ell)).
\]
Finite step sums suffice. A list with successive radii larger by factors
greater than four has length at most
\(2^m\omega_m\int|G'|\,ds/d_0\). Strict lower scalar tests on dense points
permit existential induction on these witnessed lists.

## Bounded distance in §18 on one history

Use precisely the hypotheses of [PS](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.29.0/pl-spheres.tex#L5103-L5129), enlarging \(A\)
to at least one. Normalize the initial base scalar \(Q\) to one and write
\(Y\) for the normalized far scalar. Let \(q=\max(1,R)^{-1/2}\),
\(a=1/(8C)\), \(U=a\). We will take \(0<d<U/1000\),
\(0<\eta<10^{-6}d\) and suppose \(Y\ge64C\eta^{-2}\).
On a mesh with oscillation at most \(\eta/16\) sample \(q\) with error
at most \(\eta/16\). Take the first sample at most \(\eta\) and the last
earlier sample at least \(a\). Between them, including endpoints, we
have \(\eta/2\le q\le2a\), by the neighboring samples and the modulus.
Parametrize this arc by arclength as \(\gamma:[0,b]\to M\). Then
\(q(0)\ge a/2\), \(q(b)\le2\eta\).

All these points have \(R\ge2\). The [cap bounds](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.29.0/pl-spheres.tex#L4735-L4786) and
[axial comparisons](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.29.0/pl-spheres.tex#L5035-L5101) leave both original endpoints outside
any proposed cap or neck, since \(16 C^2\le R\le4\eta^{-2}\). Thus
each point centers a strong neck. The inverse square root is
\(10^{-5}\)-Lipschitz along the arc, giving \(b\ge 2\cdot10^4 a\), or
already a contradiction. On these necks including their short prehistories
the scalar is at most \(H\eta^{-2}\) for an absolute \(H\) by comparison
with the cylinder. In the original units choose
\(Q\ge L\exp(2+H\eta^{-2})\). Then the [pinching inequality](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.29.0/pl-spheres.tex#L4618-L4637)
excludes a sectional curvature below \(-Q\) in those units, so the
normalized lower bound is \(-1\). This does not require any bound near
the far endpoint. The finite coverage by ordered sections in PS lines
5079–5101 terminates with a known positive step bound from \(\eta/2\).

Set \(z=\gamma(b-d)\), \(s=d(z,\cdot)\), using the side of the middle
sphere at \(z\) toward \(\gamma(0)\). For \(s<b-d-25a\) there, minimizing
radii stay between the sections at \(0\) and \(b-d/2\). Reaching the
initial section costs at least \(b-d-12a\). Going past the other and
returning to the section of \(z\) contradicts minimality since that section
has diameter at most \(6q(z)\), with \(q(z)\le2\eta+10^{-5}d\).
This larger comparison region lets us use the anchor
\(B(\gamma(100a),a/100)\). Its volume is bounded below in terms of \(C\)
by the neck and \(q(100a)\ge a/3\). Its \(s\)-values lie within \(a/100\)
of \(D=b-d-100a\). This placement uses no lower bound at a fixed
fraction of the arc, which could have already become very thin.

For \(8d\le r\le U/16\), take \(w=\gamma(b-d-r)\). Then
\[
 c(A,C)\,r\le q(w)\le 2\eta+10^{-5}(d+r)\le10^{-3}r .
\]
For the lower bound the anchor lies beyond the middle sphere at \(w\).
Each minimizing radius to it crosses that sphere at \(r+O(q(w))\),
and the following length \(q(w)\) lies in \(B(w,8q(w))\).
As in [PS](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.29.0/pl-spheres.tex#L5193-L5214), polar density comparison to the anchor
costs at most \(C_A/r^2\), since the lengths used are bounded by \(A+1\).
The anchor volume is at most
\(C_A\operatorname{vol} B(w,8q(w))/(q(w)r^2)\le C'_A q(w)^2/r^2\).
For \(2d\le u\le U\) the side shell \(u/2\le s\le u\) has volume at
most \(C u^3\) by the same comparison from the origin, restricted to
the minimizing radii used. An alternative proof is below.

Put \(\beta=s^{-3}\chi(s)\) where \(0\le\chi\le1\) equals one on
\([4d,U/2]\), has support in \((2d,U)\) and satisfies
\(|\chi'|\le C'/s\). With \(e=s^2\),
\[
 0\le D_\beta=\int(s^{-2}\chi'+3s^{-1}\chi)\,dV\le M .
\]
The transition shells cost a bounded amount and the remaining dyadic
shell bounds sum geometrically. Now take disjoint tests
\(\beta_j=s^{-3}\psi(s/r_j)\), where \(0\le\psi\le1\) has support in
\((1/2,2)\), equals one on \([3/4,5/4]\), and \(r_j=5^{-j}r_*\)
lies in the indicated range for \(r\). Positivity for the difference
gives \(\sum_jD_{\beta_j}\le M\).

At each such \(w\) rescale the metric by \(r^{-2}\), writing \(s'=s/r\).
The individual test becomes exactly the rescaled test with
\((s')^{-3}\psi(s')\) and error \(e'=r^2(s')^2\). By both bounds for
\(q(w)/r\), the strong neck supplies a fixed small ball inside
\(3/4<s'<5/4\), a positive lower volume ratio, positive preceding duration
(from the neck scale squared divided by ten), and a uniform curvature
bound. The new scalar at \(w\) is at least one and sectional curvature
is at least \(-r^2\) throughout that product. The ball stays on the
chosen side by its distance from the section at \(z\). Thus A:anchored
and A:radialtest with Lipschitz bound two give \(D_{\beta_j}\ge d_0>0\)
once \(r_*\le U/16\) is small enough that \(r_*^2\le\delta\) and the
\(C_Q\sup|e'|\) term costs at most \(\delta/2\). These constants depend
only on the original fixed data. Choose \(N>M/d_0\) and then
\(d<5^{-N}r_*/8\), followed by \(\eta\) and the thresholds for \(Y,Q\).
The contradiction yields the required uniform terminal bound.
The [crossing use](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.29.0/pl-spheres.tex#L5289-L5311) has \(Q=h^{-2}\) and the canonical
threshold below \(2Q\) for small \(h\). The [extension use](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.29.0/pl-spheres.tex#L6368-L6383)
also has threshold at most the base scalar. The radius \(A\) is fixed at
each use. This check supplies the terminal bound only, without asserting
a common length of unchanged prehistory for all radii.

## Alternative proof by weighted radial flux

The following works directly with the upper supports on the side.
Let \(e=k s^2\), \(k\ge0\), \(W=s^{1-m}\exp(-mk s^2/2)\).
For a smooth nonnegative spatial cutoff \(\theta\) and a smooth
nonnegative nonincreasing radial test \(P\), assume their common support
lies compactly inside the comparison region away from the origin. Then
\[
 \int\theta(-P'(s))W(s)\,dV\le\int P(s)|d\theta|W(s)\,dV .
\]
Indeed set \(a_1=W/s\). With the chartwise smoothings of A:radialtest,
\(s_j=\sqrt{2u_{\lambda,j}}\),
\[
 \operatorname{div}(a_1(s_j)\nabla u_{\lambda,j})
 \le m a_1(s_j)(1+k s_j^2)
         \left(1-\frac{|du_{\lambda,j}|^2}{s_j^2}\right)+O(\lambda).
\]
The upper bound has integral norm \(O(\sqrt\lambda)\). Multiply by
\(\chi_j\theta P(s_j)\) and integrate by parts. The partition terms sum
to \(O(\lambda)\) using a primitive with derivative
\(a_1(\sqrt{2u})P(\sqrt{2u})\) and the field \(\theta\nabla\sum_j\chi_j\)
as in A:radialtest. Both \(|du_{\lambda,j}|^2/s_j^2\) and
\(|du_{\lambda,j}|/s_j\) differ from one by \(O(\sqrt\lambda)\) in
integral norm. This gives the claim.

Take \(k=1\), \(m=3\). In the neck of \(w\) use a cutoff zero toward
\(z\) and one toward the anchor, increasing on the axial band from
\(10\ell\) to \(20\ell\) toward the anchor, for neck scale \(\ell\).
Extend by constants using separation. On its derivative support
\(s\asymp r\), the volume is \(O(q(w)^3)\) and the gradient is
\(O(1/q(w))\). Use a radial cutoff from one to zero across \(D\pm a\)
with \(-P'\ge c/a\) on the anchor. This gives
\(c(A,C)\le C' q(w)^2/r^2\). For the shell estimate take the analogous
cutoff in the neck of \(z\) toward the anchor. Its derivative support
has \(s\asymp q(z)>0\) by strip comparison and the exit distance, so
the right side is bounded. The cutoff equals one on the indicated side
shell since \(q(z)\ll d\). Take \(-P'\ge c/u\) on \([u/2,u]\),
\(0\le P\le1\), vanishing by \(2u\). This gives the \(O(u^3)\) bound.
The manuscript may use A:polar for both estimates.

## Evidence and remaining scope

SHA-256 of the examined files, including the working snapshots of A.

| Text | SHA-256 |
| --- | --- |
| [PS v1.29.0](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.29.0/pl-spheres.tex) | 0F1EDEE9489E4CBB4AB3DEB35902567E793F4118B4D8DB639C57415195CE1090 |
| [LS-12](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/low-second/limits.md) | CC9E42E0CBB9A2568DDD80DDB52E1F34B572E414220E1C4B1526DDC83B7309DE |
| [LS-14–15](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/low-second/models.md) | 9B243FD73B6CBB4EBBB31E42EAA2003EA23D9817C12A6AE4D3267DB5B5890906 |
| [Project](../PROJECT.md) | 6C6F4F22EB544198E84751FE90D24F4B60EE65646706F04A436945BF8E5A9E3F |
| [Feasibility](../FEASIBILITY.md) | 8EDF670DD07D1822854915EA74524CED5B245CB5A7787E9FE999B8C569295C5E |
| [A notes](../A-notes.md) | 3AC3DBE5854910B5AFFD2826B5BE13FDB0FAC435EC236A56D01D5F25663E4B76 |
| [A geometry and insertion](../A.tex), through line 719 | E59D647146350B1552ECC594D88A44ED53A97F16414331968F002599C0F7AB32 |
| [A including the §15 use](../A.tex), through line 1089 | C850AD1F4906825803C1458ABB7A2920E88F4529835BFA722038E41305E98283 |
| [Evolution](evolution.tex) | 5082CF3588804EC957E3BCC3F77C8A12BB4A77F9B515C99C2BEF5F8E3693B6FE |
| [Insertion](rigidity.tex) | B29EB52DB874CCDB19EEB96C20F4EBF8078232E260179A1A90E2F41A1751164B |

This is a direct mathematical proof and application check. There is no
essential computer calculation. It uses the stated buffered comparison,
local curvature estimates and, for §15, trace monotonicity. The distinct
complete-limit arguments in the unbounded case and after crossing, and
the general logic of the presented-pair construction, lie outside this
local result. The §18 derivation here checks the source interface in
advance of its assembly in A.
