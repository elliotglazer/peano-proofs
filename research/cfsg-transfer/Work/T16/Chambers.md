# Involutions, opposition and odd unipotent groups

## 1. The cell hypotheses

Use [RootMatrices §§1–5](../../HighRank/outer/RootMatrices.md),
[FixedCells §§1–4](../../HighRank/outer/FixedCells.md) and
[OddGeometry §§1–3](../../HighRank/outer/OddGeometry.md). This note
works on the ordinary odd-characteristic rows and the subsystems
specified below. It supplies the opposition arguments directly,
including the arithmetic needed for them.

Use the following finite group $Y$. Take the group on a closed
root subsystem and the whole split torus, then take fixed points
for the map sending roots by a permutation $\gamma$ preserving
positives, with letter parameters raised to the $b$th power
times nonzero scalars. Here $b$ is a power of the odd prime $p$.
The cells and fixed representatives are those of OddGeometry.
A quotient by a central subgroup of the fixed torus is allowed.
Our subsystems have the following properties.

1. Distinct simple nodes in the same orbit are mutually
   nonadjacent. Each orbit $D$ has size at most three. The
   permutation fixes every irreducible component, except that
   even a permutation of isolated components causes no change
   when it satisfies the orbit condition.
2. On a component the relative rank-two diagrams have edge
   numbers $m=2,3,4,6$ (the order of the product of the two
   step reflections). The simple-step parameters $b^{|D|}$ are
   constant across edges of order three.

These properties hold also on any subsystem on a union of orbits
of simple nodes. For clarity, the nontrivial foldings used are
reversal of an odd chain, permutation of the end pair in $D_n$,
the graph involution of $E_6$, and triality on $D_4$. In each
absolute diagram two orbits are disjoint nonneighbors, a union
of disjoint single edges between paired nodes, a singleton
edge, or a star with two or three leaves around one singleton.
The ordinary edge between singleton nodes may itself be double
or triple. The first possibility gives $m=2$, paired or ordinary
single edges give $m=3$. On the span of the central root and
the sum of $d$ leaves the two reflections of a star have product
of determinant one and trace $d-2$, giving $m=4,6$ for $d=2,3$.
On the differences of leaves the product negates. This also
gives the longest alternating words, of absolute lengths
$2(1+2),3(1+3)$ for the two stars, by comparison with the
six or twelve positive roots of $A_3,D_4$. A single doubled
or tripled edge gives $m=4,6$ by the same two-dimensional
calculation. Single and paired single edges use the three
positive roots of each $A_2$. Thus each initial alternating
word of up to $m$ steps has additive absolute lengths. The
subsystem with two specified relative steps has just the
$2m$ alternating words modulo the common longest word and
the empty word counted once, since these reflections generate
its fixed Weyl group by descent.

Write $B=UT$ for the fixed upper triangular subgroup with
$U$ its unipotent part. The chambers are $Y/B$, identified
with the Sylow $p$-subgroups. More explicitly, each fixed
simple block $X_D$ is an additive group of order $b^{|D|}$,
by the rescaling and orbit calculation of OddGeometry §3.
The cells are indexed by the fixed Weyl group $W^\gamma$.
For each $w$ the corresponding relation on ordered chamber
pairs has valency

$$
                b^{\ell(w)}
$$

where $\ell$ is **absolute** inversion length. Indeed the step
factorization and stabilizer projections of FixedCells §2 use
only subsystem collection, fixed representatives and uniqueness
of coordinates. Those arguments apply here with the parameters
just given. All nonidentity cell sizes are divisible by $p$.
The full upper group $U$ is Sylow, is transitive on each cell
at the base, and fixes just the base chamber. Its normalizer is
$B$. Two Sylow groups intersect trivially precisely when they
are opposite chambers. To see this, $U$ meets a second chamber
stabilizer in its intersection with the corresponding Sylow
group, since the quotient by the latter is a $p'$-torus. The
unique largest orbit is the cell of the longest element $w_0$,
of size $|U|$.

We also allow an operator preserving only
$Y^+=\langle P:P\in\operatorname{Syl}_p(Y)\rangle$ as an abstract
group. Every Sylow $p$-subgroup of $Y$ lies in $Y^+$ and is
Sylow there. Also $Y^+$ acts transitively on chambers, since
a negative nonidentity simple block element belongs to the
corresponding step cell, so $Y^+B$ contains the representatives
of all steps. As $Y^+$ contains $U$, its orbitals on ordered
pairs are the same as those of $Y$. Thus an automorphism of
$Y^+$ permutes these relations.

