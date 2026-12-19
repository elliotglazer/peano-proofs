# Version addendum and disposition

18 December 2026 UTC. This addendum preserves the earlier hash record. The two substantive review notes apply to D0 as specified below. Later checks apply to the indicated working revisions only. No manuscript source was modified in this review.

## Exact D0 identification

The assembled source `editor/build/v0/vojta.tex` has SHA-256 `839a8908ac36723dcc8e23fe04173bbc98fc259847b0660dc5050eb0ffb16f22`. The initial `sources.sha256` records the live working files as they stood when the list was generated. Ten of its eleven manuscript modules are byte-identical to the D0 modules, including all four primary review targets and both the contact and arithmetic sections. The additional two entries in that list are external reference files. The opening was already at an intermediate working revision by the time the list was generated.

| Opening | Bytes | SHA-256 |
| --- | ---: | --- |
| Initial header before assembly | 7,318 | `f978091c6522ca4114021fdb91edd65aee3b27c691877e85771701ae29b5b929` |
| D0 | 7,308 | `2949c2a1f9605bd30a1cf17bfed389d30438a949000775d1c74684b891e9692b` |
| Intermediate working revision in `sources.sha256` | 7,308 | `479fd91870e05d8389efb2163f196a026a1a7622f740ad8e01d92b60f3968608` |
| Later working revision in `sources-r2.sha256` and `sources-r3.sha256` | 7,408 | `74225e3a0d3c85838fd4379462a96396a44f84a34e575f844b5a99b5a9c49f5c` |

The preassembly header included a sans-serif command. D0 removed it. The intermediate edit after D0 added a plain first-page style and rephrased the sentence about presentation promises as “The algorithm assumes these promises.” The two 7,308-byte files differ by exactly these two edits. Neither changes the mathematical assertion or the use of the hypotheses in the reviewed sections. The later opening also permits testing the preimage of the divisor on the supplied projective source. Its interpretation appears in the later search section, checked below.

Run `python3 d0_binding.py` here, or supply the path to the D0 assembled source as a single argument. The script splits the exact assembly markers, removes the one separator newline between modules, verifies all ten matching digests, and reconstructs and hashes both opening variants directly from D0. The expected result is `d0_binding.txt`. The intermediate digest is of a genuine working edit. It is reproducible even after further changes to the live opening file.

## Findings and checks of revisions

**Primitive finite-place normalization.** In the initial Jacobian section, lines 138 and 151–154 require keeping the primitive integral polynomial after denominator clearing. A reading with the monic representative in the potential would lose the pointwise inequality at denominator primes. The intermediate revision in `sources-r2.sha256` supplied an explicit local correction. The revision in `sources-r3.sha256` also specifies that the monic representative is retained for the logarithmic potential. These two edits together resolve the issue. In the revised proof let C be the maximum norm of coefficients of the monic F at p, so C≥1. For an integral x, the local primitive value has norm |F(x)|/C. Its negative logarithm is nonnegative and is at least log p at a contact. Thus the potential plus log C controls the contact and the corrections sum to at most the small coefficient-height sum. This argument needs just one prime weight even for many contacts.

**Mixed induction.** Line 201 of the initial foundations section could be read as claiming definability in the arithmetic reduct. The R2 and R3 wording explicitly uses the mixed induction scheme, which is sufficient for the proofs. Quantifying over lower codes with a fixed upper input does not require elimination of upper quantifiers.

**Malformed index.** The implication in the initial search proof was correct, with a potentially ambiguous instruction about rejecting malformed codes. Both later versions explicitly make T true in this case. This gives the required polarity.

**Homogeneous supports.** In the later versions of the opening and search, the alternative positive test uses the unique lift on the supplied inverse chart. The power-membership calculation in `geometry.tex` lines 356–378 applies to the dehomogenized equations on Y with a unit ambient coordinate. Clearing constants and excluding the primes at which a nonzero equation loses primitive normalization costs a bounded initial contribution. The witnessed list from the generic descent still suffices for the upper formula. This change requires no alteration to the finite-search theorem.

## Optional precision edits

The proof supplied enough information to reconstruct the following conventions. Explicit wording would prevent vacuous lists and arbitrary external choices in the local sum of `v:ed:full`.

* At `volume.tex` line 13 use “For a nonempty $M$-list of nonzero top wedges”.
* At lines 17–18 use “Choose in $N$ a table giving one extension of the absolute value at each place of $S$, common to all entries at that place.”
* After the first critical-value characteristic polynomial in `jacobian.tex` lines 58–60 one may add “Over a splitting field each local quotient at a root of multiplicity $e$ has a basis of consecutive powers of the linear factor up to $e-1$. Multiplication by $P$ is triangular there with diagonal the critical value.” This explains why repeated critical points are counted with multiplicity.

These suggestions are editorial. Every actual application uses a nonempty list by full rank, an internal table of places, and the characteristic-polynomial multiplicities. I found no further failure in the reviewed logical and determinant arguments under the stated arithmetic inputs. This review checks the indicated interfaces and conclusions only. It is neither a formal derivation nor a verdict on all inputs to the complete paper.

