# Working notes and earlier proofs

[Catalogue](catalogue.md) · [File index](index.json) · [Historical identifiers](tags.json) · [Papers](../../verification/papers.md) · [Findings](../../verification/README.md)

These are the original mathematical drafts, rejected approaches, objections, proposed insertions, calculations and reviews available for the arithmetic and unit-distance papers. They record intermediate work. Some assertions were subsequently corrected or abandoned. Refer to the [release register](../../verification/releases.md) and the indicated edition of the paper for the statements actually asserted. Occurrences of “independent” in an old working note can refer to separate passes within one author team. They confer no independent review status.

## Smith–Toda complexes

Read [N030–N068](catalogue.md#topic-308) with the [arithmetic specification](../../verification/308.md), [second review](../../verification/308-recheck.md) and [later corrections](../../verification/precision.md#smithtoda-complexes).

| Question | Working records |
| --- | --- |
| Where is the original argument? | [N030–N045](308-01.txt) contain the eight parts on finite presentations, fixed stems, cobordism, powers, the quotient, coefficient realization, normalization and detection, interleaved with the first objections and proposed changes. N044, N046 and N047 point to earlier tagged files. |
| What was questioned? | N033–N034, N038–N039, N042–N043 and N045 include the coefficient, cube and foundation checks. [N057–N062](308-03.txt) address lifting, program uniformity, the normalization cube, the detector, the norm and the power. |
| Which repairs were attempted? | [N063](308-03.txt), [N064](308-04.txt) and [N065](308-05.txt) are different complete edited drafts for the cube, norm and power. A change in one need not appear in the other two. |
| What changed in the paper? | [N048–N053](308-02.txt) and [N055–N056](308-03.txt) include the first AMS body, cross-checks and the proposed arguments about moving weights and Appendix E. N066–N068 concern earlier assembled versions. |

The [December 14 collection](../308-followup-2026-12-14.md) and the dated files beside it continue this work. In particular the [lens coefficient calculation](../308-audit-lens-coefficient-identity-2026-12-16.md) specifies the geometric hypotheses used in passing to (43). The calculation alone does not establish those hypotheses.

## Other series

| Material | Notes | Where to find the decisions |
| --- | --- | --- |
| Polynomial recurrence and parity | [N341–N372](catalogue.md#topic-recurrence), including N355–N359 on conditional expectation and directional cubes | [SZ](../../verification/sz.md), [uniformity](../../verification/uniformity.md#polynomial-recurrence) |
| Finite sums and products | [N001–N023](catalogue.md#topic-164), including N017–N018 on inverse estimates and limits | [SP](../../verification/164.md) |
| Euclidean Ramsey configurations | [N024–N029](catalogue.md#topic-172) | [ER](../../verification/172.md) |
| Chromatic fixed points | [N069–N106](catalogue.md#topic-314), including N099–N100 on gluing and smash nilpotence | [CS](../../verification/314.md), [shared inputs](../../verification/314-recheck.md) |
| The stable Hurewicz image | [N107–N129](catalogue.md#topic-316), including N126 on the framed calculation | [CU](../../verification/316.md) |
| First-order arithmetic | [N200](catalogue.md#topic-arithmetic) | [Conservation](../../verification/conservation.md) |
| Unit-distance graphs | [Transfer](catalogue.md#topic-transfer), [graphs and estimates](catalogue.md#topic-graphs), [angular arguments](catalogue.md#topic-angular), [planar bounds](catalogue.md#topic-planar) and [spatial and sampling proposals](catalogue.md#topic-spatial) | [Applications](../../verification/applications.md), [planar paper](../../verification/double.md), [paper revisions](../../verification/papers.md) |

## Contents and limits

The catalogue covers the development through v1.0.0, the changes of format, the arithmetic reviews through v1.10.0 and the early unit-distance arguments through v1.21.2. Of the 494 entries, 397 texts are in 44 volumes, 95 are now local [edition copies](editions), and two are aliases. A version gives a source edition. It need not be the first appearance of the file.

The earlier collection marked 18 edited bodies. Its omissions comprised local paths, introductory lines and coordination text. This public edition also replaces superseded links, removes contributor identifiers and omits file information about supplied manuscripts. Relative to the preceding collection, 146 entries in volumes and 26 separate copies have changes in their bytes. The [catalogue](catalogue.md) and [index](index.json) distinguish edited texts. The [Hadwiger–Nelson note](../../verification/public/rotations.md) gives the comparison with the earlier public distribution before the common link changes. The [revision record](../../verification/public/revisions.md) is a concordance of earlier references.

The current index gives the offsets, lengths and SHA-256 digests of the texts presented here. The historical [identifier table](tags.json) records earlier digests only. Working papers and rejected arguments are included for study. The mathematical results appear in the [article inventory](../../verification/papers.md) with their own qualifications. No complete recovery of every intermediate draft is claimed.

From the repository root run

~~~sh
python -E -B -X utf8 scripts/check_history.py
python -E -B -X utf8 scripts/check_history.py --show N060
~~~

The first command checks all bodies and boundaries and rejects altered copies. The second prints the specified mathematical note. Historical programs in the catalogue are read as text. A path quoted inside a working note may refer to the layout in use at the time.
