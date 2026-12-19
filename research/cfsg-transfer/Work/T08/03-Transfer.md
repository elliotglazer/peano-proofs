# Arithmetic transfer and scope of the comparisons

## 1. Inputs

The general comparisons use a finite group table $G$ of order
$n$, with the simplicity hypothesis where stated. [S](02-Separation.md)
starts with an arbitrary group table, a Sylow 2-subgroup and two
subgroup masks. The classification application is
[IV.22.5, case 1](../../FinalRank/22-catalogue.tex#L426).
Its hypotheses include $K_C(G)$, an answer to the indexed test for
each proper nonabelian simple section. This supplies no answer on
$G$ itself. The maximum in [P](01-ProjectedSelection.md) exists
because that case provides at least one component. Presence of a
type at this maximum means presence among the indicated components,
not a quantifier over all possible simple groups. In particular the
corresponding covers in P are the ones **occurring** at involution
centralizers in this one table.

The conclusions proved here are finite implications over
$\mathrm I\Sigma_1$. When the conclusion is an exclusion its
negation is tested on the stated input and leads to contradiction.
When a subgroup, configuration or isomorphism is supplied, retain
its mask or value list. The references to the earlier chapters
below use their internal implications, with their actual hypotheses.
The arguments have no unbounded search for a simple group, a
presentation or a proof.

## 2. Uniform lists and bounds

Apply [I.1.4](../../OddOrder/01-arithmetic.tex#L180) to the following
records. Index an input of order $n$ by $[n]$, retaining the
bijection if a relabelling of the identity is used. There are
$2^n$ masks, and $n^n$ possible value lists on this domain.
For a product or quotient use tuples or first representatives,
compute each induced product by its representatives, and keep
both projection and representative lists. Surjections between
the displayed groups have finite kernels. Every identification
of two projected groups by a common lift in P uses equality
of the two kernels on that lift, so pairing their two lists of
values is a well-defined bijective homomorphism.

A derived series, a normalizer ascent and a subgroup closure
under products stabilize in at most the size of their current
table after allowing a final equality test. A subnormal chain
can omit repeated groups and consequently needs at most that
many inclusions. Test perfection and simplicity of the central
quotient on these same masks. Find the odd core by testing all
normal odd subgroups and retaining the containing one. A Sylow
test uses the largest power of two dividing the table size.
Test an elementary abelian group by commutation and squares,
and its rank by powers of two up to its order. Fixed groups,
normalizers, supports and all the maxima in P and J are
therefore tested on bounded lists. The tests of isomorphism
type use **all** bijections of finite tables, independent of
whether the chosen catalogue indexing is injective.

The groups on which an induction is performed in S are smaller
subgroups or quotients. One can minimize over all multiplication
tables of orders $m\le n$ and all the masks above, checking the
laws and the asserted failure of (S1). For an arbitrary table
of order $m$ there are $m^{m^2}$ product lists. Strong closure
is a test over actual elements and conjugators. Thus the
least-counterexample argument minimizes a tested predicate,
without induction on the assertion that an indexed answer
exists. The fixed-subgroup identity used in (S8) is the general
[Lemma VI.9.1](../../Abelian/09-kernels.tex#L11), also proved in
[WeakBalance §§1–2](../../HighRank/lifting/WeakBalance.md).
It takes an odd group and an elementary group of operators
of rank at least two. In particular it needs no hypothesis of
abelian Sylow subgroups on an ambient $G$. The normal odd
groups in the proof of S have order at most $n$, and the
completion in (S14) is on the indicated group of rank four.

Automorphisms, permutation actions on conjugate subgroups and
external semidirect products in [H](06-Pairs.md) use the
finite function-list and product constructions, even when
their orders exceed $n$. At any construction from records
of sizes at most $s$ one uses the actual product size and
the bound $s^s$ for self-maps. Maps between listed groups
of different sizes $u,v$ use $v^u$. The number of such
constructions in an argument is fixed or their iteration
is bounded by a strict change of the indicated subgroups,
as in the descent on the order of the fusion domain in H §6.
That descent is on subgroups of the same Sylow group. The
linear maps in (H4)–(H6) can use all maps on the listed
elementary abelian groups, tested for additivity. No assumption
about complexity of a linear group recognition algorithm
is needed.

The graphs in S, [G](05-Reciprocal.md) and
[J](07-Multiple.md) use subsets of the involutions of $G$.
All their vertices, edges and transport conditions are
tested on these lists. Reachability needs at most $n$ rounds
of adjoining all neighbors. Arguments propagating choices
along paths are induction on a path of length at most $n$
after deleting loops. One may retain the finite sequence
of subgroup masks and maps for every step. Independence
of the resulting subgroup of $G$ or of the set of images
in $N_G(W)/W$ is a proved equality, not an assumption that
labels match on a closed path. The block orbits in
[08](08-Blocks.md) and [09](09-Generation.md) are obtained
by conjugation by the input elements. Their positions are
the minimal normal subgroups of the indicated direct product
after factoring its odd core. Support is tested by the
other factors and the projection lists. In particular the
joint kernel in 09 §5 is a kernel on two actual quotient
actions; its bound uses only the sizes of the finite point
sets supplied by II.2.

## 3. Imported implications and witnesses

* P uses the component and support results in
  [LocalTransfer §§1–4](../../HighRank/outer/LocalTransfer.md)
  at nested nontrivial 2-subgroups of $G$. Projecting to a
  smaller centralizer quotient first requires the tested
  maximal simple order. P §2 supplies it by comparison with
  each involution in the chosen 2-subgroup. The chain of
  normal inclusions used there stays inside that 2-subgroup.
  [FourGeneration §1](../../HighRank/outer/FourGeneration.md)
  is used for a perfect lift with odd kernel and a four
  acting trivially on its perfect quotient. These hypotheses
  are checked separately whenever the lift changes.
* Odd-order solvability and completion are
  [I.11.1 and I.11.3](../../OddOrder/11-conclusion.tex).
  The values must be invariant odd subgroups at their points,
  with the fixed-subgroup inclusions on the **whole** elementary
  group used for completion. In S these are (S7)–(S13).
  In G and J one can apply I.11.3 on just one side of the
  configuration when its rank is at least three. With two fours
  alone there is no such inference in G or J.
* The isolated-involution implication is
  [III.1.16](../../RankTwo/01-isolation.tex#L795). The group
  to which it is applied can be a subgroup, a quotient, or
  an extension by an involution, and is specified locally.
  [C](04-Singleton.md) applies it twice before (C4),
  the second time only after checking noncentrality modulo
  the odd core in the new quotient. Its last corollary
  invokes [T05.N](../T05/NormalClosure.md) separately.
  H uses [III.14.10](../../RankTwo/14-dihedral.tex#L561)
  on the **simple** image $M$ after proving dihedral Sylow
  structure. It retains the exact isomorphism for the
  subsequent centralizer and automorphism comparisons.
* [II.12.1](../../Embedding/12-recognition.tex#L12) in 09
  is applied to the simple group $M$ with an actual strongly
  embedded subgroup. Its model action supplies the Sylow
  correspondence. The field bound in
  [II.2.8](../../Embedding/02-models.tex#L709) is $|M|^2$.
  The input of [II.12.5](../../Embedding/12-recognition.tex#L195)
  can be taken as this very table of $M$ if the model answer
  is requested.

When the proper-section hypothesis is used for a component
quotient of $X_t$, take the full preimage of that component
in $H_t$ and divide by the preimage of its centre. This
section is proper since $t$ is noncentral in the simple
nonabelian $G$. Pulling its answer to a table identified
by a common lift uses composition for a label list.
For a presentation use the inverse map on the generator
images and transport the element and transition indices
by the forward map, as in
[IV.22.5](../../FinalRank/22-catalogue.tex#L465). The same
finite lists transport group operations and preserve
evaluation. These implications alone do not produce an
answer on $G$. A recognition argument at a remaining exit
has to do so on the original input, including its accepting
trace, or exclude that exit.

All finite constructions above admit the first-witness
convention, returning a failure value on a failed tested
hypothesis. The proofs give success on the stated domains.
This is the scope of the arithmetic transfer; neither an
index for a proper section nor a conditional exclusion
is counted as a recognition theorem for the ambient group.
