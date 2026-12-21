# Finite planar unit-distance graphs

The notation is that of Peano Proofs v1.46.0. The ambient graph of a finite plane set has every unordered unit pair as an edge. Its minimum possible order for chromatic number six is $n_6$.

## Results

* [Complete upper manuscript](double.tex), Theorem 1, Corollary 2 and Sections 3–6. For every nonnegative integer $e$, let $m=\max(2^{21},3e+1184)$, $h=\lceil\log_2 m\rceil$ and $J=63\cdot2^{44}+2^{39}h$. The explicit algebraic generator has order and defining polynomial heights below $2^{2^{J+1400m+4}}$. There is a rational probability on its unit pairs with agreement above $2^{-e-21}$ for any labelling with $1\le k\le5$ satisfying the periodic square-grid input $\mu_k\ge2^{-e}$. The input is discharged for five labels by the project theorem on rectangular colourings at $e=259025$. This gives $n_6<2^{2^{2^{50}}}$. A finite search specifies a minimal induced graph. Its vertices have not been enumerated.
* [Complete lower manuscript](lower.tex), Theorem 1 and Sections 3, 4 and 8. Every finite set of real planar points requiring at least six colours determines at least 459 unordered unit pairs. For a subgraph, apply this count to its unit-distance completion. The vertex lower bound remains 85.
* [First selection argument](rotations.tex) attains the superseded upper bound with top exponent 54. [Overlapping intervals](windows.tex) gives the subsequent cancellation argument, included with the new choice of parameters in the complete upper manuscript. [Short lower paper](pairs.tex) gives the new lower calculation with the previous results cited by section.

The arithmetic changes concern the plane only. The original ambient averaging conventions, algebraic coordinates, assertions about higher dimensions and their source qualifications remain those of v1.46.0. The lower estimate counts distinct unit pairs once, independent of order. All logarithms in these results have base two.

## Scope of verification

[Inventory and findings](INVENTORY.md) · [Research guide](RESEARCH.md) · [Working mathematics](NOTES.md) · [Final arithmetic](audit.txt) · [New geometry](checks.txt) · [Inherited checks](inherited.txt) · [Hashes](SHA256SUMS)

The calculations are finite rational or integral author checks. The generator uses exact algebraic comparisons. No formal verification, fresh independent referee decision or expanded graph is claimed. The single-exponential target $2^{\mathrm{poly}(e+2)}$ remains open. The transfer still uses an exponent linear in $m$ inside the outer two powers. No rigidity hypothesis is used in the new results.

This is a local handoff for the maintainer of Peano Proofs. No release number, commit, tag or upload has been assigned here. The intended public contents are the two full revised articles and their proof and research records. Earlier sources and tags must be retained. No builds were made in this work package. The maintainer must still compile and visually inspect the full PDFs, update the repository index, check the assembled links and record release identifiers. The source files here do not assert that those publication steps have occurred.
