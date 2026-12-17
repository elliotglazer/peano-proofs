# Rank tests for a block-swap path preserving flags and extra stabilizers

The [unflagged rank calculation](308-block-swap-rank-parity-2026-12-16.md) treats the entire anti-diagonal as one orthogonal block. This supplement gives the exact linear test after prescribed flags and commuting symmetries split that block. It is not a computation of the full flag of the actual Z-slot carrier.

## Input and classification

Work in a presented real inner-product coordinate model. The involution τ is identity on the diagonal, −I on the anti-diagonal. Require the comparison track to commute with τ, preserve each subspace of a fixed invariant flag, and, if present, commute with a finite orthogonal stabilizer. Orthogonality then preserves each successive orthogonal difference of the flag. Only the anti-diagonal differences need to move; keep the diagonal fixed. For nested flags use the common orthogonal decomposition. Do not apply this decomposition to unrelated noncommuting subspaces.

If the stabilizer is absent, every difference is an O(r) block. More generally, given a unitary Schur decomposition into real, complex and quaternionic isotypic multiplicity spaces, its independent compact commutant factors are O(r), U(s), Sp(t). The ranks below are **multiplicities over the indicated field**, not total real dimensions of the represented spheres. One only needs the supplied coordinate factors; this calculation does not compute that decomposition for an unknown carrier. In each negative factor the endpoint is −I. The following are the minimal positive numbers of translated copies for which a *suitable* path has a based null in these groups (omit zero-rank factors):

| Negative multiplicity factor | Path and possible first linear null |
| :--- | :--- |
| O(r), r odd | No path from I to −I in the identity component |
| O(2) | Paths exist; no finite translated multiple is null |
| O(r), r≥4 even | Two for r divisible by four, four for r=2 mod 4 |
| U(s), s odd | No finite translated multiple is null |
| U(s), s even | Two |
| Sp(t) | Two |

For a nontrivial product, any impossible factor obstructs the product. Otherwise use two when every factor allows two, or four when at least one requires four. This criterion is sharp in the stipulated linear group, not in a larger based mapping space.

## Proof and finite fillings

The real rows are the determinant, winding and π₁SO(r) calculations in the unflagged note, now applied separately to each difference or multiplicity. In particular total real rank divisible by four is not sufficient: an invariant flag splitting rank four as 2+2 defeats every finite linear filling respecting that split. Forgetting the flag permits the quaternionic two-plane contraction.

For U(s), the determinant of a path from I to −I ends at (−1)^s. If s is odd, its double has odd winding in U(1): lift the determinant to a real angle starting at zero; its first endpoint is an odd multiple of π, and translation by −I doubles that total angle. No positive multiple of such a loop is null. For s even, pair coordinates and choose the path diag(q, q^{-1}) in each SU(2) block with q along the upper semicircle 1→i→−1. This path has endpoint −I on the pair, and its double is the unit quaternion loop Q through 1,i,−1,−i,1 under SU(2)≅Sp(1). Contract by normalized interpolation into the j direction and right-basepoint correction, exactly as in the block-swap note. For Sp(t), on each quaternionic coordinate use the same semicircle in Sp(1) acting on the multiplicity coordinate; the same based contraction kills its double. Pair/block products of the fillings and the unchanged adjacent coordinates preserve the stipulated orthogonal decomposition. These explicit choices give piecewise semialgebraic witnesses; even-copy necessity follows because an odd translated concatenation still ends at τ rather than I.

For actual application, the full product equator must permit these rotations and the transported permutation track must agree relative to **all** its faces. The examples with rank-two real differences or odd complex multiplicities are negative tests for such linear homotopies only. They do not preclude a change of carrier, a genuinely stable comparison outside the linear group, or the ACA₀ strategy. Before using a scalar roof, identify the exact face and stabilizer constraints; an unflagged quaternionic filling cannot be reused simply by increasing its denominator.
