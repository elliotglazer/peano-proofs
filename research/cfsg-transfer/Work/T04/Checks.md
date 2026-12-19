# Checks on the model and the catalogue comparison

The baseline is `a353e318d13a88a08780c78c7e65853d8389bec6`.
[PROJECT.md](PROJECT.md) gives the target, [the guide](README.md)
the order of the chapters and [SHA256SUMS](SHA256SUMS) the versions
of the files checked. The two [manuscript](01-model.tex)
[chapters](02-witness.tex) are the proofs. This record separates
their inputs from the independent and supplementary computations.

## Exact inputs

I compared the local entries with these original source objects.
The [replay](replay.py) checks all three Git blob identifiers by
including the blob header and byte count. Use the original bytes for
these objects. The SHA-256 manifest for text uses LF line endings.

| Object | Pinned source and scope | Git blob |
| --- | --- | --- |
| [Catalogue](../../../../releases/cfsg-v2.0.0/cfsg.tex) | [Edition v2.0.0 at 31167aac](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex), lines 446–590 for indices and answers, 1993–2001 and 2168–2190 for the defining word, 4126–4137 for the carrier, 4260–4349 for the fixed matrix test | `6311a9ddc06b9867b034c2b12fb5ad503ca5a1cc` |
| [Coefficient list](../../B4/data/half-certificate.json) | [Audit v1.0.0, half certificate](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-isigma1/lie/half/half-certificate.json) as referenced from the edition. Key `G2`, embedded revision `8da081f38942c3b2b4930ac863f772106d6ef9d8` | `ebd50206e943913a1fd7daeb019bde6ab2a5c7ae` |
| [Signed words](../../Shared/catalogue_data/words.json) | [Catalogue at 31167aac](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0/catalogue/words.json), zero-based index five | `8dc145b265aa4067c1d2eb3750293a5c09ed4f3b` |

I read the earlier [R7 proof](../../HighRank/projective/ree/07-model.md)
and [fixed-cell argument](../../HighRank/outer/FixedCells.md).
The proof here derives generation on the finite equation carrier
directly from the form and the graph domain, and proves simplicity
by two entries. It does not invoke a recognition theorem, a general
rational generation theorem, a classification of proper sections, or
an identification of the graph by an external model of $G_2$.
The arithmetic conventions come from
[I.1.2 and I.1.4](../../OddOrder/01-arithmetic.tex) and the finite
field operations and root bound from [I.3.2](../../OddOrder/03-characters.tex).
The companion revisions are listed in
[the Part VI source list](../../Abelian/sources.tex).

## Direct model

**M1. Letters and quotient.** The four letters are the signed simple
root maps from the file. The middle three positions of the short
node form a symmetric square in basis $X^2,2XY,Y^2$. The two
natural blocks make the representation faithful. The determinant
and bilinear form give the perpendicular flags used later. The
surjection uses the graph pivot $15+24$ and functional $15-06$
for position three. Using only the first minor there would not
give the projection on the entire domain. For $A\mapsto gAg^\top$
the induced change for the short node has a cubic term, distinguishable
from a linear term by formal coefficients even over the prime field.

**M2. Equality on the finite carrier.** The determinant, bilinear
form and reconstruction from the fourteen pivots give prime-field
identities on the terminal defining word. This puts their equations
in its substitution kernel. Conversely every such matrix is reduced
to a word over the given finite field. The supports in
`t04:positions` cover all 18 strict upper entries off the opposite
diagonal. Clearing $ir$ in the first column with last occupied
position $r$ leaves positions above $i$ in index order unchanged
since the letter has gap $r-i$ and its remaining terms have gap
at least that large. At the possible missing position $6-r$ the
isotropic equation has nonzero linear coefficient. For the
unitriangular residual the only uncleared top entry is $06$,
which vanishes by the inverse form. Fixing the two extremal
vectors then preserves the two planes in their common
perpendicular and their remaining perpendicular line, giving the
identity. The six upper parameters are unique in any fixed order
by increasing gaps. The two lower flags and the last-row by
first-column rank tests distinguish the twelve cells.

