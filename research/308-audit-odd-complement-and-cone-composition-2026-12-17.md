# Smith–Toda #308: finite odd complement and two-step cone comparison

December 17, 2026. Local checks on (20) and (24), not an end-to-end audit.

## The literal odd-complement quotient

Let A=∂Q and let o be the apex. In the ordered simplicial model of §6.1 the inclusion in question is A×{o}→∂(Q×Q), with disjoint basepoints. Let B=∂(Q×Q)/(A×{o}). Its subobject B₀=(A×Q)/(A×{o}) contracts to the basepoint by b on the second coordinate, retaining every point of the collapsed subset. All maps and the contraction are equivariant. The inclusion B₀→B is a simplicial monomorphism. Collapsing B₀ gives an underlying equivalence by gluing along that monomorphism, and the quotient is literally (Q/A)∧A₊ by the two-face pushout. Thus the literal J→J₂ has cofiber T∧J via a uniform equivariant comparison of finite labels. After smashing with a fixed free spectral test and taking its EG resolution, this is the same relative monomorphism/quotient comparison on each free orbit cell. In particular no comparison between separately chosen radial collapses is needed.

On dualizing, the fiber is T⁻¹J^∨. With the draft's signed evaluation, Wᵢ has T-exponent d(λ)−2m; d(λ) is even, including for signed λ and the degree-zero generator. With Wᵢ^∨ the exponent of this fiber is 2m−d(λ)−1, odd. This checks the actual geometry and parity needed at (17); the pair-evaluation equivalence on the actual modules and (18)'s identification of products are separate. For J₂→J₄ the same calculation uses Q² and gives T²∧J₂ instead. In particular it must not be substituted into the odd-vanishing argument.

## Composing the cone maps in (24)

Keep the paper's convention: d(x,y,z)=(a,b,πa), with πx=z and ιy=z−c. Use f with edge homotopies Hπ,Hι and correction (u,v,w), then g with Jπ,Jι and correction (U,V,W). The composite old maps have edge homotopies g_GHπ+Jπf_A and g_GHι+Jιf_L. Substitute the formulas for a', b' and c': the three corrections for applying the cone formula once are
`(U+g_Au, V+g_Lv, W+g_Gw+Jπu−Jιv)`.
For the last coordinate the extra terms use
`Jπ du−Jι dv = (π''g_A−g_Gπ')u−(ι''g_L−g_Gι')v−d(Jπu−Jιv)`.
On the side disks the maps agree. On the G disk, the actual composite minus the map given by the one-step formula is
`(π''g_A−g_Gπ')u−Jπdu = d(Jπu)`.
Thus the comparison of these G maps is a homotopy supported on the named disk with value Jπu in the old part. It is not strict compositionality. Neither that homotopy nor the sign computation by itself realizes the whole triple in (24).

For the next check, use the explicit double-mapping-cylinder of the two maps from the generating sphere to A and L, keeping one edge into G between their projections. If q-specific lifts are made on a positive free source, require that on old boundary cells the projected prism and the prism of the projected map are the *same simplicial map*: postcomposition with a strict filtered map sends the same `(cell, interval parameter)` label to the same simplex before normalization. This establishes the formal naturality test where the maps are strict; it does not supply the strict/tagged positive comparison through the actual graded quotient and common replacements. That is the remaining mixed-diagram check. No formalization, cutoff or TREE bound follows here.
