# T04. The seven-dimensional model and catalogue witnesses

This directory contains the final two chapters for the private Part VI
assembly, plus computations, a direct construction of the transition
lists for the first Janko group and author checks. See [the target
and trust boundary](PROJECT.md).

## Order and results

1. [01-model.tex](01-model.tex) proves `t04:model`, for the
   prime-field row $14$ over $q=3^{2a+1}$ with $a\ge1$. The determinant,
   a bilinear form and the fourteen-space give the exact equation carrier
   by row reduction. We get the fixed cells, order, Sylow eight, full
   centralizer and nonabelian simplicity without assuming any recognition
   statement. The extra proposition `t04:coordinates` computes the
   three-group law and the normalized exchange on one layer from the
   matrices.
2. [02-witness.tex](02-witness.tex) gives `t04:ree` and the proofs
   of [VI.1.2 and VI.1.1](../../Abelian/01-reduction.tex) in that order.
   Apply the trivial-field results to the original and constructed
   groups and transport the actual conjugacy to the quotient labels.
   The answer uses tag $2$, index $(14,0,3,f)$. The other answers use
   III.15.5 and VI.16.4, including the two different meanings of index
   five. Neither theorem requires a catalogue assumption on proper
   sections.
3. [J1.md](J1.md) gives supplementary evidence for the fixed signed
   witness at tag $3$, index $5$. The generator checks all 702240
   transitions as proofs built from the permitted moves and matches
   every target to the actual matrix table. The full literal expansions
   are specified by a terminating generator. Only two have been traversed
   as literal sequences.

The model proof is independent of T01–T03. The comparison and the two
closing proofs use the earlier Part VI theorems and [T01](../T01/),
[T02](../T02/), [T03](../T03/) at their stated strengths.
[The check record](Checks.md) lists these inputs and the status of the
applications. The independent readings cover
[T03](Review-T03.md) and [VI.15–16](Review-15-16.md).
[The separate review of this row](../T03/Review-T04.md) includes a
comparison on the full point set at $q=27$.
No general classification claim or release verdict is made here.

## Reproduction

Run the following in this directory using CPython 3.10 or later with
the standard library. The recorded replay used 3.12.16.

~~~text
python -B -X utf8 replay.py
~~~

[replay.py](replay.py) checks the three pinned catalogue objects and
compares all four outputs after CRLF conversion. The [recorded
output](replay.txt) gives the hashes of those lists. The model check
[check.py](check.py) and [its log](check.txt) require only the
[coefficient file](../../B4/data/half-certificate.json). The
[Janko generator](j1_moves.py) and [its log](j1_moves.txt) additionally
use the indicated VI matrix code and signed words. See
[the check record](Checks.md) for the scope, negative tests and source
versions. All chapters use the common [Part VI preamble](../../Abelian/preamble.tex).

For the additional checks described in the two readings, run

~~~text
python -B -X utf8 review_janko.py
python -B -X utf8 compare_replays.py
~~~

The [first](review_janko.py) recomputes the paths by rational
decomposition on the centralizer, enumerates the matrices with packed
columns, and identifies the factor by its action on five fours.
The [second](compare_replays.py) checks all coefficients from an
[independent implementation](review_exponent.py) of the two exponent
tests against the baseline integer calculation. The [matrix
output](review_janko.txt), [polynomial output](compare_replays.txt)
and [file digests](SHA256SUMS) are included. Text hashes use LF.
