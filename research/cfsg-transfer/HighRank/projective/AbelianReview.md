# Independent check of the abelian Sylow reduction

Reviewed 2026-12-18. The following SHA-256 values identify the texts.

| File | SHA-256 |
|---|---|
| [AbelianFusion](../lifting/AbelianFusion.md) | 490B475F8CC3A03E3FBAAD2410780B84681B085BCC7D303A7D7B190ED3E02ED1 |
| [AbelianSlots](../lifting/AbelianSlots.md) | 7AB69D4DE58899F42FBDA8E7D8F26696F961913EB7134C93F89013C3E9357144 |
| [AbelianSylow](../lifting/AbelianSylow.md) | E093649083A90BCD4E61FCC24B74E732476F926ADD3B1E2002545A9C720D35C4 |
| [EightBalance](../lifting/EightBalance.md) | 50D95587ABFC07F57FDF9140FC7B21C68A073A74975104DD85BA0AB96BFCF8D4 |
| [01-eight](01-eight.md) | EF2B133988ED69518645296A0A063EFB2B82E1A765F7E6B38CB87545890ACA70 |

No unresolved error in these implications. I used the stated OddSpan, WeakBalance (1), EightBalanced (1), QuadraticAction (2) and Parts I–III as prior results. This check concerns the reduction and the input into 01, independently of the subsequent character and recognition arguments.

## 1. Fusion and transport

In AbelianFusion §2, the central scalar group contains the commutators of the indicated nondegenerate space. Its order-\(p\) subgroup acts faithfully over \(K\). One weight on the isotropic preimage has at least \(p^a\) translates. The order-\(p\) lift exists even at \(a=1\), by the linear power map into a cyclic group modulo powers. Conjugation by \(W\) supplies all \(p\) eigenvalues with equal multiplicities. The covering inequality already fails at \(p=3,a=1\), since \(16>27/2\). For complementary moving spaces the graph calculation at \(k=8\) gives either at least five neighbors per row or seven on one row and three on every other row. In the four-dimensional exceptional calculation the Sylow-five count divides nine and is one modulo five. For rotations fixing a vector the field order bound and fixed dimension give the sole noncommuting dimension three.

In AbelianSlots, rank three of a smaller simple section calls only for (1). For the automorphism calculation the prime-field three-cycle kills the possible odd central displacement on \(N_J(V)\), and the correction of the binary cocycle belongs to \(\langle u\rangle\). The two adjusted subgroups then generate by the commuting graph test. Transfer kills the intersection of \(Y'\) with the central \(D\), which justifies simple lifts at this stage in \(X_x\). Simultaneous transport through an odd kernel follows by Sylow conjugacy on the inverse image of the elementary subgroup. The copies of each retained simple factor coincide in the common odd quotient, since they are simple direct factors indexed by the same nonzero moving space. Thus the actions used for the several \(b\)'s in AbelianSylow §§2–3 agree where required.

## 2. Actual lifting and the final normalizer

The maps of AbelianSylow (3) use WeakBalance at rank two as well. They kill displacements for the entire fixed summand \(B_V\). This is essential to (4), where the normalizing element need only fix one \(b\) and preserve its indicated component. The exception \(A=T\oplus V\) in §5 uses the normalizer acting externally on the generated subgroup. All three odd tori lie in its simple subgroup by inversion. In the close parameter comparison the inequality is already strict at eleven, \(132<144\). In §6 the involution power of a product of representatives with disjoint supports fixes both. Its local odd kernel is centralized by \(y\) coordinate by coordinate by (3), so the odd residual inverted by \(y\) vanishes. This is what supplies at least three summands before §7.

For (12) the other factors in the intersection with the terminal product occur coordinatewise, because \(B_V\le P\) preserves every factor. This includes a retained internal four on another summand, whose whole Sylow is contained in \(B_V\). Each of these other centralizers is soluble by central Sylow transfer. For (13) the same actual \(K_V\) centralizes \(b\) and \(c\), and (12) at \(c\) makes it fix the \(T\)-coordinate on \(U_b\) by (4). Injectivity after (11) gives elementwise commutation. Hence \(\pi_b^{-1}(J_{V,b})=K_V U_b\) with commuting factors. The terminal derived subgroup really is \(K_V\), including when its odd center is nontrivial. Mutual normalization for different \(V,T\) now gives a central displacement, killed by perfectness.

In §8, a normalizer of one complement need not preserve every other complement. For \(h\in C_{U_x}(B_T)\) use a common \(b\) and the fact that \(h\) fixes \(V\) pointwise. Its image preserves the unique simple factor containing the nonidentity members of \(V\) at \(b\), so it preserves the terminal derived preimage. To supply the internal component at \(x\), the image of \(C_{K_V}(x)^{(\infty)}\) in \(X_x\) is perfect and projects onto precisely that factor. The odd core of \(C_{X_x}(b)\) centralizes its whole terminal product by normality and trivial intersection. The preimage of the desired factor in this centralizer is therefore its product with a commuting soluble group. Projection of a perfect group into the soluble quotient is trivial. This puts the whole component itself in the final normalizer and proves the graph contradiction.

## 3. Order eight

AbelianSlots (6) in rank three leaves a rank-one \(D\) and an elementary Sylow four on the unique simple factor. A nontrivial \(2P\) would give a globally fixed involution. EightBalance §7 splits off the central point first in \(X_t\) and supplies the odd field quotient. Its §§2–6 must still be used. The distinction matters since 01 §2 needs an actual normal subgroup of \(H_t\).

In that proof the three kernels on \([P,v]\) have equal index and cyclic symmetry, so one inequality gives the full ordered-pair conclusion. The contradiction for proper full fusion uses a smaller simple section with a nonzero odd core in an involution centralizer, hence is an induction on exactly the stated hypothesis. The outside marks in §4 force the distinguished point on the plane. A rotated witness is detected by any invariant Sylow in the odd core, via the normal preimage of the linear intersection. In §5 the final lift correction in \(C_K(E)\) is necessary to obtain pointwise centralization of \([P,v]\). In §6 the set of Sylows normalized by \(P\) is a single orbit of \(C_K(P)\), of odd size, so the subsequent invariant choice requires no global invariant Sylow theorem. At \(q=5\) the failure of balance cannot start since the torus and field group are trivial.

The conclusion \(U_t=1\) gives \(L=S_t\triangleleft H_t\) with \(C_{H_t}(L)=\langle t\rangle\) since field automorphisms act faithfully modulo inner automorphisms. The parameter and odd outer hypotheses of 01 §2 are exactly satisfied. No recognition of the ambient simple group of order-eight Sylow type occurs in this reduction.
