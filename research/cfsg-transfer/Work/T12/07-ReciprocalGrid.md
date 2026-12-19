# Large crossings on a projective line

## 1. Hypotheses and notation

Use [T08 Theorem C](../T08/04-Singleton.md) in the singleton
case with simple $M=\operatorname{PSL}_2(q)$, $q\ge4$.
In particular the centralizer quotients $X_i=H_i/B_i$ at
the involutions $i\in\Delta$ each have the unique indicated
component $M_i$, and
$$
 H_i=C_G(i),\quad B_i=O(H_i),\quad
 Q_i=C_{X_i}(M_i),\quad R_i/B_i=Q_i,\quad
 K_i/B_i=M_i .
$$
Here $K_i$ denotes the **full preimage**. For a two-element
membership in it is equivalent to membership in the perfect
canonical lift, by odd index. Use $\alpha_i:H_i\to
\operatorname{Aut}(M_i)$ for the action, with kernel $R_i$.
For a matching pair $i,j$ the centralizers $C_{R_i}(j)$
and $C_{R_j}(i)$ coincide. Their common stabilizer in
$H_i\cap H_j$ induces identical actions on the two components
via the isomorphism given by the common terminal derived
group. In particular a two-element of the common centralizer
is in $K_i$ exactly when in $K_j$. For a crossing $i,j$
we have $R_i\cap R_j$ odd.

Take a large crossing $a,b$ with a matched four $F$
through $a$ centralizing $b$. Thus $F\le R_f$ for all
$f\in F^\#$, all these $f$ cross $b$, and $\alpha_b$
is injective on $F$.

The following reductions focus on **reciprocal internal
pairs** $b,f$, meaning
$$
       b\in K_f,\qquad f\in K_b .                              \tag{1}
$$
We always require a crossing here. The point of (1) is that
it implies strong control of both projected centralizers.
Below we derive the consequences independently of how this
entry was found. A general reduction to (1) is not assumed.

## 2. Inner displacements

Take $q$ odd and put $q\equiv\eta\bmod4$, $\eta=\pm1$,
$n=(q-\eta)_2/2$. If $f\in F^\#$ acts as conjugation by
$x\in M_b$, write $J=C_{M_b}(x)$. Then
$$
       [J,F]\ \le\ \text{image of }C_{R_f}(b)\text{ in }X_b
                         \quad\text{inside }M_b.              \tag{2}
$$
Indeed each member of $J$ lifts to $C_{K_b}(f)$ by odd
fixed lifting. Now use $F\le R_f\lhd H_f$ and
$K_b\lhd H_b$. If $x$ occurs on the left of (2), then
$f\in K_b$. To see this, take a two-element of
$C_{R_f}(b)\cap K_b$ over $x$ by Sylow lifting. This is
an involution and commutes with $f$. Their product lies
in $R_f\cap R_b$, so is trivial.

In particular if $F$ acts by inner automorphisms and
$n\ge4$, then $F\le K_b$. For each $f$ another generator
of $F$ acts as a reflection in the dihedral centralizer
of $x$, so inverts a rotation of order four. The
commutator is $x$. The same conclusion for **the inner
generator** holds if $F$ has nontrivial determinant but
no field image, even at $n=2$. The other generator acts
as an outer reflection in the full dihedral group.
It inverts the rotation of order four if $n\ge4$.
For $n=2$ its displacement on an inner reflection is
the square up to inversion of the product of these
reflections. This product is a nonsquare rotation in
the full torus with two-part four, so that displacement
has involution power $x$.

For a field image there is a different restriction. Say
$q=r^2$ and $r\ge5$. If $g\in F^\#$ acts by a field
involution, $C_{M_b}(g)$ is $\operatorname{PGL}_2(r)$
by the norm and basis calculation of
[LineRoots §2](../../HighRank/standard/LineRoots.md).
The remaining inner generator acts nontrivially on its
simple derived group $\operatorname{PSL}_2(r)$. Indeed
it is a nonidentity member of the small projective
group and the centralizer of the latter simple group
there is trivial. The involutions with field image have
trivial determinant sign by the same basis calculation,
so their product is this inner generator. By the proof
of (2) the image of $C_{R_g}(b)\cap K_b$ in $M_b$
contains that small simple group. This uses normality
of a displacement subgroup in the group being acted on.
In particular $Q_g$ then has a nonsoluble section.

## 3. A reciprocal internal pair gives a four on each side

Assume (1) with $q$ odd. The same statements below through
(3) apply at either end. Put $D=H_b\cap H_f$.
We have
$$
                      D/O(D)\text{ is a two-group},
                          \qquad Q_b,Q_f\text{ are two-groups}. \tag{3}
$$
Indeed $\alpha_b(D)$ centralizes the inner involution
$\alpha_b(f)$, and likewise in the other direction.
Each automorphism centralizer modulo its odd core is a
two-group by LineRoots §4. The joint kernel before
factoring off these odd cores is odd by the crossing.
The inverse image of the product of those odd cores
is thus normal odd in $D$, proving the first claim.
Now $C_{R_b}(f)$ maps onto $Q_b$ by fixed lifting since
$f$ maps into $M_b$. The image of $O(D)\cap R_b$ is
normal odd in $Q_b$, trivial by characteristicity of
$O(Q_b)$ in $Q_b\lhd X_b$. This proves the second claim.

