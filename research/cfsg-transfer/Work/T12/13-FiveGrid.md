# Recognition at five letters with reciprocal membership

## F1. The input and the two possibilities

Assume [07 §1](07-ReciprocalGrid.md) for $M=A_5$, and a
reciprocal internal pair with its grid as in 07 (4). This
includes the output of [T09 K2](../T09/TwoCrossing.md).
We prove $G\simeq A_9$, with the tag-one index nine witness
of [06 W2](06-Witness.md).

Use the notation of [T09 J1–J6](../T09/TwoGrid.md), thus
$$
 \begin{gathered}
 E\le R_b\cap K_f,\quad F\le R_f\cap K_b,\qquad
 b\in E,\quad f\in F,\quad L=E\times F,\\
 V=\langle b,f\rangle,\quad v=bf,\quad
 H=H_v,\quad D=H_b\cap H_f=C_H(b),\quad
 L\le S\in\operatorname{Syl}_2(D).
 \end{gathered}
$$
The only labels (members of $\Delta$) in $L$ are the six
pure points in $E^\#,F^\#$. The nine mixed points are
conjugate by rotations in $N_G(L)$. The Sylow group $S$
is also Sylow in each of $H_b,H_f$. Indeed the $H_b$-class
of $f$ has odd size. Its image in $M_b$ has size fifteen
and the fibres are odd by Sylow conjugacy over $B_b$.
The other direction is identical.

The joint action on $M_b,M_f$ embeds $S$ in $D_8\times D_8$
where $D_8$ has order eight, with $F,E$ the two independent
inner fours and $f,b$ their respective half-turns. This
uses $\operatorname{Aut}(A_5)=S_5$, as checked in
[SmallFive §1](../../HighRank/standard/SmallFive.md).
The two signs record the parities of the induced permutations.
Their joint kernel is $L$. In particular $S$ is the entire
preimage of its sign image in this product. We also have
$$
       |Q_b|=|S\cap R_b|,\qquad |Q_f|=|S\cap R_f|               \tag{1}
$$
by 07 (3) and the Sylow assertion.

If $b^H\cap S\subseteq\{b,f\}$, call this the isolated case.
By J4–J5 and [T09 G5](../T09/Grid.md), $X_v$ is a two-group
and $VB_v/B_v$ is normal in $X_v$. Otherwise J3–J6 specify
the Sylow group, give a transitive action on six labels in
an elementary eight, and give the marked centralizer test
of [09 (1a)](09-GridCompletion.md). We first eliminate
isolation. The transfer arguments below adapt
[PureFive §§2–4](../../HighRank/standard/PureFive.md) before
any actual standard component is known.

## F2. Isolation and the single signs

In the isolated case let $P$ be Sylow in $H$ through $S$.
Then $V\lhd P$, since $P$ maps isomorphically to $X_v$.
Consequently $C_P(b)=S$ has index at most two in $P$.
Any element of $P-S$ interchanges $b,f$, hence also $E,F$
by $E=S\cap K_f,\ F=S\cap K_b$. It interchanges the two
signs and the two action kernels in $S$. In particular
$P\le N_G(L)$.

We record an interchange test for this case. Suppose that
all involutions in $C_S(g)$ are unlabelled, for an involution
$g\in P-S$. Then $g$ cannot be a label. Otherwise $v\notin R_g$
since $v$ is unlabelled. If $C_{R_g}(v)$ has no four,
the argument of [T08 (C3)](../T08/04-Singleton.md) gives
$v\sim gv$. Indeed in a $v$-invariant Sylow group of $R_g$
the fixed group has just the involution $g$ and is proper
by the rank hypothesis. Parity on its cosets gives a
nonidentity displacement both fixed and inverted by $v$,
hence equal to $g$. But $gv=g^b$ is labelled. Therefore
there is a four through $g$ in $C_{R_g}(v)$, all of whose
points are labelled. Move this four into $C_P(g)$ by
$C_H(g)$. This is possible because $H=B_vP$ and
$C_P(g)$ is Sylow in $C_H(g)$ by the isomorphism on $P$.
The moved four meets $S$ nontrivially, a contradiction.
The same test works on any conjugation-invariant choice
of labels closed under taking all involutions in $R_i$
for each chosen label $i$.

Suppose $S$ has a single sign, say an involution $d$
acting trivially at $b$ and as a transposition at $f$.
Here and below existence of such an involution follows
from the corresponding sign vector, by the full preimage
description. Now $d\in R_b$, so $d$ is matched with $b$.
Thus $f\in K_d$ by (C1), since $f\in K_b$ and $f$ commutes
with $d$. We have
$$
                    |Q_b|=8,\qquad |Q_d|_2\le4 .              \tag{2}
