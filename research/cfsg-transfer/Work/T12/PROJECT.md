# T12 · Quaternion and projective-line recognition

This is working mathematics for [T12](../../PLAN-30.md), based on
revision a353e318d13a88a08780c78c7e65853d8389bec6. The goal is an
$I\Sigma_1$ proof with the catalogue and witness convention of
[IV.22](../../FinalRank/22-catalogue.tex), on the original table $G$.
No changes to releases or public distribution are intended.

Take a finite nonabelian simple $G$ of two-rank at least three, connected
commuting involution graph, no strongly embedded subgroup at two, and
$K_C(G)$ on nonabelian simple sections $U/V$ of $U<G$. For each involution
$t$ write $H_t=C_G(t)$, $B_t=O_{2'}(H_t)$ and $X_t=H_t/B_t$. Inputs to check
against [T08](../T08) are as follows.

* A rank-one component $M$ of $X_t$ maximizing the simple quotient order
  over all such centralizer components of all ranks, then maximizing $|M|$
  for that simple type. The central involution supplied by
  [Universal §5](../../HighRank/lifting/Universal.md) is essential.
* A normal $M\simeq\operatorname{PSL}_2(q)$ in $X_t$, $q\ge4$, with
  $Q_t=C_{X_t}(M)$ of two-rank one, before any centrality assumption on
  the odd kernel. The main new issue is the large cyclic kernel at odd
  $q$, where [LinePair §4](../../HighRank/standard/LinePair.md) assumes
  an actual lift. For $|Q_t|_2=2$ with even field projection and
  $(q-1)_2\ge16$ use [T09](../T09)–[T11](../T11) under their actual
  order and section hypotheses. For the elementary Sylow eight compare
  [T04](../T04).
* An actual standard subgroup with projective-line simple quotient, in
  the sense of [Guide §1](../../HighRank/standard/Guide.md). Keep the
  standardness and quotient inputs separate.

The desired output for T08 and T30 is a contradiction or an indexed
accepting answer $C(G)$ with its map and any required word witnesses.
Check the local parameter ranges, the central extensions, and uniform
bounds for the finite-table arguments. Mark any outstanding local,
selection, arithmetic or literal presentation hypothesis in the result.
The investigation and computation records are kept here and indexed
from README.md. Upstream quoted proofs are project dependencies. A
closed application additionally requires verification of their stated
hypotheses, including any external or computational input.

## Result and scope at the working handoff

The joined target is now [R1](15-Selection.md). The initial
graph and embedding conditions above are unnecessary in that
formulation. Where strong embedding is contradicted we use
the two actual classes with
[II.1](../../Embedding/01-reduction.tex). The proper-section
hypothesis is local to the single-support case. Selection in
R1 is over **all** involutions, first on simple quotient order
and then on cover order within one tied type. The projected
centralizer rank may vary. All centralizers being of projected
rank at least two is covered as well, using the stated
hypotheses on the companion papers. A nonmaximal actual
standard subgroup has the separate qualification in
[05 P5](05-Projective.md).

The target witness is on the input multiplication table.
Finite maxima use subgroup masks, and identifications use
bijections and multiplication tests on the specified tables.
Maps, signed word lists, and the distinction between finite
fixed input and variable table data are in [06](06-Witness.md).
The branch and parameter tables are in R4. See [README](README.md)
for the original papers and [Review](Review.md) for the
findings and current trust boundary. The assembled manuscript is
[projective-lines.tex](projective-lines.tex). The numerical
files and build instructions are in [Checks](Checks.md).
This is an internal draft for the project. No release,
tag modification or independent public distribution is part of
this handoff.
