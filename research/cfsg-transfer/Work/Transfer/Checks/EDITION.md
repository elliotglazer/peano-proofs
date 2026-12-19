# Reproduction of the classification transfer, 19 December 2026

For the edition `cfsg-transfer-v1.0.0` read [the mathematical assessment](../EDITION.md) and [the application ledger](../INVENTORY.md) with these results. The [manifest](../../SHA256SUMS) binds the archived inputs, programs and outputs under `Work`. The main program uses Git objects of [the Axiom source](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90), called `AX` below. `TC` denotes [the catalogue source](https://github.com/TauCetiProject/TauCeti/tree/8da081f38942c3b2b4930ac863f772106d6ef9d8). Substitute local paths and keep LF endings. CPython 3.12.16 with assertions enabled, NumPy 2.3.5 for the main suite, Node.js 24.24.0 and Git 2.50.1.windows.1 were used for the production comparisons. Each valid run below had exit status zero. Where outputs are compared, normalize CRLF to LF.

## R1. The earlier computations

From this directory run

~~~sh
python -B -X utf8 replay.py AX --compare expected
python -B -X utf8 fixed.py TC
~~~

The [33 program descriptions](COMPUTATIONS.md) and [three fixed calculations](FIXED.md) give the applications and controls. Replays matched the archived outputs, including all 54 lines for the Thompson table starting from the initial row. The additional comparisons of altered outputs are recorded there. Required objects and package conventions are given in the [runner instructions](README.md#numerical-checks-of-the-assembled-argument). Changes to the section texts did not modify inputs to these computations. The working tree alone of a remote clone that has omitted the cited objects will not suffice.

## R2. Additional fixed models

From this directory run

~~~sh
python -B -X utf8 supplement.py
~~~

The [runner](supplement.py) checks [20 input hashes](supplement/inputs.sha256) before executing any of its nine comparisons. They were reproduced twice. The checker rejected all 27 modified outputs, formed by dropping a byte, appending one or changing the first byte. A copy of the Held data with the root replaced by zero failed the orbit-size check. The following entries give the actual standard outputs. The [fixed comparison](../T29/Edition.md) explains the directions of the maps and how each computation bears on the model identification.

| Input | Output and purpose |
| --- | --- |
| Held | [Transport and subgroup chain](supplement/held.txt) with transport orders 21 and 7 |
| Janko | [Cosets and action at 7](supplement/janko.txt) on the prescribed words |
| Conway | [Seed recovery, 45 relations, orbit and index checks](supplement/conway.txt) |
| Fischer | [Even words](supplement/even.txt) and [the order-nine check](supplement/nine.txt) with the root and scalar conventions fixed |
| Thompson | [Signed blocks](supplement/order.txt), [span and constraints](supplement/simple.txt) and [the marked local action](supplement/local.txt) |
| T29 | [Signs, brackets and half maps](supplement/coefficients.txt) including deliberate changes to signs, letters and coefficients |

The last entry is the complete [T29 output](../T29/edition.txt). Older independent source calculations used by the linked proofs retain the dates and limitations of their own records. In particular [T29 §6](../T29/Edition.md#6-reproduction-and-scope) specifies which larger archived calculations were compared by digest.

## R3. The cover at position 2

From the parent `Transfer` directory run

~~~sh
python -I -B -X utf8 T16/m22.py
python -I -B -X utf8 Checks/normalize22.py
~~~

The original [M22 calculation and controls](../T16/Edition.md#6-replay) and [normalizer calculation](../FixedFamilies.md#L62-L93) passed. The production run gave [these first results](../T16/m22.txt) and [these extended results](normalize22.txt). Their LF digests are `2f77c9f2f5d33395d041042ee032774452f12be5ee81c06539acab41549713cc` and `3e72fdba856f6331196a74b658e47f1d8062268e5f55d1f729d8a73b3f0d88d9`. The two tests of the marked word distinguish the generator from its square and detect the reversed letter. The order-1,344 normalizer has an intersection of order 64. The 32 candidate vectors all admit corrections on this intersection. Only 16 do on the whole Sylow subgroup. Necessity of the vector constraints suffices for this implication. Conjugation and the transfer of odd index 21, proved in §24, are essential.

For a second calculation put the single Python block of [the normalizer review, §4](../T16/NormalizerReview.md) into a file, preserving the terminal LF, and run `python -I -B -X utf8` on that file. The code digest is `101b8fd7a9ed2331be33fb0eec07b462a5dfd879199fa344a83d5790af36a81b`. I obtained the three recorded lines exactly, LF digest `4f148d532059afc22dc9a2deeddc7386bf0e6cee688fd9338008f25ba3b4ecf6`. In particular the ranks 22 and 23 are unchanged on adjoining the intersection test and increase on adjoining the full Sylow test.

## R4. Two vertex actions and the comparison for $J_2$

From the [classification project](../../../), with `AX` the Git repository above, run

~~~sh
node Work/Transfer/T18/edition/vertices.cjs .
node Work/Transfer/T18/edition/j2.cjs AX
python -B -X utf8 Work/Binary/check_article.py
~~~

The first two commands gave the [vertex](../T18/edition/vertices.txt) and [seven-letter](../T18/edition/j2.txt) outputs, exactly as archived. The first includes closure on 4,096 words. The second checks the marked generators and transitions in both directions. [T18, Appendices A and B](../T18/Edition.md) separates the table assertions from the required centralizer and simplicity arguments, supplies hashes of the Axiom inputs and explains the rejection tests. The third run checks the [binary article](../../Binary/README.md) after the width-four correction, including the signed ordering and four negative tests. See [the quotient proof](../T27/Edition.md#L145-L170) for the change to the mathematics.

## R5. Centralizers in the full automorphism groups

From the parent `Transfer` directory run

~~~sh
python -I -B -X utf8 Checks/primeclasses.py
python -I -B -X utf8 T07/columns.py
~~~

The [prime-order check](primeclasses.py) is an independent numerical check of [the Janko and Fischer calculation](../T07/Fischer.md). The [54 input numbers](primeclasses.tsv) are the centralizer orders in the identity, involution, order-three and required larger prime classes of the four tables in [the published edition](https://brauer.maths.qmul.ac.uk/Atlas/v3/). Use the full automorphism groups, including the second tables for [22](https://brauer.maths.qmul.ac.uk/Atlas/v3/group/Fi22) and [24](https://brauer.maths.qmul.ac.uk/Atlas/v3/spor/F24/), and the tables for [23](https://brauer.maths.qmul.ac.uk/Atlas/v3/spor/F23/) and [Janko](https://brauer.maths.qmul.ac.uk/Atlas/v3/group/J4/). Retain each class separately. The column headed `order` denotes the order of the centralizer. The [15 involution rows](primeclasses.txt) have the required valuations. Deleting $2F$ from the first Fischer extension or changing the order at $7A$ there from 84 to 252 was detected. The changed value would permit a fixed subspace of dimension two.

For the six further groups use the [published order bounds, including the Held exception](../BOUNDARY.md) and the [column check](../T07/ColumnReview.md). I repeated the six-group calculation and the supplementary test on the 25 available numerical tables with [this script](../T07/columns.py). Both programs gave their recorded outputs with and without Python optimization. The two controls on the cyclic group and the deleted Held class distinguished their prescribed cases. Of the 65 involution classes in the broader test only the outer Held class survived. The square map on the two elements of class $6C$ above the fixed involution supplies the required normal subgroup of order three. The proof uses the [published McLaughlin description](../T07/Edition.md) separately.

For a further comparison I reread the last conjugacy tables from the 25 cited version 3.004 pages in the [source list](../T07/columns.py#L21-L45), using the extension subpage for the Mathieu group of degree 22. The extraction retains the class name and the decimal centralizer order, suppressing grouping spaces, exactly as specified in [the column review](../T07/ColumnReview.md). The transcription check reproduced the 1,615-row digest `3b6d1a97600020e1372f9f6e192553b65c86210c8fe62454be0900cd8e34ea2f` and all individual hashes. As in the review, the transcription comparison can be run with `--columns DIR`. Complete tables are external published data. The finite computations use only the selected values in the repository. The class sums test transcription. They do not derive the tables from group presentations.

## R6. Reading copies

From this directory run

~~~sh
python -B -X utf8 application_index.py AX --self-test
python -I -B -X utf8 ../Prior/reproduce.py
~~~

The [current indexer](application_index.py) expands the thirty sections and two bibliography fragments, compares them with the exact single-file source and reads the pinned Git blobs. I regenerated and then verified [the application index](../APPLICATIONS.md). The 576 occurrences in 36 sections refer to 503 files. The 569 closed ranges, 13 single or initial lines and 45 file descriptions are counted separately. A passage can contain more than one interval. All five adverse fixtures were rejected. For a reference continuing beyond the stated initial line the mechanical check is limited to that line. The [reproduction program](../Prior/reproduce.py) also recovered the earlier assemblies and matched the active single-file TeX. See the [concordance](../LOCATORS.md) before applying an old source line to a new version. The checks in this section ensure that the reader has the intended references. The deductions at those references are assessed separately.
