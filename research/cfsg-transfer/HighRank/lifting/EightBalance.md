# Lifting the rank-one factor at an elementary Sylow eight

## 1. Result and notation

Let $G$ be finite nonabelian simple with elementary abelian
Sylow 2-subgroup $E$ of order eight. For $i\in E^\#$ put
$$
     H_i=C_G(i),\qquad U_i=O(H_i),\qquad X_i=H_i/U_i,
              \qquad \pi_i:H_i\longrightarrow X_i .
$$
Here $O$ always means the odd core. Suppose for one $t\in E^\#$
we have
$$
       X_t=\langle\bar t\rangle\times(S_t\rtimes\Gamma),
       \qquad S_t=\operatorname{PSL}_2(q),\qquad
       q\ge5,\quad q\equiv3,5\bmod8,                         \tag{1}
$$
where $q$ is an odd prime power and $\Gamma$ is an odd
subgroup of the field group, possibly trivial. Then
$$
                                U_t=1.                       \tag{2}
$$
We use Parts I–III, the odd-span theorem through
[EightBalanced, corrected](../outer/EightBalancedCorrected.md), and
[QuadraticAction](QuadraticAction.md). In particular we use
no hypothesis on the classification of proper simple
sections beyond the result of III on a Sylow four-group.

Assume a counterexample of least order. Write $\mathcal N$
for the action of $N_G(E)$ on $E$. By the argument of
[RankOneEight §4](RankOneEight.md), independent of any fixed
subgroup hypothesis,
$$
             |\mathcal N|=21,\qquad
             \mathcal N\text{ transitive on }E^\# .          \tag{3}
$$
Indeed the odd action has order dividing 21. The stabilizer
at $t$ contains an element of order three rotating a Sylow
four-group in $S_t$ and lifted through $U_t$. The central
involution $t$ of the Sylow subgroup moves in $E$ by the
isolated involution theorem and abelian Sylow fusion.
This proves (3), so (1) holds at every $i$. We call the
four-subgroups of $E$ planes. The subgroup of order seven
acts regularly on the planes as well as on the points
$E^\#$, since it stabilizes no proper nonzero subspace.
The stabilizer of a plane $F$ in $\mathcal N$ thus has
order three. It rotates $F^\#$ and fixes a unique point
$v$ outside it. In fact the fixed and nonfixed summands
of its action have dimensions one and two over the
binary field. Similarly the three planes through each
point are cyclically permuted by the point stabilizer.

We record the Sylow convention used below. In an odd
group with an action of $E$, any invariant subgroup of
prime-power order extends to an invariant Sylow subgroup
for that prime. For a maximal such subgroup the normalizer
condition and the odd number of Sylow subgroups in the
normalizer give the assertion. Two invariant Sylow
subgroups are conjugate in the fixed group since the set
of conjugators has odd cardinality. These arguments apply
to every subgroup of $E$. In particular fixed groups in
an invariant Sylow subgroup are Sylow in the corresponding
fixed groups, by extension and conjugacy. The same
odd-fiber argument lifts fixed representatives through
normal odd kernels whenever the action is by a 2-group.

## 2. An odd subgroup on a plane

Put $\epsilon=1$ or $-1$ according as $q\equiv1$ or
$-1\bmod4$, and $m=(q-\epsilon)/4$, which is odd. For
each $i$, the projection of $E$ to $S_i$ is a Sylow
four $V_i$. The kernel of this projection on $E$ is
$\langle i\rangle$. Use coordinates in which the field
subgroup fixes $V_i$ pointwise. For this, the field
degree is odd by the residue of $q$ modulo eight, so a
Sylow four over the prime field is still Sylow over the
full field. Conjugate it to the given four and use the
conjugated field subgroup in (1).

For $F=\langle i,j\rangle$ the map $\pi_i$ on $C_G(F)$
is onto $C_{X_i}(\bar j)$ by conjugacy of involution lifts
through the odd kernel. The linear part of this last
centralizer in $S_i$ is a dihedral torus normalizer of
order $4m$ by [III, Chapter 8](../../RankTwo/08-four-recognition.tex).
Its odd torus $T_{i,F}$ has order $m$. The nonidentity
member in the image of $F$ is the unique involution in
the same cyclic torus. The other two involutions of
$V_i$ invert that torus. Consequently
$$
    C_G(F)=A_F E,\qquad A_F=O(C_G(F)),\qquad
    \pi_i(A_F)=T_{i,F}\rtimes\Gamma .                       \tag{4}
