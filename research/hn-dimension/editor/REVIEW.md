# Editorial choice for Corollary 18

The [24-page proposal](double.pdf) states the exact linear count $2d+2$. The proof gives the stronger exponential count
\[
  N_d=\left\lceil9(19/14)^{(d-2)/2}\right\rceil-3 .
\]
All bounds apply to a finite induced unit-distance graph. Passing to a smaller induced set realizes every intermediate chromatic number since one deletion decreases it by at most one. Neither count is asserted to be the chromatic number of all of $\mathbb R^d$. The [23-page proposal](../short/double.tex) and all previous papers remain intact.

| Dimension | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 23-page count | 6 | 7 | 9 | 10 | 12 | 13 | 15 | 18 | 21 | 24 | 28 |
| 24-page statement | 6 | 8 | 10 | 12 | 14 | 16 | 18 | 20 | 22 | 24 | 26 |
| 24-page proof | 6 | 8 | 10 | 12 | 14 | 17 | 20 | 24 | 28 | 33 | 39 |

## Recommendation

Use the 23-page option to keep a planar article focused on the existing project and its short scalar estimate. It needs just the two previously established three-dimensional results and small Taylor calculations. The linear count alone would lose to it for every $d\ge12$. Indeed at twelve the old unrounded count exceeds 27 and each subsequent increment exceeds two. The first twelve counts give the crossover.

Use this [24-page option](cor18.tex) when the linear headline or strongest graph matters more than the extra page. The statement is simpler. The stronger proof recovers the advantage of exponential growth. At $d\ge3$, writing $a=(19/14)^{(d-2)/2}$, one has $\lceil9a\rceil-3\ge\lceil6a\rceil$ and the inequality is strict by the small cases and $3a>4$ for $d\ge4$. At $d=2$ the order, degree, height and count in both options give exactly the paper's headline. The 24-page variant introduces a new application of a separate recent certificate, which deserves explicit referee attention.

## Selecting the three-dimensional input

