# Verification record for T12

## Replay

From this directory, at the [project baseline](PROJECT.md)
with these working files, run

~~~text
python -B -X utf8 replay.py
~~~

Use Python 3.12.16 with NumPy 2.3.5 and assertions enabled to
reproduce the version line. The driver [replay.py](replay.py)
pins the two numeric input files and nineteen upstream source
files by SHA-256, sets deterministic hashing and single-threaded
numeric operations for the child processes, and compares the
complete output with [replay.txt](replay.txt). The bare command
does not rewrite the comparison file. The two nonprogram inputs
are [the eight-dimensional and other models](../../B5/eights.json)
and [the exact signed lists](../../Shared/catalogue_data/words.json).
The driver runs eighteen upstream programs. The remaining source,
[small_images.py](../../HighRank/balance/small_images.py),
supplies evaluated operations to [local_tests.py](local_tests.py).
The programs are called from their own directories with the two
additional argument lists visible in the driver.

The record run and an independent invocation comparing the saved
text both finished successfully. The final line of the comparison
run was

~~~text
PASS replay ce4c5f5e38b16398f99505d2975d80a21c4608980d08d9869fcc4db01215edd4
~~~

The checked local files have these SHA-256 values, on UTF-8
files with LF endings.

| File | SHA-256 |
| --- | --- |
| replay.py | 35344fbec481a6549fca56ce1acd2c827856efa0a9bf4e2dcd97190ec35f807a |
| local_tests.py | 2f4304f2def4a22e56efde147465a01e56b84b6f649f15f78bfff62463dbcef6 |
| replay.txt | ce4c5f5e38b16398f99505d2975d80a21c4608980d08d9869fcc4db01215edd4 |
| grid_tests.py | f3f431e5a0e2ee43b7b2e6b4688e3fe2ac4238172f99c76f858b465c3a6f9246 |

## What is tested

* [01](01-SparseSignalizer.md) uses ten edges in a four-space.
  The new test constructs all fifteen hyperplanes and 35 fours.
  Of the 105 pairs of distinct hyperplanes, 30 meet in one
  selected point, 45 in two and 30 in three. Ten hyperplanes
  contain one selected four and five contain four. Removing
  **any** of the ten edges breaks both requirements. The
  sign and complementary triangle checks also test the
  configuration in [02](02-RedKernels.md).
* In the quadratic fields of orders $9,25,49$ the test closes
  explicit projective matrices. A repeated small subfield
  produces orders $24,120,336$ respectively. Adjoining the
  indicated distinct conjugate gives $360,7800,58800$.
  The two tori alone generate only $24$ at nine. This
  distinguishes the small parameter from the general ones.
  The cyclic and dihedral normalizer and power tests of
  [03](03-PairedTransport.md) are evaluated at dihedral
  orders $8,16,32,64$. These finite examples supplement the
  uniform arguments, which do not extrapolate from them.
* The three line and six-letter checks of
  [LineReview](../../HighRank/standard/LineReview.md),
  [LineFourReview](../../HighRank/standard/LineFourReview.md)
  and [SixReview](../../HighRank/standard/SixReview.md)
  retain both small signs, the seven-letter exception to
  generation by one inner four, and the counts at orders
  $2880,1152$. The order $6065280$ calculation uses mixed
  products $3285,792$. The subsequent point tests produce
  $40$ points and $27$ affine points.
* At the small field action of [05 P4](05-Projective.md)
  the three field programs check the pure, mixed and axis
  calculations, including the order-$2048$ transfer test and
  the sixteen last axis cases. The Higman–Sims runs check
  the fusion, lifts, actual distinguished subgroups, four
  common markings, order-four transport and degree-22
  comparison. The subgroup orders $7680,1536,512$ give
  squared norms $3,5,7$. The independent HS checks include
  six negative tests. The twelve-letter replay gives the
  degree-eleven pair and dimensions $6,4,3$, rejecting the
  three mutations specified in [TD §6](../../HighRank/balance/Twelve.md).
* The shared five-letter runs reproduce the local binary
  actions and the $315$-point comparison. The last three
  counts are $3072,3072,64$, with equality to the complete
  set of the 64 model relabellings. The three runs reject
  two, two and four negative controls respectively.
* At each index below the local test verifies all letters
  on the model and computes a conjugacy orbit and its
  stabilizer by generator walks and Schreier generators.
  The product gives the order of the generated image.
  It rejects substituting the identity for the first
  generator and adjoining the first positive letter as a
  false extra relation in every case. The driver separately
  rejects a changed input digest.

| Index | Relators | Orbit | Stabilizer | Image order |
| --- | --- | --- | --- | --- |
| 1 | 3 | 495 | 192 | 95040 |
| 5 | 5 | 1463 | 120 | 175560 |
| 6 | 3 | 2520 | 240 | 604800 |
| 9 | 13 | 5775 | 7680 | 44352000 |

## Independent checks on the new local arguments

Run [grid_tests.py](grid_tests.py) separately in this directory.
The program uses the standard library, no data files and no
fixed catalogue images. The command and observed output were

~~~text
python -B -X utf8 grid_tests.py
08 semilinear 32 subgroups through t 11 quarters without/with eighths 3 3
11–12 field involutions 30 fix four/normalizer 4 1 triple permutations 6
A9 H_b S H_v P 480 32 192 64 centralizers [(16, 8), (32, 6)] swap involutions 8
A10 H_b S H_v P 2880 64 384 128 centralizers [(32, 12), (64, 2)] swap involutions 8
14 singular points 5 perpendiculars 8 point stabilizers 24 pointwise kernels 1
PASS grid checks
~~~