$$
Indeed the indicated odd subgroup is normal since $E$
normalizes the torus and centralizes the chosen field
group, and the remaining index is eight.

We shall use the following restriction on any $E$-invariant
odd subgroup $Y$ of $H_i$. If
$$
                         \pi_i(Y)\cap S_i\ne1,
$$
then this intersection is contained in exactly one of the
three $T_{i,F}$, $F\ni i$. To check this, take a minimal
nontrivial $V_i$-invariant normal subgroup of the intersection.
It is elementary abelian by Part I. In defining characteristic
there would be a unique common fixed point on the projective
line, impossible since its stabilizer has cyclic Sylow
2-subgroups. Otherwise all nonidentity elements in the
elementary subgroup have one common eigenline pair. The odd
intersection fixes both lines, and $V_i$ preserves the pair.
Its kernel on the pair has order two since the pointwise
stabilizer is cyclic. That involution determines the torus
and $F$. In particular a three-cycle on $V_i^\#$ normalizing
$\pi_i(Y)$ forces $\pi_i(Y)\cap S_i=1$. This reasoning
uses the actual linear intersection, so the order of the
field group is unrestricted.

By [EightBalanced, corrected](../outer/EightBalancedCorrected.md), for some
distinct $i,j\in E^\#$ the group $C_{U_i}(j)$ has nontrivial
image in $X_j$. This image is odd normal in
$C_{X_j}(\bar i)$, so it contains a nonidentity element
of $T_{j,F}$, $F=\langle i,j\rangle$. For if it contains
an element inducing a nontrivial field change, commutation
with the odd torus gives such an element. To check
noncentrality, write $q=s^e$ where the field projection of
the element generates the field group over $s$, $e\ge3$
odd. A power has field action of exponent $s$ and acts
on the ratios of the two eigenvalues by $s$ or $-s$,
allowing interchange of the two lines. Triviality on the
odd torus would give $m\mid s\pm1$, whereas
$(s^3-1)/4>s+1$ for $s\ge3$. If the field projection
is trivial the assertion follows directly from (4).
In particular the case $m=1$ has already been removed.