**C1.** Such an automorphism permutes the basic step relations.
Indeed, adjoining equality to each step gives an equivalence
relation, the split step subsystem and its two fixed cells being
the whole panel. No other nonidentity cell does this. In a
word of at least two steps with additive absolute length,
keep the prefix through the penultimate step fixed and take
two distinct continuations in the last panel. Their endpoints
are related by this last step, of strictly smaller valency,
although both are related to the base by the chosen word.
This uses the product of cells along additive words, given by
the unique split cells and their fixed representatives. It
also proves that step sizes and the rank-two relations are
intrinsic. The step labels are permuted globally, since these
are orbitals, and the generated panel equivalences are
permuted accordingly.

## 2. Parabolics and opposites

For $J$ a union of node orbits, the standard parabolic $P_J$
is generated by $B$ and the step representatives on $J$.
Its residue consists of the chambers reached by just these
steps. It has unipotent radical $Q_J$ on positive roots
not supported on $J$, and Levi subgroup $L_J$ on the torus
and both signs of the roots supported on $J$. These groups
use fixed points throughout. Here are the needed details.

The split groups on roots supported on $J$ normalize each
of the two groups on roots of strictly positive and strictly
negative degree, with degree the sum of coefficients off
$J$. This follows from collection after choosing a root
ordering in which a chosen signed Levi root and the strict
positive roots are positive together, and similarly for
strict negatives. The kernel projection on positive
coordinates splits by retaining the Levi factors. Fixed
points preserve this product by uniqueness. Thus
$P_J=Q_J L_J$, $Q_J\cap L_J=1$, and its chambers are exactly
the cells of the fixed subsystem Weyl group on $J$. This
also proves that the stabilizer of the residue is exactly
$P_J$, since it contains $B$ and is transitive on those
chambers. Its opposite $P^-_J$ uses the negative triangular
group and the same Levi. We have $P_J\cap P^-_J=L_J$ by
uniqueness of negative and positive triangular coordinates
and the Levi cells. Indeed if $u=v^- l$ for $u\in Q_J$,
$v^-\in Q_J^-$ and $l\in L_J$, the element
$l=(v^-)^{-1}u$ lies in the big cell $U^-TU$. Its
opposite-Borel cell decomposition in the Levi must have
trivial Weyl index, since Levi cells for $B^-,B$ lie in
the corresponding whole-group cells. By uniqueness the
two unipotent factors are in the Levi, so both are trivial.
The radical is $O_p(P_J)$ because a normal
$p$-subgroup in the Levi lies in two opposite Sylow groups
of it. All these facts survive the indicated central quotient.

The chambers of a residue are precisely the Sylow groups
containing its radical. For the converse direction of this
claim at the base, write a chamber as $u n_w B$. Since $U$
normalizes $Q_J$, it suffices to test $n_wB$. Containment
forces $w^{-1}$ to send every positive root outside $J$
positive. Each such root occurs with nonzero parameter in
some fixed positive block outside $J$. To see the last
assertion, take the inversion blocks of an additive expression
for $w_0$. They partition the positive roots into translates
of commuting simple orbits, and give the required fixed block
by conjugating its simple block by the fixed prefix
representative. These are full $\gamma$-orbits. The
intersection formula in FixedCells §2 excludes any wrongly
signed coordinate. Thus the inversions all lie on $J$, so
$w$ is supported on $J$ by the successive inversion list.
In particular $N_Y(Q_J)=P_J$ whenever $Q_J\ne1$.

The corresponding opposite residue has labels given by
conjugating the steps on $J$ by $w_0$. An opposite is any
residue of these labels containing a chamber opposite to
one in the original residue. Such residues form a single
$P_J$-orbit, since $Y$ acts transitively on opposed chamber
pairs. Their number is $[P_J:L_J]=|Q_J|$, odd. To see that
automorphisms in C1 respect this choice of labels, a step
$s$ and its opposite $w_0s w_0$ are characterized by the
equality of products of relations for $s$ then opposition
and opposition then $w_0s w_0$. Indeed the product with a
descent gives the shortened cell and possibly the original
one, and always contains the shortened one. This follows by
the two-step panel equivalence and the additive product rule
after removing the descent. The shortened cells distinguish
the labels. Consequently a 2-group stabilizing a residue
fixes at least one opposite residue, by parity.

