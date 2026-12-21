# Notes on moving point intervals, ordinary probes and the horizontal lines

This supplement to notes-point.md records the derivation behind pointlift.tex. I wanted the same point rows on a primal section object, its receiving quotients and the local maps at the end of the argument. A pure numerical calibration of the rows does not do this. The derivative needs a particular mixed image, and a good scalar bound for that image does not preserve a commuting arrow on a bar.

## Three points where a finite comparison can go wrong

The incoming defect of the first pencil map is \(a=dK-dJ_0\). The outgoing defect is \(b=dJ_2-d(J_1^2/K)\). The alternating second difference of the three degrees is \(a-b\). Even an exact arithmetic progression of degrees is consistent with \(a=b=100\). The strict physical quotient supplies the missing comparison. If the comparison maps have losses \(e_i\), then the middle loss \(2e_1\) splits into a nonnegative loss \(\alpha\) on the saturated kernel and \(\beta\) on the quotient. With \(\lambda=2dY_1-dY_0-dY_2\) at the physical row, the two defects are exactly \(\lambda+e_0-\alpha\) and \(\beta-e_2\). This explains the two independent upper estimates used in the article.

The second danger is a small error of rank at the step which removes the auxiliary displacement. The displacement \(c\) is chosen large to make reverse calls small. The kernel comparison subsequently chooses an envelope penalty, often much larger still. If a formula substitutes \(u+\epsilon\) for \(u\) in just the kernel shift, the remaining error has a term \(c M_S\epsilon\). Even \(\epsilon\to0\) gives no estimate. Keeping the exact paired kernel rank through the whole computation solves the problem for the signed test.

The third danger is a change of the horizontal graph between the comparison at moving coefficient labels and the calculation at the output. A fixed, strict cokernel identification in a limiting category does not by itself give uniform comparisons of preimage degrees on earlier indices. My construction takes the link after the pressure comparison. There is still one fixed external point line and one fixed external pair at a time in the pressure tests. Linking uses those very positions after the centers have been integrated.

## A smaller rank computation

I started with the proof of b27y:rank. To show that the rank gradient on the cross direction vanishes, that proof makes the coefficient of the vertical row in a square arbitrarily large and uses a forward progression. It is legitimate with a whole positive vertical tail. I wanted the rank computation to use only finitely many vertical maps at the current physical index. The scaled contact proof also works by taking a fixed finite list first, so this order removes any need to enlarge the vertical list after choosing the contacts.

For a neutral pair \(a,b\), an ordinary point \(\mu\) and a fixed vertical row \(x\), let \(A=8a^2+8b^2\). At each sign \(s\) use the separated composite through \(2(x+s a)^2\). The negative square is inside the allowed domain since adding \(5x^2+5a^2\) gives a positive definite matrix. On its own the rank can include a term odd in \(s\). At fixed \(A\) the two signs add to \(2(16-2)j\) for vertical rank \(j\). But the required two tests occur at different offsets \(A+\tau[e,\mu]\) with \(s=\chi\tau\). The sign cancellation has to be justified on the same grid.

I first considered averaging over a simultaneous negation of \(a,b\). It exchanges the two offsets and the signs together, so an unwanted term proportional to \(s\tau\) survives. Instead first extend in \(x,a\) for the two signs. Use the entire exact sequence of the row and then of the column. Each such sequence and all the cleared matrices remain natural for the displacement \(v e^2+w\mu^2\). The exactness in the coefficient proved in b24:jgradeexact then gives basic pencils in \(e,\mu\) on the kernel as well. The second extension acts on those sequences. Its powers touch only horizontal variables. This is still true for \(e=a\), since the products of sections commute when both use that coordinate. An important check is that the fixed vertical list includes the cokernel past the containing column. Merely having an injection on the original sums would not show it stays injective after an extension.

At the split of this last extension, the ordinary point at arbitrary \(w\mu^2\) is an independent rank-one spectator. Consequently \(\partial_t^2 P(v,w,0)=-2\partial_v\partial_wP(v,w,0)=0\) for the rank at \(t[e,\mu]\). The cubic derivative is zero. Thus the rank at \(v=w=0\) is affine for every rational t. Nonnegativity at both positive and negative integer displacements proves exact constancy. This last step does use the unrestricted original horizontal system. The advantage is that the vertical list is frozen. The rank at zero is bounded by \(32j\) from the two copies of the source, so two tests at \(\pm T\), \(T\eta>32j\), exclude any candidate defect larger than \(\eta\).

The rank \(28j\) is the rank of the pair of tests. The proof does not use rank equality separately at each sign. On graded equations apply the directed comparison of b25:gradedkernel to the pair, then use the sum of ranks. The partner offset is essential here.

## Signs and the real test

With positive bracket directions \(D_{uv}\), square affinity gives
\[
 D_{xa}D_{a\mu}=-\delta_aD_{x\mu}.
\]
This suggests using the same row \(a\) twice for the real test. At a separated probe the rank derivative is one and the degree zero, so \(-D_{xa}D_{a\mu}/2\) applied to the degree equals \(D_{x\mu}/2\) without the probe. The real test now has the same rank calculation as each of the three imaginary tests.

