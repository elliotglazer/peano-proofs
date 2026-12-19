# Excluding the double cover of the alternating group of degree nine

## 1. The result

**Theorem D9.** There is no finite nonabelian simple group with
an involution whose centralizer is the perfect double cover
of $A_9$.

We prove this directly from the group calculations of Parts
I–IV. No recognition theorem about double-cover centralizers
or fixed catalogue data is needed. In particular the use of
IV at the end is only its case of a simple group with
involution centralizer $\mathrm{GL}_2(3)$.

Suppose $H=C_G(t)=2.A_9$ and denote the natural map to $A_9$
by $\pi$. Write $O$ for the odd core. The facts on this
cover we use are proved in [Covers §2](Covers.md) and
[the double-cover reduction §§1–2](../outer/DoubleCover.md).
A lift of a double transposition squares to $t$.
Preimages of alternating groups on disjoint letters commute.
The lifts of four disjoint transpositions are involutions.
Odd-order elements of $A_9$ have unique odd-order lifts,
so commuting such elements lift to commuting elements by
uniqueness. All involutions are conjugate and for each four
$V$ through $t$ the normalizer induces all of $S_3$ on $V^\#$.
The latter two conclusions also follow directly from the
movement and transposition arguments there.

Take the odd lifts $a,b,c$ of $(1\,2\,3),(4\,5\,6),(7\,8\,9)$.
Set
$$
                   E=\langle a,b,c\rangle,\qquad x=ab.
$$
Thus $E$ is elementary abelian of order $27$. Fix a lift $u$
of $(1\,4)(2\,5)(3\,6)(7\,8)$, an involution, and set
$V=\langle t,u\rangle$. Then $u$ centralizes $x$.

## 2. Two three-cycles

Write $C=C_G(x)$ and $Q=O(C)$. The centralizer of $x$ in
$H$ is
$$
                        C_H(x)=E\rtimes V.                     \tag{1}
$$
On the letters, centralization allows the three rotations,
an exchange of the two triples of $x$ with a simultaneous
transposition on the remaining three letters, and no further
permutations. On $E$ the element $u$ switches $a,b$ and inverts
$c$. In particular $C_E(V)=\langle x\rangle$.

In $C_G(V)$ the group $\langle x\rangle$ is Sylow at three.
Indeed the permutation centralizer of the four pairs of $u$
in $S_9$ has order $2^4\cdot 4!$ and the lifted kernel has
order two. Take a conjugator inducing a rotation of $V^\#$.
Adjust by $C_G(V)$ to preserve $\langle x\rangle$ and square
if necessary to centralize $x$. This proves that $N_C(V)$
rotates $V^\#$. The group $V$ is Sylow at two in $C$.
Otherwise its normalizer in a larger $2$-group properly
contains it and centralizes at least one of its involutions,
contradicting (1) at that involution.

We claim
$$
                       C/Q=A_4\quad\text{or}\quad A_5.         \tag{2}
$$
In $Y=C/Q$ we use the same symbols for images when clear.
Its odd core is trivial, and $C_Y(t)$ is the image of (1)
by parity on the odd fibers. If $Y$ has a nontrivial
normal $2$-subgroup, then $V$ is normal by the rotation.
Its centralizer in $Y$ is just $V$. In fact
$C_C(V)=V\times\langle x\rangle$ by (1), and simultaneous
lifting works by the fixed-point lemma of
[I.2](../../OddOrder/02-solvable.tex) for $V$ on the odd
kernel. Alternatively $C_Y(V)$ is computed in (1) modulo
$C_Q(t)$, and the only fixed line in $E$ dies in $Q$ since
$x$ is central in $C$. Thus $Y/V$ embeds in $S_3$ with
odd order and contains the rotation, giving $A_4$.

Otherwise a minimal normal subgroup $D$ of $Y$ is nonabelian
simple. In detail, it is a product of isomorphic nonabelian
simple groups, as in [Nine §3](Nine.md). Each contains
a four by [II.1](../../Embedding/01-reduction.tex), so there
is only one and $D$ contains $V$. Also $C_Y(D)=1$, since
its order is odd and it is normal. By
[III.8](../../RankTwo/08-four-recognition.tex) the group $D$
is $\mathrm{PSL}_2(q)$ for $q\ge5$ odd, $q\equiv3,5\bmod8$.
Its involution centralizer is dihedral of order $q\pm1$,
divisible by four, with cyclic odd part. By (1) the odd
part has exponent at most three, so the order is $4$ or
$12$, giving $q=5,11,13$. The fields are prime, so the
outer group has order at most two by III.8.
The index is odd, whence $Y=D$.

