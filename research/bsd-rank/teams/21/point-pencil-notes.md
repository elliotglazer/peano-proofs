# Moving point pencils and their sections

## What the translation actually means

Fix \(Q=[k]P\), with \(P\) of positive canonical height \(H\). The sections on the horizontal marker at physical span \(C/k^2\) use poles of degree \(N=CK/k^2\), where the numerical square \(K=D^2\) is chosen after \(k\). The translated sections have their pole divisor at \(Q\). Translating a degree \(N\) divisor at the origin while retaining its class would force \([N]Q=O\). This rules out a literal translation action on the unchanged pole space even when the requested jet depth occupies a tiny fraction of that space.

In the division tower one has to compare the two rows \(Z=z/k\) and \(Z-\mu\), where \(\mu\) is the ordinary point row of \(P\). Their numerical arguments at level \(l\) differ by \([D/l]P\). Substituting \(x_0+Q\) on the second row removes exactly that difference because \(kl\mid D\). An error in this choice of argument survives passage to higher levels. Translation on the first row by \([D]P\), for example, introduces a second factor \(D/k\).

The unrestricted point shift is important. The width \(C(Z-\mu)^2\) has a rank-one positive semidefinite matrix with determinant zero. A lower split with both entries positive cannot lie strictly below it. The explicit lower split \((C/2)Z^2-2C\mu^2\) gives difference
\[
 C\{(Z-2\mu)^2/2+\mu^2\}.
\]
The upper split \(2CZ^2+3C\mu^2\) gives difference \(C\{(Z+\mu)^2+\mu^2\}\). The point row permits negative twists. Thus the full construction takes place above a strictly positive marker floor. It survives small decreases by a common Taylor offset. Subdivide the squares before substituting the physical variables. Every subsequent marker inequality is a congruence of the original matrix inequality, so there is no growth in the number of elementary steps from making \(k\) large.

This argument uses a fixed finite enlargement of the scaled list. Extending first to a grid of the old unscaled marker can introduce extra widths, rows and occurrence counts depending on \(k\). No bound uniform in such a grid is needed. The split width and sign conventions transfer from the earlier presentations in realization.tex and proof.tex. The ordinary curve in this calculation may be arbitrary. No complex multiplication of that curve is used.

## Height and denominator bookkeeping

For a point step \(2\mu^2/l^2\), take the frame at \([D/l]P\) in which the abscissa coordinates are the primitive integers \((q^2,p)\). The local maximum of the two scalars is one at every finite place. Its archimedean logarithm is \(2KH/l^2+O_E(1)\). The two canonical section norms have maximum in a fixed interval of positive numbers, with both bounds one off the exceptional places. It follows that the frame log norm for width \(\tau\) is \(-K\tau H+O(1)\) at infinity, even for negative \(\tau\). A primitive frame of either sign is a model frame at every designated good prime. Retain a single choice throughout all composites.

A potential loss is to estimate coordinates translated in the monomial pole basis. The pole denominator at \(Q\) would appear in every column, especially at primes where \(Q\) meets \(O\). Instead use the two-sided basis of b06:vbasis. Both the evaluation bound and recovery of coefficients cost \(O_E(\log^2(2K))\) in logarithms, on a fixed exceptional support. Translating from \(N[Q]\) to \(N[O]\) merely changes the argument of the canonical norm. The point frame is charged only at the two split endpoints. For \(Jb,aJ^{-1},ab\), the differences of endpoint widths are \(2C,3C,5C\). This accounts for the full linear terms in their archimedean bounds. The common denominator at each exceptional prime clears the worst coordinate in the whole list. Multiplying one denominator per entry would destroy the estimate.

One additional comparison gives the upper price without a moving choice of section. For \(\epsilon>0\) add \((C/\epsilon)(Z-(1+\epsilon)\mu)^2\) to \(CZ^2\). The new centered width is \(C(1+1/\epsilon)\) and the point increment \(C(1+\epsilon)\). At the generic point the pencil argument is \(-[\epsilon D/l]P\), finite by positive height. Hence the section \(1\) of \(2\Theta\) to the appropriate power is a unit for the generic jet. If the argument reduces to \(O\), this chosen section ceases to be a unit. The other member of the pair is then a unit. A column of the two powers solves the preimage test at every good place without a selector.

## Shortening and contacts