$$
The first equality follows from (1). For the second,
$C_{R_d}(f)$ maps onto $Q_d$ by odd fixed lifting. Its
Sylow group embeds at $f$ since $R_d\cap R_f$ is odd
($d$ acts nontrivially at $f$). Its image centralizes
a transposition in $S_5$, whose centralizer has two-part
four. Thus $d$ is not conjugate to $b$. Neither is it
conjugate to $f$, since then $K_d,K_f$ would be conjugate,
forcing $f\sim b$ by the single involution class in each
of those groups, and hence $d\sim b$.

If there is just one independent sign and it is single,
$P=S$ by the interchange requirement. Then $S'= \langle b\rangle$,
so $N_G(S)\le H_b$ and $S$ is Sylow in $G$ by normalizer
growth. No conjugate of $d$ belongs to $L$ by (2), the pure
rotations and nonlabelling of the mixed points. Transfer
of the sign of $S/L$ at $d$ contradicts simplicity. In
detail the fixed cosets contribute $-1$ each, there are
oddly many, and all two-cycles contribute $1$. We use
the coset formula of [I.2](../../OddOrder/02-solvable.tex)
throughout.

If there are two independent signs, $S=D_8\times D_8$.
No involution of double exterior sign is labelled. The
graph argument of J3 after (2) there proves this for every
such involution. Indeed its two exterior factors are
matched with the two half-turns respectively. A matched
graph through their product must contain $bf$ or a product
of $b$ with an exterior point on the opposite axis, both
excluded in J2–J3. Now for an interchange involution $g$
the fixed subgroup $C_S(g)$ is a diagonal dihedral eight.
Its involutions are mixed inner or double exterior and
are all unlabelled. The interchange test applies.

Here $P$ is Sylow in $G$. If $P=S$, the unique unlabelled
involution of $Z(S)=V$ is $v$. If $P>S$, its center is
$\langle v\rangle$ since no interchange centralizes $S$
and the fixed line in $V$ is that line. Both give
$N_G(P)\le H$ and the assertion by normalizer growth.
The sum modulo two of the signs on $S$ extends to $P$.
Indeed in the interchange case it is invariant and an
interchange can be chosen involutory. For a representative
$u$ exchanging the two direct factors $D_1,D_2$, write
$u^2=aa^u$ with $a\in D_1$, using that $u$ fixes its
square and exchanges the factors. Then $u a^{-1}$ works.
Transfer the corresponding binary character at $d$.
Every conjugate in $P$ has exactly one sign by (2), J2–J3
and the interchange test, again impossible.

## F3. Isolation with no single sign

We now have $S=L$ or $S=L\rtimes\langle y\rangle$ with $y$
an exterior reflection on each axis. In the latter case
$y$ acts by transpositions on both pure planes, fixing $b,f$.
By (1), $|Q_b|=|Q_f|=4$ in both cases. We may restrict the
labels for this paragraph and the rest of F3 to $b^G\cup f^G$.
This is closed under matching since $E,F$ are Sylow in the
two kernels and their nonidentity members are conjugate on
each plane.

First $P$ is Sylow in $G$. It is Sylow in $N_G(L)$, since any
two-subgroup there fixes one of the nine mixed points, and
all those points are conjugate. The action of $P/L$ is
faithful by the order-sixteen bound on $C_G(L)$ at two in J2.
Each involutory action has fixed dimension two in $L$, being
either the two transpositions or a graph interchange. When
$P/L$ is a four-group the common fixed dimension is one,
since the graph is further restricted by the fixed lines.
Thus $L$ is the unique elementary group of order sixteen
in $P$ by the intersection and projection ranks. This gives
$N_G(P)\le N_G(L)$ and the assertion by normalizer growth.

If present, $y$ is unlabelled. Otherwise $W=\langle b,f,y\rangle$
has six labels and one unlabelled point $v$, since $yV$
consists of conjugates by $L$. It is the unique such eight
in $S$. In $L$ an eight has at most four labels, and an
eight outside $L$ must meet $L$ in $V=C_L(y)$ since
the only involutions outside $L$ in $S$ are $yV$.
Transport $y$ to $b$ or $f$ and, inside its target centralizer,
put the transported eight in $S$ by F1. Uniqueness preserves
$W$ and $v$. This would fuse $y$ to $b$ or $f$ in $H$.
In the latter case $yv$ fuses to $b$ there, also impossible.
Now every interchange involution $g$ has only unlabelled
involutions in $C_S(g)$ since its fixed points on $L$ are
mixed off the identity. The interchange test proves that
**all labels of $P$ lie in $L$**.

