# Conditioning, quantitative choices and downstream use

This continues the [separation review](01-bridge.md) on the [identical inputs](01-SHA256SUMS).

## HB-04. Size consistency and the forcing trap

For a general variable forcing a single zero bit can change its mean from \(1/2\) to zero. Law preservation for the particular operators used here follows by averaging the normalized indicator of a prescribed pattern over \(N\) disjoint copies, with variance at most \(2^k/N\) for \(k\) prescribed bits. A root variable is fixed by all the relabelings. A variable marked on a fixed finite set is fixed by the relabelings away from those marks. In the second case each of the prescribed bits must have at least one endpoint outside the marks. Then copies reusing all marks still have distinct bit sets. For bounded tests of any finite vector of such variables, the pairing is unchanged on every copy, so the joint law survives. Truncation removes the bound on integrable tests.

This supplies the full forced \(L^p\) bound in (B4) by the sum \(C_0\) of absolute detector coefficients, even at fixed letters. It also supplies the consistency needed by the atom proof. In reducing \(n\) to \(s<n\), the old marks are the anchors and the first \(s\) fresh sites. For each of the finitely many internal words and letter tuples on those sites, use the wave defined with the \(s\)-site crosses. The remaining extra crosses are common to this entire vector after the remaining letters are fixed. Their edges each have an endpoint outside the old marks. Hence forcing this whole additional set preserves the vector's joint law, including all first-\(s\) letters and bits. This proves the exact consistency of all first-\(s\) table entries, also after any prescription among these bits. It would be false to assert the stronger statement that all the \(c^{(n)}\) are restrictions of a common independent array.

## HB-05. Separation, including explicit tolerance choices

