# Odd zeta values in Peano arithmetic

Started 17 December 2026 UTC. This work is a proposed paper proof subject to tracked author verification. The companion [bounds directory](../bounds/) contains the interpolation, scale and numerical statement work.

## OZ-01 — Target

For a variable natural number $k$, prove in first-order Peano arithmetic one arithmetic sentence separating from zero every nonzero integer polynomial on the tuple
$$
       \pi,\ \zeta(3),\ldots,\zeta(2k+1).
$$
For $k=0$ the tuple is just $\pi$. A polynomial is a coded finite list of exponent tuples and signed integer coefficients. Combine like terms and delete zero coefficients before testing nonzeroness. Give one primitive recursive bound depending on this input, including the arity, for the reciprocal of the absolute value. The arithmetical test and conventions for reading the real numbers are part of the theorem. The conventional algebraic independence assertion follows.

## OZ-02 — Proof strategy and boundaries

The strategy is a single marked system of ordinary loops based at $-1$, viewed on the line with $0,1$ removed. The desired period matrix has entries $2\pi i$ and $(2^n-2)n!\zeta(n)$ for odd $n>1$ in a representation of a weighted affine group. A finite Kummer calculation, truncated word comparison and interpolation should suffice for the needed orbit estimate. We use an active line at a single point. The size of the polynomial is included in the scale.

The argument may use identified parts of the earlier project proof [Primitive Recursive Schanuel in Peano arithmetic](../../../releases/v1.23.0/schanuel.tex), abbreviated PS. Its final exponential-graph theorem alone would not imply the claim. The particular lemmas and adapted proof passages needed here must be checked at their hypotheses. A separate [source inventory](notes/sources.md) distinguishes the other papers and Lean sources used for context or ideas from actual proof dependencies. No published external input, formal verification, motivic realization theorem or unproved preprint theorem is presumed to supply the arithmetic conclusion. Any unresolved requirement must remain explicit in the scope.

## OZ-03 — Artifacts

The intended assembled manuscripts are `oddzeta.tex` and `oddzeta.pdf`. TeX modules, original notes, diagnostic checks and subsequent revisions will be retained in this directory and the [companion work](../bounds/). Filenames and relative links are for the joint research handoff. The release choice and repository changes are separate from this author review. There is no automated proof checker for this manuscript.