At \(W_\tau=A+\tau[e,\mu]\), the negative square gives
\[
    D(W_\tau)-2\delta_x D(W_\tau)-2\delta_aD(W_\tau)
                         -2\chi\tau D_{xa}D(W_\tau).
\]
The difference of the last derivatives at opposite offsets is \(2 D_{xa}D_{e\mu}D(A)\). The odd term after summation is therefore \(+8\chi T_e\) with \(T_e=-D_{xa}D_{e\mu}D/2\). The horizontal source for the sum of composites has rank 64. At the receiving slot the base degree contributes \(28dS\) because each \(a^2\) derivative also differentiates the horizontal rank. Neglecting this part leaves a residue \(4dS\).

Once the receiving comparison has been made, form the actual horizontal link by taking the doubled cokernel. For its real pairing with \(x\), differentiate first in \((\mu-a)^2\) and then in \([x,b]\). Simultaneous negation of the probe removes the pure parts. This leaves \(-D_{\mu a}D_{xb}/2=T_q(\mu,x)\). The internal bracket of an imaginary pair has zero rank derivative. Four-row polarization therefore gives \(T_q(\mu,x)=-T_q(x,\mu)\), even if the receiving base has nonzero degree. Since \(\bar q=-q\), the measured \(\operatorname{Re}(qz_*)\) becomes \(\operatorname{Re}(z_*\bar q)\) as required. For \(q=1\) we keep the original ordinary point.

## Squeezing a linked line

The original proof b23:clink uses a dominating ray to prove the first pencil section strict. The range argument b29t:range gives a bound with \(2C\) on a displacement of size \(C\). I asked if the same rays could approach an individual linked line at its exact mean.

Let \(p\) be the old point, \(H\) its height, and \(\Lambda=(p-a)^2\). Work with the doubled signed system. The ray at
\[
     R_t(U,c)=U p^2+c(b^2-a^2)+t\Lambda
\]
has mean \(UH\). It has this single slope for all rational \(U,c\) and \(t>0\). The split lower witness with probe sum \(\theta/2\) and old width \(U-\theta\) approaches that mean from below. The difference is \((t-\theta)\Lambda+\theta(2p-a)^2/2\), independent of \(U,c\). This independence is the decisive observation. The rays through negative values of \(c\) are also valid, because the diagonal requirement on a signed probe is positivity of the sum of the two widths.

Strictness on every vertex of the full domain follows by comparison to \(M(p^2+(2p-a)^2+b^2)\). For each such vertex take the strict cokernel \(C(X)\) in the direction \(\Lambda\). It is necessary to prove the pencil columns on these cokernels before using an upper comparison. Arbitrary injections on ambient bundles need not induce injections on quotients. The diagram of the complete three-term pencil rows, with vertical strict injections on all three terms, supplies the columns and rows on the cokernels.

Write \(X=n\Lambda+v b^2\). The counterexample to setting the upper slope equal to \(vH\) directly is geometric. For \(U=c=v\) the matrix on \(p,a\) in \(R_{n+d}-X\) has determinant \(-v^2\) for every finite \(d\). With \(U=v+\varepsilon\) and \(c=v\) the determinant is \(d\varepsilon-v(v+\varepsilon)\). Choosing \(d>|v|+1+(v^2+|v|\varepsilon)/\varepsilon\) suffices. Thus \(C(X)\) embeds into copies of the upper ray quotient of slope \((v+\varepsilon)H\). This argument leaves \(n\) fixed and is enough because the mean of \(C(X)\) is \(vH\). The reverse comparison uses a larger \(n\), identified integrally by the second section. Its determinant is \(d\varepsilon-v(v-\varepsilon)\). Neither calculation applies to an arbitrary mixed symmetric displacement on several links. In the application the upper width is split, so ordinary convolution gives precisely \(\operatorname{tr} G\) and a zero upper call at this strike.

## Which order of choices is needed

The total number of probes in a requested word, the rational labels on each old factor and the orders of the genuine external products are all numerical parameters. A selected continuity cell of mass \(p\) used in \(N\) independent positions costs the normalization \(p^{-N}\). This cost precedes the accuracy in the old selection. The number 16 in that selection concerns the rotation coordinates and does not bound \(N\).

I fixed a raw unit \(\kappa\) by nested positive parts of the invariant coordinate. The continuity partitions have multiplier oscillation tending to zero. On refining a part with rational lower weight \(p_0\) into \(N\) intersections, one can choose the first child certified to have weight above \(p_0/(2N)\). This avoids exact comparisons of limiting weights and works at one old span since the weights agree on all rational spans and boxes. The unmarked receiving phase keeps the original normalized law. If using a finite menu of direction guesses, the later averaging argument needs only an approximation to this unit.

For one comparison the displacements and enlarged test lists precede all first offsets \(A_i\). The cap lower bound precedes narrowing the frequency band. The grid and strict margins precede \(\delta,\delta'\), then the common dyadic multiple \(k\), then the age \(h\). The upper tape price and physical comparison are made at the actual critical width \(h\ell\). The lower endpoints needed by every quotient, including the preimages of saturated pencil kernels, must be listed before the auxiliary compensating shift. The numerical tilt and both meshes are chosen only after the exact paired rank, and at that old index. Enlarging a first offset is an outer operation. Independent horizontal links are taken only after passage to the joint section and receiving limits.

Finally the local comparison uses the displayed presentations of bars and nodes. For a requested finite accuracy choose enough integral combinations of the pencil before the inner scale. Their pairwise determinants have zero normalized valuation on the fixed durations. Applying the rank comparison to the two matrices defining a projected solution controls mean absolute error on the old states. A section rank can change along a point twist, so the section enters through naturality of evaluation on the image presentations and never as one of these constant-rank vertices.
