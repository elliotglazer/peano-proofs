# Independent project review of the five-dimensional filling

17 December 2026 UTC. Mathematical review under Protocol A, scoped to the fixed homotopy comparisons, framed level, smooth and PL surgeries and their arithmetic interpretation. This is a separate project reader's assessment. It is neither a formal proof nor a review of the whole PL sphere argument. The review is for the local research handoff, without a release tag.

**Outcome.** In snapshot 02 I found a choice-order gap affecting realization of middle classes on one fixed PL model. HF-03 gives a quantitative correction, now in snapshot 03, and checks the downstream uses. I found no outstanding premise in the revised parts reviewed, given the stated upstream project arguments. The global conclusion still needs the earlier smooth ball-extension and collar construction and the companion PL results. I did not reprove the full smooth movie argument or perform a new complete review of the companion handle theorem.

## Scope and record

* [HF-01–02](fixed.md) checks the relative simplicial comparison, finite generation with standard witnesses, perturbation filtrations, fixed versus variable assertions, and the precise ordinary inputs to the two vanishing tests.
* [HF-03–07](geometry.md) records the main objection, its repair and recheck. It also treats the framed collapse, approximation and boundary markings, the double-cylinder computation, low surgeries, the corner and normal-frame signs, the graph move and the middle pairing and filling. The closed-disk interpolation and outside-collar clarifications appear in HF-06 and HF-04.
* [HF-08](tables.md) checks which statements are arithmetic and which observations permit simultaneous smooth witnesses at variable lengths. It records the interpretation in a putative nonstandard countermodel.
* HF-09 below records the [original diagnostic code](diagnostics.py) and [its output](diagnostics.txt). The proofs do not assume the tests succeed. [Review manifest](SHA256SUMS) covers the files in this directory other than itself.

The mathematical notes in this directory were written for this review. Earlier arguments, the draft that needed repair and its corrected successor are preserved in the sibling project. No correspondence, private transcript or third-party book copy is included.

## HF-V1. Bound versions

Both linked five-dimensional snapshot manifests were checked against their files. Technical references in the review use the line numbering of the TeX files, principally snapshot 03.

| Object | SHA-256 |
| --- | --- |
| [Snapshot 02 manifest](../high/five-work/history/02/SHA256SUMS) | `aaa8918ff1766e1255b8f2057219cd9b805b645a795fcbad55693d6789a88ba0` |
| [Snapshot 03 manifest](../high/five-work/history/03/SHA256SUMS) | `71beeeb7143948785a4bf694a4b8a50618c2077ed9f2b97ff9a5ad5ab3c9117f` |
| [Fixed tests 02](../high/five-work/history/02/fixed.tex), [03](../high/five-work/history/03/fixed.tex) | `f79959b9a5cb6cc7dcffe0cd68bac974b540889e5e068a8513a63565b7a37569` |
| [Level 02](../high/five-work/history/02/level.tex) | `4d4e994e6791963a9254f8172167fec9e4c58e6a2afbfd9802e4a01fce584cea` |
| [Level 03](../high/five-work/history/03/level.tex) | `b1895d699722a5c06b1b1ac20cd3f9375fbdbf946823a0578a749bf65d49487c` |
| [Surgery 02](../high/five-work/history/02/surgery.tex) | `8191daa2b0338afa0c6e85605e58d57e5c03f537d8b4e0b0981bb0e8a9b3cc46` |
| [Surgery 03](../high/five-work/history/03/surgery.tex) | `2108c5fd808236568911bf3a324e5ebaaf27dc2c01e7b22e40ed2693d8138b00` |
| [Smooth table conventions and fixed models, 03](../high/five-work/history/03/cerf.tex) | `aa2ee3b62ae1cd70dff547b6c1410340d7bdc3d5453fc65c7502a7103f3d9019` |
| [Collar output, 03](../high/five-work/history/03/collar.tex) | `aff6e7e9472286e62a0148bf2c62860b87ef0b7e1aa855cae42b7bc32443864f` |
| [Combined driver 03](../high/five-work/history/03/higher.tex) | `5a2ca4c12148eab678cd4425d01bce83c01d21a9fcf5997d6e105f5ce1139ab5` |
| [References 03](../high/five-work/history/03/references.tex) | `e92322f4ea0b12b7f6b9fdce837d5a1c84bce0c5feba170ae4dbfb0ae293965c` |
| [Numerical tests](../high/common/statement.tex) | `c15e093a9745c0b3e1d23764e3aef9c21a99af155fb95b2d91d500cd8ec3b64c` |
| [Moves](../high/moves.tex) | `6d5957f1bd9e61f8bbebc033c7462bacd80a0d6d830c9946e27a482b2b5133c0` |
| [Disks](../high/disks.tex) | `60b1bdeebd7172dc32625874b3acbf601f561c8aa3b7ed790d8a4d866e41a68c` |
| [Handles H3](../high/handles.tex) | `8db21796d34d35600f733b385677c31665252cc3ba571f1502d40d3a01dfd426` |
| [Filling criterion](../high/five.tex) | `d7e657fd3d99579fefcc9670695dd7fcb84079ad39ead2713f0b945be6cf45b4` |
| [CU, revised text at tag v1.27.0](../../../releases/v1.0.0/316.tex) | `5ad4ff21d18919b3c13bfea9fc656d230064e100fc240a9e48c8da8454034d72` |
| [CU-X1–4](../../../verification/316.md) | `d03cf2d1791f0961df5bea10d81b42e9e4ee4fb29356b3d75587ab781cac9e6a` |
| [P-CU1–2](../../history/editions/48b71c984349-precision.md.txt) | `48b71c984349346b20975fab28b177f397ac7a7671556d4de5020df34d6c2c37` |
| [PL4 v1.27.0](../../../releases/v1.27.0/pl4.tex) | `8ea1aec35f21a73e214ed06104b75e5b31fed1ce29c278d88ca12a0ad6cd63e0` |

