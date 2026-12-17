# Smith–Toda, final check of the numerical constructions and the incoming boundary map

[Review and disposition](integration.md) · [Smith–Toda source at this review](assemblies/308-second.txt) · [Released paper](../releases/v1.0.0/308.pdf)

I reviewed the assembled file releases/v1.0.0/308.tex, SHA-256
d42cbdea35c606c5c7e57d7c2ae8e9656fd7f3ccfe83db7f22e893b98fc1f7ce.
Line references below are to that file. This pass started at 22:42:49 UTC on December 16, 2026.

I found no outstanding objection in the assigned passages. The example at lines 2721–2809 does give a nonzero group for every \(r\ge1\). Two short suggested clarifications are included below. Neither changes the stated result.

## 1. Which weight and which symmetric power

In \(R_1\), a monomial of weight \(p\gamma\) has
\(k w_0+\ell w_1+j\gamma=p\gamma\). Applying \(\nu\) gives
\(k+\ell=0\), so \(k=\ell=0\) and \(j=p\). This is a count of multiplicities in the topological associated graded. Applying the odd-square relation of the rational algebra here would incorrectly kill the whole example. The argument uses (4) and lines 2103–2113. Start above \(2\sigma(p\gamma)=4p\), where the filtration is stably zero, and descend to order \(p+1\). Every intervening graded piece is stably zero. The inclusion of order \(p\) into order zero and the projection to the order-\(p\) quotient are thus equivalences. The positive free sphere has nonempty supports, so the \(p\) ordered inputs have disjoint nonempty support in the free product. This permits the homotopy-orbit comparison even for \(p\mid p!\). The base unit comparison is harmless by flatness. There is no application of the fixed-weight averaging in (23) at the moving weight.

## 2. Sign row and local group

Put \(d=2p-3,\ b=pd,\ q=b+p-2\). For a cyclic generator \(g\) with odd boundary \(g-1\) and even boundary \(N\), the multiplier \(g\mapsto g^a\) lifts semilinearly in degrees \(2j,2j+1\) by the coefficients
\(a^j,\ a^j(1+\cdots+g^{a-1})\). The two differential identities follow from \(g^a-1=(g-1)(1+\cdots+g^{a-1})\) and \(N(1+\cdots+g^{a-1})=aN\). Thus the exponent in degree \(s\) is \(\lceil s/2\rceil\), with opposite sign for the inverse convention. The sign of the multiplier is \(a^{(p-1)/2}\) modulo \(p\) by taking the ratio of Vandermonde products. The \(p\)-cycle acts trivially on the sign module. Hence the first invariant is at \(s=p-2\), one dimensional, including at \(p=3\). Section 8.4 identifies it with the sign cohomology of \(\Sigma_p\), and field duality gives the homology dimension.

For the integral local sign module \(M\), write \(G=\Sigma_p,\ H=C_p\). On a free right \(G\)-resolution, transfer sends
\(x\otimes_G m\) to \(\sum_{uH\in G/H}xu\otimes_H u^{-1}m\).
The projection back multiplies by \((p-1)!\), a unit. The target in degree \(p-2\) is \(\mathbb Z/p\). Below \(q\), finite generation and reduction modulo \(p\) kill the local homology. At \(q\) reduction therefore gives exactly the mod-\(p\) line, so the transfer injection identifies the local group as \(\mathbb Z/p\). The orbit filtration is bounded below by \(b\). First Hurewicz gives \(\pi_q=\mathbb Z/p\) and \(\pi_{q-1}=0\).

## 3. Uniform cycles and the quotient of germ programs

In lines 2763–2779 the shuffle must be used on the group resolution and the entire permuted smash. A symmetric Alexander–Whitney inverse on \(p\) letters, or equivariant representatives of a basis of sign homology in the coefficient chains, would require separate justification. Neither is needed. One can insert the following after “degree” at line 2770.

> The two shuffle factors are the free group resolution and the entire smash power. The slotwise homotopies suffice by filtration by string length in the spectral diagram. For the coefficient orientation take the product of the sphere chains at the identity support. Choose representatives for the free group bar basis, so lifting a coefficient cycle requires no equivariant splitting.

The truncation with cycles at \(b\) is valid in each free bar degree and then by finite filtrations and union. The first horizontal boundary is zero in coefficient homology by the sign-row cycle equation, and subsequent obstructions are in coefficient degrees \(>b\). Finite searches for correction chains thus terminate, decreasing the bar degree each time. Along each backward quasi-isomorphism search jointly for a preimage cycle and a boundary witnessing the comparison. Mod-\(p\) chains here are reductions of the free local chains, as justified at line 3349.

At \(Fi=w_2-w_1\), the two spare slots give \(F_{p+1}S^{2p^2}\) in degree \(-2\), with parameter \(S^2\). Its stable degree is \(2p^2-2p-2=q\). Degree \(-3\) uses \(S^1\). Thus one uses ordinary finite positive probes throughout. A possible expansion of lines 2788–2790 is the following.

> Denote this program by \(g\). The scalar action of §4.1 gives \(D\to H_{-2}Q(R_p)_i\), \(a\mapsto ag\). Represent any class on the same probe by §4.3. At each prime dovetail the searches for a path comparing it with \(u g_p\) for \(0\le u<p\). One search succeeds, so a single numerical program returns the residue and the comparison path. This proves surjectivity. The kernel consists of the programs divisible by \(p\) on a tail, exactly \(\varpi D\) by ordinary division there. The degree \(-3\) probe admits a null by the same finite-source search.

This argument requires no oracle for choosing residues and no fixed germ of a single integer multiplier. In (20) the two-term cone preserves \(H_{-2}\) because \(\varpi\) annihilates that group and \(H_{-3}=0\). Every nonempty exterior word has positive \(\nu\), so its residual coefficient has negative \(\nu\) and is stably zero by the same effective filtration argument. The resulting vertex equivalences are compatible with unit insertions. Finite path pullbacks give the coaugmentation equivalence, and their fiber model commutes with the cone up to quasi-isomorphism. For \(r=1\) this already tests (29). This is the incoming transition. Formula (34) only requires outgoing transitions at and above the boundary.

## 4. Checks on the integrated numerical arguments

* Lines 1593–1608 place the common later stages before the universal prime and input tests. A disagreement between total numerical procedures has finite traces. The same table works for equality of simplices even for noninjective stage arrows. Homology equality remains a witnessed boundary assertion.
* Lines 2042–2085 supply the extra decision procedure needed for literal filtered quotients. Interior tags reduce preimage recovery to the residual coefficient at order \(i-\sum s_j\). An old simplex cannot acquire a new preimage through a new interior. This handles the filling rounds, unions and doubling and supports the numerical projections above.
* Lines 3373–3478 use path lifting for strict squares, opposite orientations of the two-edge circle for rotation, and actual integer maps on the integral cellular local unit. Finite sources and cylinders in the telescope give both the denominator and the further common clearing factor used in §11.
* Lines 3504–3565 compare products by the common interval refinement, allowing degenerate attaching faces. The comparison with graph singular complexes is natural for the prescribed maps. Padding the finite list of horn dependencies, then extending by graph horn retractions, preserves the old endpoints. In lines 3182–3204 the finite cone is suspended to \(F_bV\) before using the smashed (3a), and \(A_j=st,\ B_j=rh\) has the stated ratio. Ambient size and suspension bounds are taken after fixing the prime. Only the finite record of generator choices and paths needs a common prime cutoff.