The use of the defining word algorithm in the opposite direction
is finite. Every terminal generator vanishes on the terminal word
with an arbitrary letter appended. By taking Laurent coefficients
the same statement, with its original kernel, holds for any member.
Iterate on the supplied word and specialize to the identity.
For an invertible group of seven-by-seven matrices the prefix
deletion bound is $q^{49}$. For the terminal word the number of
extensions is at most $50$ by the specified algorithm. These tests
only concern the prime-field charts and finite entries in $k$.

**M3. Fixed cells.** The graph calculation gives $\tau^2$ as
entrywise cubing by generation. For $\theta=3^a,\sigma=3^{a+1}$
one has $\theta\sigma=q$, so the defining equality
$\tau(g)=g^{[\sigma]}$ is equivalent to $F(g)=g$.
For the last tail use the intersection of the subgroup beginning
at gap three and its $F$-image. Their coordinates begin with
$\beta$ and $\alpha$ respectively. Both have the last two
commuting letters after that, so uniqueness gives the intersection
precisely. Normality follows from initial gap vanishing and its
image. Each fixed coset in the series has odd size, so contains a
fixed representative under the involutory permutation $F$.
The two surviving permutation labels give unique fixed coordinates
because the longest representative $w$ is itself fixed and the
opposite unitriangular subgroup meets the upper triangular group
trivially.

**M4. Centralizer and simplicity.** The commuting copies on
$\alpha,\beta$ have a common signed natural tensor block with the
minus sign at $e_2$. Their common center is generated by $t$.
The fixed map $a\mapsto aF(a)$ has exactly this kernel and misses
$t$ by the intersection calculation. Counting elements fixed
under $t$ in the two cells proves equality with the full
centralizer. The two-part computation and the absence of elements
of order four in the projective factor give an elementary Sylow
eight. An order-eight lift has two distinct reciprocal eigenvalues
over a field extension of degree at most two. Thus the only possible
values of $q$ modulo eight would be $1,-1$, both excluded.

Commutators with $T$ give all of $U$ successively. The entries at
$60$ of $wuw,wuvw$ are $1,-1$, so removing the two unipotents
gives $w,wt$ in the derived subgroup. The right unipotent may
first have to be conjugated by $d(c)$, which preserves $U$.
As $q-1\equiv2\bmod4$, the squares and $t$ give all of $T$.
This proves perfection. The doubly transitive action is faithful
by the first weight, coprime to $q-1$. A nontrivial normal subgroup
has a nontrivial orbit invariant under the corresponding point
stabilizer, hence acts transitively. Its quotient is a soluble
image of $B$ and perfect, so trivial. This finishes the model
without importing any assertion about the possible abstract groups.

**M5. Coordinates.** The short coordinates on the three tails
determine each other coordinate by comparing two fixed elements
modulo successive tails. The scalar parameter $v=c^{2-\sigma}$
has inverse $c=v^{\sigma+2}$. The left action and the signs in
$y=u_{02}+z^{\sigma+1}$ and $x=-u_{03}-yz$ give the same product
as [the abstract law](../T01/05-law.tex). Independently of the
argument determining $j$, the seventh column of $wm(r)$ recovers
the normalized function of [the comparison](../T03/03-conjugacy.tex).
The extra coordinate proposition is a check and supplies no premise
for simplicity or recognition.

## Applying the prior theorems

* [VI.2](../../Abelian/02-eight.tex) supplies Sylow ascent and
  fusion in the nonsoluble local situation, with the marked
  involution central in its own centralizer. The opening
  [Proposition VI.1.3](../../Abelian/01-reduction.tex) is used
  at the original group, including the elimination of the possible
  odd kernel completed in [VI.10](../../Abelian/10-separation.tex).
  I checked this interface against [the prior readings](../../Closure/PartVI/Findings.md).
  No catalogue premise on smaller sections is attached to this step.
