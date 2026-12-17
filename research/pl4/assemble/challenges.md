# Tests at the interfaces of the final manuscript

17 December 2026 UTC. These are edited mathematical extracts from the last challenges within the author team, with the computations written out here by the integrating author. They refer to the [text identified in IK01](closing.md). The [claim register](../VERIFICATION.md) and [findings](../FINDINGS.md) retain the earlier readings and repairs. References PR-V in the [geometric tests](../review/price/positive.md) and the [Laurent tests](../review/price/valuation.md) are local to their respective documents.

## IL01. A change of meridian invisible on both ends

The applications review tried changing the lift of an interpolating translation in one self-match of [polygon 0](../geometry.tex#L373-L425). In coordinates of period one on both torus directions let
\[
        h(z,t)=(z+\chi(t)(1,0),t)
\]
on its strip, with $\chi$ a rational PL function constant zero near the initial end, constant one near the final end and affine between. Both end maps are the identity. But the new meridian goes once around a torus generator in addition to its old path. The change need not extend to a self-map of the filled product since inclusion into that product kills its meridian and is injective on the torus subgroup.

Consequently one cannot just erase this twist from every match and appeal to the two end maps. Instead take one interpolation and retain the band it actually carries to the polygon. The group computation in [§6](../geometry.tex#L592-L609) has already killed the torus group before reading the four meridians. On the algebraic side, use [the two ends of the transported band](../cloud-sweep.tex#L49-L65) to move the placement in the [cyclic Hom](../cloud-width.tex#L437-L462). A slot transfer in [§27](../charge.tex#L874-L904) occurs in the end collars. The empty band is fixed. The [comparison on the jets](../polygon.tex#L176-L196) is performed on the vacuum, using placements in the fixed collars. The ordered actions of other arguments are still those of the actual strip. Thus none of these steps needs the much stronger assertion that the twist gives the identity functor on a band.

## IL02. A puncture with four faces on the paste

An extreme test from the same review is a stellar subdivision of the edge $A=01$ on $\partial\Delta^5$, with the complementary simplex $D=2345$. The old support is $A*\partial D$, the exterior $\partial A*D$, and the interface $\partial A*\partial D$. Both exterior facets $F$ have four tetrahedra at that interface. In particular choosing a disjoint exterior **facet** would fail.

A vertex of [the terminal block](../linear.tex#L188-L200) is the barycenter of a flag containing the face $F$. There are at most five faces in the flag. The contribution of $b_F$ alone to each of its five barycentric coordinates is at least $1/25$. This lower bound persists on every simplex of the block, which therefore misses the entire interface. This is precisely the omission allowed in [the gluing proof](../assembly.tex#L141-L178). In a cone with new vertex $v$ and a boundary facet $T$ the same calculation applies to $v*T$. In the relative collapse after deleting that facet the coned pairs each contain $v$ and so acquire no additional coface from the old side.

## IL03. An incoming relation hidden in positive widths

Suppose a finite chain involving positive widths had boundary $a c_0+b c_1$ in the original closed calculation. The [forward map to fractions](../cloud-width.tex#L382-L395) sends it to a boundary. The two length-zero images are in the disjoint arguments, so injectivity of their **localized** comparison on cohomology forces the corresponding localized relation there. [The vacuum placements](../charge.tex#L947-L956) carry this relation to the scalar test by IK03–04. It gives $a+b x^2=0$ over the coefficient field with $x$ transcendental. Thus $a=b=0$. There is no premise about an inverse before localization. A similar relation at the puncture would give one at the closed value by ball filling.

The support review compared the multiplicities in this step. The three ordinary match triples have polygon labels $(0,1,0),(2,3,1),(2,0,3)$ and the cable entries have labels $(0,2)$. Their product of zeroth readings is $\tau_0^4\tau_1^2\tau_2^3\tau_3^2$, the product around the four slot circuits of lengths $4,2,3,2$. The two cable labels differ, so identifying repeated polygon variables does not annihilate the difference required there. The pants polynomial and the product of the two commutator discriminants at [the pin](../pins.tex#L80-L100) have nonzero constant terms $16$ and $64$ in the indicated tests. Use the two [coordinate circles at their common point](../../../releases/v1.27.0/pl4.tex#L2245-L2257) to fix a single free pair first. Basing an individual boundary circle can conjugate its word without changing its trace. Recomputing the commutator after unrelated conjugations of the two generators would not be justified. The sign of the lifted vacuum still needs [the two ordered calculations](../sew.tex). Multiplicities alone would not fix it.

## IL04. Two tempting tests of the coends

In the disk review consider successive rows with groups of positions $(12)(3)$ and $(1)(23)$, separated by a braid. Neither common disjoint footprints nor a vanishing assertion on the composite should be inferred. The [coarse row](../cloud-grid.tex#L437-L499) retains the output test with unrestricted argument $d$. For a placement $F$ and inputs $b_i$ its kernel is $\operatorname{Hom}(d,F(b))$. Contracting
\[
      \int^{(d_i)}\operatorname{Hom}(d,F(d_i))
        \otimes\bigotimes_i\operatorname{Hom}(d_i,b_i)
\]
gives that kernel by the represented bars. Natural endomorphisms in $d$ then recover endomorphisms of $F$ with the input naturality still imposed. Multiplication at unrelated placements uses the free variables in the larger disk, followed by the indicated placements. One must keep the intervening cuts until this stage. Substitution of a particular $d$ in the middle would lose the represented test.

A second test is a finite stabilizer of a stationary template in [§8](../../../releases/v1.27.0/pl4.tex#L3953-L4035). The shuffle $j$ commutes with permutations. An ordered retraction need not do so. For an equivariant choice at that template, average the retraction $p$ and its homotopy $H$ by conjugation under the stabilizer over the characteristic-zero field. Then $\bar p j=1$ and $\partial\bar H=1-j\bar p$. The condition $Hj=0$ when imposed is preserved. Only these linear relations are needed for lifting the comparison at the template. Multiplicativity of an average would not follow. Actual geometric loops and their effects on the arguments remain in the transport.

In the graph review, testing a representation by the unit alone could miss other simples. For [an edge](../cloud-graphs.tex) use separate incidence groups even if its endpoints will coincide. Test the coefficient comparison by each external product $X\boxtimes Y$ of finite objects and all weights. On the bar, evaluation on a represented input commutes with its direct sums and contracting gives $\operatorname{Hom}(X\otimes Y,\mathbf 1)$. On the function side evaluation at the identity gives this same map by the diagonal adjunction. The finite simples of the product group are included in these tests. Only then restrict to the vertex groups and take the unit test. The ordinary restriction comparison there uses bounded-below coefficients. This order matters independently of the $h$ truncations of IK04.