To exclude $11,13$, note that in each of these cases
$|C_Q(t)|=9$, $|C_Q(V)|=3$. The fixed-point product
formula for the four, [I.2, c02:hyperplanes](../../OddOrder/02-solvable.tex),
gives
$$
               |Q|=|C_Q(t)|^3/|C_Q(V)|^2=3^4 .
$$
In particular $Q$ is a $3$-group. On
$\bar Q=Q/\langle x\rangle$ the three fixed groups
$C_{\bar Q}(v)$, $v\in V^\#$, have order three, intersect
trivially and generate, by the same formula and fixed-point
lifting. Thus the binary characters of $V$ on
$\bar Q/\Phi(\bar Q)$ are the three nonprincipal ones with
equal multiplicity, by rotation, and the principal one is
absent. Here the characters take values $1,-1$ in
$\mathbf F_3$, so the decomposition follows by the four
ordinary averaging projections over that field. Fixed-point
lifting applies also through the characteristic Frattini
subgroup. The quotient is nonzero, hence has dimension
three. It follows that $\bar Q$ is elementary abelian.
The commutator on it into $\langle x\rangle$ is zero.
Indeed distinct weight spaces pair trivially by $V$-invariance,
and lifts of each weight commute in the corresponding
conjugate of $E$. Thus $Q$ is elementary abelian by generation.
The nontrivial action of $V$ now gives a faithful action
of the simple $Y$ on $\bar Q$. Neither $11$ nor $7$ divides
$|\mathrm{GL}_3(3)|=2^5\cdot3^3\cdot13$, whereas
$11$ divides $|\mathrm{PSL}_2(11)|$ and $7$ divides
$|\mathrm{PSL}_2(13)|$. This proves (2), using the order
sixty identification of [III.4](../../RankTwo/04-tori.tex)
for $q=5$.

In either case of (2) the involution centralizer in $Y$ is
$V$, so $C_Q(t)=E$. Consequently
$$
            |Q|=3^7,\qquad C_Q(V)=\langle x\rangle,\qquad
            |C|_3=3^8 .                                        \tag{3}
$$

## 3. One three-cycle and the common fixed group

For $e=a,b,c$ put $C_e=C_G(e)$ and $P_e=O(C_e)$.
The centralizer $C_H(e)$ is the direct product of
$\langle e\rangle$ with the double cover on the other
six letters. Its only involution is $t$ by the square
rule. Thus $t$ is isolated in $C_e$, giving
$$
             C_e=P_e C_H(e),\qquad
             C_{P_e}(t)=\langle e\rangle
$$
by [III.1, r01:isolated](../../RankTwo/01-isolation.tex).
That theorem applies to any finite group, here $C_e$.
For the second equality use normality of the intersection in
$C_H(e)$ and the trivial odd core of $2.A_6$. The group
$P_e/\langle e\rangle$ is abelian inverted by $t$, by
fixed-point lifting and the fixed-point-free involution
argument. Explicitly all the elements $w^{-1}w^t$ in
this quotient are distinct as $w$ varies and are inverted.
Hence $P_e$ has class at most two.

From any one of the three descriptions we obtain
$$
   C_G(E)= E\, C_{P_e}(E)\langle t\rangle .
$$
Indeed the centralizer of $E$ in $C_e/P_e=2.A_6$ is
generated by the images of $E$ and $t$, since the two
disjoint cycles on the six letters have only their
rotations in their common centralizer. These generators
lift inside $C_G(E)$. Thus its odd core $U=E C_{P_e}(E)$
is the same for all three $e$. It satisfies $U'\le
\langle e\rangle$ for each $e$ and is therefore abelian.
As $C_U(t)=E$, we have
$$
    U=E\times D_-,\qquad D_-=[U,t],\qquad
    C_G(E)=U\rtimes\langle t\rangle,\qquad
    D_-\le P_a\cap P_b\cap P_c,                              \tag{4}
$$
where $t$ inverts $D_-$. These descriptions are preserved
by $N_H(E)$.

