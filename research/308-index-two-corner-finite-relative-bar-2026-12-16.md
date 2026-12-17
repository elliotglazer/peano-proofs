# Index two: exact finite relative bar at the repeated-label equator

This continues the [three-slot attachment](308-index-two-raised-coefficient-2026-12-15.md) and the [repeated-label loop](308-index-two-repeated-label-loop-2026-12-15.md). It computes the ordinary free-bar corner, not the actual stable or signed carrier of the paper.

Write the repeated coefficient symbol with named occurrences a₀, a₁. The boundary of `D_A∧a₁` uses the edge
`P→Q`, with P=(C,a₀,u,a₁) and Q=(C,u,a₀,a₁).
Exchanging the whole `a₀` past the z disk restricts on `∂D_z=u a₁` to `P→R`, R=(C,u,a₁,a₀). This follows by block substitution, rather than by independently choosing two singleton moves. The common `Bua` face is kept literally fixed. The corners Q and R have the same coefficient labels but distinct occurrences.

In the homogeneous bar, let T=(P,Q,R) and U=(Q,R,Q). Take the quotient by the right action interchanging the two a occurrences, with trivial action on the ordinary corner coefficients. Set e=[P,Q]-[P,R] and l=[Q,R]. Then ∂T=e+l and ∂U=2l, since the [Q,Q] face is degenerate and [R,Q]=[Q,R] in the quotient. Consequently

    e = -l modulo boundaries;
    2e = ∂(2T-U).

These are identities using only the two specified triangles, their faces and translates. The loop e is nonzero in the integral H₁ of the full free bar quotient: lift it starting at P, and the second edge, run backward with the copy swap, ends at the nontrivial translate of P. The homogeneous bar is contractible, so covering-space monodromy identifies this class with the nontrivial element of C₂. In particular, using T alone does not yield the relative integral filling. The formulas can be checked by deleting vertices, discarding consecutive repetitions, and taking the lexicographic representative under the simultaneous copy swap.

## Finite stable version and its precise hypothesis

For a trivially acted-on common parameter sphere K, the degenerate edge and the two translated nondegenerate edges in U give the usual reduced two-cell complex of BC₂, with 2-cell attaching to the 1-cell by degree two. After adjoining this one cell and smashing with K, the cofiber is the suspension of K/2. Thus, after inverting 2, there is an actual stable null of the named loop in this presented ordinary corner, relative to its base vertex. No further geometric rotation or adjustable spare axis is needed for this restricted statement. Equivalently keep the integral null for twice the stable difference, and represent division by 2 via the allowed odd-prime localization of the finite sphere source. The null concerns the track of the prescribed edges; it does not replace either edge or move the common Bua face. It does not give an integral unstable disk with the same boundary.

There is a useful warning for trying to identify this finite complex inside the positive model. For a cellwise strictly acted-on bottom coefficient module, the normalized C₂ bar has one copy in each degree with alternating differentials τ−1 and 1+τ, up to orientation. At an odd prime the trivial eigenspace has differentials 0,2,0,2,… and the sign eigenspace has −2,0,−2,0,… . Hence the sign sector of the **two**-skeleton has a surviving degree-two class; its cap first appears in the **three**-skeleton. The trivial two-cell argument cannot simply be recycled for an equivariant relative square. This last test is a chain calculation for the presented coefficient sector, not an obstruction in the full stable spectrum or a claimed action on the actual topological faces.

The next required step is to construct a map from the ordinary finite pair, with its named face maps and copy-swap action, into the actual positive stage and prove its restrictions agree with the two previously chosen actual boundary comparisons. Neither the word calculation nor localization establishes that factorization. The signed MU path before Euler inversion, uniform ACA₀ proof, and explicit cutoff are unchanged.

Reference for homogeneous bar and block substitution: [Berger–Fresse, *Combinatorial operad actions on cochains*](https://doi.org/10.1017/S0305004103007138).