Fix an odd prime $p$ dividing the order of this linear
intersection. Then
$$
            p\mid |\pi_j(C_{U_i}(j))\cap S_j|
            \qquad(i,j\in E^\#,\ i\ne j).                   \tag{5}
$$
Here is the symmetry needed for this assertion. On a fixed
plane, $C_{U_i}(j)=U_i\cap A_F$ depends only on $i,F$.
For a Sylow $p$-subgroup $P$ of $A_F$ invariant under $E$,
put $v\in E-F$. Set $P^*=[P,v]$. Then
$$
                      \pi_i(P^*)=(T_{i,F})_p
                       \qquad(i\in F^\#).                    \tag{6}
$$
The commutator lies in the torus, since the field quotient
is abelian. It contains the full $p$-part by inversion and
the Sylow property. The same argument for $P\cap U_i$
shows that the $p$-part of the intersection in (5) is the
image under $\pi_j$ of $[P\cap U_i,v]$. Also
$$
                    P^*\cap U_i=\ker(\pi_i|_{P^*}).
$$
These three kernels have equal index by (6), and a
three-cycle on the plane permutes them after arranging
preservation of $P$ by conjugacy in $C_{A_F}(E)$.
The initial failure therefore makes all three kernels
distinct. For the converse implication on each ordered
pair, if $P^*\cap U_i$ has nontrivial image in the
$j$-torus then so does $C_{U_i}(j)$. This proves (5)
by plane transitivity. The kernels also show that
$$
                         [P,v]\ \text{is noncyclic},         \tag{7}
$$
since a cyclic group has just one subgroup of each index.

## 3. A proper subgroup with full fusion

We show that no proper subgroup $M$ containing $E P$ has
$N_M(E)$ inducing all of $\mathcal N$. Here and below
$P$ is as in §2 on one fixed plane $F$.

We give first two details about sections with elementary
abelian Sylow 2-subgroups. Let $L$ have $O(L)=1$ and
such a Sylow subgroup $B$ of order four or eight. If a
subgroup of automorphisms of $L$ preserving $B$ acts
transitively on $B^\#$, then either $B$ is normal or
$L$ has a simple normal subgroup $J$ containing $B$ with
$C_L(J)=1$. Indeed a nontrivial normal 2-subgroup must
give $B=O_2(L)$. Otherwise a minimal normal subgroup is
a direct product of nonabelian simple groups, since odd
groups are soluble. Only one such factor is possible
even among all minimal normal subgroups, as each needs
a four by [II, Chapter 1](../../Embedding/01-reduction.tex).
Thus the simple subgroup is characteristic, its Sylow
intersection with $B$ is all of $B$ by transitivity,
and its centralizer must be trivial. If $B$ is normal
then $C_L(B)=B$, since $C_L(B)$ has a central Sylow
subgroup and its normal odd complement would be
characteristic there.

Next let $W\le X_i$ contain $\pi_i(E)$, let its normalizer
of this eight rotate the three points of $V_i$, and let
$W\cap S_i$ contain a nonidentity odd member of $T_{i,F}$.
Writing $L=W\cap S_i$, we have $O(L)=1$ by the restriction
in §2 and the rotation. The Sylow four $V_i$ cannot be
normal in $L$. If it were, the odd element centralizing
one of its members would centralize the four since the
point stabilizer in the automorphism group of the four
has order two. This contradicts $C_L(V_i)=V_i$.
Thus $L$ has the characteristic simple subgroup $J$
just obtained. It is normal in $W$. By the Sylow four
theorem of III.8,
$$
                 J\cong\operatorname{PSL}_2(a),\qquad
                 a\ge5,\qquad a\equiv3,5\bmod8.
$$
Now $W$ is a direct product of $\langle\bar i\rangle$
and its intersection with $S_i\rtimes\Gamma$. In that
second factor the kernel of the action on $J$ is odd,
since $J$ contains its Sylow four and is centerless.
The kernel is exactly the odd core as every normal odd
subgroup centralizes $J$. The image in $\operatorname{Aut}(J)$
contains the inner group with odd index. The automorphism
description of III.8 therefore makes the image the full
product of the inner group by some odd subgroup of the
field group. The diagonal quotient has order two.
Consequently $W/O(W)$ has form (1), with the given marked
involution and possibly changed parameter.

Return to $M$ and put $X=M/O(M)$. For every $i\in F^\#$,
$W=\pi_i(C_M(i))$ satisfies the conditions just used,
by the point stabilizer in (3) and (6). Also
$$
              \pi_i(C_{O(M)}(i))\cap S_i=1                  \tag{8}
$$
by the same rotation and §2. The Sylow eight of $X$
cannot be normal. Otherwise its centralizer in $X$ would
be itself, so every odd subgroup normalized by it would
be trivial there, since normalizing each other forces
commutation. This contradicts (6) and (8). Thus $X$
has a nonabelian simple normal subgroup $J_0$ containing
the eight, with $X/J_0$ odd.

Fix $i\in F^\#$. The quotient of $C_X(i)$ by its odd
core is precisely $W/O(W)$, by the common source $C_M(i)$
mapping onto both groups with odd kernels. Moreover
$C_{J_0}(i)\triangleleft C_X(i)$ contains the Sylow
eight and has odd index. Its quotient by its odd core
therefore again has form (1), since the perfect simple
factor maps trivially into a soluble quotient. Here the
odd core of a normal subgroup is its intersection with
the ambient odd core.

Finally $U_i\cap M$ maps into $O(C_X(i))$ by normality.
By (5)–(7) some member of $[P\cap U_i,v]$ has nontrivial
linear image at another point of $F$, so survives in $X$
by (8) there. Its image belongs to $J_0$ because it is a
product of commutators with $v\in J_0$ in the quotient.
Hence $O(C_{J_0}(i))\ne1$. The smaller simple group
$J_0$ contradicts minimality. This proves the assertion
about $M$.

## 4. What a Sylow subgroup would force

Let $B$ be an $E$-invariant $p$-subgroup of $G$. For each
$i\in E^\#$ mark a plane through $i$ if
$\pi_i(C_B(i))\cap S_i\ne1$, using the unique torus
in §2. If the mark is $L$, it is witnessed by an element
of $C_B(L)$ with nonidentity linear image. Indeed $L$
centralizes the linear intersection, so lift a nonidentity
member using an odd fiber. Conversely any such witness
forces that mark. The markings transport under $N_G(E)$
because the simple factor of $X_i$ is characteristic and
the relevant involution in the torus determines the plane.
Enlarging $B$ to a bigger invariant $p$-subgroup preserves
every mark already present.

Choose $h\in F^\#$. In the odd subgroup $U_h P$ take an
$E$-invariant Sylow $p$-subgroup through $P$, and extend it
to a maximal $E$-invariant $p$-subgroup $Q$ of $G$. On
$F^\#$ all three marks are $F$ by (6). At every point
$u\in E-F$ the mark is $\langle h,u\rangle$. Indeed
$Q\cap U_h$ is Sylow in $U_h$, so its fixed group at
$u$ is Sylow in $C_{U_h}(u)$. By (5) this supplies the
required witness, since images of Sylow subgroups are
Sylow and meet a normal subgroup in Sylow subgroups.

Thus $F$ is the unique plane marked by all three of its
points. The marks outside $F$ identify $h$ as well. The
action of $N_{N_G(Q)}(E)$ on $E$ is trivial by (3).
Hence $N_G(Q)$ has a normal odd complement by central
Sylow transfer. The subgroup $Q$ is Sylow there by
invariant extension in the odd complement, and is Sylow
in $G$ by the normalizer condition in $p$-groups.

Every $E$-invariant Sylow $p$-subgroup of $G$ containing
$P$ therefore has the marks just found, for some $h\in F^\#$.
In fact all invariant Sylow subgroups are conjugate under
$N_G(E)$ by first conjugating them in $G$ and then matching
the eights in the normalizer of the target Sylow subgroup.
The inclusion of $P$ forces the distinguished plane to be $F$.

Now choose $N$ among the proper subgroups containing $EP$
such that $N_N(E)$ induces the order-three stabilizer of $F$,
maximizing $|N|_p$, breaking a tie in favor of $N_G(P)$.
Such a subgroup exists. Take $N_G(P)$
and adjust a representative rotating $F$ by invariant
Sylow conjugacy in $A_F$ as in §2. It is proper by simplicity
and cannot induce the full action by §3. Furthermore $P<Q$
since $P$ centralizes all of $F$ and cannot witness the
outside marks of $Q$. Indeed a witness fixed by the whole
of $E$ would have trivial linear image there. Thus
$N_Q(P)>P$ is an invariant $p$-subgroup of $N_G(P)$.
In particular $|N|_p\ge p|P|$.

Let $v$ henceforth
denote the fixed point of the plane stabilizer outside $F$.
In $N$ the point $v$ is isolated by fusion control on the
abelian Sylow subgroup. Indeed a commuting conjugate can be
put into $E$ using $C_N(v)$ and cannot differ from $v$.
Thus
$$
          v\text{ is central in }X=N/O(N),\qquad
          N=O(N)C_N(v)                                     \tag{9}
$$
by III.1. It follows that $[P,v]\le O(N)$.

We need a further conclusion about **any** proper subgroup
$M\ge EP$ inducing the rotation on $F$ in $N_M(E)$.
It too satisfies (9), with the same $v$, by §3. Such
an $M$ cannot contain an $E$-invariant Sylow $p$-subgroup
$Y$ of $G$, even if $P\le Y$ is not assumed.

Indeed $Y\cap O(M)$ is invariant Sylow in $O(M)$. Its
$F$-fixed group is Sylow in $C_{O(M)}(F)$, which contains
$[P,v]$. Thus (6) forces the three marks of $F$ on $Y$.
By the global Sylow description above there is a single
$h\in F^\#$ giving all the outside marks. Take $u\in E-F$
different from $v,hv$. The plane $L=\langle h,u\rangle$
avoids $v$. Its witness at $u$ in $C_Y(L)$ gives a witness
in $C_{Y\cap O(M)}(L)$ by commutation with $v$. In fact
the nontrivial linear image is inverted, so the commutator
still has nontrivial image at $u$, and (9) puts it in the
odd core. The three-cycle in $N_M(E)$ carries this witness
to one in $C_{O(M)}(L')$ at $u'$ with the plane through
$u'$ and $h'\ne h$. Fixed-group Sylow conjugacy, or just
the Sylow property in $C_{O(M)}(L')$, forces this same
mark on $Y$ at $u'$, a contradiction.

In this last application the relevant witness subgroup
is the preimage in $C_{O(M)}(L')$ of its linear intersection
at $u'$. It is normal there, so the presence of a nonidentity
$p$-element in the intersection is detected by every Sylow
$p$-subgroup.

## 5. An odd kernel in the maximal choice

In $X$, the image of $E$ still written $E$ is Sylow,
and $O(X)=1$. The central involution $v$ splits off.
Use transfer from $X$ into $E$, followed by the linear
map onto $E/F$ with kernel $F$. On $v$ this is nontrivial
since $v$ is central and the index is odd. Since $F$
is generated by commutators with the three-cycle, transfer
to the abelian target kills it. Thus
$$
                   X=\langle v\rangle\times X_0,
                   \qquad F\in\operatorname{Syl}_2(X_0).
                                                               \tag{10}
$$
The action on $F$ includes the three-cycle, also in $X_0$
since $v$ is central. Apply the four-group observation
of §3. Either $F$ is normal with $C_{X_0}(F)=F$, or
$$
     S\ \le X_0\le S\rtimes\Delta,\qquad
     S=\operatorname{PSL}_2(a),\quad a\ge5,\quad
     a\equiv3,5\bmod8,                                      \tag{11}
$$
with $\Delta$ odd field automorphisms. In (11) we use
III.8 on the unique simple normal subgroup and its
automorphisms as in §3. We choose coordinates fixing
$F$ pointwise under $\Delta$ as in §2.

Put
$$
 K=O_{p'}(O(N)),\quad \widetilde N=N/K,\quad
 O_0=O(N)/K,\quad D=O_p(\widetilde N),\quad
 R=C_{\widetilde N}(D).
$$
The kernel $K$ has odd order prime to $p$. We distinguish
the two quotients by retaining tildes for images in
$\widetilde N$ and using $X$ for the quotient by all of
$O(N)$. The group $O_0$ has no nontrivial normal
$p'$-subgroup by inverse images. Hence $D=O_p(O_0)$ is
its Fitting subgroup by solubility, so $R\cap O_0=Z(D)$.
In particular
$$
                            [R,O_0]\le Z(D).
$$
Every involution of $R$ therefore centralizes $O_0$.
Indeed it fixes every displacement it induces there,
and each displacement has odd order.

We claim $R\le D$. Otherwise $R$ is even, since $O_0$
is the odd core. Its intersection with the image of $E$
is nontrivial by normality, and is invariant under the
three-cycle. It cannot contain $\tilde v$, which acts
nontrivially on $O_0$ by (7) and (9). Here and below, if
an involution $s$ has $[P,s]\le O(N)$ and centralizes
that commutator group then it centralizes $P$, by the
same displacement argument. Since $K$ is $p'$ this
applies also after projection. Hence $\tilde F\le R$
and $\tilde F$ centralizes $O_0$.

If (11) holds, the normal closure of $\tilde F$ in
$\widetilde N$ centralizes $O_0$ and maps onto $S$ in
$X$, since $F$ is a Sylow four of this simple group.
Inside $S$ there is a rotation of $F$ normalizing $E$
in $X$. Lift it in this normal closure $J$. For a lift
$c$ the groups $\tilde E,\tilde E^c$ are both Sylow in
$$
       \tilde E O_0\cap\tilde E J=\tilde E (O_0\cap J).
$$
Indeed $\tilde E\cap J O_0=\tilde F\le J$ by projection
in (10)–(11), which gives the displayed intersection.
Correct by an element of $O_0\cap J$ to normalize
$\tilde E$. This still centralizes $O_0$. Lift once more
through $K$, correcting by $K$ to normalize $E$. The
resulting element $g\in N_N(E)$ rotates $F$ and centralizes
the image of $[P,v]$ in $O_0$.

We spell out the final correction because mere stabilization
of the projected odd subgroup would not suffice. The two
groups $[P,v]$ and $[P,v]^g$ are $E$-invariant Sylow
$p$-subgroups in the odd group $K[P,v]$. There is a
conjugator in $C_K(E)$. Indeed the set of conjugators in
$K$ is nonempty by Sylow conjugacy and has odd order.
Adjust $g$ by this element. It now centralizes $[P,v]$
pointwise, since $K$ meets that group trivially. Yet it
rotates the three distinct kernels in (6)–(7). This is
impossible.

In the other case of (10), $F$ is normal in $X_0$ and
$X_0/F$ has order three. Every $E$-invariant $p$-subgroup
of $N$ maps trivially to $X$, since $E$ is normal
self-centralizing there. In particular $P\le O(N)$.
Since $\tilde F$ centralizes $O_0$, each $E$-invariant
$p$-subgroup of $O(N)$ is centralized by $F$ using the
coprime kernel $K$. There is an invariant Sylow subgroup
there through $P$, and it must equal $P$, already Sylow
in $C_G(F)$. Consequently
$$
                p|P|\le |N|_p=|P|\, |X|_p\le3|P|.
$$
This forces equality and $p=3$. Our tie convention now
gives $N=N_G(P)$, impossible because $N_Q(P)$ is an
$E$-invariant $p$-subgroup strictly larger than $P$.
The proof of $R\le D$ is complete.

## 6. Normalizer growth

Take an arbitrary Sylow $p$-subgroup $Y$ of $N$ containing
$P$. It need not be chosen invariant under $E$. The
quotient $\widetilde N$ has elementary abelian Sylow
2-subgroups. It is soluble in the first case of (10),
and in (11) its quotient by the soluble radical is the
displayed group $X_0$. By §5 and [QuadraticAction (2)](QuadraticAction.md)
we have
$$
                      K d(Y)\triangleleft N.                 \tag{12}
$$
Indeed $Y$ maps isomorphically to a Sylow subgroup there.

We can arrange that $T=d(Y)$ is normalized by $E$ while
keeping $P\le Y$. Among the Sylow $p$-subgroups of
$K d(Y)$ take those normalized by $P$. The set is nonempty
because it contains $d(Y)$. Two such subgroups are conjugate
under $C_K(P)$, since the nonempty set of conjugators
in $K$ has cardinality prime to $p$ and is $P$-invariant.
Thus the set of subgroups has odd cardinality. It is
$E$-stable by (12) and normalization of $P$, so $E$
fixes a member. Conjugate $Y$ by the same element of
$C_K(P)$ used to attain that member. Further, a rotation
of $F$ in $N_N(E)$ sends $T$ to another invariant Sylow
subgroup of $KT$. The two are conjugate by an element
of $C_K(E)$ by the odd conjugator argument of §5.

Hence $M=N_G(T)$ contains $EP$ and induces the rotation
of $F$ in its normalizer of $E$. It is proper since
$1\ne Z(Y)\le T$ and $G$ is simple. By §3 the full
action is impossible, so $M$ is another candidate in
the maximal choice. But $N_G(Y)\le M$ since $T$ is
characteristic in $Y$. If $Y$ is not Sylow in $G$, the
normalizer condition gives $|M|_p>|Y|$, impossible.
If $Y$ is Sylow in $G$, then $N_G(Y)$ contains a Sylow
eight of $G$ by conjugating from $Q$ in §4. Conjugate
that eight to $E$ inside $M$ to obtain an $E$-invariant
Sylow $p$-subgroup of $G$ in $M$. This too is impossible
by the last argument of §4. This proves (2).

## 7. Removing the local shape hypothesis

In fact, if $G$ is finite nonabelian simple with elementary
Sylow eight and $H_t$ is nonsoluble for an involution $t$,
then (1) holds automatically and (2) applies. To see this,
$O(X_t)=1$ and the central $\bar t$ splits off by transfer
into the elementary Sylow eight followed by any projection
nontrivial on $\bar t$. The other direct factor $L$ is
nonsoluble with $O(L)=1$ and a Sylow four-group. We have
$O_2(L)=1$, since otherwise the quotient by this normal
2-subgroup has 2-part at most two and is soluble by transfer
and Part I. A minimal normal subgroup of $L$ is therefore
nonabelian simple by the two-rank argument of §3. It
contains a Sylow four and has trivial centralizer in $L$,
since the centralizer is normal and cannot have an even
part by the bound on $|L|_2$. The Sylow four theorem
and automorphism calculation in III.8 now give (1).

Thus in this Sylow type every component in an odd-core
quotient of an involution centralizer is an actual component.
The soluble-centralizer alternative has no such components.
There is no assertion here identifying the ambient simple
group from these centralizers.

## 8. Dependencies and bounds

The lifting conclusion in (2) is simultaneous with the
removal of the whole odd core. The bound on the Sylow
2-subgroup in §7 is essential to the argument. The
balanced alternative uses [EightBalanced, corrected](../outer/EightBalancedCorrected.md)
including its argument at $q=5$. The unbalanced argument
uses the isolated involution and Sylow four theorems of
III.1 and III.8, with no list of simple groups of
elementary Sylow order eight. The field primes in (1)
and (11) need not agree, and the argument never requires
a Sylow subgroup of (11) invariant under its four.

The minimal-order argument in §3 is induction through the
simple sections of the given group, represented by pairs
of subgroups of its table. Simple sections of sections
have the same form by inverse images. All parameters in
(1) are at most the table order by the projective group
order. The induction assertion thus quantifies only over
bounded tables, field maps and isomorphisms, as in III.8.
The other choices are subgroup maxima, Sylow conjugators
and least prime divisors of finite orders. Their searches
use the bounds of I.1–3. The extra arithmetic for quadratic
action is given at the end of QuadraticAction. These are
paper arguments in the $I\Sigma_1$ interpretation of I.1.