A Sylow subgroup $P$ of $D$ maps isomorphically onto
$D/O(D)$, and $P\cap K_b$ maps isomorphically onto a
Sylow subgroup of $C_{M_b}(f)$ by odd lifting. Moreover
$P\cap R_b$ maps isomorphically onto $Q_b$. These two
subgroups of $P$ commute since their commutator lies in
$P\cap B_b$. Likewise on the other side. In particular
a four through $b$ in $P\cap R_b$ exists by T08's rank
hypothesis, and similarly through $f$. For a **grid**
we assume such fours $E,F$ through $b,f$ with
$$
                   E\le R_b\cap K_f,\qquad
                   F\le R_f\cap K_b .                         \tag{4}
$$
They commute and intersect trivially. The existence of
a four in $Q_b$ alone would not imply (4).

Every $e\in E^\#$ belongs to $\Delta$, is matched with
$b$ and has $R_e$ containing all of $E$. Similarly for
$F$. Each $e\in E^\#$ and $g\in F^\#$ satisfy
$e\in K_g,\ g\in K_e$ by the common restriction in §1,
and cross by odd lifting and centrelessness. Thus all
nine pairs are reciprocal internal, and all their
$Q$'s are two-groups by (3).

## 4. Independent reflections in odd extension degree

Assume (4), $n\ge4$ and $q$ has odd extension degree.
Then
$$
                    P\cap K_b\le R_f,\qquad
                    P\cap K_f\le R_b .                         \tag{5}
$$
Here $P$ is Sylow in $D$ through $EF$. Take any involution
$x\in P\cap K_b$ other than $f$. Its image in $M_b$
is a reflection and $x\in\Delta$ by conjugacy in $H_b$
to $f$. It centralizes $E$ by §3. Hence $\alpha_f(x)$
centralizes the inner four $\alpha_f(E)$, and is itself
in that four. Indeed it has trivial field projection by
degree, and a projectivity centralizing the four must
preserve the half-turn eigenline pair and centralize
a reflection in that dihedral group, leaving exactly
the four.

Choose $c\in E$ with $\alpha_f(x)=\alpha_f(c)$.
Then $y=xc\in R_f$ is an involution. The four
$\langle f,y\rangle$ is matched. Its action at $b$ is
faithful and inner, since $c\in R_b$ and $f,x$ project
to distinct involutions in $M_b$. By (2) applied to
this four, $y\in K_b$, so $c\in K_b\cap R_b=B_b$ and
$c=1$. Thus every such reflection lies in $R_f$ and
they generate $P\cap K_b$. This proves (5) by symmetry.

For even extension degree the same reasoning applies to
each reflection with trivial field projection on the
opposite side. The rotation squares always lie in the
opposite kernel by [T09 V4](../T09/Relative.md).
Indeed $\alpha_f(P\cap K_b)$ centralizes the inner four
$\alpha_f(E)$, whose semilinear centralizer is abelian.
Its projective part is the central four and the field
projection is cyclic. Therefore the derived subgroup,
containing the rotation squares, maps to one. This
weaker statement avoids assuming an opposite-parity
reflection has no field action.

## 5. Excluding all mixed points of a grid

Assume (4), now just $n\ge4$ and $q\ne9$. Then
$$
       V=E\times F,\qquad
       V\cap\Delta=E^\#\cup F^\#.                              \tag{6}
$$
First $N_G(V)$ induces at least the independent groups
$S_3$ on the two triples. In $X_b$ the inner normalizer
of $F$ induces $S_3$, by the quaternion-axis three-cycle
and a rotation of order four as in
[LineSylow §4](../../HighRank/standard/LineSylow.md).
It fixes $E$ pointwise. Lift the action to $V$ by Sylow
conjugacy over $B_b$ in the preimage of $V$. Interchange
the two sides to get the other action. In particular
all nine products $ef$, $e\in E^\#$, $f\in F^\#$, are
conjugate.

If one belongs to $\Delta$, all fifteen points do.
Matching on $V^\#$ is an equivalence relation, with
classes the nonzero parts of the subspaces $V\cap R_i$.
Indeed for matched $i,j$ all of $V$ lies in the common
centralizer and (C1) identifies these subspaces.
The two pure triples are entire classes by faithful
inner action on the opposite side. Fix a mixed point
$v$. The actions on $M_v$ of all six pure points
have trivial field projection. To see this for $a\in E^\#$
write $v=cg$, $c\in E^\#$, $g\in F^\#$. In $X_a$ its
action is inner by $g$. Hence $H_a\cap H_v$ is soluble,
since $Q_a$ is a two-group and the automorphism
centralizer of an inner involution is soluble.
If $a$ had nontrivial field action in $X_v$, its
fixed subgroup in $M_v$ would be
$\operatorname{PGL}_2(\sqrt q)$, nonsoluble since $q\ne9$.
Odd lifting gives a contradiction. The argument at
$F^\#$ is identical.

Thus the image of $V$ at $v$ is projectively linear,
of rank at most two by the dihedral involution
centralizer. Its rank is two since $E$ acts faithfully.
Hence $V\cap R_v$ is a four disjoint from both pure
planes. Its three nonzero elements have the form
$a\lambda(a)$ for an isomorphism $\lambda:E\to F$.
An independent transposition on $F^\#$ fixing the
second coordinate of $v$ would preserve this class
through $v$ but change the isomorphism. This proves (6)
by contradiction.

All arguments so far take place in the original table,
its subgroups and the two projective actions. The quotient
sections have size at most $|G|$, and the field operations,
images and action kernels are bounded as in the other
T12 notes. They require neither completion of an odd
family nor a catalogue assumption at the mixed point.