The image of $N_H(E)$ on $E$ is the group of signed
permutation matrices on $a,b,c$ of determinant one.
Indeed a transposition of triples has odd letter sign
and so does inverting one cycle. The kernel in $H$ is
$E\times\langle t\rangle$. This action and its dual are
irreducible over $\mathbf F_3$ by the diagonal sign changes
and transitivity on the three coordinate lines. It is
transitive on the lines with exactly two nonzero coordinates.
In particular the groups $Q_{x'}=O(C_G(x'))$ for such
$x'$ in $E$ are the $N_H(E)$-conjugates of $Q=Q_x$.

## 4. The nonabelian alternative at two three-cycles

Return to $\bar Q=Q/\langle x\rangle$. By (3) it has
order $3^6$. Its fixed group at each $v\in V^\#$ is an
elementary group of order nine, since the one at $t$ is
the image of $E$. The intersection of the three is
trivial. The Frattini quotient therefore has the three
nonprincipal weights, each of dimension one or each of
dimension two. If the latter, $\bar Q$ is elementary
and the same commutator and generation argument as in
§2 gives elementary abelian $Q$. We exclude the former.

In the former case $Z(\bar Q)=\Phi(\bar Q)$ has order
$27$. Indeed if the center projects nontrivially on the
Frattini quotient it covers that quotient by the three
weights and rotation, making $\bar Q$ abelian. An abelian
$\bar Q$ generated by the elementary fixed groups would
be elementary, a contradiction. Thus the center lies
in $\Phi(\bar Q)$ of order $27$. Its elements of order
dividing three form a nonzero invariant subspace containing
the three weights by rotation, proving equality. The
group $\bar Q$ consequently has class two and exponent
three by generation. The commutator is an isomorphism
$$
       \bigwedge^2(\bar Q/\Phi(\bar Q))\ \longrightarrow\
                              Z(\bar Q)                         \tag{5}
$$
since it is surjective and both spaces have dimension three.

In fact the preimage $Z_0$ of this center is central in $Q$.
Pair it with $Q$ by commutators into $\langle x\rangle$.
Weight vectors in the center lift in the fixed group of
their kernel involution. They commute there with the
other lifts of the same weight, and commute with each
of the other two fixed groups by opposite signs under
a member of $V$. These groups generate $Q$. Hence
$Z_0=Z(Q)$ and $Q$ too has class two and exponent three.

The action on the Frattini quotient of $\bar Q$ factors
through $Y$. It is nontrivial on $V$, so $Y=A_4$ by
$5\nmid|\mathrm{GL}_3(3)|$. The odd group $D_-$ maps
trivially into $Y$ since $t$ inverts it and $A_4$ modulo
its normal four is abelian of odd order. We now have
$U=C_Q(E)$. In (5) the image of $E$ in the top space
is one line. Its centralizer in that space under the
pairing is just itself, giving
$$
           U=E Z_0,\qquad |E\cap Z_0|=9,\qquad
           |D_-|=9,\qquad D_-\le Z_0.                         \tag{6}
$$
For the last inclusion use $[E Z_0,t]\le Z_0$.