The fixed homotopy text itself was unchanged from 02. Its revised bibliography in 03 correctly identifies the text in the older CU directory as read at tag v1.27.0. The rolling sibling modules are identified here at their review hashes. Subsequent edits are outside this receipt unless explicitly recorded. For [the H3 correction](../high/VERIFICATION.md) I checked the use of outgoing faces in the initial decomposition against PL4 660–752. With the incoming collar first and every remaining face in increasing dimension, all proper faces are processed before a block and no coface has been processed. The attaching patch is therefore the whole lower-factor rim times the normal factor. At an outgoing face the link is a ball, its cone is still a ball, and the cone on the boundary of the link belongs to the exposed part of the normal rim. The two-mark frontier has a free cutting coordinate also on the original boundary. This addresses the missing outgoing foot in the old H2 convention at the interface used here. The two uses in the five-dimensional argument are the supplied filling of the double and the final constructed filling. Neither requires a new five-dimensional product theorem.

## HF-09. Finite diagnostics

Use `python3 diagnostics.py` from this directory. The recorded run uses Python 3.9.6 with the standard library. The input ranges and negative tests are literal in the program. Reproduction used `python3 diagnostics.py | diff -u diagnostics.txt -` with that version. A different version changes the first line. The code has SHA-256 `07e3add67df64b8dfe435c1f3ecccf7ccc38fc6269d120d70d6c0cb95755ef06` and the output `881c9fa36f4be72c79fc3ced314d53e6138580fe6ed9b19037f6cbf28cf2da1c`.

1. For simplex dimensions one to five the code generates the nonempty chains of nonempty faces. For every missing horn face it checks the double-subdivision carrier and the last-vertex boundary, then tests monotonicity under removal of one chain entry. This gives 62,276 vertex cases and 246,672 covering comparisons. In 61,656 vertex cases the set of maxima really is a strict subface. A variant missing the extra horn apex fails on a chain consisting of the full two-simplex.
2. For first degrees $1\le b\le6$, second degrees $0\le q\le5$, and $2\le t\le\min(b+1,5)$, enumerate every shuffle. On the first simplex evaluate the integral basis obtained by cobounding the cochains on the $(t-1)$-faces missing vertex zero. This is a basis of the cocycles on that simplex by coning to vertex zero. The code checks that a first repeat kills the twist and that the two zero-face translations telescope in the simplicial face identity. It then checks the back restrictions for normalized fronts. All 16,884 individual high coefficient tests vanished. There were 630 face tests with a possible nonzero component at the lower degree $b-2$, so a stricter drop cannot be inferred from the same back-vanishing argument. The excluded case $t=1$, $b=1$, $q=0$ fails as expected.
3. Compute the local determinants for the parabolic graph, with both possible orientations of each of the two projected pairs, including interchanging the branches. Of sixteen endpoint assignments exactly eight fail the opposite-sign test. This checks the sign convention in HF-06. It is not an algorithm for constructing the smooth correction.

All calculations are finite integer tests. They supplement the mathematical comparison and cannot establish the required statements on nonstandard tuples. To check the handoff bytes use `shasum -a 256 -c SHA256SUMS`. The next priority for a broader assessment is a separate review of the earlier variable smooth ball-extension proof and the independent tracking of its fixed model uses.

