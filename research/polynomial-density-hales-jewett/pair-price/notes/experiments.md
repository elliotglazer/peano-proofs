# Five working arguments and adverse cases

This is an edited mathematical reconstruction for the R35 handoff, made from the development arguments, TeX drafts and finite controls linked below. It is separate from the original working TeX snapshots. It does not purport to recover every discarded scratch calculation.

## PP-N01. A smaller singleton alphabet can create a spurious face

Fix a surjection \(b:L\to\{0,1\}\) with \(|L|>2\) and choose a section with image \(\Phi\) of size two. At length \(n\) take the response \(f_n\) which equals one just when every singleton is in \(\Phi\), independently of the pairs. Add the zero chart. These families are hereditary. Indeed an exterior containing a forbidden singleton kills the restriction and otherwise the block rule produces precisely \(f_m\). For the full product input the maximal uniform density in this family is \((2/|L|)^n\), but restricting to the section gives a full-density chart. The discrepancy remains for a one-word law required to agree at every input, since a forbidden singleton word forces the mean to be zero on the larger alphabet. Thus it is unsafe to produce a maximizing law on a section and treat its conditional conclusions as conclusions at the original alphabet.

The two-frame device in [pair.tex](../pair.tex) first takes the extreme law over the whole prefix. A failing template pair supplies one offending block, two fixed letters there, and a common positive fraction of offsets. Copying preserves the scalar product at arbitrary positive multiplicities. The stationary comparison uses only common exteriors away from this block. A genuine collision of projected bits causes no problem. The discrepancy is in the classes, so \(1-b\) can still be restored to the original first letter's bit by old switches.

## PP-N02. Why use two differences

At fixed baseline, the extra-copy phase has the form
\[
 H=E_{\epsilon,\eta}a(\epsilon)b(\eta)
      \prod_{ij}u_{ij}^{\epsilon_i\eta_j},\qquad
       |u_{ij}|=1,\quad |a|,|b|\le1 .
\]
Two successive Cauchy–Schwarz steps give
\[
 |H|^4\le E_{\epsilon,\epsilon',\eta,\eta'}
 \prod_{ij}u_{ij}^{(\epsilon_i-\epsilon'_i)(\eta_j-\eta'_j)} .
\]
For a row point \(x\), both signs in this last expression multiply the *same* row \(R_x\). A walk step has law \(\tfrac12\delta_1+\tfrac14\mathcal L(R_x)+\tfrac14\mathcal L(R_x^{-1})\). For example, with \(x\) uniform on the two-element group, conditioning on \(x=0\) gives return one and conditioning on \(x=1\) gives return one half. Total return \(3/4\) differs from \( (3/4)^2+(1/4)^2=5/8\) obtained by independently redrawing the row. This detects the error in [pair-00](../drafts/pair-00.tex).

The second difference also tests global phase. A row product \(F(y)\equiv-1\) has \( |E_y F|=1\), but the signed one-column test is \(\tfrac12+\tfrac12\Re E_y F=0\). Using the modulus would identify this row with the identity. Retaining the actual row functions is what makes the later pivot \(1/|H|\) count the correct group. See [the finite controls](../checks/check_pair.py).

## PP-N03. Covariance as a smaller witness

Suppose \(A\) is nondegenerate and \(|A|=|A^\perp|=\sqrt d\). A product of two independent complementary waves may have order \(|A^\perp|^2=d\), so induction on group order does not apply to that expression by size alone. Instead choose one common character of \(A\) at each site, decompose each marked reading into the corresponding components and multiply the components by the same phases for every mark. In a fixed character sector the new order is bounded by \(|A^\perp|\). A common Gaussian list acting on these components gives a smaller scalar at every marked reading. Conditional covariance recovers the original products exactly, and many independent copies recover the covariance in \(L^2\). The induction is applied to the *joint list* of smaller scalars before taking empirical covariances.

