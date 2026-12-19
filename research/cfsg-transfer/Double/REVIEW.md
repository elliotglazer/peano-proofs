# Review of the assembled argument

**First assembly, 18 December 2026 UTC.** The [draft PDF](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/verification/public/transfer/earlier/R090/research/cfsg-transfer/Double/double-covers.pdf) has SHA-256 `573aac39bc189991d6fac7014b17d60ee3927f6e51456490441026f8a00b69ae`. The [results](RESULTS.md) and [applications](INPUTS.md) are indexed to the individual chapter files. The [claims](PROJECT.md) specify precisely the results under review.

These records are author readings by Codex. The underlying research has also been checked in parts by other instances in this project. There has been no external refereeing or machine verification.

| Chapters | Reading and application |
|---|---|
| 1–3 | [From the variable input to four fixed centralizers](../Closure/PartV/01-03.md) · D1 and the uniform part of D2 |
| 4 | [The local calculation at three](../Closure/PartV/04.md) · D2 at eight and the smaller group used at eleven |
| 5–6 | [Two exclusions](../Closure/PartV/05-06.md) · D2 at nine and ten |
| 7–9 | [Characters and order](../Closure/PartV/07-09.md) · D2 at eight and the reusable placement argument |
| 10–11 | [The representation and word test](../Closure/PartV/10-11.md) · D2 at eight and five supplementary bounds |
| 12–13 | [Local calculations at three and five](../Closure/PartV/12-13.md) · D2 at eleven |
| 14–15 | [Centralizers and involution products](../Closure/PartV/14-15.md) · inputs for both subsequent routes |
| 16–17 | [Prime restrictions and placement](../Closure/PartV/16-17.md) · D2 at eleven, order and table |
| 18–20 | [Geometry, transport and closure](../Closure/PartV/18-20.md) · uniqueness in D2 |
| 21–22 | [Presentation and conclusion](../Closure/PartV/21-22.md) · existence, four supplementary bounds and D3 |

Read the notes together with [the findings ledger](../Closure/PartV/Findings.md). Where a reading names an earlier version its hash and the earlier file have been preserved. The ledger gives the recheck after the change. See also [the prior research record](RESEARCH.md), which separates the earlier proposal to rely on published identifications from the direct proofs used here.

## State of the calculations at first assembly

The eight standard outputs compared by [replay.py](replay.py) match the frozen files. The additional run at seven also matched. Two counts gave the same output action at index 22. The calculation on the original action and the repeated action gave matching logs, including 2772 fixed points and the orbit of 406875 subsets. The [computation record](COMPUTATIONS.md) gives the commands, input files, reference logs and failure tests.

The [first review](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/verification/public/transfer/earlier/R090/research/cfsg-transfer/Double/REVIEW.md) left the larger reproduction and final assembled check open.

## First edition

See the [closing record](CHECKS.md) for the checks at `double-covers-v1.0.0` and the [editorial comparison](BUILD.md) for the changes to the opening and a link. The 22 chapter files, the input and result indices and the programs have the same bytes as in that first assembly. The [earlier finding](../Closure/PartV/Findings.md) and its recheck still apply at the specified versions. No unreviewed higher-rank result has been used to discharge D1–D3.
