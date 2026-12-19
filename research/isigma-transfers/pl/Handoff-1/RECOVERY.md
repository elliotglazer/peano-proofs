# Two early versions of the proof in dimensions zero through two

19 December 2026. The identifiers L.F2 and L.F3 refer to the working
texts recorded under those findings in `L-record.md`. All digests here
are SHA-256 of complete files. The TeX uses UTF-8 with LF, including
the final line break.

## L.F3 recovered exactly

[L.F3.tex](L.F3.tex) is a verified reconstruction of the proof before
the short-link correction. It has 486 lines and 24,475 bytes. Its digest
is `8abd42861302dce78a09aee06a952645d8c2e1a04b3d4fa2d292a7864d508eaa`,
matching both L.F3 and the independent table in `Review/low.md`.

The surviving standalone proof build, `local.pdf` with digest
`cfa5acadba32909f72feaffb0a320cb3443bd36a7d7dd07e19903b955f5c02fa`,
retains the earlier wording of Lemma 4.1. Starting with L.3, `L.tex`
at `b518e119f1853a69661385f941725e9f6c3934cb685c5971c2b596de9474e0c3`,
I restored that wording and its source line breaks on lines 389–391
only. The full digest matched before saving and again on the saved file.
There is no surviving independent source copy among the files checked.

The restored lemma leaves open a reading in which the first neighbor
repeats on a triangle link. On a tetrahedron both proposed chords then
exist. The corrected proof explicitly assumes length at least four and
four distinct neighbors. Use L.3 for the theorem.

## L.F2 remains missing

The earlier digest is
`8870175f0c2551f6de8f8dc6e5fe7be1f75e5c4480807d6e7662ae8d6fb62bc2`.
The project source, build copies, frozen edition and available archive
paths yielded no matching earlier source. The retained standalone build
already has the separated equivalences and revised size estimates.
L.F2 records changes to the theorem, literal initial trace entry,
bounded path comparisons and certificate size accounting. It does not
preserve all the earlier wording. Reversing those changes from the
available evidence did not yield the recorded digest. No speculative
L.F2 text is included.