**C2.** Every group of automorphisms of $Y$ normalizing a
nonidentity $p$-subgroup stabilizes a proper parabolic. If
the operator group is a 2-group, it preserves a pair of
opposite proper parabolics.

Here is an explicit verification of the odd-prime adaptation
of [Radical §§1–2](../../HighRank/outer/Radical.md). Iterate
$R\mapsto O_p(N_Y(R))$. The ascending sequence stops at a
radical $R$, and every operator preserves every term. Conjugate
$R$ into $U$. Among all conjugates in $U$ minimize $\|v\|^2$
over rational vectors $v$ in the root span satisfying
$\gamma v=v$, dominant and with each support root of $R$
pairing at least one with $v$. The support
means the union of nonzero coordinates in the collected
expressions. Feasibility follows by scaling a strictly dominant
invariant vector. The minimum is obtained by inspecting the
orthogonal projections of zero onto the intersections of
active equalities. Indeed, from any feasible point move
towards the projection onto its current equalities until a
new one becomes active or the projection is reached. Each
interruption strictly increases the rank of the equalities.

For $g=u_1n_wu_2$ in $N_Y(R)$, allowing triangular factors
$u_i\in B$, the support of $u_2 R u_2^{-1}$ has pairings
at least one both with $v$ and with $w^{-1}v$. Triangular
conjugation preserves the pairing filtration by the degree
rule. The intersection of the two upper groups uses exactly
the positively transported roots by split collection.
Conjugation through the central quotient gives the same
equalities on the lifted unipotents since their lifts of
$p$-power order are unique. Bring $(v+w^{-1}v)/2$ to the
dominant chamber by a fixed Weyl element. A negative simple
pairing is negative throughout its orbit, and the corresponding
step reflection increases the scalar product with a strictly
dominant invariant vector, which proves existence by
maximization. Every transported support root stays positive
by its pairing. Minimality therefore forces $wv=v$ by the
strict midpoint norm identity. Such a $w$ is supported on
the zero nodes $J$ of $v$ by descent. Now
$R\le Q_J$ and $N_Y(R)\le P_J$, with $J$ proper. Hence
$N_{Q_J}(R)$ is normal in $N_Y(R)$ and is $R$ by radicality.
Normalizer growth in a $p$-group gives $R=Q_J$. This proves C2,
including the opposite assertion by the preceding paragraph.

**C3.** Suppose $Y=S$ is one of the simple ordinary exceptional
indices and a four $V$ of automorphisms normalizes some
nonidentity $p$-subgroup. Then

$$
       D_p(V)=\langle x\in C_S(v):v\in V^\#,\
                             x\text{ of }p\text{-power order}\rangle=S .
$$

Indeed each of the two invariant opposite radicals in C2
is an odd group, so is generated by the fixed groups of
$V^\#$ by [I.2](../../OddOrder/02-solvable.tex). Their joint
subgroup is normalized by the common Levi factor, and
together with it they contain $B$ and the opposite
triangular group. Those generate $S$ by the negative step
cells. Simplicity and nontriviality therefore give C3.

## 3. The obstruction to moving every chamber to an opposite

**C4.** Let $a$ be an automorphism of order dividing two of
$Y^+$ (or of $Y$). If the relative diagram has an edge of
order $3,4$ or $6$, then $a$ normalizes a nontrivial
$p$-subgroup of $Y^+$. No assertion about a fixed $p$-element
is needed.

If the conclusion fails, every chamber $U_1$ goes to an
opposite chamber. Otherwise $U_1\cap U_1^a$ is a nontrivial
invariant $p$-group. The label permutation of $a$ must be
the opposition permutation. In fact, start with a chamber
$c$ and its opposite $c^a$. For a step $s$ choose an
$s$-neighbor $d$ of $c$ at relative position $s w_0$ from
$d$ to $c^a$, possible by the additive cell product. The
distance from $d$ to $d^a$ can be longest only if the
label of the step from $c^a$ to $d^a$ is $w_0 s w_0$,
by the panel multiplication in §2.

Take two incident labels $J$ with the indicated edge
order. Choose coordinates $c=B,c^a=B^-$ by transitivity.
The two residues through them on $J$ and the opposite
labels are interchanged by $a$. Their chambers, as actual
Sylow groups, are
$$
             Q_J V,\qquad Q_J^- V,\qquad
                         V\in\operatorname{Syl}_p(L_J).
