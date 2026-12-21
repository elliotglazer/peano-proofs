# Inventory of arguments

All references below are to [version 3](hyperbola.tex). H1–H7 are independent of the periodic hypothesis. H8–H11 use the explicit premise only at H10.

| ID | Result | Input, check and use |
|---|---|---|
| H1 | Lemma 2.1, entropy costs | Pad both strings with uniform digits. The chain rule follows by multiplying conditional probabilities and taking logarithms. Conditioning decreases entropy by concavity. The joint deficit is $\log_2(1/\delta)$. The two explicit one-variable inequalities control the truncation even at a zero-probability digit. The law of the digit actually drawn is essential. |
| H2 | Lemma 2.2, coarse variation | For each order use the entire opposite string to bound the deficit. Any digit occurs at most $h$ times in the admissible intervals. Merging the positive and negative deviations and using the binary second derivative gives the stated square-root estimate. |
| H3 | Lemma 2.3, fine densities | Select disjoint forward intervals at marked starts for each individual realization. The union bound uses H1. Each posterior ratio has expectation at most one by summing over the smaller support. Normalize the two likelihood products one digit at a time. The four-factor Hölder estimate can also be obtained from three Cauchy–Schwarz inequalities. No conditioning on the retained sample occurs in that estimate. |
| H4 | Lemma 3.1, complete sums | Products of cyclic characters form an orthogonal basis under the normalized finite measure by summing geometric series. The difference of the two conditional projections selects maximum depth $h$. A single component of depth $h$ suffices. Shift its unit at the complementary half-depth. The derivative condition has at most four roots, including the prime two. |
| H5 | Lemma 3.2, truncation | Conditional projections are averages over translates of a subgroup and commute with every translation. The coarse bound uses the pointwise nonnegative kernel on the complement of the capped density. Distinct bands are orthogonal. The fine bands cost at most $w/16$ by H4 and the caps. |
| H6 | Theorem 1.1 and Corollary 1.2 | The density of the prefix distribution of a point of the set relative to uniform prefixes is $\delta_B/\delta$. The ambient pair average instead has weight $\delta_B^2$. Use H2–H5 before Cauchy–Schwarz. Empty rectangles have zero weight. Lifting from arbitrary depth preserves the entire pair law. On the inverse limit the residue rectangles generate the measurable sets up to completion. Sets approximable in measure by finite unions form a sigma algebra by continuity on increasing unions. Both marginals are Haar, hence the error is at most twice the measure error. Scaling by $p^T$ identifies the allowed differences in the stated square. |
| H7 | Corollary 4.1, arbitrary coupled labels | Condition on both endpoints and use the intersection of their two sets of indices with the same specified label. Dropping all densities below $\epsilon/(2k)$ loses at most half the input mass. The events for distinct retained labels are disjoint. Apply H6 once for the entire product. |
| H8 | §5, the coefficient group and dual | Coprime squarefree parts give rational injectivity in the first complex embedding. Real orthogonality uses both. Signed evaluation matrices have inverse denominators dividing four locally. The Chinese remainder theorem gives surjectivity, with two extra digits at two. The subgroup in the kernel separates all differences of spatial frequencies of norm below $M$. |
| H9 | Lemma 5.2, the unit list | Force both conjugate valuations by evaluating a numerator and its conjugate in opposite order. The factor four ensures integrality. Rounding to the prescribed progressions in the two complex embeddings is simultaneous. Digit products for all unit parts include the first residue and lifts at two. Valuation bits can have either sign. Only the specified subproducts are needed. The norm clears denominators away from the prescribed primes. The extra factor in $Q$ is prime to the prescribed primes and supplies the separation in H8. |
| H10 | Lemma 5.3, probability vectors | Use the **assumed** periodic inequality for each index. A random simultaneous translate avoids box boundaries almost surely by integration of their indicators. Grid approximation uses bounded convergence. Wrapping on a square of side $P$ costs at most $2/P$. A uniform rotation of the second coordinate gives independent angles. Apply H7 to all conjugate pairs together. Independent labels on sufficiently small boxes work since the spatial shift has norm at least $1/\sqrt d$ and at most one. |
| H11 | Theorem 5.1, Fourier mass | H8 makes the Fejér averages on each fibre probability vectors. Their coefficients acquire one factor of the cutoff, hence the agreement has its square. The spatial error uses H9 while all residue phases agree exactly. Compare H10 with the agreement on the finite group. Only the wrapped pairs can fail to lift. For a projected cyclic subgroup the wrap count is exact because the step belongs to that subgroup. Use the negative real part off the prescribed range. Size follows from the coefficient box, with injectivity from H8. |

## Contextual sources

- [Bardestani and Mallahi-Karai](https://arxiv.org/pdf/1507.05300v4), arXiv 1507.05300v4, §3.2, Theorem 3.7, p. 10. The preprint uses the truncated hyperbola in the plane over a local field. Its Fourier calculation motivates the reciprocal pair. [The journal page](https://link.springer.com/article/10.1007/s11856-017-1448-4) identifies *Israel Journal of Mathematics* 217 (2017), 313–335. Only the preprint theorem is compared. The journal text has not been checked. No proof step takes a bound, identity or convention from this paper.
- [Finite six-chromatic unit-distance graphs in the plane and exponential bounds in higher dimensions](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.40.0/double.tex), Peano Proofs, v1.40.0, commit 6edd00c8bd8b5f804e899241593ad09293353378, TeX. This is a project argument. No external certification is presumed. For H10 the numerical example $e=259025$ is the parameter in Corollary 2 and its periodic agreement input. Treat it as a stated hypothesis when using Theorem 5.1. This paper does not review the underlying obstruction in the plane.
- The planar component was developed together with work on nearby directions. The simultaneous four-coordinate lift is rederived in §5. The comparison used an early working file with LF SHA-256 f846184fcf9b9d988eea7b1090f9e1c65cff19fddab9dfe1d8e9ffc628599478. Later high-order refinements are not inputs.

### Reproduction

From this directory use the following commands in order. The second test includes a floating point check of a finite Fourier sum. The displayed last discrepancy may be platform dependent. Use ordinary Python with assertions enabled. The replay script uses pypdf and pypdfium2 only for the document checks.

~~~powershell
python -B -X utf8 manifest.py
python -B -X utf8 check.py
python -B -X utf8 spatial.py
python -B -X utf8 verify.py
~~~

Recorded replay gives interpreter and library versions, source and program digests, page and label checks. The verifier compares stdout with the saved diagnostics. All pages were rendered and tested for text and margins. The checks are supplementary. No computer result is a premise of the universal proof.

To rebuild in a fresh copy use Tectonic 0.17.0 with the cached TeX bundle and Latin Modern Math, as in the build record.

~~~powershell
tectonic --untrusted --only-cached --keep-logs --keep-intermediates hyperbola.tex
~~~

The local fontconfig default configuration was unavailable. The requested fonts loaded from the bundle. There are no missing glyphs, unresolved references or overfull boxes in the final TeX log. A rebuild may change generated metadata. Check the archived bytes before rebuilding. The manifest and the verification log deliberately do not certify themselves recursively.
