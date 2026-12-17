# Conditional projections and diagonal joining

17 December 2026. Working supplement for the binary unary and square project. This is the mathematical component at [arity/TEAM.md](../arity/TEAM.md), project brief SHA-256 `b28ac32fa53067af6c4241fd5ffce964b3a7cec9ad6ff0916ede7eeb265eec78`. The verification procedure is Protocol A, edition 2 with research handoff amendment of 16 December 2026, SHA-256 `5171835b01149870c4e49cb547d0f95fb69ad8f4418fd6ff67e971b426f98b75`. No separate tag, machine formalization or public release is asserted.

## DG-00. What needs proof

The input from `am:environment` is a singleton stationary random law on observations indexed by finite deviations on a countable ordered set, for a numerical alphabet $I=\{0,\ldots,m-1\}$, $m\ge3$. The environment may have additional jointly stationary coefficients. Conditional proper sets of entire columns at every position are independent. All names use numerical probability tables. Countable bundles of the relevant finite and bounded real observations are allowed, provided the same hypotheses hold for the new law. We must show the following results for arbitrary coded sizes.

1. The actual conditional projections on a line and their adjoints respect the indicated restrictions, disjoint extensions, mixed rectangles, proper-cut products and separated probes.
2. The joining restricted to a single line has an intrinsic diagonal expansion on countably many matched lines. With $\langle f,g\rangle=\mathbb E\overline f g$ and input vectors $e_{j,a}$, it has summands $c_a\prod_j\langle e_{j,a},f_j\rangle$. The maps on the other $m-1$ factors return $c_a\overline e_{l,a}$. The adjoint on $\overline e_{l,a}$ returns $\overline c_a\bigotimes_{j\ne l}e_{j,a}$. Choices are required to be measurable in the conditional law, with bounds by $1/|c_a|$.
3. The supporting proofs must be arithmetic with uniformly indexed tables, with no use of arbitrary-length hierarchies of set definitions. This includes repeated Cauchy–Schwarz for variable $m$ and the countable spectral calculations. Later uses include product rules on proper leaves, one-probe projections and measurable enumeration of perfect tuples even in conditional laws whose stationarity is not assumed.

The intended manuscripts are [projection.tex](projection.tex) and [diagonal.tex](diagonal.tex), in that order. This is an implication from explicit data to line conclusions. It does not claim to construct the data or to finish the independent four-completion argument by itself.

## DG-S1. Source and arithmetic convention

Ryan Alweiss (submitting contributor), [Polynomial density Hales–Jewett. A proposed proof](https://hexagonmath.org/pdf/2612.02600v1), 13 December 2026, Hexagon 2612.02600v1, proposed preprint. Read Chapters 5–6, printed pp. 26–34 (PDF pp. 49–57), plus §§4.3–4.6, Chapter 7 and the uses at §§9.1, 11.2, 12.2. The PDF SHA-256 is `218e4f3b1e3e2061108791120321b50e82fab0000ef7cfe90ff3c32fd45db8f6`. Text index SHA-256 `e721127ff02b2b9715eb8ab7effefb049b782c3752494d4efdbb981e5c0a70b5`. Only the source of the arguments is cited. No proposition of the preprint is presumed. The TeX supplies reconstructions, including a route to arithmetic compact-operator decompositions that avoids making an unrestricted maximal-family choice. Third-party copies and extracts are not to be exported. The proof uses the [probability tables](../arithmetic/probability.tex), SHA-256 `4520286f0928d8eebed0343a035ec6b186003668b8c2a7194db0e148225f91d7` and their [arithmetic checks](../arithmetic/checks/probability.md) for this general convention.

