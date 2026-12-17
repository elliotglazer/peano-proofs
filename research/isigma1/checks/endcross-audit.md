# Interfaces in the final contradiction

I checked the numerical predicate and proof of `p:input`, the change of base in lifting and the normalized class functions, `t:prime`, the signatures of `t:adelic` and `t:arithmetic`, the constants and assembly in `p:digit` and `t:lower` and the deductions in `conclusion.tex`. As a comparison I used the PA paper at `work/erh/erh.tex`, especially its lines 109–133, 713–831, 1456–1468, 1615–1677, 2170–2261, 2506–2583, 2815–3032, 6604–6648 and 6775–6826. I found no failure of these interfaces. This does not independently prove the tensor plane or the internal digit construction.

## Proposed replacements

| Source and inspected SHA-256 prefix | Inclusive range | Local fragment |
|---|---:|---|
| `conclusion.tex` `15777fec22c28241` | 4–31, from “Argue in” to “bound.” before “This excludes” | `checks/endcross-bounds.tex` |
| `analytic.tex` `bbaae14711c07a11` | 720–750, after the subsection heading and before `e:reszero` | `checks/endcross-lift.tex` |

The first gives a single pair of error envelopes and tracks when the constants and prices can be fixed. The second is optional. It spells out the change of Galois group and the Euler summands before collecting equal norms. Both passed an offline TeX syntax test with the corresponding sections. References to omitted sections were unresolved in that test.

## Number theory and weights

The underlying record is the same as in §3.2 of the PA paper. The trace in the new formula certifies the bounded computation. The comparison over the input field `k` uses `Gal(K/k)`, even for nonnormal `k`. A pole in the class sum forces a vanishing ray factor, without any divisibility assertion for entire zeta quotients. The subsequent residues belong to the absolute group. At a real strip zero the sum weighted by class sizes vanishes and the identity term is negative, hence a positive term exists. Reflection and the maximizing Gaussian exponent precede the choice of the split prime. The normalized indicator of its selected class has mean `1/d`. At an unramified prime the weighted sum over places with arithmetic Frobenius `h⁻¹` is exactly this indicator, since each such place occurs `f_v` times. The inversion is essential for `h(x)^p ≡ x`.

For each fixed scale only finitely many real interval tests are needed, even for named real endpoints. At the arithmetic scales the membership tests use algebraic endpoints. The sampling argument in `excess.tex` uses integer membership tests, rational probability vectors depending only on adjacent cuts, and rational weights and deviation levels. The real weights enter through deterministic errors, at most `m⁻⁵` for the sum of logarithm truncations. Circular separation is used only within one group at one dilation. Enlarging the trim then handles all real dilations. The deleted prime list is fixed and the lower prime cutoff eventually exceeds it.

## The prices and growth

Fix `q` once. Its largeness requirements, including `q ≥ 1000` and the containment in `e:band`, precede every later polynomial growth requirement. The scale choices depending on `q` are made after fixing it. The price at the scalar over `K` gives a single `J` at the chosen principal prime. Only the lift inequality is used after changing place witnesses. Exact labels are indexed independently of coefficient reduction. The dimensions of all diagonals are integers, with real widths multiplying their logarithms. The argument by binary powers in `order.tex` and `adelic.tex` requires no real dimensions.

The initial digit codes are used only three times. Their counts can depend on `J`. The common product and all later replicas preserve per-lane allowances. At position `j` the partial share history depends only on earlier digits, `y` and independent share labels. Thus the auxiliary carry read leaves the current digit context independent. Convexity gives a loss of order `τ_j` after division and the sum of these losses tends to zero. The last block uses its initial width bound of order a power of `1+L_{L_m}` over `jc_0`. The associated carry log cardinality is `o(A)` even with the degree of the fixed field among the constants. The output allowance `c_0 A+O_K(1)` is absorbed by the later height surplus of order `L_m`.

All large-`u` comparisons use fixed exponents after choosing the field, prime, regularity and numerical shape data. The two estimates are implications for one tensor supplied at the chosen exponent. No collection over a family of tensors or price witnesses indexed by all exponents is needed. The conclusions over first-order theories use the stated conservation results externally. I checked the formula levels and the displayed grid estimates, without separately re-auditing those cited metatheorems.
