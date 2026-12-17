# C3 · The two estimates for the same numerical family

**Review manuscript · 17 December 2026 UTC** · [PDF, 162 pages](erh.pdf) · [TeX](erh.tex)

[Previous version](../c2/README.md) · [Original working paper](../../../README.md) · [Original review questions](../../../CHECKS.md)

This is a paper argument for Theorem 1.2 on p. 4. The numerical test is on pp. 3–4. Proposition 5.1 gives its analytic meaning. In particular the index of the distinguished coefficient counts zeros **with multiplicities**. It need not count copies of just one zero.

## How to check the comparison

* At p. 58 fix the two prices and use the same unweighted array at every occurrence of the basic test. At p. 84 take the limit in the pressure calculation with the field and lane data fixed. Only then take the outer limit. This matters when the number of lanes has no prescribed upper bound.
* At p. 105 check the three precisions, the output addresses, and which copies of the carry are available at the two prices. For the upper bound the superscript plus retains different output addresses even at a collision of residues. For the lower bound retaining the entire carry as an extra input to a successive read could disclose the value that the read is supposed to recover.
* At p. 147 compare the bounds after subtracting the *same full allowance* for the low signals and dividing by the same positive lane count. The choice of one split principal prime with $q\ge10000$ is made before choosing the regular bands.
* The finite comparison on pp. 148–161 specifies where [the tagged plane argument](../../../../../releases/v1.23.0/schanuel.tex) is used. In the counting calculation each adaptive call uses its actual arguments. In the field estimates the independent choices are attached to entries of maps on whole chunks. Copies of the same chosen entry in the expansion must use one value.

Additional changes from C2 concern list coding before primitive recursion, place weights and the prime ideal condition, the variables in the unit integral, explicit checks at zero factors and the uniform depth of the geometric extensions. In the spectral argument the normals are fixed before testing. The dense families of offsets are data of the individual algebras, so they may be rescaled.

The build used `tectonic -C --keep-logs erh.tex` with cached packages. It resolved 761 internal references with 342 labels. A rebuild may change the PDF date. This is a saved review copy. The checks on previous versions remain attached to those versions. No verdict of independent review, formal verification or release is made here.

| File | SHA-256 |
| --- | --- |
| erh.tex | `fcc6116932d18c5f677ec6c406c586adb68132723d8c6af72b970bfe0308935f` |
| erh.pdf | `be6f6e332c558089aee93704b2acc689850728d349711146ae2627aa55309601` |