$$
The intersection of the two stabilizers **in $Y^+$** is
$L_J\cap Y^+$, invariant under $a$. It contains every such
$V$. Intersecting each chamber with this common subgroup
therefore gives exactly $V$, so $V\mapsto V^a$ is an
involution or identity on the Levi chambers. Two Levi
chambers are adjacent precisely when the corresponding
$Q_J V$ are adjacent in that residue, and likewise with
the negative sign, by Levi cells. Thus this permutation
is an automorphism of the rank-two chamber system,
possibly exchanging its labels. Every chamber goes to
an opposite there since $V\cap V^a=1$. Applying the
previous label argument in rank two, the induced map is a
duality for $m=3$ and type preserving for $m=4,6$.

Here are the finite rank-two counts used to exclude this
possibility. Form the bipartite graph of the two kinds of
panels, taking chambers as edges. It has girth $2m$ and
diameter $m$. Indeed two panels of distinct types meet in
at most one chamber, by the two one-step cells. An alternating
gallery of at most $m$ steps has additive length. Each
endpoint reached along a prescribed such word has a unique
gallery of that type, by the product of the valencies.
The words of length below $m$ give different cells. A
shorter circuit would give two galleries between opposite
edges in that circuit of the same length below $m$ and
different first labels. For the diameter bound, a shortest
path of $m+1$ edges between vertices would give a length-$m$
gallery between its first and last edge. The other alternating
word gives a gallery of the same length starting and ending
through the other panels on those edges, shortening the
vertex path. There are opposite edges by the longest cell.
In particular if an edge goes to an opposite then its
end vertices go to opposite vertices of the prescribed
types. Indeed a path of length at most $m-2$ between the
corresponding vertices yields an edge gallery of length
at most $m-1$, and the parity is fixed by the label action.

For $m=3$ the incidence graph is a projective plane of order
$u=b^{|D|}$. Any two distinct points are on a unique line
by diameter and girth. Identify its lines with points by
the involutory duality. The resulting incidence matrix $A$
is symmetric, has zero diagonal and satisfies
$A^2=uI+\mathbf 1\mathbf 1^{\mathsf T}$. The constants have
eigenvalue $u+1$. On the rational sum-zero space the square
is $uI$. Its trace is zero for nonsquare $u$, by choosing
successive invariant pairs $v,Av$ modulo prior pairs.
For square $u$ the two eigenvalues are $\pm\sqrt u$, so
the trace there is divisible by $p$. Both conclusions
contradict $\operatorname{tr} A=0$.

For $m=4,6$ let $s+1$ be the number of points on a line,
$t+1$ the number of lines on a point. Both $s,t$ are
positive powers of $p$. Let $A$ be adjacency of distinct
collinear points and $T$ the induced involutory permutation
matrix. Put $k=s(t+1)$, $l=-t-1$ and $h=m/2$. The point
graph has diameter $h$ and valency $k$. Its distance matrices
$A_i$ with $A_0=I,A_1=A$ sum to the all-ones matrix. Up
to distance $h-1$, a vertex at positive distance has one
neighbor closer to the base point, $s-1$ neighbors at
the same distance and $st$ farther, by the unique shortest
incidence path and girth. At distance $h$ it has $t+1$
neighbors closer, one along each line by diameter, and
the rest at the same distance. Thus for $h=2$,
$$
        A^2=kI+(s-1)A+(t+1)A_2,
$$
and for $h=3$,
$$
        A^2=kI+(s-1)A+A_2,\qquad
        AA_2=stA+(s-1)A_2+(t+1)A_3 .
$$
Substitute $A_h=-\sum_{i<h} A_i$ on the sum-zero space.
The result there is $(A-lI)P(A)=0$ for
$$
  P(X)=X-s+1\quad(h=2),\qquad
  P(X)=(X-s+1)^2-st\quad(h=3).
$$
The points move distance $h$, so
$\operatorname{tr}(T P(A))=0$ since $\deg P<h$. On the
sum-zero space the image of $P(A)$ lies in the $l$-eigenspace,
where $P(A)$ acts by $P(l)\ne0$. Thus
$$
              0=P(k)+P(l)\operatorname{tr}(T|_{\ker(A-lI)}).
$$
The trace is an integer because $T^2=1$. But
$P(l)=-(s+t)$ or $s^2+st+t^2$ is divisible by $p$,
and $P(k)=st+1$ or $(st)^2+st+1$ is prime to $p$.
This proves C4.

