# PG156 · Scope and assumptions

**First release.** [pg156-v1.0.0](../../verification/public/revisions.md#entry-pg156-v1.0.0), 17 December 2026 UTC. Protocol_A tracked author verification for PG156-G and its stated reductions. The [release review](REVIEW.md#first-release) describes the limits of the checks.

## Target

For the usual positive prime predicate with bounded divisibility, put

$$
G_{156}\equiv\forall b\,\exists p\,\exists q\,\bigl(
 b<p<q\le p+156\ \land\ \mathrm{Pr}(p)\land\mathrm{Pr}(q)
 \ \land\ \forall t<q\,(p<t\to\neg\mathrm{Pr}(t))\bigr).
$$

The objective is one proof of $G_{156}$ in first-order PA. A proof in $\mathsf{ACA}_0$ suffices by arithmetic conservation. The proof is informal. Neither a uniform bound on all gaps nor an estimate for the first occurrence is sought.

The stronger intermediate conclusion is eventual existence of such a pair in $(x,2x+156)$ for integral $x$. The 34 shifts, truncations, witness and decimal scales are fixed in §§12–16 and Appendices G–L of the [article](prime-gaps-156-pa.pdf). The variable $x$ is unbounded. The arithmetic interpretation has to work with a varying prime modulus, size of a coefficient array, Fourier cutoff and desired accuracy.

## Claims and proof routes

PG156-R is the implication $\mathsf{PA}\vdash(\mathcal T\land\mathcal N)\to G_{156}$ of Theorem 1.1.

* PG156-T is the uniformity statement of §11 restricted to the moduli, coefficients, frequencies and ordered choices of accuracy of §14. It includes the two alternatives for three smooth factors and both ranges for one smooth factor. Small conductor tests have fixed divisor powers. Logarithmic savings are chosen after the finite decompositions and before $x$.
* PG156-N comprises the bounds on the four integrals per shell in §16.2, the five deletion integrals (16.4), the existence of the limiting marked term and its tail and individual bounds (16.5)–(16.6) for $0\le\nu<192$. In particular the upper bounds have to enclose the corresponding mathematical quantities. A list of floating-point outputs alone would not express PG156-N.
* PG156-S is the alternative reduction of Theorem 15.2 to T and a single existential assertion. The assertion asks for a positive rational lower sum at some integer index in the construction of §15.1.
* PG156-K is the universal arithmetic sentence of §8.2 for the three complete-sum inequalities in Proposition 8.1. The constants are fixed. For every prime the primitive recursive test uses tables of roots of unity, positive denominators, and a separation bound for nonzero algebraic values. The finite-cover argument of §§3–8 gives a proof in arithmetic in Corollary 8.2.
* PG156-KS is Theorem 1.2. The paper derives T from K in Proposition 11.1, using the arguments in Appendices A–F. Thus it suffices to prove K in PA and to establish strict positivity in (15.1) by any rigorous method.
* PG156-U is Theorem 1.3. It removes K in the preceding implication using Corollary 8.2. The remaining condition is strict positivity of the fixed integral $\mathfrak L$ in ordinary real analysis.
* PG156-N3 is the final item of N. It specifies bounds on the marked contribution for the exact data, periodization and centers in §16.4. Corollary 1.4 uses these bounds in ordinary mathematics. The first two items of N are proved in Appendices G and H. The third is a hypothesis in the comparison at 192 frequencies.
* PG156-F comprises the 256 separate bounds of Appendix I on the signed transforms. Appendices J–L give the proof for the regenerated coefficients. With the bound in Appendix I on the omitted terms, the first two items of N and the three losses of §17, these yield $10^{18}\mathfrak L\ge72944011408252$. This proof avoids N3.
* PG156-G is Theorem 1.5. Theorem 15.2 gives a primitive recursive mesh index using the binary length in §15.1. Lemma 15.3 also gives the fixed index $2^{30}$ without summing the envelope. At this index the rigorous real bound implies that the rational lower sum exceeds $.00006294$. Thus a true existential sentence with a finite witness gives the numerical part of the PA proof. Theorem 1.3 supplies the universal part. The full rational subdivision has not been expanded.

The quantifiers in §2 use number codes for the fixed formulas and finite tests. Distinct endpoints use the conventions of the [source concordance](SOURCES.md). The analytic and numerical arguments and their dependence on the finite data are listed in the [inventory](CHECKS.md). The split lets the arithmetic implication be reviewed without accepting the geometry or the numerical error analysis.

## Contents and distribution

The [single-file AMS source](prime-gaps-156-pa.tex), [PDF](prime-gaps-156-pa.pdf), [relative paths in the manifest](SHA256SUMS), [programs](../../scripts/prime-gaps-156/), [derived tables](data/), [research guide](RESEARCH.md) and [findings](REVIEW.md) belong to the PG156 project in `elliotglazer/peano-proofs`. Keep the existing visibility and all earlier tags. Only mathematical text, code and numerical evidence belong here. Retrieve the third-party article and verification archive from the author using the pinned references. The project does not redistribute the source PDF or the original software bundle.

The review standard is the [repository agreement](../../PROJECT.md). The [register](../../verification/releases.md) and [release record](REVIEW.md#assemblies) distinguish historical drafts, working papers and the first tagged edition. The tag covers this article and its associated evidence only. The deposited [paper](../../releases/pg156-v1.0.0/prime-gaps-156-pa.pdf) and [source](../../releases/pg156-v1.0.0/prime-gaps-156-pa.tex) are identical to the copies here. The computation uses the [separate PG156 instructions](COMPUTATIONS.md) with the pinned archive for the large enclosure runs. The final arithmetic can also be replayed from this checkout alone.
