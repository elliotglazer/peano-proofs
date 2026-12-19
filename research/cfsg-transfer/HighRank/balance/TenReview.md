# Independent check of the split degree-ten argument

I reread the following texts with particular attention to the handoff from [TenLocal, Theorem H](TenLocal.md) to the semilinear form and the transfer. The hashes identify the versions checked.

| Paper | SHA-256 |
| --- | --- |
| [TenForm.md](../standard/TenForm.md) | 2f43ef5bb39913ffac6dbc3a3846b96d45c93bdbc4852ce030a3e83d3e6d6194 |
| [TenKernel.md](../standard/TenKernel.md) | ef67b8b76b3657249abd59639d81baa1cb8e0bc41c74e8a6ea2ae787a070eca8 |
| [TenMixed.md](../standard/TenMixed.md) | d68158bbeaaab95bcb22e2a0c07211f6a26fc2248df48060dd2efe4fd5df2e67 |
| [TenTransfer.md](../standard/TenTransfer.md) | 0196cfd9ff8f756a6946bbabaaca3e0a7b376812c62d54a02e3356682137af34 |

The argument passes these checks under the standard reduction and indicated smaller-section inputs. No property of an entire hypothetical ambient sporadic group was used. In particular the numerical ambient comparison in [Ten](Ten.md) is unnecessary. This audit checks the use of the smaller-section hypotheses, without re-proving the classification of those sections.

## Kernel and second singleton

At TenKernel §3 the Sylow group used for the kernel must be normalized by both commuting involutions. This follows from the odd Sylow count for a 2-group action. If it has order at least eight, the element of order eight used there need not itself belong to the kernel. Its square does, by index two. This is enough for the discrepancy argument. That discrepancy belongs to the invariant Sylow group and simultaneously to an odd group, hence is trivial. The possible central fourth power really is excluded at the second singleton, since the fourth power of an eight-cycle has four pairs, while a double has just two. The correction in the odd kernel works by taking an odd power after lifting, preserving the central fourth power. In the other case the transporter fixes the alternating subgroup on the remaining six letters, exactly the stronger exclusion in TenOuter.

The bound in §4 uses the index of the image of a fixed group in a central quotient. The two appearances of $|C_Z(t)|$ are legitimate. The kernel on $C_D(t)$ has that size. The obstruction to lifting a fixed point lies in $Z/[Z,t]$, of the same size by the displacement homomorphism on the abelian centre. Thus the enlarged fixed-group test has the stated parameters even if the full fixed group does not lift.

In §7, conjugating the outer involution by the second coset of the index-two subgroup in its transposition centralizer has the claimed displacement. It lies in the index-two subgroup since the action on the quotient is trivial. It centralizes the subgroup by normality and pointwise fixedness, and is not identity by the explicit fixed group. The only choice is the transposition. This is sufficient to distinguish the two candidate actions of the singleton. Neither the order-four conclusion for the kernel nor this test requires naming a particular central extension.

## The actual extraspecial group

The order 1152 in TenMixed uses the exclusion of the five-pair orbit by its stabilizer, including the realization of the two-regular-four type at the middle orbit. The period of the twelve distinguished points in (3) is unique after passing to the quotient by $u$. A possible nonzero period of the six-point union of punctured planes would either move a point to zero or into a mixed point. Thus $u$ is fixed without having assumed the extraspecial group.

The group of rotations $C_3^2$ is normal in the coordinate image. The triple-commutator identity in §4 is applied only modulo the central line where the commutator subgroup is abelian and the triple commutators are central. For independent vectors $v,w$, choosing a third independent argument kills the coefficient at that argument. This removes the obstruction on $R_0/V$. The two rotations then give an invariant complement to the fixed line by odd averaging. Its inverse image is the required actual $R$. The asserted nondegenerate pairing between its two four-dimensional sections forces the centre to be exactly the indicated line.

