# Part VI · Finite checks

[Replays for the full manuscript](#checks-for-the-assembled-manuscript) · [Build](#typesetting)

## Earlier checks through Chapter 16

Run in the directory containing [this paper](README.md). Only Python 3.10 or later and its standard library are required for the new essential checks. The recorded environment was CPython 3.12.14. Both checks were rerun on the collected sources and their output compared in full after line-ending conversion. The [manifest](SHA256SUMS) binds the programs, data and logs.

~~~text
python -B -X utf8 ../HighRank/balance/janko_one.py
python -B -X utf8 seven.py ../Shared/catalogue_data/words.json
~~~

1. [Integer checks](../HighRank/balance/janko_one.py) with [full output](janko-one.txt). The search bounds and equations are [14.1–14.4](14-five.tex) and [16.1](16-janko.tex). A signed divisor search at 280 candidate sums gives two indices. The valuation bound at three removes 1575. The prime-normalizer choices have four joint survivors, two alternatives at each of two independent pairs. The centralizer proof resolves them. Of 34 square-sum lists only one satisfies both rational-column tests. The searches over the remaining restriction coordinates give nine vectors with the indicated repetition. Of the 2400 admissible label orders six pass the necessary path checks. Every survivor has the displayed degree-seven vector at position six. The code rejects both a perturbed product trial and a zero denominator, a changed class coordinate, and a changed even trace. This check uses ordinary integer arithmetic, the integer square root, combinations, products and permutations.
2. [Matrix verification](seven.py) with [full output](seven.txt). The [signed words](../Shared/catalogue_data/words.json) have SHA-256 `49deba8cdf3efdaafbc7f5da4c3053b41745c6ae8dbeac0a8806197c4fb5d198`. The checker validates the digest and index five. It scans every first occurrence under both generators, with a matrix represented by a tuple of seven byte rows. Equality compares all entries. The stopping bound of 175560 accepts only a closed list of the exact size. It verifies the words, the three specified generator positions, the conjugates of the sign and the diagonal Sylow group, the full count commuting with the sign, and all classes of the indicated order-sixty factor. It rejects a changed relator, a different second generator, a position outside the centralizer, a wrong generating position inside it and an undersized Sylow list bound. See [16.3–16.4](16-janko.tex) for the implication to simplicity, occurrence and the literal presentation. The upper bound is the previously checked [V.11.2](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-transfer/Double/11-mcl-words.tex#L164), with its [coset replay](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-transfer/Double/COMPUTATIONS.md).

Optional discovery work used NumPy 2.3.5 with signed 32-bit integers. Products of reduced entries have sums at most 700. Run `python -B -X utf8 ../Closure/PartVI/search.py ../Shared/catalogue_data/words.json`. The [saved script](../Closure/PartVI/search.py) combines two searches with the input path supplied as an argument. It returned [the indicated conjugator and centralizer indices](../Closure/PartVI/search.txt). No correctness assumption about this search is required once the integer checks pass.

The mathematical deductions are separate from these enumerations. The evidence assumes accurate execution of the stated Python operations and storage of the indicated bytes. No floating-point estimates, black-box group recognition, or proof-assistant axioms enter these tests. The complete third witness list of word derivations is specified by a terminating generator in V.1.6. It has not been expanded by the matrix check.

## Checks for the assembled manuscript

Run `python -B -X utf8 replay.py` from this directory, with the neighboring work and earlier input directories present. The [driver](replay.py) starts a fresh interpreter in each source directory, aborts on a failed process, normalizes CRLF to LF, compares the complete standard output with the preserved bytes, and prints its SHA-256. Restrict a run by appending one or more of `T01 T02 T03 T04`. The authors and the assembler used CPython 3.12.16 and NumPy 2.3.5. Each script was also run separately by the assembler. The individual records document the domains, bounds and invalid inputs.

| Driver | Output | Use |
| --- | --- | --- |
| [T01 checks](../Work/T01/checks.py) | [Log](../Work/T01/checks.txt) | Signed divisors at five, order identities and the multiplication law over the prime field. [Bounds](../Work/T01/Checks.md). |
| [T02 check](../Work/T02/check.py) | [Log](outputs/T02-check.txt) | Fixed quotients, field action at 27 and the matrix coefficient. The [proof](../Work/T02/CHECKS.md) distinguishes examples from the general argument. |
| [T02 planes](../Work/T02/planes.py) | [Log](outputs/T02-planes.txt) | Small linear maps and connected graphs in the [review of Chapters 5–7](../Work/T02/Review-05-07.md). |
| [T02 review](../Work/T02/review.py) | [Log](outputs/T02-review.txt) | Independent search at five using half-differences, with [bounds](../Work/T02/Review-T01.md). |
| [T03 replay](../Work/T03/replay.py) | [Log](../Work/T03/replay.txt) | Nine points, the field of order 27, and both polynomial calculations using [pinned inputs](../Work/T03/COMPUTATIONS.md). |
| [T03 model](../Work/T03/check_model.py) | [Log](outputs/T03-check_model.txt) | Additional check at 27 of the matrix comparison on all 19,684 points, with [reconstruction by intersections](../Work/T03/Review-T04.md). |
| [T04 replay](../Work/T04/replay.py) | [Log](../Work/T04/replay.txt) | [Pinned data and model](../Work/T04/Checks.md), the two earlier checks at five, and the [transition generator](../Work/T04/J1.md). |
| [T04 Janko comparison](../Work/T04/review_janko.py) | [Log](../Work/T04/review_janko.txt) | Second test of matrices, order and the centralizer, with [proof](../Work/T04/Review-15-16.md). |
| [T04 coefficient comparison](../Work/T04/compare_replays.py) | [Log](../Work/T04/compare_replays.txt) | A [further implementation](../Work/T04/review_exponent.py) checked all 181 polynomials and all 1,153 remainders. See [the reading](../Work/T04/Review-T03.md). |

The general exponent argument reduces to 181 nonvanishing tests and 1,153 exclusions in 71 quotient rings of maximum degree 337. The checks at the prescribed exponent are controls. For the first Janko presentation the extra derivation generator verifies 702,240 signed transitions, with 35,365,835,642,340 elementary moves after expansion. The program verifies the compressed construction and one expanded example. The complete expanded list has not been stored.

## Typesetting

For the chapter build use `tectonic --untrusted --only-cached --keep-logs --keep-intermediates abelian-sylow.tex` with the bundle available. For the single file use [assemble.py](assemble.py), compile the output in a separate directory with the same engine and compare. The check used Tectonic 0.17.0 and pypdf 6.21.4. The host printed a Fontconfig notice about its default configuration. Both builds completed with no missing characters, unresolved references or overfull boxes. The text and page streams were compared after PDF decoding, with no reliance on timestamps in the file metadata.
