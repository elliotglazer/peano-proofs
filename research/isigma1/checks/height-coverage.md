# Tensor comparison and the height bound

The source is the local weak-induction draft as read on 17 December, through 04:46 UTC. Line ranges refer to the files before applying these insertions. The PA comparison is work/erh/erh.tex, Git blob 71150d28b816c1bbf61127aa79af385f6b254f98, especially P1 lines 3144–3510, 3838–4086, 4404–4903 and Appendix F lines 19403–19786.

| Source | Replacement within checks | Content |
|---|---|---|
| order.tex 199–205 | height-order.tex | Closed coordinates for all sublists, collisions and movement in the completion. |
| simulation.tex 259–292 | height-simulation.tex | Proof of the evaluation lemma. Expand by decreasing pair index before choosing seeds, prepare a fixed traversal, then test each node on bounded counts and partitions with explicit integral coordinates for the high part. |
| square.tex after 332 | height-square.tex | One integer threshold checks all later square estimates by monotone bounds. Includes separate radii, anchor meshes, upper length and number of origins. |
| trace.tex 187–212 | height-lift.tex | A prescribed extension degree and weighted rounding in conjugate coordinates. Keep identical choices in the expansion of any one original term. |
| trace.tex 269–309 | height-trace.tex | Product expansion and second moment with a dyadic cutoff. The original transcendental cutoff did not support the asserted exact algebraic test. |
| trace.tex 311–359 | height-recombine.tex | Basis expansion, denominator bounds, integer CRT exponents at all finite places, then concentrated archimedean rounding. |
| trace.tex 413–448 | height-elimination.tex | Closed exhaustion of domination by rational relaxations and a finite exclusion without the plane as parameter. The new comparisons all point to the previous prefix. |
| trace.tex 472–495 | height-gap.tex | Center the logarithmic bounds as required in the box lemma. The resulting threshold precedes all decompositions. |
| plane.tex 204–237 | height-plane.tex | Quantitative shortening from an enclosure on a rational box. Use after the column argument in the revised plane proof. |

The comparison calculus, two-stage cancellation, additive branch grouping, and row and column estimates are consistent with the indicated weak induction. In particular no second-stage search in the trace construction needs the soundness of the requested earlier comparisons. The order and simulation insertions primarily supply explicit coding details. The totally imaginary assumption of simulation.tex remains in force. The trace choices above use exactly one distinguished lift in each chosen orientation. The unrestricted claim over a field with real places would also require real lifts of the real embeddings. The odd degree construction permits them.

The closed-diagram compactness arguments rely on the logical lemmas in logic.tex, the number-field input in number.tex, and the curvature and barycenter results in metric.tex. The curvature proof should include the upper bounds from every original rational scale in its tangent diagram when claiming rigidity. The local ball argument is separate from the rest of the fixed machine and routing estimates in Appendix F, which this note does not reprove. All fragments passed a structural check of braces, environments and references in their intended context. The parent manuscript build remains separate.
