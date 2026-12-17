# Review of the assembled Corollary 18 options

**HN-A.** The public source has SHA-256 `78e76bcd5abf9360fadc55a80f6eea899f4b11fc46824b24aed4689a7ab6918c`. The Peano text has `87612683f9c632d49ed3a8bef9fd5dfdcd58289ac6d79e952e1697e532051614`. Their differences lie in the links in the bibliography and whitespace. For both proposed insertions I preserved the opening of the original article, including the title and abstract, checked the introduction and read the end of the assembled proof through the bibliography. The references to the planar conclusion and the general transfer still point to Corollaries 2 and 17. The dimension formula is Corollary 18.

| Version | Complete TeX SHA-256 | PDF SHA-256 |
| --- | --- | --- |
| [Linear](editor/double.tex) | `3755fe19c3d259174f470eab0618d38ed491f518b2739529508328352ece0fb0` | `813556ea6f11f64afa1a0343e1c14a9127ff04459f1b94887f6b6e2072f6dd8f` |
| [Short](short/double.tex) | `55a470a98ee72ccff8bd37cda5954c3cdb3f5e3aa2b5bcee563781ad65d32650` | `cd118e7b0911e76d655bdebc511da9817a09d572d3c3ede63e67b1e12e5aa0a3` |

## Mathematical applications and findings

**HN-B.** The [short review](short/VERIFICATION.md) identifies the source texts for the common planar result, dimension transfer and three-dimensional rotation theorem. The original general corollary requires numerical and matrix data. In both drafts these are selected in the proof. No parameter beyond $d$ remains in the added statement. Neither draft changes the finite search in Corollary 17.

**HN-C.** The [linear proof](editor/cor18.tex) needs a quantitative agreement estimate at seven labels. A bound on the chromatic number of the full space would leave the finite size and coordinate estimates open. The [companion proof](review/eight-proof/eight.tex) checks the measurable estimate with a positive error and the [data record](review/eight-proof/SOURCES.md) fixes the profile. In the short application of this proof in the linear article, the chord debit uses both copies of an off-diagonal term in the symmetric pairing. Removing the diagonal costs nothing by its sign. One Boolean row can fail under positive unit agreement. The extra coefficient, after the weights and that row, is less than 90. The total over classes has weights $\rho_i$, with $\sum_i\rho_i^2\ge1/7$. Thus the needed lower bound exceeds $(1/7-57/400)/90=1/252000$. The cited rotation theorem at $u=252000$ uses $X=2^{32}$, giving order and height at most $2^{2^{448}}$ and degrees at most two. These lie strictly below the common cap.

**HN-D.** In dimension four the simplex has five vertices in addition to its centre. Counting matches to the centre gives the signed inequality even when that number is zero. The resulting deficit is $H(0)/9-1/20-1/25=1/3600$ with $H(0)=13/16$. Dividing by $7/5$ gives $1/5040$. The [checks](editor/check.py) enumerate all 46,656 assignments in the six-label test and evaluate the 144 transformed coefficients in two ways. Any assignment into a larger label set induces one of these equality patterns by relabelling the at most six labels used. The second reader used polynomial interpolation instead. For $x\ge17$ the energy bounds for $f_4$ cost $(1+7/16)(.026)+.052/5<1/20$. Thus the compact and tail estimates meet.

**HN-E.** In higher dimensions the negative excursion bound follows from convexity of the transformed solution after its first possible zero. The tangent estimate multiplies the previous constant by $2/e<14/19$. Dimension five is checked separately with $k=11$. The two induction starts use $B_nq_n<1$ for $n=6,7$. Then $q_{d+2}=(19/14)q_d$ gives the estimate at every later index of each parity. The bound on $k^2$ permits $e=\lceil d/2\rceil+11$ in Corollary 17, since $(19/14)^2<2$. The growth and the small integer counts in the article give at least $2d+2$. A single vertex deletion changes the count by at most one, and the remaining graph is still induced. Coordinates retain their defining polynomials.

**HN-F.** The [second reading](rank/editor-review.md) records its exact earlier hash `f62c3702…`. The [author record](editor/REVIEW.md) documents the clarification of the probability space and recheck at the final text. The [23-page alternative](short/cor18.tex) uses a different starting profile at dimension three. Its [separate verification](review/short-check/review-short.md) checks the normalization and the tetrahedra rather than transferring the seven-label estimate between conventions. The [earlier record](rank/VERIFICATION.md) and [assessment](review/review.md) retain the earlier calculations and limitations.

## Reproduction