The first check enumerates all subgroups containing the
specified reflection in [08 (S3)](08-Swaps.md). Six contain
roots of the half-turn of order four. In three cases the
reflection inverts all such roots and there is no element
of order eight. In the other three, all the eighth-order
squares generate the required cyclic group and the
commutator test recovers a generator. Replacing the
reflection by a field involution fails inversion.

On six letters the test counts the odd involutions
centralizing a regular four and its normalizer separately.
Only one passes the latter test. A second involution
centralizing the four fails the triple condition of
[12 N5–N6](12-NineRecovery.md). The two explicit letter
models then give the local orders in [13 F4](13-FiveGrid.md)
and [11 N4](11-NineGrid.md) with [12 N8](12-NineRecovery.md).
Each displayed pair in the centralizer list is an order
and its multiplicity among the fourteen points in (1a)
of [09](09-GridCompletion.md). Including the omitted point
$v$ fails the two-group test in each model. The test
also compares the full swap cosets of involutions with
the orbits used for the fusion arguments.

For [14 J3](14-SharedFive.md) the final test realizes the
space of [T09 L2](../T09/TwoCentralizer.md) as even
subsets of five symbols. For each of the five singular
vectors the pointwise kernel on its perpendicular is
trivial. Fixing just the singular vector allows odd
elements of order three. The preceding Sylow calculations
are tested separately by [T09 C4](../T09/CHECKS.md).

## Boundary of the checks

The uniform arguments, including selection, odd-kernel
transport, strong closure and every fusion reduction, are
paper proofs. The checks above do not verify those proofs
mechanically. Exact local hypotheses and which transfer
steps are used are specified at each invocation in
[04](04-Quaternion.md), [05](05-Projective.md) and
[06](06-Witness.md). For the signed presentations the
replay tests the generated-image direction. The upper
bounds and finite derivation existence in the reverse
direction depend on the exact output comparisons of
[T29 Table L](../T29/Catalogue.md) and
[Fixed F1–F3](../../HighRank/transfer/Fixed.md).
The driver does not enumerate all signed transition paths.
Use [T04 J1](../T04/J1.md) for the separate transition
generator at five. The T09–T11 rank and diagram results
are used at their stated assumptions in 05 P4. Their
component tests are separate from the four displayed
ambient images.

## Typesetting and source checks

Check the assembled one-file XeLaTeX source against all fifteen
original numbered papers, then build it into an existing
temporary directory outside the source tree.

~~~text
python -B -X utf8 article.py
tectonic --untrusted --only-cached --keep-logs --outdir <temporary-directory> projective-lines.tex
~~~

The default invocation of [article.py](article.py) reads the
papers in numeric order and verifies the source and the presence
of all companion files. Pass **--write** only to regenerate
[projective-lines.tex](projective-lines.tex). The expected line
is

~~~text
PASS projective-lines.tex 15 papers, 144 companion references
~~~

The checked build used Tectonic 0.17.0+20260731 and its
cached TeX files. Fontconfig reported that it could not find
a default configuration. Compilation succeeded with no missing
characters, unresolved references or box warnings in the TeX
log. The PDF has 52 A4 pages. The original render and pages
changed on the final pass were inspected using Poppler
26.11.0 and Pillow 13.0.0. With pypdf 6.21.4 all 346 link
annotations resolved to internal destinations, covering
all 144 companion entries and all 15 papers. The outline
has 90 entries including the opening page. These are
presentation checks only.

| Checked input or output | SHA-256 |
| --- | --- |
| article.py | d6169db6693ba08fba28e58ab1f35104887026a0266748b065ba4cf932536ccf |
| projective-lines.tex | 2bee958a40f6f32b3aafa076c17231f74d432337fc1ea168872faf4f0fd2a1ce |
| Tectonic binary | e3ced88101042086cb0b031e68319c7861d446e9210b2b9cc42ee067486bb2b6 |
| Temporary PDF, 2026-12-19 | 6d48a17d8383984170ad27f0ef81a95f2f7dc368d4c6e3db927faf3835fea710 |

The PDF includes a creation time. Its digest identifies the
inspected rendering only. The tracked manuscript for this
working handoff is the TeX source. Later releases need their
own assembled PDF and review.


## Second setting of the article

The black article style uses a standard title and abstract. No numbered source proof or reference changed in the typesetting revision. The earlier digests above identify the first rendering. The source register and all 346 internal links in the new 52-page PDF were checked with pypdf against the 360 destinations. The outline contains 90 entries. The change in T29 Table L preserves the upper bounds and the generated images at positions 1, 5, 6 and 9 needed in [R4](15-Selection.md), and adds [explicit simplicity checks](../T29/SimpleSmall.md).

| Revised file | SHA-256 |
| --- | --- |
| article.py | d3faa62d63332dede1dcf200a8f01f0121b6f70e170c66e4e6fbf5f3cc393452 |
| projective-lines.tex | 26c4d664d076f1842858116f95b01e972185ae8863ef45c46db07ba56f5a2c57 |
| projective-lines.pdf | 726dcbbb3aa28ff298454aeefbdfb6d858c4d7fa723c809a86c8679bbe2c6810 |
