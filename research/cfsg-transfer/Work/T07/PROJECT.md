# T07 · Canonical lifts at a rank-one centralizer

Private paper project in [the assignment plan](../../PLAN-30.md), based on the
project tree at `a353e318d13a88a08780c78c7e65853d8389bec6`.
This directory is for the research handoff only. No release or change to
existing tags is part of the assignment.

Work in $I\Sigma_1$ on a finite nonabelian simple group table $G$ with the
proper-section hypothesis $K_C(G)$ of [Part IV](../../FinalRank/22-catalogue.tex).
The commuting graph on involutions is connected. For any involution $i$ let
$H_i=C_G(i)$, $U_i=O_{2'}(H_i)$, $X_i=H_i/U_i$ and let
$m=\max_{i,L}|L/Z(L)|$ over the components $L$ of $X_i$.
At a fixed $t$ take a component $M$ of $X_t$ whose simple quotient $S$ has
order $m$, is unique **up to this occurrence** in the following sense, and
has $r_2(C_{X_t}(M))=1$. Precisely, no other component of $X_t$ has simple
quotient isomorphic to $S$. This leaves all other types, smaller components
with quaternion Sylow subgroups, and ties at other involutions in scope.

The target is $[U_t,K]=1$ where $K$ is the terminal derived group of the
full preimage of $M$ in $H_t$. Thus $K$ would be an actual component of
$H_t$. Here $S$ has a supplied indexed odd classical identification in
natural dimension $d\ge17$ for linear and unitary groups, $d\ge18$ for
symplectic groups and $d\ge33$ for orthogonal groups. The parameter $q$ is
odd and the matrix field in unitary type has size $q^2$. Check the smaller
ranges of [MarkedClassical](../../HighRank/lifting/MarkedClassical.md)
at $q\ge5$ separately if possible. Any extension below the maximum must
state its own hypotheses. The consumers are T08 and T14. T06 handles the
larger projected centralizer and repeated components.

Start from [SingleDisplacement](../../HighRank/outer/SingleDisplacement.md),
[ClassicalMaximum](../../HighRank/outer/ClassicalMaximum.md) and
[LocalTransfer](../../HighRank/outer/LocalTransfer.md). The intended method
is to transport the odd completion through supported signs in a proper
normalizer, keeping track of diagonals and central kernels. Explicit
residual hypotheses on the indexed presentations, exceptional fixed
groups or mark tests will be retained wherever unresolved. Use masks for
subgroups, least representatives for sections and maps on the actual
bounded tables, with finite fields taken from supplied witnesses. No
classification hypothesis about $G$ itself or catalogue witness for it
is requested in this row. Record the proof, checks and limitations here.