In the degenerate case \(E=A^\perp\), adjoining the whole dual of \(E\) can exceed the order budget. It suffices to attach partners for the radical. With \(H=\mathbb Z/8\times\mathbb Z/2\), standard diagonal pairing, \(A=\langle4\rangle\times\mathbb Z/2\), we have \(E=2\mathbb Z/8\times0\) and \(R=\langle4\rangle\times0\). A character taking \(4\) to \(1/2\) must take \(2\) to \(1/4\) or \(3/4\). One cannot demand that the extension have order two. Adjoin \(y\) satisfying \(2y=t\) for a suitable \(t\in E\) as in [px:complete](../split.tex). The resulting group has order eight, strictly below sixteen. The [finite example](../checks/check_waves.py) also shows why one must correct the constant term in the translated pairing.

## PP-N04. A character tests concentration without choosing a split

With \(C=C^\perp,\ E=\widehat C,\ y=\pi_C h\), the shifts on \(C\) leave \(y\) visible. Averaging over all of \(H\) instead would average \(y\) and lose the conditional information \(f_r(y+Xr)\). For an affine coset \(\mathcal L=l+U\) obtained from the large-energy set, write \(V_X=\{r:(r,Xr)\in U\}\), \(D=|V_X|\). Every nonempty fiber \(\mathcal L_y=\{r:(r,y+Xr)\in\mathcal L\}\) is one translate of \(V_X\). Attach an extra character \(t\) and sum its values on this fiber. If \(t\notin V_X^\perp\), the sum is zero. Otherwise the modulus is \(D\) and the phase only needs the fiber class in the quotient by \(V_X\). On the permitted affine set of \(y\)'s that class is affine in \(y\). This supplies purity without choosing an additive section. The lack of a section is real already in \(\mathbb Z/4\to\mathbb Z/2\).

There are \(|U|/D\) permitted outputs \(y\) and \(|E|^n=N\). If \(\mathcal L\) contains \(\eta N\) points with \(f_r(z)>\tau\), their score averaged over \(y\) is at least \(\tau\eta\). Against the event that the character sum has modulus at least \(k\), the centered score at fixed \(X\) is bounded below by
\[
  1_{D\ge k}\frac{1}{D}\left(\tau\eta-\frac{\kappa |U|}{DN}\right).
\]
This uses the actual posterior. It explains both the extra character and the need for positive frequency of large \(D\) with a controlled upper tail. See [affine.tex](../affine.tex) and [the finite check](../checks/check_affine.py).

## PP-N05. Keep an intrinsic diagram through finite edits

The vertical dimension of a shift–modulation relation records support information but moves under a shear. A family of relations with common comparison graph modulo finite-dimensional errors has a finite quotient diagram. A simultaneous shear transports that whole diagram canonically, including the intermediate spaces. Only the abstract diagram and, where necessary, its parity function should be frozen. Retaining the position of the vertical would amount to conditioning on the very intersection information being estimated.

The quotient must be built before arbitrary probing. In \(K=\mathbb F_4\), let the graph map on two \(K\) coordinates be \((x,y)\mapsto(y^2,x^2)\). Its largest \(K\)-linear subgraph is zero, since multiplication by an element \(a\notin\mathbb F_2\) would require \((a^2-a)y^2=(a^2-a)x^2=0\). A probe seeing only the first coordinate sends the graph to the full graph of zero, which has four elements. Taking its field core at this stage gives four instead of the one obtained by compressing the original core. The safe representation is the preimage condition in px:tagexp on the *original* relation, followed by testing the canonical defect spaces. This example concerns an unjustified order of operations and does not satisfy all the good-probe hypotheses.

Likewise a list of class coefficients \(u\) over \(\mathbb F_2\) does not in general make the diagonal matrix with entries \(u\) invariant under all \(P\) with \(uP=u\). The lift \(u^\top u\) has the same diagonal and is invariant. This matters when the correction is shared by all words. See [diagram.tex](../diagram.tex), [the diagram controls](../checks/check_diagram.py) and [the interface audit](../checks/review.md).