If $P=L$, the abelian Sylow result
[VI.1.1](../T04/02-witness.tex) at rank four gives a single
involution class, impossible. Suppose $S=L<P$. By the
fixed-plane computation each lift of the interchange can
be corrected to an involution $\sigma$ by $L$ since its square
is in the fixed plane $Z$, which is exactly the image of
one plus the action. All four outside involutions form
$\sigma Z$. The eight $Z\langle\sigma\rangle$ is the unique
elementary eight without a label. If $\sigma$ were conjugate
into $L$, take its image in $Z^\#$ by mixed transitivity.
It is central in $P$. Adjust the conjugation inside the
target centralizer to move the eight into $P$. Uniqueness
then gives a normalizer moving the plane $Z$ in this eight.
Its induced group has two-part four, since $P$ is Sylow
and induces just the four shears translating $\sigma$ by
$Z$. Two different planes giving all shears would give
the three elementary upper triangular operations in a
basis adapted to both planes, generating a group of order
eight. This contradiction excludes fusion into $L$, so
transfer of the sign of $P/L$ at $\sigma$ is impossible.

There remains $S>L$. If $P/L$ is elementary, choose
$t\in E$ moved by $y$. The element $s=ty$ has square $b$.
Every conjugate of $s$ in $P$ lies in $yL$ since squares over
interchanges belong to their fixed graphs, with no labels.
Transfer a character of $P/L$ nontrivial on $yL$ at $s$.
Fixed cosets contribute $-1$, two-cycles contribute $1$
since conjugates of $b$ in $P$ belong to $L$, and four-cycles
contribute $1$. This is impossible.

If $P/L$ is cyclic of order four, $y$ cannot fuse into $L$.
Otherwise take its image to be $v$ by mixed transitivity.
Move $\langle y,E\rangle$ into $P$ by a further conjugation
in $H$. The image of $E$ consists of labels off the identity
and hence lies in $L$, centralized by $v$, whereas $y$ acts
nontrivially on $E$. A lift $\sigma$ of a generator of $P/L$
can be chosen of order four. In fact its action $r$ has
fixed dimension one, by the graph interchange with square
acting as the two transpositions. Thus $1+r$ is a single
nilpotent block of length four, and $(1+r)^3=1+r+r^2+r^3$
maps onto the fixed line, allowing correction of the fourth
power. Since $\sigma^2$ is conjugate to $y$ by $L$, each
conjugate of $\sigma$ in $P$ projects to a generator.
Transfer the character with kernel $S$ at $\sigma$.
Every two-cycle contributes $1$ since all involutions are
in $S$, and the fixed cosets and four-cycles give the same
contradiction as above. This finishes isolation.

## F4. Nonisolation and the actual odd subgroup

Return to the original $\Delta$. By J3–J6,
$$
 \begin{gathered}
 S=L\rtimes\langle y\rangle,\quad
 W=\langle b,f,y\rangle,\qquad
 N_H(W)/C_H(W)=\operatorname{GL}(W)_v,\\
 WB_v/B_v\lhd X_v,\quad
 P=L\rtimes\langle y,g\rangle\in\operatorname{Syl}_2(H),
 \quad y^2=g^2=[y,g]=1,\quad E^g=F,\quad b^g=f .
 \end{gathered}                                                \tag{3}
$$
Here $y$ is exterior on both axes and the six points of
$W-\langle v\rangle$ are conjugate in $N_H(W)$. Also
$Z(P)=\langle v\rangle$ by J5, so $P$ is Sylow in $G$ by
normalizer growth. Both $Q_b,Q_f$ are fours by (1).
In particular $R_b=B_b E$ and $R_f=B_f F$.

Put
$$
   U=\langle B_e\cap B_j:e\in E^\#,\,j\in F^\#\rangle,\qquad
   N=N_G(U).
$$
This is an odd subgroup $U$ by [09](09-GridCompletion.md)
and J6. Furthermore
$$
        U=\langle B_e:e\in E^\#\rangle
         =\langle B_j:j\in F^\#\rangle .                       \tag{4}
$$
Indeed $C_{B_e}(j)\le B_j$ since in $X_j$ the centralizer
of the inner involution $e$ is a two-group. The kernel
$Q_j$ is a four and the automorphism centralizer is a
dihedral eight. Interchanging $e,j$ gives equality of the
fixed groups with the intersection. Use coprime generation
on $B_e,B_j$ by the opposite four. Thus $N_G(L)\le N$
by J2. Also $H_b\le N$, since $H_b=B_b N_{H_b}(E)$ by
Sylow conjugacy in $R_b$, and similarly $H_f\le N$.
For $e\in E^\#$, $C_{B_v}(e)\le B_e$ by the same argument
in $X_e$, since $v=bf$ acts there as the inner involution
$f$. Hence $B_v\le U$ by generation on $E$.