In §5 a nontrivial fixed coset above the central line in a larger invariant Sylow subgroup of $C_G(R)$ would interchange $t,tu$ and act trivially on $V$. Such an operation is ruled out by the zero-translation test, as required. For the calculation of $C_X(T_0)$ the fixed space equals the displacement space and equals $V/\langle u\rangle$. The lifted involution can be adjusted by the odd kernel to lie in $tV$. Its centralizer in $R$ is still $V$, so the adjusted lift normalizes $E$. This proves equality of the centralizers and gives the exact order 144.

## Recovery of the four-element field

In TenForm §2 the relevant pairing on the first four letters is preserved by the centralizer in the alternating eight of the specified double. On the other four letters the regular four is characteristic in the alternating group. Thus the stipulated centralizer in Theorem H indeed normalizes $R$. The action of $t$ has displacement rank four, so all clauses of H apply, including **the splitting over $A_5$** used in §6. This last clause is in [TenLocal](TenLocal.md) after the display of Theorem H and in its concluding transfer argument. I suggested naming the splitting explicitly in TenForm §2 since the bare quotient by the involution alone would not state it.

The displaced nonsingular vector is fixed modulo $s$ and has zero component on the opposite block by the independent rotation. Consequently its two possible lifts differ by $s$. The induced alternating five on the four-dimensional quotient is transitive on the fifteen nonzero vectors because the chosen three is fixed-point-free, as are all fives. A fixed point of either prime in an orbit stabilizer would violate this fact. In the six-dimensional orthogonal quotient the 35 singular points leave 20 outside the hyperplane of the nonsingular vector. The number $2+8\delta+k$ for pairs with both lifts of the first class, where $k=0$ or 6, is a multiple of five only at $(\delta,k)=(1,0)$. The parallel count for the second class forces six pairs in the final category. Thus the binary labels on singular summands are determined without assuming the determinant form. The remaining invertible summands are determined up to the indicated exchange by the two independent rotations. 

The two polarization identities in §5 give the scalar law $n(Sx)=\omega n(x)$ for multiplication by $\omega^2$ and $B_n(Sx,y)=\omega^2 B_n(x,y)$. Testing a binary quadratic difference on the hyperbolic basis, sums of nonpaired vectors and sums of two whole pairs proves that the only ambiguity is addition of the binary form. The subgroup argument in §6 uses the two independent rotations to exclude a graph of the two factors. The semilinear involution has nine nonzero fixed singular vectors over the four-element form, distinguishing its action from a family interchange with only five. Thus the centralizer index $144/36$ supplies both binary parameters.

## Transfer

TenTransfer §2 applies the fixed-space inequalities to every automorphic image of $R$ in the Sylow subgroup. In the critical rank-four case outside the two simple factors the image must contain both a semilinear involution and a nonidentity linear operation, since its intersection with the factors has rank at most two. The fixed space of the former spans over the larger field, so their common fixed binary dimension is strictly less than four. This proves characteristicity and the odd index by normalizer growth.

In §3 a central involution moved at a point of a faithful action of the extraspecial group of order 128 forces the point stabilizer to have order at most eight by total isotropy. The resulting orbit exceeds ten. For §4 the two possible permutations of $u$ at a conjugate of $t$ are **three or four disjoint transpositions**. The five-pair case belongs to the other class, and would have a nonsolvable centralizer. I suggested making the four-pair meaning of the term “full flip” explicit at that line.

After removing the odd kernel, the two representatives over a permitted involution are $x,xu$. If central displacement is nontrivial they are conjugate and there is no index loss. Otherwise the centralizer inside $R$ doubles in size. Both alternatives give the same lower bound $16|C_X(\xi)|_2$. This is the crucial factor in the two-active-factor exclusion, which needs $1024>512$. Finally the transfer uses odd index and the involution value on every fixed coset. It requires no identification of $G$ or fusion outside those cosets.