* At $q>5$, [T01 characteristic](../T01/02-characteristic.tex)
  and [T02 elimination](../T02/05-orbit.tex) apply to the actual
  centralizer and keep the same $q$. In particular the field
  exclusion is needed at $(q,g)=(27,3)$. I use their conclusions
  at the indicated strengths. The independent T03 reading is in
  [Review-T03.md](Review-T03.md). It checks the hypotheses on both
  groups, the action, the field calculation and conjugacy. The
  preceding [split torus](../T02/01-torus.tex) is a prerequisite
  of the trivial-field order analysis. No step applies recognition
  to a previously assumed simple model.
* The point comparison uses left actions in both tables, hence
  $\rho_H(\psi(x))=\pi\rho_G(x)\pi^{-1}$. The conjugated image
  gives existence, faithfulness gives uniqueness and composition
  gives the product law. The exact output uses the labels of
  $H'/Z(H')$ in the prescribed order. Simplicity has already
  established $H'=H$ and $Z(H')=1$. Tag $2$ has index
  $(14,0,3,f)$ with zero rank slot and $q\le |G|$.
* At $q=5$ the local hypothesis uses [VI.16.4](../../Abelian/16-janko.tex)
  on a centralizer of order $120$. The output uses the signed
  presentation at tag $3$, index $5$, including occurrence.
  See the separate [reading of VI.15–16](Review-15-16.md)
  and [the direct transition construction](J1.md).
* In the main theorem [III.15.5](../../RankTwo/15-indices.tex)
  applies in dimension two. The case $\mathrm{PSL}_2(5)$ gives
  the alternating answer at tag $1$, index $5$. The omitted
  $q=9$ is excluded by congruence and the binary field has
  $2^d\ge8$ in its branch. The other answers are at tag $2$,
  $(0,1,p,f)$. [IV.22.4](../../FinalRank/22-catalogue.tex)
  specifies the transport to the original table. For the
  signed presentation use the inverse isomorphism on generators,
  the forward isomorphism on representative and proof indices.
  Remainder triples, right-nested tuple codes, and the finite
  checking traces use I.1.2 and I.1.4. All choices can be found
  by testing finite lists including the $n^n$ lists for table maps.

These are applications of the indicated prior results. The
separate readings here cover the specific interfaces and chapters
identified. They do not give an independent verification of every
earlier chapter of Parts I–VI.

## Replays

Run `python -B -X utf8 replay.py` from this directory with standard
CPython. The [recorded output](replay.txt) used 3.12.16. The
[model check](check.py) compares the graph, four signed coefficient
lists, all quotient changes in degrees zero through six, signs,
weights, twelve permutations, tensor factors, pivot entries and
coordinate formulas. The coordinate entries and exchange column
are checked as polynomials in the independent letter parameters.
The [log](check.txt) includes nine rejection tests. They change
a root entry in two tests, the graph projection, a cubic term,
the order or sign of upper letters, the common center, the second
pivot parameter and the order in the coordinate test.

The other three checks compare the [integer calculation](../../HighRank/balance/janko_one.py),
[the matrix enumeration](../../Abelian/seven.py) and the
[signed transition generator](j1_moves.py) with their saved outputs.
The [last check](j1_moves.txt) includes seven rejection tests
for a changed catalogue, a wrong leaf, a row overflow, a forward
reference, a wrong endpoint, a bad offset and an illegal primitive
move. All 702240 signed transitions were checked through derivations
using earlier proofs in contexts. Two were also checked by expanding
each primitive move. The distinction and the method of obtaining
the full literal lists are in [J1.md](J1.md).

The [T03 reading](Review-T03.md) has a separate replay because
it includes two finite polynomial checks for that contribution.
For the manuscript I tested the common Part VI preamble, the first
sixteen chapters and the fifteen new chapters through this row in
the order now recorded by [the assembly](../../Abelian/abelian-sylow.tex).
The chapter compilation completed without unresolved references.
The shared opening and bibliography are maintained in that assembly.

**Public reading.** The original test used the file identity printed above. The public replay checks the corresponding public TeX at blob `7d25048811c0aa79ea01f5c2bbb6818b59748e2d`. Only project URLs changed in that specification.