For any fixed final \(m\), let \(L_m=2^{m(m+1)/2}\) and \(b=E_Jw\). At a given eligible state and list, take the minimum of \(\min(1,1/b)\) over its entire orbit. Each toggle of a logical cell subset is a permutation preserving \(w\) times the underlying law. Therefore
\[
 E(w-w')\le L_m E\big[w(1-\min(1,1/b))\big]
 =L_m E(b-1)_+\le L_m\epsilon,\qquad E_Jw'\le1.
\]
No positivity of \(b\) at a fixed point is needed, since zero contributes nothing. If \(\epsilon\le1\), the loss against \(g_n\overline Z\) is bounded by
\[
 \|Z\|_{2,w}(L_m\epsilon)^{1/4} 2^{1/4} G_8,\qquad
 G_8=\sup_n\|g_n\|_8 .
\]
Indeed the squared loss after the first Cauchy bound costs \(E(w-w')|g_n|^2\). Apply Cauchy again using \(Ew |g_n|^4=E b|g_n|^4\le2G_8^4\). The equality requires \(g_n\) independent of the list choice at each fixed state, as holds in (B3).

For each anchor word and each fixed letter tuple, let \(T\) impose those crosses, that word, and the final configuration of the \(k\) fresh auxiliary loops from the empirical approximation to \(F^{s,t}\). Their normalized initial indicator \(L\) has mean one and is at most \(2^k\). The initial loops are ignored when forcing the final configuration. For each root-measurable integrable \(U=U(f,V_2,\ldots,V_D)\), flip averaging on just those loops and HB-04 give \(E L\,U[T]=E U\). This identity concerns the unweighted law. It cannot be used as an exact identity after reweighting. The proof instead uses \(E_Jw'\le1\) for nonnegative terms, and
\[
 E L(1-E_Jw')\le 2^k(1+L_m)\epsilon
\]
for the bounded indicator. Both \(L\) and the prescriptions are independent of the fresh edit in the sense needed here. The cross prescription depends on \(h\) but never on the list \(J\), and the law calculation is performed at fixed \(h\).

For a table in an eligible orbit, put \(P_j=\Pi_{<j,m}\), \(R_j=f-V_j\). Then
\[
 \|P_j R_j[T]\|^2=\|R_j[T]\|^2-\|f[T]\|^2+\|P_j f[T]\|^2
\]
on that orbit, by hereditary membership of \(V_j[T]\). Sum over \(j\). The last terms are bounded in sum by \(M_m\) because the whole table is pair-free. Integrate with \(w'L\). The first terms cost at most \(\sum E|R_j|^2\) by the cap. The middle terms regain \((D-1)E|f|^2\) up to the error in the last display times \(D-1\). Consequently the upper bound for the weighted sum of the left sides is exactly
\[
 M_m-M_*+(D-1)2^k(1+L_m)\epsilon .
\]
Each orbit has uniform conditional measure under its invariant weight, so the norms may be evaluated at the actual word. Thus (B12) follows by Cauchy with a further factor \(2^{k/2}\|Z\|_{2,w}\). The detector eliminates \(V_d\) using the same auxiliary settings, \(L,w'\), and \(Z\) throughout its sum. For each fixed \(n\) the forced averages converge by boundedness of forcing. The marginal cap then makes the error in the \(w'\)-norm at most its unweighted error. No convergence rate uniform in \(n\) of these averages is required.

Here are possible rational choices giving the advertised quantifier order. Given \(\xi>0\), take \(U=\sum_k\sum_{s+t=k}u_{st}F^{s,t}\) with
\(\|Y_\lambda-U\|_2<\xi/(4C_0)\) by (P4), with a finite sum over \(k\ge1\). Define
\[
 A=1+C_0\sum |u_{st}|2^{(s+t)/2},\qquad
 B=1+C_0\sqrt{D-1}\sum |u_{st}|2^{s+t}.
\]
Use \(m_0\) with \(M_{m_0}-M_*<(\xi/(4A))^2\). For each \(m\ge m_0\) take
\[
 0<\epsilon_0\le \min\left\{1,\ 
   \frac{\xi^2}{16B^2(1+L_m)},\
   \frac{\xi^4}{512L_m(1+G_8)^4}\right\}.
\]
Splitting the square root in (B13) by subadditivity, the two resulting terms are at most \(\xi/4\) each. The \(U\) replacement and the lost marginal mass each cost at most \(\xi/4\), all relative to \(\|Z\|_{2,w}\). Larger rational upper bounds for \(A,B,G_8\) suffice. The criterion is uniform over all larger input lengths, list laws and block sizes. In particular the block size may be chosen after this tolerance. A negligibly small scalar error in comparison to \(m\) alone would not be sufficient if a fixed positive power of \(L_m\) were overlooked.

## HB-06. Weyl and atomic interfaces

In [the Weyl convention](../arrays/b-waves.tex), the coefficients use counting norm, and the letters use uniform probability. At fixed \(X,c\),
\[
 R=\sum|c_a|^2=E_h|g_X(h)|^2,\qquad E R^j\le E |g_X(h)|^{2j}.
\]
For an orthogonal direct summand \(A\) of \(H\), the splitting \(q(u+v)=q(u)+q(v)\) on \(A\oplus A^\perp\) follows directly by \(B(u,v)=0\). Under a block edit \(X\mapsto X+JDJ^\top\) the phase difference is \(P_D(J^\top a)\), including loops, by the ordinary-sum identity in HB-03. Thus a supported probe with Fourier labels in \((A^\perp)^m\) on the edited word has a lower table. If \(\Pr(U_A(c)\ge\tau)\ge\tau\), [the mixture argument](../arrays/b-mixture.tex) uses only the fourth moment for truncation and obtains norm \(\le\sqrt2\) with real pairing at least a constant \(\rho>0\) independent of \(m,\epsilon\). Choosing \(\xi<\rho/\sqrt2\) in (B6) first excludes this. The sixteenth moment then gives \(E U_A(c)\to0\) by \(U_A(c)\le R^4\), uniform boundedness of \(E R^8\), and Cauchy–Schwarz on the exceptional event.

The active label tables there are on \(X,h_1\) and exterior data. The uniform probe projection on \(h_2\) at each such point costs at most the index cutoff \(I_0\) on the active event. Choosing \(I_0\) after \(\epsilon\) and the balance tolerance after \(I_0\) avoids any assumption that this index is uniformly bounded. Recording all finite active tables for each \(X,h_1\) before sampling these bits and letters is allowed by exterior independence. The selected orbit cannot move the exterior. These facts justify the use of [the balance theorem](../arrays/b-statement.tex) even if the original coefficient law is not finitely supported.

In [the atom argument](../rank-recurrence/binary.tex), the following uses of (B3)–(B6) are essential.

* Lines 62–115 can use a simultaneous simple vector approximation independent of fresh bits and letters by averaging over their flips and letter shifts, then over permuted versions. Each coordinate error is at most \(2^{-2^n}\) in \(L^{4n}\), hence the entire wave is controlled uniformly over all assigned bits and letters at any fixed eventual moment, with factor \(d^n\). This transfer controls finite sums of fixed moments on all label subsets, including a specified prefix. It does not assume that threshold classifications or inter-dimensional consistency survive rounding. In the weighted pairing the error is at most \(\sqrt2\|g-\tilde g\|_4\|Z\|_{2,w}\). A simple auxiliary variable fixed by the fresh flips can be retained as exterior data. This is the sense of “independent of the bits” in (B5), where the bits are the **fresh matrix**. It need not be a function only of \(c\). Alternatively quantize the actual \(c\) with a sufficiently fine clipped rational mesh and zeros outside an expanding box. A bound on \(E|c_a|^{8n}\) supplies an explicit tail threshold simultaneously in the finite list.
* Lines 118–143 choose a block list inside the largest label class by changing its density relative to the independent base law. On this class \(\sum r_i=0\) for size \(d\), since every character order divides \(d\). All block sums of actual labels are therefore in the proper subgroup \(D^\perp\), for the selected nonzero translation subgroup \(D\). The variance estimate is uniform over exteriors at fixed \(m,d\) by construction. Selection depending on the coefficients is paid for by the weights.
* The prefix comparisons at lines 220–246, 558–582, 646–697 and 770–789 need HB-04 with the entire first-\(k\) letter table. For the tail mass inequality, summing \(|Y_b|^2\) over extensions drops cross terms by translation averaging in the remaining letters. The additional averaging over \((C^\perp)^{n-k}\) does this as well since \(C\le C^\perp\). Projection gives the displayed \(J_k-J_n\) bound, and positivity controls the difference between a squared sum and a sum of squares. Conditioning at an already fixed patch is legitimate before these operations. At lines 782–786 a maximum moves *inside* the tail-letter average for an upper bound. Neither argument needs a coupling of all coefficient vectors across \(n\).
* Lines 294–394 use \(z_r=y+Xr+\operatorname{diag}(X)\beta\), where \(\beta=q|_C\) is additive on isotropic \(C\), possibly of order larger than two. For an edit, the change at \(J^\top r=0\) is exactly \(J\operatorname{diag}(D)\beta\), which need not vanish. Thus retaining all shifts at lines 927–940 is necessary. The selection criterion ensures no nonzero block label can hit on any point of the orbit. Membership of the remaining hits depends only on logical loops, and all cross phases have labels in the strictly smaller \(C^\perp\). This gives an (E1) table, even though the pairing there is generally degenerate. The same term in the affine update at lines 478–506 accounts for arbitrary \(\beta\).
* Lines 535–543 use the bound in (B4) **at fixed \(X\)** uniform in \(n\), including arbitrary prescribed patch values. The low-energy branch chooses \(m\), then balance accuracy, then truncation and finite factorial count orders, then the list size \(a\), then the late dimension \(n\). Terms requiring \(n\) large for fixed \(a\) include the potentially enormous reciprocal eligibility factor. The binding bound from (B6) has precisely this order and allows all such weights. Independent uniform half-marks for the common zero shift in a double-list comparison give mean factor one in the two reweighted products. No independence of the unmarked counts is required.

## HB-07. Coding and verdict

Each forcing is a finite sum of cylinder translations with indicators. Arbitrary common finite assignments and the products tested here are expressible by number-coded arrays. The limits defining \(\Pi_{<j}\) need the decreasing scalar norms at a single level of comparison. The moment extraction at order \(p\) uses one and the same rule with auxiliary cutoff \(D'>d^{p+1}\). Increasing \(p\), \(m\), the orbit enumeration size or the number of templates thus changes the lengths of lists and scalar thresholds. It does not require a new iteration of comprehension per unit of these parameters. Simultaneous choices inside finite menus use ordinary induction and the displayed bounds. This is the arithmetic level of this bridge, relative to the incoming hierarchy and downstream balance/atom calculations.

I found no unresolved mathematical failure in the bridge on the indicated versions. One editorial precision is useful at (B5): “Auxiliary coordinates independent of the bits” should be read with the **fresh** bits and with such coordinates held fixed by the edits, as above. This ensures the transfer of approximants formed by averaging over fresh flips in the atom argument. No extension of (P6) to arbitrary additive edits is involved.

