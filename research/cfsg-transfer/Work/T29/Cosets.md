# A signed coset bound and its two uses

## A1. Right-coset deductions

[cosets.mjs](cosets.mjs) uses the signed list in [S1](Sources.md).
An uppercase letter denotes an inverse. A sign pair may be represented
by a single involution precisely when the positive square was found as
a literal word. This substitution has an explicit two-move proof,
$X\to Xxx\to x$. Any unused power relation remains available. For a
level with alphabet $A$ and subgroup alphabet $B\subseteq A$ use the
relators supported on $A$ and no others. This gives a valid bound even
in a group subject to further relations.

Regard every label $i$ as an actual right coset of $\langle B\rangle$
in $\langle A\rangle$. The first label is the identity coset. The
following invariant is sufficient. Parent pointers give equal cosets.
Every occupied slot at $i$ for a signed letter $x$ with entry $j$
gives the coset equality $i x=j$. Unoccupied slots give no assertion.
The same actual coset may have several labels.

* Initialize subgroup letters to loops at the first label. Insert
  an edge together with its inverse. Conflicts of targets, in either
  orientation, force equality because a signed letter is invertible.
* Merge equal labels by attaching the larger current representative
  to the smaller. Copy the outgoing slots to the survivor, merging
  targets of any common occupied slot. An old pointer can always
  be followed to its new representative by transitivity.
* For each newly recorded edge $i x=j$ scan relator shifts $xw$.
  We must have $jw=i$. The same applies to the reverse edge.
  Follow the known prefix from $j$ and the known reverse suffix from
  $i$, using actual inverse slots. If the prefix consumes the entire
  word, its endpoint must equal $i$. With one unknown step its two
  endpoints force the edge. With more unknown steps do nothing.
  A cyclic shift is justified by conjugating the original identity.
* On exhausting pending scans, assign a missing outgoing slot $i,x$
  a fresh label with interpretation $i x$. Process labels in increasing
  order, skipping merged labels and using the indicated alphabet
  order within a label. Once all surviving slots are present, check
  the reciprocal targets for every signed letter.

These rules preserve the invariant by induction on individual writes
and identifications. In particular every coset of a signed word has a
representative among the live labels, by induction on the word. Their
number is therefore an **upper bound** on the index. No enumeration
completeness theorem is needed. No coincidence is inferred from equality
in a model.

All quoted counts refer to this deterministic order. Use the positive
generators in the displayed alphabet order, immediately adjoining the
negative of each noninvolution. Take the first occurrence of each
distinct cyclic shift from the sorted relator list, skipping the
already enforced inverse pairs. For an edge scan all its forward shifts
and then all shifts at the inverse edge. Stacks are last-in first-out.
In a successful run with allocation cap $m$ there are at most $m-1$
merges and at most $m|A^\pm|$ directed slot writes. A copied slot also
counts as a write. Each scan has fixed finite length. Conflicts created
by a merge number at most $|A^\pm|$. This gives primitive recursive
bounds for the fixed trace including compression of pointers.

## A2. Checking an action

Where an action is needed, number surviving labels consecutively from
zero, in increasing order of their original labels. Use their signed
slots as right permutations, so words act in their written order.
Check every original supported word fixes every label and check inverse
slots. The resulting permutation group is therefore an **image**.
Length of a point orbit gives a divisor of the image order. Lower
bounds from nested orbits are multiplied only for subgroups proved to
be contained in the previous stabilizer. These are separate checks
from A1. A lower bound matching a product of A1 upper bounds proves
equality throughout the chain, and hence that the abstract group
defined at each level embeds in the next.

Both arguments apply to the fixed abstract presentations in ordinary
mathematics. Image orders, label orbits and any normal subgroup tests
are fixed finite calculations. Once an exact comparison is obtained,
[L2–L4](Catalogue.md) gives transition lists and arithmetic transfer.
The right-action convention and the column-matrix convention in
[Conway](Conway.md) occur in different models. The comparison maps
the named generators and respects the products in the respective
conventions.