The public [Astra baseline](https://github.com/elliotglazer/astra-6-3-math/blob/d290e0f2a78e527d6469440616fd3d61fc9b0606/hadwiger-nelson/releases/v1.21.0/double.tex) is optional. To run the full check, supply its path as `ASTRA`. The public text is also recoverable by applying either Astra patch in reverse to the corresponding full source. Work in a temporary directory when reversing patches.

```sh
LC_ALL=C shasum -a 256 -c SHA256SUMS
python3 -I -B replay.py
python3 -I -B replay.py --astra "$ASTRA" --print
```

[Replay](replay.py) · [Results](replay.txt) · [Wong certificate attribution](review/eight-proof/SOURCES.md) · [Companion checks](review/eight-proof/RESEARCH.md)

The replay uses `patch`. The optional print check used Tectonic 0.17.0, CPython 3.12.14, Pillow 13.0.0, pypdf 6.21.4 and pypdfium2 5.13.0. With all resources cached one may set `TECTONIC_OFFLINE=1`. The Peano patches keep its bibliography and point the new rotation entry at its source revision. They reproduce all pages of their Astra counterparts pixel for pixel at scale 1.5 with these tools. The script checks internal PDF destinations, numbering and the new rotation link. Rebuilding under different TeX bundles can affect the page comparison.

The exact numerical replays cover both sets of radial estimates and the [seven-label certificate](review/eight-proof/verify_eight.py), including 20,740 Boolean masks, 16,460 radial intervals and the infinite tail. The [adverse checks](review/eight-proof/controls.py) reject eight deliberate errors. The [original source file](review/eight-proof/eight.json) is attributed to King Tat Wong under CC BY 4.0. No software output is being used to infer a universal analytic step without the associated mathematical bound. This is a mathematical author assessment. It gives no release verdict or claim of a formal derivation.

## HN-G. Final 23-page linear version

[TeX](editor/six/double.tex) SHA-256 `fc333e89ddb5484c3b87eb81d19ac718e2d6c373150bda1bdefd1c9a276fe819`. [PDF](editor/six/double.pdf) SHA-256 `ac079bbc7f1846644e818bce33a428353414857e7addc868c3cc51101eb25770`. [Patch](editor/six/cor18.patch) and [Peano counterpart](peano-six.patch). Earlier statements in this file about the two options apply to the [original record](.).

I rechecked the newly assembled pages 22–23 and the positive-agreement application with the [proof appendix](editor/six/SIX.md). A class of density $\rho$ has mass $\rho$ at zero in its normalized spectral measure. The occupied Gram matrix is dominated by the unconditioned one in the indicated normalization. The degree-$\ell$ projector bound gives an absolute debit of $(2\ell+1)\eta$ for one cross term. Both copies of each such term in the trace are charged. The unit diagonal contributes with favorable sign. This is sufficient because the linear and angular inequalities still apply at the actual $f(1)$. The final cost $12.69759383943$ is below 13. Taking the density-weighted sum gives the strict table bound from $1/7-7/50=1/350$. The lower bound on the infimum may be weak. This suffices in the squarefree-rotation theorem at $u=4550$.

For the numerical profile I checked the roles of the two norms, angular remainder, diagonal debt for rounding, kernel at zero, high-frequency energy inequality and interpolation after the fractional linear change of variables. The [additional reading](six-audit/REVIEW.md) includes a direct rational construction of the ordinary matrices. The [full arithmetic inventory](editor/six/RESEARCH.md) reports the source checks and the new calculation. The 123 matrix checks and 110,592 positive coefficients cover the continuous parameter via the proved estimates. Thirteen deliberate faults were rejected. The [separate calculation in dimensions at least four](editor/six/dimension.py) uses the same parameters as HN-D and HN-E. The article retains the title, abstract, Corollaries 2 and 17, and the stronger exponential conclusion before deletion.

The updated replay adds this third article to both patch tests. Supply the [original harmonics.json](https://github.com/aliuyar1234/verified-math-bounds/blob/446dcfe64dc98fa6cf2015844a116bbc12b0162e/175-chromatic-number-r3/harmonics.json) as `HARMONICS`. Its SHA-256 is `f821934d5bdcbc3ad23c4be0e3212cf0d88da4b216a1fd209a2d1ac06b5ad14e`. This file belongs to the historical $7/50$ calculation. Other files from the same project cannot be substituted. The [replay log](replay.txt) records the full invocation with all three sources.

```sh
python3 -I -B replay.py --astra "$ASTRA" --print --six "$HARMONICS"
```

The new proof uses none of the earlier Wong calculation or the later eight-label estimate. For the latter result consult [its own verification ledger](uyar-analysis/VERIFICATION.md) and the [shared base proof](editor/nine/BASE.md).