Consider the subgroup $R$ generated by all the $Q_{x'}$
of §3. Each preserves $U$ by (6) and acts on it by
$$
                   e\longmapsto e+f(e),\qquad d\longmapsto d
                 \quad(e\in E,\ d\in D_-)
$$
in additive notation, with $f:E\to D_-$ linear.
For $Q$ itself, the commutator is in $Z_0$ and, pairing
a lift of the $t$-fixed line in (5) with a lift of either
other weight, is inverted by $t$. This gives the claimed
form. The action has kernel $C_Q(E)=U$, so gives **all**
maps vanishing on the plane $E\cap Z_0$, since both
groups have order nine. The conjugate annihilator lines
of that plane span $E^*$ by irreducibility in §3.
The induced group of $R$ on $U$ is therefore all of
$\operatorname{Hom}(E,D_-)$ of dimension six.
Its kernel is $U$ by (4), since $t$ acts nontrivially
on $D_-$. Maps vanishing on $x$ alone give
$$
                          |C_R(x)|=3^{5+4}=3^9 ,
$$
contrary to (3). This disposes of the nonabelian case.

## 5. Normalizer of the elementary seven-space

Now $Q$ is elementary abelian and $E\le Q$, so $Q\le U$.
The group $U$ is abelian by (4) and therefore centralizes
$Q$. The action of $Y$ on $Q$ is faithful since $V$ acts
nontrivially and no nonidentity normal subgroup in either
case of (2) misses $V$. It follows that $U=Q$, and that
$C_G(Q)=Q$ by (4). In particular
$$
        M=N_G(Q)/Q\ \le\mathrm{GL}_7(3),\qquad
        C_M(t)=N_H(Q)/E=N_H(E)/E.                             \tag{7}
$$
Centralizers lift by parity and $E=C_Q(t)$, $Q=O(C_G(E))$.
In this quotient $t$ denotes its own image. The fixed
space $C_Q(t)=E$ has no nonzero vector fixed by $C_M(t)$.

We record the precise double cover in (7). The signed
permutations of §3 act faithfully as $S_4$ on the four
lines represented by vectors with entries $\pm1$. A
diagonal change of two signs gives a double transposition
there, and on the original nine letters it changes two
triple orientations by a transposition in each, with
lifts squaring to $t$. An interchange of two coordinates
with sign change on the third induces a transposition
on the four lines and is represented on nine letters by
four disjoint flips with involution lifts. Thus lifts
of the three adjacent transpositions of $S_4$ are
involutions. Multiplying the two end lifts independently
by $t$ ensures each adjacent product has order three.
The two end lifts have commutator $t$. These relations
specify a group of order at most $48$ by the elementary
symmetric-group relations modulo $t$. For the order
bound one may move the last adjacent generator, with
a string of its decreasing predecessors, to the right
as a coset representative, giving successively at most
$2,3,4$ cosets. They hold also in $\mathrm{GL}_2(3)$
acting on the four projective points, after the same
choice of signs. Indeed an involution with two fixed
lines has eigenvalues $1,-1$ up to scalar, and one
with none lifts with square $-1$. Both groups have
order $48$, and hence $C_M(t)=\mathrm{GL}_2(3)$.

Its Sylow group $S$ at two is semidihedral of order
sixteen, by the action of $\mathbf F_9^\times$ and
cubing on the two-dimensional space over $\mathbf F_3$.
Its center is $\langle t\rangle$, so $S$ is Sylow in $M$
by normalizer growth. The noncentral involutions in
$\mathrm{GL}_2(3)$ are conjugate by their eigenlines,
and $t$ is conjugate to one of them in $M$ by the
rotation inside $Y$. Thus all involutions in $M$ are
conjugate. Its odd core is trivial, since its fixed
subgroup at $t$ would be normal and odd in
$\mathrm{GL}_2(3)$, hence trivial. All involutions would
then invert it, impossible for a four unless the core
is trivial. A nontrivial normal $2$-group would contain
all involutions and hence $\mathrm{GL}_2(3)$, which
is generated by its involutions. For example elementary
row additions are products of two reflections, and the
reflections also supply determinant $-1$.

Thus a minimal normal subgroup $M_0$ of $M$ is nonabelian
simple by the rank-two argument of §2. It contains all
involutions, hence $C_M(t)$ and $S$. By the semidihedral
fusion theorem [IV.1, f01:fusion](../../FinalRank/01-fusion.tex)
its involutions are conjugate internally. Therefore
$M=M_0 C_M(t)=M_0$. Its centralizer of order $48$ has no normal subgroup
of odd order besides $1$. In
[IV.1, f01:quotient](../../FinalRank/01-fusion.tex) the order
is $2q(q^2-1)|\Gamma|$, with $q\ge3$ odd. Hence $q=3$
and $|\Gamma|=1$. By [IV.10, f10:three](../../FinalRank/10-three.tex)
this leaves exactly
$\mathrm{PSL}_3(3)$ or the eleven-point group of order
$7920$ there.

## 6. The three-dimensional possibility

In §3 let $P$ be the Sylow $3$-subgroup of $P_a$.
It is characteristic since $P_a$ has class at most two.
We have $P\cap Q=\langle a\rangle D_-$ using (4) and
$P_a\cap C_H(a)=\langle a\rangle$. The containment
$P\ge\langle a\rangle D_-$ is strict. Otherwise $E$
centralizes $P$. All its conjugates under $C_H(a)$
would also centralize $P$. They generate a group
containing $t$ since the cycles on the six remaining
letters generate their alternating group and double
transpositions have lifts squaring to $t$. This contradicts
the nontrivial inversion of $D_-$.

In the $3$-group $P E$ the subgroup $Q=E D_-$ is
therefore proper, so $N_P(Q)$ has nontrivial image
$W$ in $M$ by normalizer growth. This image centralizes
$a$ on $Q$ and is normalized by the cyclic order-eight
stabilizer $T$ of $a$ in $C_M(t)$. In fact the stabilizer
downstairs in the signed group is cyclic of order four,
acting by quarter turns on the other two coordinates,
and its involution lifts with square $t$.
All representatives in $N_H(E)$ of the stabilizer
centralize the actual $a$, so preserve $P$.

Suppose $M=\mathrm{PSL}_3(3)=\mathrm{SL}_3(3)$. Its group
$T$ acts irreducibly on a plane and fixes a line setwise.
Indeed the generator has an eigenvalue of order eight,
of degree two, with the remaining degree one. On that
plane $t$ acts as $-1$ and on the line as $1$. A
nontrivial $3$-group on this natural space has a nonzero
proper fixed space, by orbit counting and faithfulness.
For $W$ its fixed space is $T$-invariant and hence one
of the line and the plane. Both admit only scalar or
irreducible actions of $T$. The induced $W$-action also
on the quotient by its fixed space is trivial, since
that quotient is irreducible under $T$ and a $3$-group
has nonzero fixed vectors there. Consequently $W$ lies
in the additive group of maps from the quotient to
the fixed space. This two-dimensional space is
irreducible under $T$, being the plane or its dual
with a scalar twist. Thus $W$ is the entire group of
such maps. In particular all of $C_M(t)$ normalizes $W$.

But then $W$ centralizes every image of $a$ under
$C_M(t)$, and these span $E$. The pointwise stabilizer
of $E$ in $M$ is just $\langle t\rangle$, by (4) and
$Q=U$. This contradiction excludes the matrix group.

## 7. Two groups of order eleven with a common normalizing subgroup

Suppose $|M|=7920$. For a subgroup $R$ of order eleven,
[IV.10, equation f10:eleven and its sequel](../../FinalRank/10-three.tex)
gives $|C_M(R)|=11$, $|N_M(R)|=55$ and $144$ such
subgroups. Choose $A$ of order five normalizing $R$.
By the same chapter its centralizer in $M$ has order five. Its normalizer
has order twenty by Sylow counting, since of
$1584,792,396$ only $396$ is $1\bmod5$. Let $g$
induce an automorphism of order four on $A$.

We have
$$
                        \langle RA,R^g A\rangle=M.             \tag{8}
$$
Indeed $R,R^g,R^{g^2}$ are distinct since $N_M(R)$
has odd order. In the generated subgroup $K$ the
number of eleven-groups divides $144$ and is $1\bmod11$,
so is $12$ or $144$, the count one being excluded.
Here $N_K(R)=RA$ has order $55$. The count $144$ gives
(8). With count twelve, $|K|=660$ and $|N_K(A)|=10$,
since of $132,66,33$ only $66$ is $1\bmod5$.
The twelve normalizers of order $55$ each contain
eleven groups of order five. Hence each five-group
normalizes exactly $12\cdot11/66=2$ eleven-groups.
But $N_K(A)$ contains a member of $Ag^2$, forcing
$R^{g^2}$ into $K$ in addition to $R,R^g$. This is
a contradiction.

Finally a nontrivial element of order eleven on the
seven-space $Q$ over $\mathbf F_3$ fixes a plane, since
the order of $3\bmod11$ is five. Likewise a nontrivial
element of order five fixes a three-space, since the
order of $3\bmod5$ is four. Both statements follow by
factoring the corresponding roots into Frobenius orbits
as in [I.3](../../OddOrder/03-characters.tex).
The normalizing $A$ acts trivially on each of the
planes fixed by $R,R^g$, since $\mathrm{GL}_2(3)$ has
order prime to five. Two planes in the three-space
fixed by $A$ have nonzero intersection. By (8) this
gives a nonzero vector of $Q$ fixed by $M$, contrary
to (7). This proves D9.

## 8. Scope and numerical checks

All sections are obtained inside the given finite
group, and the only classification calls are at
Sylow four or the semidihedral group of order sixteen.
The linear groups used outside these calls act on
spaces of dimension at most seven, or on the six
parameters of the action in §4. The common fixed
groups in (1)–(4) concern full odd cores of the
specified centralizers. No fusion of distinct
three-cycle types is assumed and no order bound
for the ambient simple group is used. In particular
the power-of-three contradiction in §4 uses the
$3$-part of a single-element centralizer, never a
postulated Sylow order of $G$.