* The [existing eight-colour theorem](https://github.com/elliotglazer/astra-6-3-math/blob/hadwiger-nelson-v1.0.0/hadwiger-nelson/releases/v1.22.0/spatialplus.tex), Theorem 1, gives a tower of three twos on 516. This misses the corresponding uniform cap on 92. The older transfer in the three-dimensional row of Corollary 17 has $h\ge2^{664}$, also too large even at a small gap. Both statements are valid independently of these new arguments.
* The [two marked tetrahedra](https://github.com/elliotglazer/astra-6-3-math/blob/hadwiger-nelson-v1.0.0/hadwiger-nelson/earlier/v1.21.0/radicals.tex#L1085-L1109) yield a positive agreement bound with six labels. The [verification](../review/short-check/review-short.md) for those data supplies the seventh colour only.
* [Wong, arXiv:2612.19123v2](https://arxiv.org/html/2612.19123v2), §§2.2–2.3, 5.1–5.3, 6.1–6.3, 7.4 and Appendix A, supplies a radial profile with the right density threshold and explicit weights. The measurable-chromatic theorem alone provides no listed rate in the number of violations. The 24-page paper extends the proof of his Proposition 5.5 to classes with nonzero probability of unit pairs. All uses of unit avoidance are explicitly charged. The unnormalized colour proof, arithmetic and source attribution are available in the [independent eight-colour supplement](../review/eight-proof/RESEARCH.md). The source [inventory](../review/eight-proof/SOURCES.md) gives the exact versions, rights and dependency on Theorem 1 of [the squarefree-rotation transfer](https://github.com/elliotglazer/astra-6-3-math/blob/hadwiger-nelson-v1.0.0/hadwiger-nelson/releases/v1.22.0/hopflight.tex).
* [Pelleriti's eight-colour](https://lemmata.iol.berlin/three-space-coloring) and [nine-colour](https://lemmata.iol.berlin/three-space-nine) results concern the whole space. Their headline conclusions, even combined with compactness, do not specify the order and coordinate bounds here. [Uyar's certificate](https://www.aliuyar.dev/math/chromatic-number-r3-at-least-10/) offers another approach. His early certificate has one missing unit row. His final certificate also uses derivatives at the unit sphere after taking compact approximations. A positive distance gap depending on the approximation does not directly establish a uniform bound on a derivative under small positive conflict. The present editorial proposal has no dependency on that work.

I found no directly reusable three-dimensional eight-colour statement with the required order, field and height simultaneously among the statements checked. The search was limited to the named papers, project records and publicly indexed literature.

## Small certificate and growth

The [simplex argument](../review/simplex.tex) used a different four-dimensional profile. To bring the verification into the main article, I varied the coefficients and distance to allow a larger positive constant. The older function required a much longer check out to $x=34$. The new profile permits a direct energy estimate from $x=17$. In the variable $X=x^2$ the near-zero minimum in the first lobe is isolated by partitioning at 29 and 48. The three intervals suffice for the shifted polynomial coefficients. With centre weight $1/5$ alone and no pair, even the largest admissible constant $21/200$ fails at $x=27/5$. This last claim follows from an upper Taylor sum in [the checks](check.py). The floating-point exploration in tune.c was used only to suggest a range of candidate parameters.

The full unit simplex has squared radius $2/5$. One algebraic realization comes from centring the five vectors $e_i/\sqrt2$ and using Gram–Schmidt in their span. Its five edges to the centre are treated in both orders. With centre label matching $j$ vertices the unordered vertex count is at least $j-1$. The coefficient $1/50$ gives the ordered lower bound $-1/25$. The unit multiplier loses $20/50$ from $7/5$, leaving exactly one. The two extra sites at squared distance $9/10$ make a separate nonnegative test. The constant in the last line of (26) is $H(0)/9-1/20-1/25=1/3600$. The normalized gap is $1/5040$.

For the transformed series I computed all 144 coefficients both by homogeneous Horner evaluation and by the product of two binomial expansions. All five energy comparisons use the derivative identity. The alternating ratio bound applies through index 22 as well with upper ratio $289/(46\cdot48)$ in the unweighted series. Starting at dimensions six and seven, the stronger comparison $-f_n q_n<1$ propagates separately by parity. The shift by three in the colour count matches the exact values in dimensions two through five. The exponential comparison uses $2/\exp(1)<14/19$. The size induction uses $32\lceil\log d\rceil\le32d<2^{e+26}$ and $r^2<2$. For $5\le d\le127$ the displayed double logarithm is below $7+64+38=109$. For $d\ge128$ it is below $d/8+(d+1)/2+38<d$. The degree is at most two in dimensions three and four and one above four. These comparisons concern integer defining polynomials and heights.

## Versions and reproduction

The baseline is the [Astra source at the public tag](https://github.com/elliotglazer/astra-6-3-math/blob/hadwiger-nelson-v1.0.0/hadwiger-nelson/releases/v1.21.0/double.tex), SHA-256 78e76bcd5abf9360fadc55a80f6eea899f4b11fc46824b24aed4689a7ab6918c. [The patch](cor18.patch) changes the introductory signpost, adds the new corollary after Corollary 17 and appends three references. The existing abstract, corollaries and proofs are preserved. It is specific to this baseline.

The second reviewer read the assembled TeX at f62c3702351ef10e8240c88f0fdfda40e36446397fa2504ad50f4b876fac18c2 and independently checked the 20,740 masks, off-diagonal totals, $H(0)=13/16$, the polynomial table by interpolation at $0,\ldots,23$, the five energy inequalities, and the tail. The subsequent two wording changes specify the seven labels and the uniform initial point modulo the periods in the dimension-three case. The final [TeX](double.tex) and [PDF](double.pdf) appear in [the manifest](SHA256SUMS). I verified the exact patch application and read the rendered pp. 22–24. The TeX log reports the inherited input encoding package ignored under XeTeX. There are no unresolved references or overfull boxes.

To replay in a fresh directory, use CPython 3.9 or later and Tectonic. Supply the unmodified certificate file of Wong, SHA-256 9973c2746544f640ddfa32d7ad7e22c0cdd6e5406407a961da947af81b47204b. Set ASTRA_HN to the absolute path of the Hadwiger–Nelson directory and EIGHT to that of the certificate.

~~~sh
python3 -B -E -I check.py "$EIGHT" > check-replay.txt
cmp check-replay.txt check.txt
python3 -B -E -I -O check.py "$EIGHT" > optimized.txt
cmp optimized.txt check.txt
python3 -B -E -I assemble.py "$ASTRA_HN/releases/v1.21.0/double.tex"
mkdir -p build/replay
cp "$ASTRA_HN/releases/v1.21.0/double.tex" build/replay/double.tex
(cd build/replay && patch -s -p1 < ../../cor18.patch && cmp double.tex ../../double.tex)
SOURCE_DATE_EPOCH=1797490800 tectonic --keep-logs --keep-intermediates --outdir build double.tex
~~~

This is a paper proof with exact arithmetic checks. No formal verification of this amendment is claimed. Its dependency on Wong's profile has also been checked in the earlier supplement. The printed argument can use the results quoted from Wong's preprint directly.
