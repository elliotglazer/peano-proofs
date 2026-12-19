# T16 · Odd exceptional and presentation components

Work in the CFSG project at baseline
`a353e318d13a88a08780c78c7e65853d8389bec6`. The pinned arithmetic
specification is [v2 §3](../../../../releases/cfsg-v2.0.0/cfsg.tex).
The goal in [PLAN-30](../../PLAN-30.md) is the B5 implication of
[IV.22](../../FinalRank/22-catalogue.tex) on the following inputs.

* The ambient coded table $G$ is nonabelian simple of 2-rank at
  least three, its commuting graph on involutions is connected and
  it has no strongly embedded subgroup at two. Catalogue witnesses
  are supplied for nonabelian simple sections $U/V$ with $U<G$.
* For $H_t=C_G(t)$ and $X_t=H_t/O_{2'}(H_t)$, select a simple
  isomorphism type $S$ maximizing the order of a simple component
  quotient of some $X_t$. Retain all covers of that type, even in
  ties. T16 concerns $S$ supplied with tag 2 at odd $p$ on rows
  $6,7,8,9,10,11,12,14$ (including $q=3$ where allowed, and
  $q=3^{2a+1}$ with $a\ge1$ on row 14), or tag 3 at $0\le i<26$.
  In each use of a tag the full witness belongs to the specified
  quotient, obtained by preimages inside the proper subgroup $H_t$.

The target is exclusion or a witness for $C(G)$ in $I\Sigma_1$.
An alternate use of such an $S$ in an auxiliary proper-section
test has weaker conclusions and is recorded separately. T08
supplies the exact exits of selection. Initially use
[ConnectedSelection](../../HighRank/lifting/ConnectedSelection.md)
and [ConnectedBlocks](../../HighRank/lifting/ConnectedBlocks.md)
for active products, and the [standard-component hypotheses](../../HighRank/standard/Guide.md)
for actual quasisimple components. No centrality assumption on an
active odd kernel is implicit. T29 coordinates literal comparisons,
including the transition proofs needed for any tag 3 output. T30
consumes the resulting implications and open cases.

The deliverables in this directory are paper proofs,
verification notes and any essential replay files. No release,
change of visibility or external communication is part of this
row. No use of ambient classification, transfer of an unbounded
ordinary theorem without proof, or search through unbounded
candidate witnesses is allowed.
