# Both directions of one crossing and the moving low flags

The proof fragment is `gains.tex`. These notes record the calculations behind the choices, including failed tests. I use the same normalized two-flag pairings as the fragment. On unnormalized objects I write \(r(X\mid Y)=|X|-|X\cap Y|\).

## Why the projected inputs can be different

A crossing sees two images of the original low inputs on one local quotient. They need not agree. The first tempting comparison was to delete a routed direction at cost \(2D_l^2\) in the units where the offset on the other slot has length \(2D_l\). This fails. With a rank-one common quotient, take dual scores \(X=0,\ U=a,\ Z=W=2a\), and \(a>b>0\). The first hinge difference integrates to \(ab\) even though the increment on the second input vanishes. The random three-dimensional checks also have many such cases.

The useful quantity is the *sum* of the two directions before any losses, in the order dual,
\[
 T_b(W,X)-T_b(W,U)+T_a(U,Z)-T_a(U,W),\qquad
 T_b(W,X)=\int_0^b {\bf E}(W-X-v)_+\,dv.
\]
My first proof attempt tried to compare the effect on the two terms using a joint law of \(X,Z,G,K\) where \(U=X+G,\ W=Z+K\). Four flags need not admit one simultaneous grading. It suffices to differentiate the intersection of the fixed cut with \(G_v\cap U_{t+v}\) in \(t\). The grade at the moving face \(u=t+v\) splits into the two images of \(X_t\) and \(G_{u-t}\) outside ties. This bounds the rate from above by \(|C\cap U_t|-|C\cap X_t|\). Integrating and translating gives a lower bound \(\langle G,W\rangle-\langle G,Z\rangle\), hence \(\langle G,K\rangle\). See `b14:hcross`. This needs only modular ranks, including on the order dual. The duality reverses scores, so the product to feed to the prime sum is \((D_i-A_i)(D_l-A_l)\).

For an offset-independent deletion probability \(\theta\), shorten the first integral to \(b'=(1-\theta)b\). Use the theorem on precisely those four flags, since the actual second increment lies below \(3b/4\). Rescaling a 1-Lipschitz integrand from length \(b\) to length \(b'\) costs at most \(b'(b-b')/2\). Thus the lost amount is \(O(\theta b^2)\) without any score difference between centers. On the main first powers this gains \(D_l/D_i\) relative to the crude estimate. It is important to retain the reverse direction. This is `b14:hroute`. The argument would not cover deleting the expensive offsets selectively.

## Keeping a single degree account

The degree loss of a join controls a specialized generic join that strictly contains the join of the two specializations. The same isogeny controls the ordinary errors and the remote errors on disjoint sets of primes. The paired version of the degree is
\[
 d^\sharp(X,N)=d_W(X)-\sum_p r(n_pX\mid N_p)-(W/T)\sum_p|N_p|.
\]
The last term is modular. The middle charge on a local pair has the right submodularity before saturation. Thus each comparison of two flags in a sorting sequence has a nonnegative saving after paying the remote excess, and the remaining saving pays the ordinary join excess. For several reads per prime one pays a multiplicity. The ordinary geometry has bounded multiplicity. At most 20 endpoints for each of nine translates, then four directions per piece, fit 2048. The factor \(2\max p_i\) is available because the two directions of a crossing also require a partner activation. Section `b14:hboth` through `b14:hadd` uses this to erase on the actual input and the projected sum while charging the true sorted sum.

A second issue is the product of ordinary erasure images. Exactness of an individual bar need not imply joint surjectivity. The comparison only needs this deficit on the *input*. For that input, one dense set of remote hits gives nearly the right weighted rank by the triangular incidence estimate. Reorder the cells to put each required macroscopic radial interval first. The difference between its generic projection and the original grades costs \(b(e_++3e_-)/(1-5\delta)\). Form the inverse image of the product of these projections on the finitely many ordinary radial pieces. Its reductions at the ordinary prime give the entire product by the integral decomposition and equality of lengths. Restrict back to the input and pay the common duration times the rank defect. The number of macroscopic intervals enters here. Replacing it by the number of remote cells would invalidate the scale argument.

## The mask window

