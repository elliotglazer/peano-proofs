# Author verification of the six-colour bounds

The [project](PROJECT.md) fixes the statements and proof systems. These records, [source checks](upper/bands-review.md), [reading of the full article](upper/full/AUTHOR_REVIEW.md), [lower theorem ledger](lower/INVENTORY.md) and [findings](FINDINGS.md) constitute **Protocol_A tracked author verification** for this revision. They report internal model author checks. No independent referee decision or formal proof is claimed.

## HN-U · Construction

The rows below refer to the [39-page article](../../releases/v1.44.0/double.pdf) and [source](../../releases/v1.44.0/double.tex).

| Claim | Available inputs, application and conclusion |
| --- | --- |
| U1 · §1 | Theorem 1 treats every periodic table with an arbitrary integer reciprocal mesh, including the translated tables restricted to the square in [BA, Theorem 1](../../releases/v1.16.0/bands.tex#L43-L61). The [endpoint and normalization check](upper/bands-review.md) gives $e=259025$. A minimal induced obstruction in Corollary 2 has chromatic number exactly six. The assertion of an upper bound on the minimum uses one witness. No efficient enumeration is asserted. |
| U2 · §3 | Orthogonality counts equal power sums. The collision term is controlled by the doubled phase and Hölder. The remaining tuples are shifted through one residue class, using distinct residues in the first block. Newton and the invertible Vandermonde give unique lifts of each permutation. Cauchy–Schwarz bounds arbitrary differences by the count for difference zero. The missing scalar coefficient is determined since its leading coefficient is nonzero. These steps use exactly the integer box, the torus and the scalar mesh of Lemma 4. |
| U3 · Lemma 5 | The shift in the penultimate coefficient is $D2^D\theta h$ with the same sign for every shift. A separated collection has size at most $L^{1/500}$. The progression estimate bounds both the denominator and the slow coefficient before summing complete periods. The integral uses monotonicity on the interval near one. The Chinese remainder theorem applies to a reduced numerator. Derivative interpolation, the monomial calculation for primes dividing $L$, and the affine orbit calculation for larger primes bound the full product. The [local review](upper/bands-review.md) checks the prime and high-power cases. |
| U4 · §4 | The lifted root of $-1$ and its conjugate give opposite valuations on the base direction. The rational corrections are units there. In Lemma 6 condition on all indices first. A line equation leaves at most one prescribed residue among $4\cdot5^{31}$ choices at each retained position. The binomial calculation bounds the occupancy average, including the discarded index. The common denominator $D[t]$ clears every aligned list in its own frame. Multisets give the determinant product bound used in choosing $L$. |
| U5 · §5 | The moment at exponent $2t$ and Lemma 6 give two independent differences. At the smallest scale solving the two rows separates a form of denominator dividing $W_0 D_C$ from a small real form after scaling by $Q^D$. On the whole probe lattice $Q^D\overline{SC}z$ clears the rational part. Thus a character with no indicated fit has a rare shortest block. At larger scales one rounds the parent only. The two scalar images and the determinant bound the possible forms. The failure probabilities over all polynomials and transitions sum to less than one, including rejection when a small prime disappears in $2t(x)$. Strict comparisons of algebraic numbers permit finite search. |
| U6 · §§6–7 | The two parity partitions give the indicated Chebyshev difference. The probes of order at most $D-2$ lie in the fitted lattice and are independent of the chosen coordinate. The sinc-square coefficients for rounding sum to one, and the multiplier on a short arc is small at each remaining frequency. Ordinary interpolation on a single progression is upgraded to integral interpolation by two coprime multiples. The two independent endpoints, the additional column and the common rational rotation are used before the union bound. Both directions of the change from $Z$ to $ZV_f$ are needed. See A3 in [the application review](upper/full/AUTHOR_REVIEW.md). |
| U7 · §§8–9 | The label spectrum is a probability before the rotation is chosen. The whole-tile count works on each coset, with aligned fine and coarse cells. Bounded strips at shifted boundaries pay the cost of replacing neighbour weights. The operator acts on two arrays independent of $f$. Since $0.999-5.051\cdot0.1972>0.002$, there is room to remove weights and then discard at most half the rotations. Each grid edge lies in the additive span with the prescribed denominator. Signed averages over embeddings bound every coordinate of the tile difference. Integer divisibility of the conjugate norm gives separation for distinct roots, even in a redundant ambient field. |
| U8 · §§9.1–10 | The [full comparison](upper/full/AUTHOR_REVIEW.md), A4–A7, checks all consequences, including the revised degree threshold, the Cartesian grid and the uniform inputs. [FT](../../releases/v1.40.0/double.tex#L56-L75) supplies its earlier planar estimate for larger palettes. For higher dimensions the prior [proof and import register](../../verification/exponential.md) applies at the retained theorem numbers. The [computations](../hn-exponential/VERIFICATION.md) and [eight readings](../hn-exponential/review/README.md) cover the coefficients, the Bessel argument and the twenty dimensions in the earlier revision. The new application check covers the revised finite cutoff. |

The finite ingredient from [BA](../../verification/bands.md) is a project proof. The citation of Benjamin Przybocki identifies the origin of the method. It supplies no unproved step in this paper. The elementary character sum, mean-value and arc estimates are proved here. The analytic operations use finite orthogonality and the approximations of §9.4.

## HN-L · Obstructions

The [application ledger](lower/INVENTORY.md) records the principal claims and the preceding lemmas that remain in use. H01–H03 and H12–H19 give the weighted count for every allowed placement. The distance test bounds $S+2F$, where $S=\sum_x\binom{d_x}{2}$ and $F$ counts unordered pairs farther than two apart, from below. At 83 vertices its lower bound is $20754360299/4150000$. The two published simple-graph inequalities of S01 give upper bounds $44726/9$ and $44818/9$. Both are smaller. The smaller orders are excluded in the same paper. The [geometry checker](lower/mixed.py) and [distance checker](lower/triples84.py) use exhaustive integer and rational enclosures, including boundary faces. See [C12–C14](lower/CHECKS.md) for the coverage arguments, historical test thresholds and exceptional cases.

## Reproduction

From the root, with assertions enabled and CPython 3.11 or later, run

~~~sh
python -E -B -X utf8 research/hn-bounds/replay.py
python -E -B -X utf8 research/hn-exponential/check.py
python -E -B -X utf8 research/hn-exponential/review/replay.py
~~~

The first command checks exact equality of the two generated upper sources and the inputs to both lower-bound tests. The [arithmetic controls](upper/check.py) concern the displayed numerical comparisons only. They reject five perturbations. The full lower-bound output is compared to the recorded files, omitting the interpreter version line in one historical control. The computational evidence is pinned by the [edition ledger](../../verification/public/evidence.json), including the first command under `SIX`.

This reading used CPython 3.12.16 and Tectonic 0.17.0 with the cached TeX packages. To inspect the upper PDF, install the print tools specified in [the collection instructions](../../verification/public/replay.md) and use the command below. The [page inventory](../../verification/public/page-images.tsv) records the 108 dpi rendering digests. The [links](../../verification/public/v144-links.tsv) include repeated annotations.

~~~sh
python -E -B -X utf8 research/hn-bounds/upper/full/check_full.py --article releases/v1.44.0/double.tex --pdf
~~~

The proof uses ordinary integer arithmetic, rational arithmetic, real approximation and the published crossing lemma. Successful replay by itself does not justify a geometric covering argument or any universal mathematical inference.

## The Cartesian square in Corollary 15

The [generator](../../scripts/hn_six.py) implements the bound for up to five labels. With `--gap-bits 259025 --count 961` it gives $m=778259$, $J=4611861940287832064$ and $J+1400m+4=4611861941377394668$. The output consists of a header, 31 scalar records and 961 vertices. The vertex records contain 902 edges to earlier vertices. Intersecting the two earlier-neighbour sets on each edge counts 48 triangles, each at its last two vertices. Every record after the header agrees with the [previous generator](../../scripts/hn_double.py) on these inputs. The full output, with LF line endings, has SHA-256 `6d7569b3b0cbff5cba4846cd8a6332665fa154975eb4db1d2cfe3ac9499038cd`. The change in $J$ restricts the rank allowed for each scalar, which is well above the ranks encountered in this prefix.
