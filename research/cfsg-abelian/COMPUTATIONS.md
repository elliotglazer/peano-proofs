# Part VI. Finite calculations and typesetting

## Reproduction

From the root of an unmodified checkout of `abelian-sylow-v1.0.0` with LF line endings run

~~~sh
python -E -B -X utf8 research/cfsg-abelian/check.py
python -E -B -X utf8 research/cfsg-abelian/check.py --full
python -E -B -X utf8 research/cfsg-abelian/check.py --pdf
~~~

The [driver](check.py) first checks the two [inventories](SHA256SUMS), the 34 source comparisons, chapter expansion, statement labels, review files and saved outputs. A changed-output control must fail. The first line uses only the Python standard library. The second runs the calculations below. The third reads and renders the released PDF. The checks are read-only. Use CPython with assertions enabled. The recorded environment used CPython 3.12.16, NumPy 2.3.5 and Node.js 24.24.0. The PDF check used pypdf 6.21.4, pypdfium2 5.13.0 with PDFium 153.0.7999.0, and Pillow 13.0.0.

## Calculations for the proof

The [nine-run driver](../cfsg-transfer/Abelian/replay.py) compares complete stdout after line-ending normalization. Its [reproduced digests](runs/full.txt) refer to the individual output files linked below. The older [calculation inventory](../cfsg-transfer/Abelian/COMPUTATIONS.md) supplies the individual invocations. See [VI-R6 and VI-R12](FINDINGS.md) for the change in the role of the path search and the number of expanded transitions. In addition the present driver replays the coset count and the extra integer calculation.

| Check | Program and input | Output | Mathematical use |
| --- | --- | --- | --- |
| C1 | [Signed divisors, classes and group law](../cfsg-transfer/Work/T01/checks.py) | [T01](../cfsg-transfer/Work/T01/checks.txt) | The candidates 1575 and 1463 arise from bounded divisors. The valuation test leaves 1463. Independent integer and formal identities check the signs and the coordinate law. |
| C2 | [Fixed groups](../cfsg-transfer/Work/T02/check.py), [planes](../cfsg-transfer/Work/T02/planes.py), [second reading](../cfsg-transfer/Work/T02/review.py) | [Fixed groups](../cfsg-transfer/Abelian/outputs/T02-check.txt) · [Planes](../cfsg-transfer/Abelian/outputs/T02-planes.txt) · [Divisors](../cfsg-transfer/Abelian/outputs/T02-review.txt) | Checks the low endpoints, patterns and divisor calculation. The finite sweep of odd degrees through 101 is only a test. Chapters 23–26 give the general argument. |
| C3 | [Exponent driver](../cfsg-transfer/Work/T03/replay.py), [test specification](../cfsg-transfer/Work/T03/COMPUTATIONS.md), [moduli](../cfsg-transfer/HighRank/projective/ree/witnesses.json) | [T03](../cfsg-transfer/Work/T03/replay.txt) | The two explicit integer tests of Chapter 28. The specialization counts are 120, 45, 12, 3 and 1. The resulting degree bound and subfield argument reduce the problem to 1,153 exclusions using 71 moduli of maximum degree 337. |
| C4 | [Small action](../cfsg-transfer/Work/T03/check_model.py) | [Reconstruction](../cfsg-transfer/Abelian/outputs/T03-check_model.txt) | Checks the example over the field of 27 elements on all 19,684 points. The general comparison uses the marked actions, exponent theorem and exchange map in Chapters 27–31. |
| C5 | [Model and signed calculations](../cfsg-transfer/Work/T04/replay.py), [coefficient data](../cfsg-transfer/B4/data/half-certificate.json), [signed words](../cfsg-transfer/Shared/catalogue_data/words.json) | [T04](../cfsg-transfer/Work/T04/replay.txt) · [Model](../cfsg-transfer/Work/T04/check.txt) · [Integer search](../cfsg-transfer/Abelian/janko-one.txt) · [Matrices](../cfsg-transfer/Abelian/seven.txt) · [Transitions](../cfsg-transfer/Work/T04/j1_moves.txt) | Checks the three original input objects, formal coefficient identities, class restrictions and order, the matrix realization at eleven and the signed presentation. See [calculation details](../cfsg-transfer/Work/T04/Checks.md). |
| C6 | [Separate Janko calculation](../cfsg-transfer/Work/T04/review_janko.py) | [Matrix check](../cfsg-transfer/Work/T04/review_janko.txt) | Recomputes the order and centralizer with a different matrix representation. The product coefficient bound prevents carries. The order-60 factor is compared with its action on five fours. |
| C7 | [Exponent comparisons](../cfsg-transfer/Work/T04/compare_replays.py) and [additional integer replay](Review/review17.py) | [Comparison](../cfsg-transfer/Work/T04/compare_replays.txt) · [Extra replay](Review/review17.txt) | Reproduces both lists and the exclusions. Only the CPython version header of the latter is excluded from comparison. Its original run was on 3.12.14. |
| C8 | [Row five](../cfsg-transfer/HighRank/transfer/cosets.mjs), [invariant](../cfsg-transfer/HighRank/transfer/Presentations.md) | [Separate run](runs/cosets.txt) · [Combined rows](../cfsg-transfer/HighRank/transfer/cosets.txt) | The 25,080 live cosets and cyclic subgroup of order at most seven give the upper bound $7\cdot25080=175560$ for the fixed presentation. |

