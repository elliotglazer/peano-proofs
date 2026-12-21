# Inventory of arguments

The numbering is that of [version 2](periods.tex). All necessary estimates are proved there.

| ID | Location and conclusion | Inputs and use |
|---|---|---|
| P1 | 2.1, all prime powers | Characters of an additive pair factor by the two components. Negation preserves the unit measure. For a unique deepest active character the last unit digit is free, also at two. At most two positions can contribute negatively. Used in (2). |
| P2 | 2.2, all $q>64k^4$ | Units lift with equal fibre size. At unramified primes the fixed algebra splits into finite fields. Each component is a field extension or a split pair. A conic line has at most two points, and its nontrivial multiplicative action has free orbits on nonzero additive forms. The fourth moment and last-digit tests give the estimates. At a ramified prime exactly one radical vanishes to second order modulo the prime. The trace on its remaining quadratic factor surjects onto the ground field. Used in (2) and 4.1. |
| P3 | 3.1, conditioning a box | For each nonempty block the factorial bound gives a reciprocal prime sum at most four. Even binomial cutoffs bound the product of avoidance indicators by telescoping. Each squarefree term costs at most one distribution comparison per block choice, uniformly in the event modulo $n$. Avoidance is positive, including when $n=1$. Used in §4 for $w=4,16$. |
| P4 | §4, (1) and (2) | Independent signed evaluations are inverted after multiplication by four. Division loses at most $r+2$ local digits. The Chinese remainder theorem preserves these data. At the other primes translation by the prescribed vector and multiplication by $R$ are invertible. Apply P1, P2 and P3 conditionally on the small-prime data. Total variation is charged twice in a Fourier coefficient. |
| P5 | 4.1, four columns | Endpoint exponents and a middle exponent give the four basis vectors at each small prime. At each large prime P2 guarantees span, since a proper linear subspace has a nonzero annihilating form. The determinant after clearing denominators and the four norms have total degree at most 32 together. The polynomial zero count and P3 impose all nonvanishings on the same four columns. |
| P6 | §5, Theorem 1.1(1) | P4 and the exponential moment bound give a single list for all at most $M^5$ character tests. A finitely generated subgroup of a scaled integer lattice is free of rank at most four, by successive projection on coordinates and splitting off a generator of each nonzero projected ideal of integers. P5 implies rank four already modulo two. Counting identifies the reductions at each $h\le M$ with the full quotient. Orthogonality of geometric sums gives Parseval with probability normalization. The contribution of the constant character is at least $1/k$. |
| P7 | §5, Theorem 1.1(2) | The columns of P5 generate every quotient under consideration. Uniform bounded integer coefficients approximate each quotient law, with loss at most $1/(16k)$. Each index-$h$ subgroup has a four-element generating list, so the finite union bound covers all quotient colourings simultaneously. Extend partial labels arbitrarily on missing cosets. A test edge has two distinct actual endpoints even if their projections coincide. |
| P8 | §6, Theorem 1.1(3) | The product of complex norms clears a step, and the two unit embeddings bound each rational coefficient. Each sampled endpoint involves at most five directions. Expansion of the integer polynomial gives the indicated coefficient bound. The two positive squarefree parts are coprime and greater than one. Their square roots generate a real field of degree four. All searches terminate by P3–P7 and exact comparisons of algebraic numbers. |
| P9 | 6.1, prime cycle | The two target maps are homomorphisms on the generated group. A zero relation therefore has unit phase. A nonzero coordinate of a relation bounds the number of exceptional primes. A uniform linear form and one scalar give a probability at most $1/q$ outside those primes. The two triangular factors per step have nonnegative Fourier coefficients of total mass at most one after smoothing. Only a finite Fourier expansion is used. |
| P10 | §6, Corollary 1.2 | Apply P9 to the cleared vectors of P8 with the two coordinates divided by the two rectangular periods. Euclidean error below $1/64$ fits inside the separation margin proved for the seven labels. A nonzero homomorphism to a prime field is onto. The bound on the prime uses the logarithm of the bit length of the common denominator. P7 excludes every period up to $M$ for the full step graph. |

## Contextual sources

- [Bardestani and Mallahi-Karai](https://arxiv.org/pdf/1507.05300v4), arXiv 1507.05300v4, §3.2, Theorem 3.7, p. 10. The preprint uses the truncated hyperbola in the plane over a local field. Its Fourier calculation motivates the reciprocal pair. [The journal page](https://link.springer.com/article/10.1007/s11856-017-1448-4) identifies *Israel Journal of Mathematics* 217 (2017), 313–335. Only the preprint theorem is compared. The journal text has not been checked. No proof step takes a bound, identity or convention from this paper.
- [Finite six-chromatic unit-distance graphs in the plane and exponential bounds in higher dimensions](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.40.0/double.tex), Peano Proofs, v1.40.0, commit 6edd00c8bd8b5f804e899241593ad09293353378, TeX. This is a project argument. No external certification is presumed. The seven-label lattice is from §2. Its radius, separation, periods and tolerance to perturbations are recalculated here.
- The large-prime argument uses the same elementary fourth moment method as the local working paper on nearby directions, version with SHA-256 ed7ae7caaafbcd83461c1af66ce9f97e49fe8da6cd01c89fc190fcfcc1b39369. Lemma 2.2 gives the proof including ramification. No result from the paper on nearby directions is assumed.

### Reproduction

From this directory use the following commands in order. Use ordinary Python with assertions enabled. The replay script uses pypdf and pypdfium2 only for the document checks.

~~~powershell
python -B -X utf8 manifest.py
python -B -X utf8 check.py
python -B -X utf8 verify.py
~~~

Recorded replay gives interpreter and library versions, source and program digests, page and label checks. The verifier compares stdout with the saved diagnostics. All pages were rendered and tested for text and margins. The checks are supplementary. No computer result is a premise of the universal proof.

To rebuild in a fresh copy use Tectonic 0.17.0 with the cached TeX bundle and Latin Modern Math, as in the build record.

~~~powershell
tectonic --untrusted --only-cached --keep-logs --keep-intermediates periods.tex
~~~

The local fontconfig default configuration was unavailable. The requested fonts loaded from the bundle. There are no missing glyphs, unresolved references or overfull boxes in the final TeX log. A rebuild may change generated metadata. Check the archived bytes before rebuilding. The manifest and the verification log deliberately do not certify themselves recursively.