## 4. An invariant rank-one subgroup

**C5.** Suppose $S$ is an ordinary odd exceptional simple
index and $x$ an involutory automorphism. Either $x$
preserves a subgroup $\mathrm{SL}_2(b^d)$ from an orbit of
$d$ simple nodes, in some frame, or it stabilizes two
opposed chambers and exchanges the two step labels in
the rank-two split $G_2$ diagram. Here $b=q$.

For the proof take an $x$-stable parabolic $P_J$ of least
order, allowing $S$ itself. For $P_J=S$ the following
argument uses $L_J=S$. Otherwise choose an $x$-stable
opposite as in §2, so $x$ preserves $L_J$. If its diagram
has a noncommuting pair, C4 gives a nontrivial $x$-stable
$p$-subgroup in $L_J$, and C2 there gives a proper
$x$-stable parabolic of $L_J$. Its product with $Q_J$
is a smaller $x$-stable parabolic in $S$, by the standard
subsystem construction inside $L_J$. The same argument
excludes any invariant nontrivial $p$-subgroup in $L_J$.

If $J$ is nonempty, its relative nodes are therefore
mutually commuting, and all Levi chambers are sent to
opposites by $x$. The label argument in C4 makes the
action on Levi labels trivial. In this direct product
of rank-one chamber systems the rank-one factor on a
specified label is intrinsic as the subgroup generated
by the Sylow subgroups in the intersection over chambers
with that coordinate fixed, as that coordinate varies.
Indeed the unipotents on the other labels intersect
trivially by choosing opposites there, and central torus
intersections affect no $p$-subgroup. This subgroup is
$x$-invariant. If $J$ is empty then $x$ stabilizes an
opposed chamber pair. The signed step groups at a fixed
label are preserved, by the stabilizer formula (4) of
FixedCells or [Crossing §1](../../HighRank/outer/Crossing.md).
All the relative diagrams have a fixed label for an
involution preserving sizes and edge numbers except
potentially the reversals of $F_4$ and $G_2$. Indeed
triality has two distinct sizes, folded $E_6$ a path of
sizes $q^2,q^2,q,q$, the split $E$ diagrams have a unique
branch node. The double-edge reversal in $F_4$ is
impossible. The nontrivial sign in the torus of one
rank-one subgroup centralizes the neighboring simple
block exactly when the corresponding Cartan entry is
even. At the double edge this condition distinguishes
the two orientations.

In all these uses the signed groups generate an actual
$\mathrm{SL}_2(b^d)$ in $S$. They are the linked
determinant-one subgroups on the commuting nodes, with
successive field powers and reciprocal scalings, by the
rank-one formulas. A projective kernel is central by
the action on the corresponding panel. Its central sign
is nontrivial since it acts by $-1$ on a neighboring root
with odd sum of Cartan entries against the orbit. This is
immediate on simple edges, using a same-length neighbor
at the double edge. In folded $E_6$ one uses the other
two-node orbit or the other singleton, and in triality
the sum at the central node against the three outer
nodes is $-3$. Both entries on the triple edge are odd.
This proves C5.

## 5. Arithmetic and comparison

The subgroup and chamber constructions may be enumerated
within the finite input groups and their subsets. A group
of size $n$ has at most $2^n$ subgroup masks. Parabolic
labels use at most eight nodes and 120 positive roots.
The projections in §2 use rational systems of order at
most eight and at most $2^{128}$ subsets of constraints.
The descent of parabolics is by strict order. The largest
distance-matrix computation needed in §3 is ordinary
rational linear algebra on the panel lists, which can
be formed as equivalence classes on the chamber list.
Elimination, traces, basis extension and parity use
bounded matrices as in [I.3](../../OddOrder/03-characters.tex).
In particular the only square-root test is an integer
test in the projective plane calculation.

For mathematical context, the anisotropy obstruction is a
special case of the phenomena in Parkinson, Temmermans
and Van Maldeghem, *The Combinatorics of Automorphisms and
Opposition in Generalised Polygons*, Corollary 2.16 and
Theorem 10.2, [author-hosted text](https://www.maths.usyd.edu.au/u/jamesp/10.pdf),
[DOI](https://doi.org/10.1007/s00026-015-0277-6). The
paper's general theorem is not used. Section 3 proves
the required statements for the displayed cells and
common-prime parameters.