We next prove $K_y\le N$. In $M_y$ the actions of $b,f$
are disjoint transpositions. Indeed (3) transports the
pair $b,f$ to $y,yv$ with $y$ going to $b$, and likewise
with $y$ going to $f$. Both reverse actions are therefore
exterior involutions, and distinct since $v$ is unlabelled.
The two centralizers in $M_y$ generate $M_y$. Each contains
the triples on the complement of the associated pair,
and the two complementary triples meet in one letter.
For instance the subgroup generated is transitive on five
letters, divisible by three and hence of order $15,30$ or
$60$. The first is impossible by the normal Sylow five
and its normalizer of order ten, and the second by simplicity.

Now $B_y\le N$ by coprime generation on $V$. The centralizers
at $b,f$ are in $H_b,H_f$, and $C_{B_y}(v)\le B_v$ since
$C_{X_v}(y)$ is a two-group by (3) and J6 for $b$.
By odd lifting $C_{K_y}(b),C_{K_y}(f)$ cover the two
centralizers in $M_y$ just considered. Hence $K_y\le N$.

In (3) the full action on $W$ is already available in $N$.
The two shears multiplying $y$ by $b,f$ separately are
realized by members of $L$ as in J5. Of the two reverse
shears multiplying $b$ by $y,yv$ separately, one belongs
to $K_y$, since the transporting grid has one pure plane
inside $K_y$. Modulo $\langle v\rangle$ these operations
generate $\operatorname{GL}_2(2)$, and they contain a
nontrivial translation by $v$ and hence both independent
ones by conjugacy. Since $C_H(W)\le H_b$, this proves
$N_H(W)\le N$. Normality modulo $B_v$ gives
$H=B_v N_H(W)\le N$. Thus also $H_y\le N$ by (3).

## F5. Fusion and standardness

Every involution of $P$ is conjugate in $N$ to $b$ or $v$.
For $S$ this follows from the independent rotations, $g$,
and the conjugacy of the involutions $yV$ to $b$. Above the
two interchanges $g,yg$ each involution is conjugate by $L$
to the indicated representative, by the fixed-plane argument
of F3. Each representative centralizes $y$. Transport $y$
to $b$ in $N_H(W)$ and move the resulting representative
into $S$ by Sylow conjugacy in $H_b$.

These two classes cannot fuse in $G$ by J2. Thus $N$ contains
a Sylow group and the centralizers of its involutions and
controls their fusion. As in [12 N9](12-NineRecovery.md), if
proper it would be strongly embedded, impossible by
[II.1](../../Embedding/01-reduction.tex) with two classes.
Consequently $U=1$, and (4) gives $B_b=B_f=1$ and the same
at their conjugates.

Take $J=K_b=M_b\simeq A_5$, $C=C_G(J)$. We have
$E\le C\le H_f$, and $C$ centralizes $F\le J$.
The map $\alpha_f$ embeds $C$ since its kernel there
lies in $F\cap C=1$. The image is inner since the inner
preimage $M_f F$ centralizes $F$, whereas $y$ acts on
$F$ by a transposition and represents the sole other
coset. Hence $C$ embeds in $A_5$ with a four. If the
image is all of $A_5$, perfectness kills the projection
to $F$ in the direct product $M_f\times F$, giving
$C=M_f$. Symmetrically $C_G(M_f)=M_b$ by $g$.
Then $H_b$ and $H_f$ each normalize both simple factors.
So does $K_y$, since it is generated by $C_{K_y}(b)$
and $C_{K_y}(f)$ by F4 and $B_y=1$. Its induced action
on either factor centralizes the transposition induced
by $y$, so is trivial by perfectness and solubility
of the transposition centralizer. This puts $K_y$
in $M_b\cap M_f=1$, a contradiction.

Therefore $C$ has order four or twelve. Indeed order
twenty would give a subgroup of index three in $A_5$,
impossible by the coset action. In order twelve its
image fixes a letter since it is intransitive and
the stabilizer of a two-set has order six. Thus it is
$A_4$, and in either case the only involutions of $C$
are $E^\#$. Each determines $J$ uniquely as its selected
component by (C1) and the vanishing odd cores. This
proves tight embedding and $N_G(C)=N_G(J)$ exactly as
in [12 N10](12-NineRecovery.md). Order excludes a conjugate
of $J$ in $C$. We have verified standardness and $r_2(C)=2$.
The involution $f\in J$ centralizes the conjugate $M_f$.
Thus [S5](../../HighRank/standard/PureFive.md) gives
$G\simeq A_9$, as asserted.

All actions just used have degree at most sixteen except
for the transfer cosets, subgroups, and quotient tables
of the given group. The involution restrictions use
conjugacy tests in the table. The only use of completion
before removal of the odd cores is 09 with its stated
bounds. These constructions and the cited inputs give
the proof in $I\Sigma_1$.