Using literal \(n(F)\) on both sides gives the direct comparison `b14:hpay` with half the denied image in the objective. Its problem is the unknown response of all these masks to the high multipliers. The replacement uses a companion \(M\) and changes only the high charge to \(P=M+n(A)\) in flag notation. The same section still sees \(F=Y+A\).

For an incidence with the generic cut \(F_{\ge x}\) one must enlarge the local mask to \(P_{\ge x}+n(F_{\ge x})\). The increased allowance over a rank step \(B'\subset B\) is the difference at its ends of
\[
 \Gamma(P,N;B)=|(P+N)\cap B|-|P\cap B|.
\]
Estimating this by the whole image mismatch at each step would cost \(2D/s\) occurrences. Instead fix \(x=y+s-u\). Then \(y=x-D-s,\ldots,x+D-2s\) and the terms telescope from the first endpoint to \(x+D-s\). The remaining \(\Gamma_- -\Gamma_+\) is exactly the term needed at the low tightening after reindexing. This is `b14:hwindow`. It also works with nontrivial dependence of intermediate ranks on all other masks, since the replacements are bounded by the same two endpoints before averaging.

At one old step write \(B=\pi G_y,\ M'=M_{\ge y}\subset B,\ Y'=Y_{\ge y}\), and use the actual return \(C\) between \(L_-,L_+\). Compare the low objective `b14:hpairobj` to two pairs
\[
 (C\cap Y',M'), \qquad (C+Y',B\cap P_+).
\]
The point is that the high mask in the second test can only increase. The join excess of \(n(C+Y')\) is paid by degree. Outside \(B\) the extra rank of \(n(Y')\) modulo \(n(C)+B\) is subtracted back at the meet test. Inside \(B\) the missing portion is paid by \(\Gamma_+\). These inequalities hold without any assumption on the unknown return other than the order inclusions and section isogeny. Averaging the objectives over the interior thresholds keeps both competitors nested. The ordinary price \(K r(C\mid Y')\) is covered using \(k_0\ge bK\) and the width estimates on \(C+Y'\) and \(Y'\). A very negative degree of \(C+Y'\) is kept in its objective, with factor \(1-k_0/T\). Bounding that degree independently would require a hypothesis on arbitrary returns.

## Stopping with small scalar displacement

Use a rational tilt \(\lambda_0>0\) that can differ from the layout parameter \(\lambda\). The high maximization has coefficient \(H-\lambda_0(y-s)\) on rank, the low one \(\sigma_{iy}=H-\lambda_0(y+D_i+s/2)\) before the ordinary duration adjustment. The shift by \(s/2\) is forced by the grid step of the second moment. For a scalar score \(c\) relative to a score \(u\) on the same grid,
\[
 \tfrac12(c^2-u^2)+(D+s)(c-u)
   =s\sum_y(y+D+s/2)({\bf1}_{y\le c}-{\bf1}_{y\le u}).
\]
Consequently the terms in the arbitrary return \(C\) cancel, leaving the moment on \(Y\) and the actual high section price. This gives `b14:hnew`.

For the largest high optimizer, an increase in companion masks can only raise the selected cuts. Give the objective a small convex chord approximation to \(\tau_0 |G|^2\). A one-map loss bounded by \(\omega+e\) now forces a displacement of order \(\sqrt{(\omega+e)/\tau_0}\). Trying to impose a single tolerance \(e\) at every change is circular, since this bound can be much larger than \(e\). A change of the low pair is accepted only if the corresponding mean increases by more than \(\zeta\). The means are bounded above independently of the last frequency by the whole-slot degree and the score window. Hence there are fewer than a fixed \(d\) changes. Choose the budgets backwards from a final positive tolerance with \(e_0=0\) and
\[
 e_l+q C_b\Xi(e_l,\tau_0,\epsilon_c)\le e_{l+1}.
\]
First set the interpolation and width errors to zero and use strict inequalities. Then make both errors small. The scalar weights are summed before using Cauchy-Schwarz, so growth of the number of primes does not enter this recursion. The two comparisons at the stopping point are allowable because leakage is submodular, the new local mask lies in the current image and is above the old mask, and the probe itself has zero leakage. Uniform arithmetic upper and lower domains are necessary for this argument. Merely knowing that the initial coefficient cuts are admissible does not suffice.

I checked the asymmetric endpoint rule separately. With a prescribed lower high chain and lower low pair, one charges only the support over the successive grades of that chain at its *initial* companion masks. On the low side a third test joining the old pair with the seed covers the directed loss of the latter. The full-cut seed below zero and zero seed above zero gives the discounted support `b14:hcheap`. The two-prime decomposition `b20h:chunks` gives the sign of the unmasked price at the actual high inclusion by using consecutive images. Only forward integral actions are needed.

## The obstruction at the zero center

A high cut fixed by the two radial multipliers has a severe packing restriction. For slots of total mass \(m_E\), a section vanishing there injects into its first \(d=W-m_E\) digits because the complementary suffix of width \(m_E\) evaluates injectively. Translates beginning at \(0,d,2d,\ldots\) in the high tape are independent even if the *rest* of each section overlaps earlier translates. Eliminate on consecutive sets of \(d\) digits. The other prime acts as a unit there. The error from the last incomplete block is at most \(W^2/(T-W)\) per unit score span. This gives a cost for positive differences of marginal upper tails. It rules out using the unmodified translated trial comparator for the zero-center estimate under these tests. In particular the tail of the main band with very small ordinary amplitudes cannot be ignored.

An attempted repair uses a common two-score law on all copies. If \(H\) is a trial cut with positive centered pairing \(c(H)\), take its top half of the whole mass when \(|H|\ge1/2\). Otherwise fill to \(1/2\) by upper grades in the quotient by \(H\). Modularity gives at least half of \(c(H)\), up to one final grade. Selecting a level of the original trial by its centered pairing and amplifying the common two-score height recovers the original lower pairing. No point action beyond transport of the trial cuts and angular flag is needed for this repair. However the marginal obstruction is only the first obstruction.

A stronger restriction uses an auxiliary active profile of angular masks. In each copy \(c\) impose the *actual* quotients by the upper angular cuts at thresholds in \([-D_i+s,D_i+s]\). The critical width is the mass \(b(c)\) of that copy's imposed profile. Substitution of the mean width into one rank formula for all copies would be unjustified. Grade the high comparator by copies in increasing order of \(P_c={\bf E}b(c)\). Grade the simultaneous stock by the same order. At every threshold, separately in every grade, pack the kernel with stride \(W-b(c)\). The part of the stock not in the kernel is bounded by the projections of the actual low comparator cuts onto the imposed quotients. This gives
\[
 U_j-C_j^{\rm sec}\le -\sum_c\mu(c)P_c j_c+\epsilon .
\]
The right side is bounded by \((W/T)(\mathcal U(J)-j(B))+\epsilon\) by summation by parts on the coordinate prefixes, with \(0\le P_c\le W\). Thus even replacing all marginal laws by a common law cannot give the discounted zero-center criterion under the extra finite scalar symmetries. The obstruction applies to mixed high cuts and to either of the two section prices. No critical rank law on a point-translated comparator was assumed. It does not exclude a nonzero tilted center or constructions without the required comparator symmetries.

## Reading the remaining term on the actual local quotients

The objective recovers a horizontal weighted rank on the low cuts. To recover the ordinary pairings, weight the remote hits by \(\sigma_p=R'/p\). On a contributing cell with lower endpoint \(s_k\),
\[
 (1-\delta)s_k\le \sigma_p\le s_k .
\]
Apply the lower triangular estimate both with weight \(\sigma_p\) and with \(b-\sigma_p\). The latter turns the available unweighted upper estimate into the required new upper estimate. For the union and intersection of \(Y'\) with an angular cut \(E\), lower estimates alone suffice. Their negative degrees are bounded in mean by supermodularity. The join error is divided by \(T\), which may be chosen *after* all the finitely many angular prices at width \(W\). For a selected pair, the averaged symmetric difference between \(n(Y')\) and \(M'\), divided by \(T\), tends to zero. This proves `b14:hdirected` on the same returned list.

Changing the weight in the high short-thickness calculation is also important. It changes \((\log p)/R'\) to \((\log p)/p\). The coefficient of each copy is then \(P_c\) using the *unweighted* radial mean of that copy. The zero horizontal mean of `b17:trbalance` does not imply that this new mean vanishes. The angular chain in `b14:hcollision` uses full prefixes of copies at all copy boundaries and the small-price angular intervals within each copy. The two powers of each short-thickness test are included with weight \((\log p)/R'\) per prime. Their sum is bounded as the last frequency increases, which is enough for the same leakage proof.

On a generic cut \(G_y\), grade over these prefixes \(P_k\) and write \(X=G_y\cap P_k\), \(I=G_y\cap P_{k-1}\), \(Z=X+P_{k-1}\). After the actual specialization and angular quotient write an image as \(X^\circ\). Then the signed difference of the charge on \(G_y\) and the sum on its graded pieces telescopes into the sums of
\[
 \big(|X^\circ\cap P_{k-1}^\circ|-|I^\circ|\big)
       -\big(|Z^\circ|-|X^\circ+P_{k-1}^\circ|\big).
\]
Both parentheses are nonnegative. The negative sum is bounded by the excess rebate times \(\max_i p_i b_i'\), which can be a large factor. In the small algebra checks both signs of the *net* occur. Even an exact specialization on many inputs does not in general preserve meets after a further angular quotient. The distinction is relevant to `b25:allplaces` and `b25:movefixed`, whose neutral and charged subquotient conclusions have different hypotheses.

In `b14:hrankbudget` the only positive terms left, up to controlled error, are the deficit of splitting \(G_y\) over the translates of the short tape and the excess of the local intersection over the image of \(I\). The negative terms retain the cost of section packing, the tilted support slack, missing companion rank, the specialized join excess and the angular energy. This identifies where a quantitative elliptic input would have to enter. A partial lower bound for one positive term alone cannot be used as a lower bound for the net. I have no derivation of the required positive amount from independent rational points or from the terminal price comparison.

## Relation to other comparisons

The angular and high resampling estimates overlap the independent route in `teams/20/budget.tex`. The moving argument uses the later `b20h:tilt` and `b20h:chunks`. Conversely the short-thickness calculation `b17:trgraded` applies to displacements produced by `b14:hleak` by charging individual tests with the displayed weights. The original point-and-storage argument still uses one joint array, fixed before summing over either axis. The reductions here are an alternative comparison on the same types of ordinary and remote objects. They do not identify the constructed optimizers with the original terminal motions. The one-kernel test `b28:ukgoal` has a different geometry and remains a separate possible approach.


## Stronger target on the actual returns

There is a way to avoid imposing either upper estimate for the static comparator stock. Keep the moving calculation through the global and low telescoping steps. At the high change measure the grade rank against the actual section cut \(U_y\). Subtract its uniform rank \(W\alpha_k\) and call the expected difference \(t_k\). Then
\[
 \sum_k t_k=-\sum_i q_i {\bf E}\big\{\operatorname{tr}(C_i-F_i)+D_i+s\big\}.
\]
The \(H\) part cancels the low trace term exactly up to the layout baseline. The low pairing left over uses \(C_i-Y_i\) itself. The resulting test `b14:hexact` is evaluated on these actual arrays. It needs no separate estimate of a pullback of \(J\) to the section tape.

A useful sign check is `b14:hexactgain`. The new test exceeds the old one by five nonnegative quantities. They are the unused paired degree saving, the surplus over the static section comparison, the pairing gained by sorting, the surplus over the old-mask triangular inequality, and half the weighted squared return distance. When the comparator is concentrated on one high axis the static comparison can be especially wasteful, since a section in a quotient of a moving high cut may hit that axis without belonging to the static inverse image. The new test keeps precisely that contribution. The first-digit obstruction controls the old criterion only. The local rank decomposition can still be used by adding the five gains.

I checked the identity directly in 900 binary three-dimensional examples, taking \(f=e=\mathrm{id}\), one active slot, independent random signed flags on arbitrary bases, and averaging every allowed offset. In 887 cases the actual comparator gain over the static section estimate was strictly positive. This model checks the algebra on the changing sections. It is not a test of arithmetic height or the required size of the improvement in the elliptic application.