For the shortening of physical depth \(s\) choose the zero divisor \(n[Q]+[-[n]Q]\) and raise the corresponding function to the integer power \(Ks/n\). The extra depth \(s/n\) can be arbitrarily small relative to the imposed depth. The product of the first \(n-1\) chord equations has zeros at the consecutive positive multiples and their reflected successors. Divide only by the vertical equations at \(2Q,\ldots,(n-1)Q\). The remaining reflected point is deliberately retained. Including the last vertical equation would give the wrong divisor. When \(n=1\) use the vertical equation at \(Q\).

After reduction modulo the cubic, both polynomial parts are divisible by those primitive vertical factors over the integers. For a factor \(ux+v\) use the high-end recurrence when \(|u|\ge|v|\) and the low-end recurrence otherwise. This avoids an exponential in the bit length at each division. The resulting section has coefficient log bound \(O_E((n+1)^3(1+k^2H+\log(n+1)))\). After taking the power and dividing by \(K\) the multiplier cost is bounded for \(s=S/k^2\) and fixed \(S,n\). Generic rank requires only a finite cost for each \(n\). No uniform claim as \(n\) increases is needed.

Shortening does not give the local containment at a prime where \(Q\) reduces to a dyadic label. In that fiber the shortening section vanishes at the label as well. The local calculation belongs on the original containing sum. Translate the parameter at \(O\) to get \(t\) at \(Q\), and expand a parameter at the label as \(u_0+u_1t+\cdots\). In degree \(j<i\), the \(i_\tau\)-fold product contains at least \(i_\tau-j\) constant factors. This proves the duration bound \((e_\tau-e)L_v(Q,\tau)\) without division by a factorial. Local liftability of the vanishing sections follows from the unit minor for restriction to a proper jet. The vertical duration is the old \(\nu_0(d_\tau-d-h)L_v\). Retain the smaller one.

The physical durations may shrink to zero. Select rational inner durations after the finitely many moving contacts have been listed, weighting the approximation errors by every rank and multiplicity in use. Then raise the common divisible square scale. A proof using convergence at each fixed prime would miss all the moving contacts. A derivative of the multiplication map on the curve could vanish at primes dividing the scale. The argument only pulls back generating sections and translates a smooth parameter. It never divides by that derivative.

## Which preimages must be retained

On the old neutral coefficient tape with critical evaluation \(E_\xi\), use
\[
 A^+_\xi=E_\xi^{-1}\operatorname{Ann}B_\xi,\qquad
 A^-_\xi=E_\xi^{-1}\operatorname{Ann}(B_\xi+Y(Q,d)).
\]
The coefficient interval \(J=A^+/A^-\) maps integrally and generically isomorphically to the corresponding physical interval \(X\). An old vertical map \(f\) on the neutral tape preserves both endpoints. Its graph preimage is the relation \(x\in A^+\), \(x'\in (A')^+\), \(x'-fx\in (A')^-\). This last membership is essential. Using equality in the ambient coordinates would drop the free target bottom and would fail to represent the quotient graph.

On entering the section diagram, the same map acts on the source tape tensor by the identity on that tape and \(f\) on the coefficient tape. The section theorem preserves integral preimages. Thus it preserves the condition defining that graph at the common evaluation width and gives a genuine map at each index. The outgoing kernel of a pencil is the preimage of the last lower endpoint inside the middle upper endpoint. The incoming image is the sum of the ambient image of the first upper endpoint and both middle bottoms, taken generically and saturated. Include that full upper cut and the two bottoms in the induction list.