The three underlying commands for `--full` run from the repository root as follows.

~~~sh
python -B -X utf8 research/cfsg-transfer/Abelian/replay.py
node research/cfsg-transfer/HighRank/transfer/cosets.mjs research/cfsg-transfer/Shared/catalogue_data/words.json 5
python -I -B -X utf8 research/cfsg-abelian/Review/review17.py research/cfsg-transfer/HighRank/projective/ree
~~~

## Why the checks suffice

At five the [integer search](../cfsg-transfer/HighRank/balance/janko_one.py) enumerates the divisor and degree alternatives in Chapter 14. Its old path enumeration is now a cross-check of [Lemma 16.1](chapters/16-janko.tex). The [matrix calculation](../cfsg-transfer/Abelian/seven.py) verifies the signed substitutions, distinct matrices, closure and full centralizer of order 120. Combined with C8 it gives equality of the orders and hence the isomorphism. The fixed-instance argument of V supplies the derivations. See [09](Review/09.md), [10](Review/10.md), [23](Review/23.md) and [28](Review/28.md).

The [explicit generator](../cfsg-transfer/Work/T04/j1_moves.py) and [its proof](../cfsg-transfer/Work/T04/J1.md) represent all 702,240 transitions by earlier derivations on exact substrings. Acyclic substitution, reversal and prefix offsets give a literal derivation for every transition. The program checks the compressed construction, and expands two transitions of lengths 2,048 and one. For a base path of length $m$ and output residue $k$ at initial residue zero, summing over the seven residues gives $7m+k$ moves. The computed total of 35,365,835,642,340 is the length after expansion. The entire expanded list has neither been traversed nor stored.

In Chapter 28 the formal nonvanishing tests precede the degree bound. The remaining tests reduce polynomial remainders over the prime field. Agreement between the convolution implementation and the [integer implementation](../cfsg-transfer/HighRank/projective/ree/independent.py) is supplemented by the [comparison calculation](../cfsg-transfer/Work/T04/review_exponent.py). The negative controls include altered denominators and signs, a changed generator, invalid table endpoints, a forward reference, a repeated polynomial factor and prescribed-exponent tests. The [mathematical argument](Review/17.md) provides termination and completeness of the enumerations. Ordinary software, exact input decoding and execution are trusted for the reported runs. The proof uses fixed finite identities and bounds, with no axiom asserting program soundness.

## Typesetting

In separate clean working directories compile the [single source](../../releases/abelian-sylow-v1.0.0/abelian-sylow.tex) and [volume](volume.tex) with its `chapters` directory. The recorded builds used Tectonic 0.17.0 with the cached bundle.

~~~sh
tectonic --untrusted --only-cached --keep-logs --keep-intermediates abelian-sylow.tex
tectonic --untrusted --only-cached --keep-logs --keep-intermediates volume.tex
~~~

Both builds had clean TeX logs. The host emitted a Fontconfig notice about its default configuration. The extracted text, decoded page streams, page boxes, named destinations, annotations and RGB renders agreed on all 126 pages. Sixteen pages were inspected visually. The [page digests](pages.tsv) are for decoded streams and RGB buffers at 108 dpi. The [19 web links](web.tsv), 972 internal links and 538 destinations belong to this edition. The RGB digest of the consecutive buffers is `13f794d9acf8c51ade2fd61a98e79033a7ea064dcdb2ac824b717d5bcdabb2f7`. Metadata and changes of renderer can affect binary hashes. These comparisons establish consistency of the copies.
