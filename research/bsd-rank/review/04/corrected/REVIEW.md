# ML publication copy, author review

The publication text is [modularity.tex](../../../versions/corrected/modularity.tex). Its SHA-256 after LF normalization is 1bc103d7a09644fc095eccb88a191c9cee11cbdd401ea39927b7a3aed1bea28d. The source used for the original PA review has digest f40bfde220fb1d03f68ccbc4224702529a60b019101c15f02e5e9150ddba3ee5. The original is unchanged. The [manifest](SHA256SUMS) uses source paths relative to the BSD article directory, replacing CRLF by LF and preserving the final newline.

## Conclusion

I found a citation gap in the optional classical success argument. The previous Fricke reference was inaccessible. The text now derives the sign from the stated newspace hypotheses. Two published editions were unavailable for a full comparison, as recorded below. All substantive classical premises of the optional proposition are explicitly assumed. This leaves Theorem 4.1 part 1, the exceptional invariant proofs and Theorem 1.1 unchanged in logical strength.

Theorem 1.1 proves modularity of the deleted series and the bounds required for growth in PA. It does not assert universal success of the full parametrization test, unconditional full modularity in restricted induction, or rank equality. The proof of the PA result retains its earlier imports. The dependent theorem statements at 72–92 and 62272–62315 are byte-for-byte unchanged. The [prior review](../release/REVIEW.md) records the precise earlier article inputs and the [prior mathematical notes](../release/NOTES.md) give the arithmetic comparison. The earlier review concerns the original source.

## Changes by line

| Lines | Verification |
| --- | --- |
| 2348–2358, 2362–2368 | Parts 2–3 of Theorem 4.1 separate existence of successful standard traces from the soundness implication in part 1. A trace may always be supplied independently. |
| 3035, 3038–3063, 3101–3103 | Proposition 4.7 now lists the hypotheses on modularity, local conductor support and divisibility, optimal parametrization, integral orthogonal congruences, isogeny, differential, ordinary scaling and classical modular forms. |
| 3065–3088 | Direct Fricke calculation, then the lattice, eigenvalue bound and coefficient recurrence. The determinant argument at 3090–3100 is unchanged. |
| 3133–3146 | Precisely the assumed principal-level spanning, averaging, Fourier inversion and an elementary cyclotomic test. |
| 3173–3176, 3282–3283, 3970–3974, 4003–4004, 4791–4792 | Explicit qualifications on ordinary success and the twist applications. The one-invariant predicate uses the supplied finite conjunction. The direct exceptional argument at 3618–3967 remains unconditional. |
| 6170–6174, 14461–14464, 22057–22059 | Apply the direct calculation at 41179–41308 for the four or eight required invariants. The conditional lifting and rank criteria retain their other hypotheses. |
| 16954–16956 | The pole-clearing construction at 16957–16967 uses its own bound. No success or degree assumption from the optional proposition is needed. |
| 41187–41189 | Give the rational twist quotient and its verification in place. |

## Classical comparison

* The [BCDT Theorem A and introductory equivalence (2)](https://doi.org/10.1090/S0894-0347-01-00370-8) comparison used [one author copy](https://math.stanford.edu/~conrad/papers/tswfinal.pdf) and [a second author copy](https://www.imo.universite-paris-saclay.fr/~christophe.breuil/PUBLICATIONS/STW.pdf). I could not compare the paginated publisher copy. At 3039–3045 the existence and exact local factors of the newform are premises. For the conductor statement see [Stoll §23, p. 112 after 23.8](https://www.mathe2.uni-bayreuth.de/stoll/teaching/ElliptischeKurven-SS2023/Notes-EllipticCurves-pub-screen.pdf#page=112). The other mentions of BCDT at 51374–51384, 55937–55944 and 57623–57636 identify methods. The arithmetic proofs there give the required calculations.
* [Murty–Pasten, Theorem 4.1, first paragraph of §6 and Theorem 6.1](https://doi.org/10.1016/j.jnt.2013.05.006) were compared in the [author copy](https://people.math.harvard.edu/~hpasten/preprints/modabcJNT.pdf) and [journal text](https://www.academia.edu/112450421/Modular_forms_and_effective_Diophantine_approximation). The application uses divisibility by the congruence integer, degree at most 163 to the specified curve and a nonzero integral differential multiplier. It requires no claim that this multiplier equals one.
* For the newspace assumptions see [Stein, Theorem 9.4 and following paragraph](https://www.wstein.org/books/modform/modform/newforms.html). The text specifies the trivial-character hypotheses, including orthogonality, exactly. The direct sign proof uses only them and the integral determinant classes already established at 2662–2670.
* The [Khuri-Makdisi theorem](https://doi.org/10.1142/S1793042112500418) comparison used the [final accepted version](https://arxiv.org/abs/0903.1439v6), Theorem 3.5, Corollary 3.13 and Theorem 5.1. The publisher copy was unavailable. At 3133–3137 the needed assertion about the products of triples is an explicit hypothesis for the indicated weights and levels.

## Author checks and limits

I reread the changed passages with their proof boundaries and checked the forward uses of the two theta calculations. No use of the three reductions reappears in that argument. The occurrence of the optional proposition at 15486 points out that its bound cannot supply higher congruences. The occurrence at 40688 explicitly excludes reliance. The calculation at 6794 uses only the integral minimization substitutions. The full modularity statement at 14440 is the definition of the stronger target. The conditional arguments at 14460–14489 and 22002–22064 do not assert the missing lift or dimension premises.

The [checks in the notes](NOTES.md) passed on the pinned text. All 62,337 lines were retained, with 113 changed lines in 17 ranges. Locations of 973 labels, 3,618 environment boundaries, 474 structural headings and 11 theorem or counter commands agree exactly. All 4,807 ordinary references have targets. The direct level-eleven calculation and 268 twisted Fricke cases passed. These checks cover numbering, the displayed finite certificate and the principal risk in redirecting the fixed cases. They do not amount to a full proof-assistant check. No typesetting test was performed. The general local and patching proofs continue to rely on their separate reviews, with the interfaces recorded in the prior PA review.
