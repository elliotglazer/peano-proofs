# Sharper finite moving-weight bound in Smith–Toda §8.4

This sharpens one group-homological input of [the pinned manuscript, §8.4](308-smith-toda.md#L971-L1022), not the geometric comparison required to use that input. The [all-height OpenAI source](https://github.com/openai/math/tree/main/preprints/Finite-Smith-Toda-Complexes-at-Varying-Primes-September-23-2026) uses the weaker bound in Proposition 6.2; arXiv:2610.23215 is Angeltveit's separate V(4) paper.

Let p be odd, 0≤k<p², k=lp+b with 0≤b<p. Use the manuscript's Sylow and block-restriction calculation. For an even generator of sphere degree d, the cofiber of adjoining a distinguished sphere factor has zero ordinary mod-p homology if b>0; for b=0 and l>0 the first nonzero degree is exactly

    kd + l(2p−2) − 1 = kd + 2k − 2l − 1.

To see the precision, the restriction map is surjective; its cohomology kernel is the signed invariants on l copies of the positive multiplier-invariant cohomology of C_p. There is no connecting degree shift for this kernel. Write v for the cyclic degree-two class and u for degree one. Its positive basis is v^{j(p−1)} (even) and uv^{j(p−1)−1} (odd), j≥1. In tensor positions the stabilizer of a multiset acts by the Koszul signs. Any repeated identical odd basis member kills the invariant in that orbit, since its transposition acts by −1; otherwise the signed sum over distinct translates is a nonzero invariant (no division by the orbit size). Only one copy of the class of degree 2p−3 can occur; every other position costs at least 2p−2. One such odd class and l−1 copies of the bottom even class attain equality and survive. For an odd generator with b≤1, the known relative minimum l(p−2) is also attained: the multiplier's sign character selects the bottom odd class of degree p−2, and a swap of p-blocks acts by −1 for the block sign, cancelling its Koszul sign. With b≥2 the leftover transposition kills this row. An independent finite orbit/min-degree check covered 768 sampled l,p cases through p=127; the proof is the signed stabilizer argument, not extrapolation.

In the fixed moving weight β, the positive masses satisfy sum_i k_i σ(γ_i)=σ(β), hence

    sum_i l_i ≤ floor(σ(β)/p) ≤ C

on the same tail used in §8.4, not C separately for each factor. The only potentially losing types are killed z_{j,∅}, X_j, uncut z_{j,S} with |S|=1, and h_{j,∅}. All others have the claimed slope already from the uncut degree estimate. In a nonzero sector the even killed loss against slope 2k_i is 2l_i+1 for a nonzero multiplicity; the relevant odd loss against the extra slope k_i is 2l_i+b_i (with b_i≤1). So if N_crit counts just these types then one may replace the error in Eq. (28) by 2 floor(σ(β)/p)+N_crit, or by the uniform E=2C+N_crit. In an individual sector one can retain the exact sum of the two displayed losses and ignore absent factors. This deduction assumes the adjacent whole-module entries and the associated graded identification, just as the original estimate does.

For fixed indices in Eq. (29), μ=ν(λ)+m>0 and target t, impose p>C and 2pμ+2ν(δ)−2m−E>t for the connectivity contribution. The inequalities are for **this estimate only**: they do not make the module dictionaries, unit comparisons or signed detector uniform, and they yield neither a global prime cutoff for V(n) nor a TREE witness bound.
