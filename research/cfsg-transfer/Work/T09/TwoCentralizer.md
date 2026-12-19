# The second centralizer in the interchange case

## L1. The normal subgroup

Use [K10](TwoCrossing.md). Write $P=\widehat P$ now, put
$a=a_0$, $Z=\langle a\rangle$, $A=\langle a,b\rangle$,
$H=H_a$ and $X=X_a=H/O(H)$. We identify $P$ with its image
in $X$. Let $v$ be a semilinear interchange involution and put
$$
                 J_0=C_{P_0}(v),\qquad D=J_0 A\langle v\rangle .
$$
Then
$$
 \begin{gathered}
    D\triangleleft X,\quad D\cong Q_8*D_8,\quad Z(D)=Z,\qquad
    C_X(D)=Z,\qquad X/D\ \le\ S_5,\\
    C_X(t)\text{ is a two-group for every marked }
                        t\in (V\cup V')-A .                    \tag{1}
 \end{gathered}
$$
Here $D_8$ has order eight. The embedding is on the five singular
points of $D/Z$, with $P/D$ fixing one and regular on the other
four. In particular the images of marked points are double
transpositions.

In fact $J_0$ is quaternion of order eight by K8. It commutes
with the dihedral eight $\langle A,v\rangle$, with intersection
$Z$. Thus $D$ has order $32$, with centre and derived subgroup
$Z$, and $D/Z$ elementary of rank four. The graph fixed by $v$
in $P_0/A$ consists of zero and three vectors $(e,t)$ with
$et=a$ in the coordinates of K5. These are all solutions of
$et=a$, by counting. Thus **every element of $P$ with square
$a$ belongs to $D$**. For one in $P_0$ this follows from that
graph since $J_0 A$ covers it. For $u v$ the condition implies
that $uA$ is fixed by $v$, giving the same conclusion. Likewise
every involution of $P$ conjugate to $a$ in $G$ belongs to $D$.
Indeed the three points of $A^\#$ belong to $D$, and for any
involution $uv$ the same argument puts $u$ over the fixed graph.
Conversely no marked point lies in $D$ by (6) of K5.

Consequently $D/Z$ is elementary strongly closed in $P/Z$ with
respect to $H/Z$. An element above this subgroup with square
$a$ retains that square under $H$, and one of order two remains
unmarked. The odd core of $H/Z$ is $O(H)Z/Z$ by central Sylow
transfer on its preimage. The image of $D/Z$ is therefore
strongly closed in $X/Z$ as well, by odd lifting. We write bars
for the quotient by $Z$.

## L2. Five singular points

A nonzero vector of $\bar D$ is singular if its lifts in $D$
square to one. The five singular points are $\bar b$ and
the four pairs of involutions outside $P_0$, since all eight
of them belong to $D$. Conjugation by $P$ fixes $\bar b$ and is
transitive on the other four by K8. Since $D$ acts trivially on
$\bar D$, this makes $P/D$ regular there.

Here is the independence calculation. In the orthogonal sum
$\bar J_0\oplus\langle\bar b,\bar v\rangle$ the three nonzero
vectors of the first plane all have square $a$, while in the
second plane only $\overline{bv}$ has square $a$. Thus the
singular points are $\bar b,\bar v$ and
$\bar u+\overline{bv}$ for the three $\bar u\in\bar J_0^\#$.
They span and have sum zero, giving the unique nontrivial
binary relation. In particular every proper subset is
independent. The common fixed space of $P$ on $\bar D$ is
exactly $\langle\bar b\rangle$. Indeed view the space as the
five-letter permutation space modulo the constant vector,
or equivalently its even subspace since five is odd. There
are two orbits, a singleton and an orbit of length four.

## L3. Strong closure gives normality

Apply [T05 N1 and N1a](../T05/02-closure.tex) in $H/Z$, with
ambient odd-core quotient $\bar X$. A component $J$ moved by
$\bar D$ is simple, since a nonsimple one would have order
divisible by $128$ whereas the Sylow order here is $64$.
Put $S=\bar P\cap J$ and $B=J\cap\bar D$. Then $S$ is Sylow
in $J$, and $B$ is its set of elements of square one. By
[T05 S](../T05/01-statements.tex) this is a central elementary
subgroup of $S$ of rank at least two.

Suppose $B<\bar D$ and $B$ contains a singular point. The sum
of its singular points is nonzero by L2. It is fixed by
$N_J(S)$, since $B$ is characteristic in $S$ and singularity
of its elements is detected by their lift orders in the central
extension $X$. This gives an isolated involution in $J$.
Indeed fusion of central Sylow elements within $S$ here is
controlled by $N_J(S)$ since every involution of $S$ is central
in $S$. Match the two Sylow groups in the centralizer of the
target. Any commuting conjugate can first be put in $S$ in
the centralizer of the original element. This contradicts
[III.1](../../RankTwo/01-isolation.tex) in the nonabelian simple
group $J$. Thus every proper such $B$ has no singular point.

Distinct moving components commute and meet trivially, so there
are at most two. If two, their intersections give a decomposition
of $\bar D$ into two planes. It is orthogonal for the form given
by commutators in $D$. Indeed lifts of the two components in
$X$ commute since the commutator lies in $Z$, giving a pairing
through the perfect components with values in $Z$. Both planes
would have no singular point, giving nine singular points in the
sum instead of five. If there is a unique moving component, its
intersection $B$ is $\bar P$-invariant, since $\bar P$ normalizes
$\bar D$. Hence $B$ contains $\bar b$ by parity and L2, forcing
$B=\bar D$.

In this last case $B$ has rank four. The nonabelian Sylow
alternatives in T05 S are impossible. A Suzuki parameter has
odd exponent, and the unitary alternative with centre of order
sixteen has Sylow order $16^3>64$. Thus $S=B$, and the abelian
Sylow refinement there gives $J\simeq\operatorname{PSL}_2(16)$.
Its involutions are conjugate by translation and scaling, so
their central lift orders cannot distinguish the five singular
points from the ten others. This excludes the last possibility.
N1 now gives $\bar D\triangleleft\bar X$, hence $D\triangleleft X$.
Only the elementary version of T05 at proper simple sections
is required here.

## L4. The marked centralizers

The action of $X$ on $\bar D$ preserves the five singular points,
which span. Its kernel is $D C_X(D)$. Indeed an automorphism
of $D$ trivial on $\bar D$ has central displacement a homomorphism
$\bar D\to Z$, realized by conjugation in $D$ by nondegeneracy
of the commutator form. The centralizer $C_X(D)$ is normal,
and its Sylow subgroup $C_P(D)$ is $Z$ since $P/D$ acts
faithfully by L2. Thus $C_X(D)=Z$ by central Sylow transfer and
$O(X)=1$. This gives the embedding in (1).

A marked point in $P$ lies outside $D$. Its image permutes
the four singular points other than $\bar b$ without a fixed
point, by regularity. Thus it is a double transposition, with
centralizer of order eight in $S_5$ by the two possible swaps
within the two pairs and their exchange. Its centralizer in
$X$ is a two-group. In fact it has order sixteen since the
Sylow order of $H_t$ is sixteen by K10 and $V$ or $V'$ lies
in the common centralizer. Here $C_X(t)$ is the image of the
common centralizer by odd fixed lifting. This proves (1).

All nonidentity points $a$ of $A$ are conjugate by $N_G(V)$
by K3. Thus the same conclusion holds at every such $a$
for each $t\in V-A$. The calculations concern the fixed
four-space, its five displayed points, and subgroups of the
original table and the specified quotients. The strong-closure
and isolation instances have the same finite bounds as in
[J6](TwoGrid.md), so these assertions are uniform in $I\Sigma_1$.