The point comparison loss \(\eta=\deg X-\deg J\) is nonnegative and at most
\[
      \frac{A R(\xi)\bar\nu}{\sigma\delta}
              (h\ell+C'_E h\log(2/\ell))
\]
in the rank-one normalization. It splits into nonnegative pieces on every corresponding saturated filtration. In a three-term pencil the middle kernel and its quotient therefore use losses \(\lambda_I+\lambda_Q=2\eta_0\). For the physical diagram the row is strict by factoring the old strict quotient row through the saturated packet quotient. If \(b=2\deg X_0-\deg X_--\deg X_+\), the actual two defects are
\[
       e_{\rm in}=b+\eta_--\lambda_I,\qquad
       e_{\rm out}=\lambda_Q-\eta_+ .
\]
Their difference is the second difference of the code degrees. One cannot bound them by that difference. For example degree \(-1,0,1\) on rank-one lines with identity lattices at finite primes and real norms \(\exp(-d)|x|\) allows unit first-coordinate inclusion and second-coordinate projection. Both defects are one despite zero second difference. This is also the example in b22ps:sign. The physical strict row and the loss comparison give separate bounds. They are consistent with the corrected b12:ploss and the direct computation in b12:psource.

On receiving slots each defect is multiplied by the corresponding frequency moment \(M\). The other summand in the induced degree, namely the rank times the receiving degree, cancels because each compared pair has equal rank. This step must be exact as the shift can be arbitrarily large. Common auxiliary factors multiply the defect by their true rank. If the factor has rank \(j\in[1/2,1]\), normalize by a neutral rank \(1/j\) as well. Replacing \(j\) by one prematurely can introduce an uncontrolled error equal to the shift times \(1-j\).

## Graph price versus local solutions

For commuting generic arrows the difference of graph prices is \(\eta_V-\eta_G\). The graph loss lies in \([0,\eta_V+\eta_W]\) by the two-step filtration by the graph and its quotient. This gives the signed bound even with an external point matrix of positive graph price. Likewise the change of the image-minus-coimage degree is \(\eta_I-\eta_{V/K}\). These formulas concern the actual saturated structures. A positive-price horizontal coefficient is left on its external ordinary factor. The generic preimage equations for \(\sum_i f_i\otimes M_i\) can first be formed on the induced endpoints and then tested with the literal \(M_i\). Claiming that the \(M_i\) act on the neutral vertical tape would require a different argument.

At finite places a comparison of saturated solution cuts does not automatically compare the solutions of the reduced equations. The following calculation addresses the latter problem. Stack the variables including auxiliary ones into \(T\). A row asks for membership in a saturated relation \(L_a\) on a subtuple \(T_a\). Let \(S,S'\) be the solution modules over the finite local ring and \(\Phi\) the ambient comparison. The quotient \(\Phi^{-1}S'/S\) injects into the sum of kernels of the maps on the reduced \(T_a/L_a\). The extra cokernel outside \(\operatorname{im}\Phi\) has length at most the ambient cokernel length. Projecting the solutions cannot enlarge this cokernel. For the signed bound, \(\operatorname{len} S'\le\operatorname{len}\Phi^{-1}S'\) by the equality of the ambient kernel and cokernel lengths. Projection subtracts a solution length on the auxiliary variables alone. Its decrease is bounded by the auxiliary kernel length. This proves the two one-sided bounds in b21pp:prices.

For a concrete reason to count equations, take the diagonal comparison \((x,y,z)\mapsto(x,py,z)\) and the source equations \(y=x,\ y=z,\ y=0\). The target equations \(y'=px',\ y'=pz',\ y'=0\) are the corresponding primitive integral relations. Modulo \(p\) the first system has zero solution space and the second has two free variables. The ambient loss is only one. This example precludes bounding the change of simultaneous solutions by a single ambient defect. It also explains why arbitrary intersections at colliding labels need their own argument.

For an integral generic pencil the middle homology after reduction has one piece from the cokernel of the incoming map to the saturated middle kernel and another from the kernel of the outgoing coimage map. The determinant bound on those two isogenies gives the sum of the two defects. One may use one duration per prime in this sum. Repeated independent tests at the same prime require their multiplicities, or a common longer test with a proved restriction argument.

## Alternative interpolation calculation under extra hypotheses

The scaled proof of b16:spacket works directly with both small marker spans. The following exploratory calculation explains what would be required to keep the second marker at a large unscaled span. It is a conditional inequality and is not used in the article.

Write \([u,v]_+=uv^{\mathsf T}+vu^{\mathsf T}\), \(Y=y/k\), \(\xi=z-k\mu\). Start at \(a y^2+c z^2+p^2+r^2+s_1[y,p]_++s_2[z,r]_+\). A positive enlargement replaces the terms involving \(z,r\) by
\[
       \Lambda \xi^2+(c+\epsilon)k^2\mu^2+
                  (1+\epsilon)r^2+k s_2[\mu,r]_+,\qquad
       \Lambda=c+(s_2^2+c^2)/\epsilon .
\]
The difference is the sum of the squares of \(\sqrt\epsilon r-s_2\xi/\sqrt\epsilon\) and \(\sqrt\epsilon k\mu-c\xi/\sqrt\epsilon\). This is a rational positive comparison by elimination for rational parameters. If monotonicity of the upper call, a negligible reverse call and a product rule for the separated centered jet are all available, the centered origin cost is \(o(k^2)\) and only the pure point shift remains in addition to the following four rows.

Here are sufficient hypotheses on those remaining four rows. Let \(F\) be the degree before dividing by probe rank \(R=P+R_0\), at \(A Y^2+Pp^2+R_0r^2+u[Y,p]_++v[\mu,r]_++b\mu^2\), averaged over simultaneous negation of \(u,v\). Suppose it is concave along each square, that \(b\) contributes \(RHb\) exactly and that
\[
        F|_{u=0}=F_0=R f(A)-Hv^2+RHb .
\]
On compact interior tests with \(b=0\) assume \(f(A)\to\nu H A\) and \(F-F_0\to-\nu H u^2-2Tuv\). The compact limits can be taken on fixed points if the separate chord bounds yield local uniformity in the diagonal variables. For example, a larger fixed diagonal box with a uniform bound gives uniform Lipschitz control in its smaller box by secants. The unrestricted shifts in \(b\) are removed before using these compact conditions.

Choose fixed \(B>0\), \(0<\gamma<1\), \(s_1^2<a\). At
\[
 A=B,\quad P=1-k^2s_1^2/(ak^2-B),\quad R_0=1+\epsilon-\gamma,
 \quad u=v=b=0
\]
add the two square steps
\[
 t(ak^2-B)\left(Y+\frac{k s_1}{ak^2-B}p\right)^2,\qquad
 w\gamma\left(r+\frac{k s_2}{\gamma}\mu\right)^2.
\]
Write \(F(t,w)\) for the result and \(G=F-F_0\) on that array. At the corner \((1,1)\) subtract \(RHk^2s_2^2/\gamma\) to remove the extra point shift. Put \(t_0=k^{-2}\). Since \(G(0,w)=0\), separate concavity gives
\[
 F(1,1)\le F_0(0,1)+k^2\{F_0(t_0,1)-F_0(0,1)\}+k^2G(t_0,1).
\]
At fixed \(t\) the \(w^2\) terms of \(F_0\) cancel. Thus \(G\) is concave in \(w\) and
\[
 G(t_0,1)\le k G(t_0,1/k)-(k-1)G(t_0,0).
\]
The two small terms have \(u=s_1/k\) and \(v=s_2,0\) respectively. To estimate \(kG\), start at the diagonal with \(A,P\) each decreased by \(s_1/k\). Move distance \(s_1/k\) along \((Y+p)^2\). Slopes of \(F\) in this step are trapped between the secants at opposite fixed distances \(h\), then \(h\) tends to zero. For \(F_0\) use the same diagonal secants for \(f\) and the product rule for the affine rank \(R\). Concavity and convergence of \(f\) to an affine function imply convergence of those slopes. The result is \(kG\to-2s_1 v T\). This argument avoids multiplying an arbitrary compact convergence error by \(k\).

After dividing by \(k^2\) and restoring the preceding pure shifts the resulting upper bound is
\[
    (2+\epsilon) H(\nu a+c+\epsilon)
              -\nu H s_1^2-H s_2^2-2s_1s_2T .
\]
The lost \(s_1^2\) term comes from the diminished starting rank of the probe. This calculation would recover the desired entry from the large-span contact lower bound and the two relative signs. Its extra hypotheses include separate concavity of the original quotient and the transfer from a positive enlargement to a degree bound with changing probe rank. The direct scaled argument avoids these extra requirements.

## Changing width away from all labels

The ordinary input to a diagonal comparison can have an integral width, while the current physical span \(c=C/k^2\) is rational. For a local rectangle containment, tensoring the two reduced factors requires only that \(cK\) be integral and that the ordinary Taylor rows form saturated prefixes. The rank estimate stated at integral widths is a different issue.

For generic projection from a larger span one can preserve all the relevant ordinary packets. Take \(A\) monic with roots the distinct finite abscissas of a full dyadic grid. Nonzero grid points stay finite at each good odd prime and the full grid is Galois invariant. Thus \(A\) is rational with designated integral coefficients. The polynomials \(1+A^{2^j}\) are pairwise coprime in characteristic zero, each with value one on the finite grid. Their leading terms give value one in the pole frame at \(O\). Among \(t+1\) candidates at least one avoids the \(t\) extra points as well. Raising this choice to a suitable power gives the width change, including unit action on the jets where an extra point meets the grid. There is no product of the moving primes in these coefficients. For a projection of a generic inclusion it is enough to preserve the packets individually. Transporting a sharp joint rank or independence through an arbitrary projection would need additional input.

The relevant dyadic input in teams/06/realization.tex, lines 1270–1283, asks only for a cofinal set of integral horizontal widths. The monotone defect calculation at lines 1347–1381 passes this input to rational widths. Its proof uses the kernel packets at fresh dyadic labels as well as coverage of the shorter join. The independent two-axis conclusion is b06:replace at lines 1473–1489. The extra point in that proof uses b16:pcordinary, including the shortening at \(Q\) itself. Thus the integral-width wording of b27n:columns causes no gap in the ordinary projection step under those stated inputs.
