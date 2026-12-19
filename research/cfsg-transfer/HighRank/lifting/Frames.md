# Odd cores along alternating involutions

## 1. Scope and the four on the letters

Write $H_a=C_G(a)$, $O_a=O(H_a)$ and $X_a=H_a/O_a$, with
$O$ the odd core. Let $G$ be finite nonabelian simple and suppose
$$
       X_t=\langle\bar t\rangle\times T,\qquad
                  A_m\le T\le S_m.                            \tag{1}
$$
Assume integers $n,r$ with
$$
        m=2n+r,\qquad 4\mid n,\qquad n>r\ge16.                \tag{2}
$$
In applications one can take $n=4\lfloor m/12\rfloor+4$ for
large $m$. We use the following specific size hypothesis.

**(L)** If $v$ is an involution with pure permutation image
consisting of $n$ transpositions in (1), and $S$ is a simple
quotient by the center of a component of $X_v$, then either
$S$ is alternating or neither $A_n$ nor $A_r$ is a section of
$\operatorname{Aut}(S)$.

We will prove there is an odd subgroup $W$ with the following
properties for **every** such $v$.
$$
 \begin{split}
     W&=\langle O_t,O_{tv},O_v\rangle,\\
     C_W(t)&=O_t,\qquad C_W(tv)=O_{tv},\\
     H_t,\ H_{tv}&\le N_G(W).
 \end{split}                                                 \tag{3}
$$
Moreover $t$ is conjugate to $tv$ in $N_G(W)$, and likewise
to **every** involution of $H_t$ with image in $\bar t A_m$.
The odd cores can be arbitrary solvable groups. The argument
uses only the quotient (1).

Use a four $V=\langle v,u\rangle$ acting on the $m$ letters
as follows.

* On each of $n/2-2$ four-sets the action is regular.
* Each of the three homomorphisms onto a transposition group
  occurs on exactly two pair orbits.
* The remaining $r-4$ letters are fixed.

Each nonidentity element has $n$ transpositions. Take no
$\bar t$ coordinate. Lift $\langle\bar t\rangle\times V$ to
an elementary eight $E=\langle t\rangle\times V$ through the
odd kernel in (1). The same letters denote the chosen lifts.
We call this particular four a frame. In the permutation on
the $n$ pairs of $v$, the element $u$ has $n/2-2$
transpositions and fixes four pairs, flipping two of them.
On the spare $r$ letters of $v$ it is a double transposition.
Thus the pair permutation, the sum of its internal flips, and
the spare permutation have even parity separately. These
properties are symmetric in the three nonidentity elements.

## 2. The simultaneous conjugations

For each $v\in V^\#$ there is a conjugation fixing $V$
pointwise and sending $t$ to $tv$. We check this even in the
outer case where a translation on the full product of regular
fours has not been assumed.

By [Fusion, Theorem CF](../standard/Fusion.md) and
[SplitFusion, Theorem SF and (4),(7)](../standard/SplitFusion.md)
there is a conjugation sending $t$ to $tv$ and centralizing
$v$. Indeed each even permutation involution lies in a product
of regular fours and also in a space of even pair flips.
Choose the elementary lift for the applicable translation
through the given $v$, by Sylow conjugacy in the preimage.
The conjugating element normalizes
$$
       F=C_G(t,v)=C_G(tv,v).
$$
Its odd-core quotient identifies at $t$ with
$$
       \bar F=\langle t\rangle\times
              ((2^n:S_n)\times S_r)_{\rm adm}.               \tag{4}
$$
Here $2^n$ denotes the binary permutation module on the $n$
pairs, the colon denotes the split action and the constraint
in the inner case is that total flip sign equals spare sign.
There is no constraint in the outer case. The centralizer
maps onto this group by adjustment through the odd kernel.
The displayed group has trivial odd core, by projection to
$S_n,S_r$ with a 2-kernel.

Let $B_n$ be the even submodule of $2^n$, and put
$R_n=B_n:A_n$. Then
$$
                   \bar F^{(\infty)}=R_n\times A_r.           \tag{5}
$$
Indeed differences under $A_n$ already span $B_n$ on the
even submodule, by replacing one entry of a pair of entries.
Thus both factors are perfect and the quotient is solvable.
They are characteristic in (5). Modulo its largest normal
2-subgroup the two simple factors have different orders, and
the terminal derived subgroups of their preimages recover
the original factors.

Here is the elementary automorphism calculation on $R_n$.
The normal 2-subgroup $B_n$ is characteristic. An automorphism
acts on $A_n$ by a letter permutation by
[B5 Alternating §1](../../B5/Alternating.md). Remove that
permutation. The resulting map on $B_n$ commutes with $A_n$.
It takes the vector on positions $i,j$ to itself or to its
complement. Indeed the stabilizer has orbits the pair and
its complement, and the whole-space constant vector cannot
be the image of a vector moved by $A_n$. The complement option
is uniform and contradicts addition on three positions.
The map therefore fixes $B_n$ pointwise.

The change on the permutation complement is a cocycle in
$B_n$, and in the **full** module $2^n$ it is a coboundary.
For a left-action cocycle $f(gh)=f(g)+g f(h)$ the first
coordinate on the stabilizer of 1 is a homomorphism to the
binary field, hence zero. Set $b_i=f(g)_i$ for any $g$ taking
1 to $i$. This is independent of the choice and
$f(h)_i=b_i+b_{h^{-1}i}$. Thus every automorphism is induced
by conjugation in $2^n:S_n$.

It follows that the image of $u$ under the conjugation on
(5) can be restored by an element of $\bar F$. Indeed the
pair action can be restored by the preceding calculation and
the spare double by a permutation on the spare letters.
Correct any sign constraint with an odd permutation
centralizing this double. Both $t$ and $v$ remain fixed in
this correction. Lift the correction into $F$, then conjugate
the resulting involution to the original $u$ by $O(F)$.
This proves the assertion.

Consequently the four involutions $s\in tV$ are interchangeable
by translations fixing $V$. At each the four has precisely
the same letter description. For $s,s'\in tV$ distinct,
the centralizer of their product at $s$ has the form (4)
after division by its odd core, and
$$
 C_{O_s}(s')=O(C_G(s,s'))=C_{O_{s'}}(s),\qquad
 C_{O_s}(V)=C_{O_t}(V).                                     \tag{6}
$$
For the last equality intersect the first with $C_G(V)$.

## 3. Which components can see the four

Fix distinct $u,v\in V^\#$ and put $X=X_v$. In this section
use $t,u$ also for their images in $X$, and put $C=C_X(t)$.
By odd lifting the image of $F$ of (4) is $C$, so
$C/O(C)=\bar F$. In particular $u$ projects to the element
in (5) described at the end of §1. The elements $t,tu$ are
conjugate in $X$ by §2.

Let $D$ be the last derived subgroup of $\langle u^C\rangle$.
Its image in $\bar F$ is all of (5). Indeed the normal closure
projects onto both simple factors independently, by taking
commutators with them, and commutators with $B_n$ then give
$B_n$. The image is perfect. Thus the solvable quotient by
$D$ of the normal closure has odd order and $u\in D$.
In particular
$$
  D\triangleleft C,\qquad D/(D\cap O(C))=R_n\times A_r.       \tag{7}
$$
Every nontrivial image of $D$ has $A_n$ or $A_r$ as a section,
since an image without either is solvable and perfect.

We use the usual component facts of
[B5 Components](../../B5/Components.md). In the odd-core-free
group $X$ all component centers are 2-groups. The involution
$t$ permutes the components. For every interchanged pair,
the diagonal map $x\mapsto xx^t$ from one component gives a
quasisimple subgroup in $C$ with the same simple quotient.
The subgroups so obtained commute and meet only centrally.
Thus there are at most two interchanged pairs, since the
only nonabelian composition factors of $C$ are $A_n,A_r$,
each once. Equivalently one can count in
$C_{E(X)}(t)$, normal in $C$, where $E(X)$ is the product
of the components. The individual diagonals are normal in
that centralizer, since conjugation by a member of it
conjugates the argument $x$ in the diagonal map.

The perfect group $D$ fixes each of these pairs and each
member of them. On those pairs $tu$ therefore interchanges
exactly as $t$ does. The two elements are conjugate, so
$tu$ cannot interchange any further pair. This proves that
$u$ fixes all components, and the same holds for its normal
closure under $C$. In particular $D$ acts on each component.

Call a $t$-orbit of components used if $D$ acts nontrivially
on one of its members. The action of $D$ factors through
automorphisms of the simple quotient on a member since
central displacements on a perfect group vanish. By (L)
and (7) the quotient must be alternating, say $S=A_d$.
Tiny degrees are impossible by (7), including degree six
by the bound four on the outer group in
[balance/Alternating §1](../balance/Alternating.md).
In fact $d\ge r$ by order. The action of $D$ on $S$ is
inner by perfectness.

Here are details of the comparison at a used orbit. For a
single component $L$ let $\tau\in S_d$ induce $t$ on $S$,
allowing $\tau=1$. The image of $C_L(t)$ is normal in
$C_S(\tau)$ with abelian quotient of exponent at most two.
Indeed the central displacement of a lift, taken modulo
$[Z(L),t]$, is a homomorphism on $C_S(\tau)$, whose kernel
is exactly that image. Each value has square one there since
$t$ inverts its displacement. For a pair the diagonal
instead maps onto the whole $S$. Denote the respective
fixed subgroup or diagonal by $P$, and the respective
image by $F_0$. Write $U$ for the image of $D$ in $S$
at this orbit. Then
$$
               U\le F_0,\qquad U\triangleleft F_0.
$$
Indeed $D$ commutes with $t$, its image is perfect and
$D\triangleleft C$. In a pair we identify the coordinates
by $t$. Also $P$ is normalized by $D$. Hence $D\cap P$
maps onto $U$, since $[D,P]$ does so.

For a pair we have $U=S$. For a single component write
$a$ for the number of transpositions of $\tau$ and $b=d-2a$.
The terminal derived group of $C_S(\tau)$ is a product of
$R_a$ if $a\ge5$ and $A_b$ if $b\ge5$, with smaller factors
omitted. The same proof as (5) works if there are fewer
than two spare letters, because even flips suffice.
The perfect $U$ is normal in this product and contained in
it. It equals a product of some of the displayed factors.
For the first factor a nontrivial simple projection forces
the full even flips by commutation, and for each simple
projection taking commutators with the corresponding factor
makes it independent of the others. No residual solvable
factor can occur in the perfect image. In particular $O(U)=1$.

It follows from (7) that the map onto $U$ factors through
$R_n\times A_r$. Each output factor is supplied by the input
with the same alternating degree, by simplicity after
division by the flips. A factor $R_a$ can only come from
$R_n$ with $a=n$, since a simple group cannot map onto
$R_a$. In this case the map on that factor is an
automorphism. A simple output of degree $n$ receives the
natural quotient of $R_n$ followed by an automorphism,
and degree $r$ receives an automorphism of $A_r$.
There is no extra coordinate distortion. A commuting second
factor would have solvable central image after the first
has surjected and is perfect.

Each input degree occurs at **at most one** used orbit.
Indeed $D\cap P$ maps onto $U$ and acts trivially on the
other orbits. Two such groups supplying the same degree
would have commuting images both surjecting in the same
simple factor of $D/(D\cap O(C))$ modulo the flips.
Thus there are at most two used orbits. Each is preserved
by $C$, since $C$ normalizes $D$ and its two simple labels
cannot be interchanged. This statement permits a single
orbit to receive both labels.

## 4. The two inclusions

We claim
$$
              [C_{O_t}(v),u]\le O_v,\qquad
                 C_{O_u}(v)\le O_v.                          \tag{8}
$$
Continue in $X=X_v$. We show
$$
            [O(C_X(t)),u]=1,\qquad O(C_X(u))=1.              \tag{9}
$$

First consider $O(C_X(t))$. It fixes each member of a
used orbit, including both members of a pair by oddness.
On a pair it centralizes the diagonal, since the diagonal
is then normalized by it and has trivial odd core. Thus
it induces the identity on either component. On a single
member with $S=A_d$ its image consists of inner automorphisms
by oddness. In the notation of §3 this image is in
$C_S(\tau)$ and hence in $F_0$ by the 2-quotient calculation.
It is normal in $F_0$, so lies in
$O(F_0)\le O(C_S(\tau))$. This last odd core is trivial unless
exactly three letters are fixed, in which case it is the
three-group on those letters. To see this directly, the
odd core centralizes the normal even flips on the moved
pairs, forcing trivial pair permutation for at least three
pairs. For fewer pairs the whole moved-letter group is
a 2-group. On the fixed letters use the alternating or
symmetric group there, whose odd core is trivial except
in degree three. When there are exactly three fixed letters
the perfect $D$ acts trivially there. In every case the
actions of the odd core and $u$ commute. On the unused
members $D$ acts trivially, and $C$ permutes just these
members among themselves. Thus the first commutator in
(9) acts trivially on every component.

For the other assertion let $J=O(C_X(u))$. The used
components are exactly those on which $u$ acts nontrivially.
In fact every factor listed for $U$ in §3 sees a
nonidentity permutation from §1. Their simple quotients
are alternating of the following sizes. On a pair the
degree is $n$ or $r$, and on a used single component
the degree is at least $r$. Consequently $J$ fixes each
used member. There are at most two orbits. If both are
pairs they have different degrees, so odd order suffices.
If just one is a pair and the other a singleton, the pair
uses one label and the singleton uses just the other.
A pair of degree $r$ cannot have the same degree as a
singleton receiving the label $n>r$. A pair of degree
$n$ could have the same degree as a singleton receiving
the label $r$ through the spare letters. Even then an
odd permutation cycling all three components is impossible,
because $u$ acts with $n/2-2$ transpositions on the pair
and only two on that singleton. These counts differ by (2)
and all automorphisms preserve cycle type.

On every used component $u$ fixes at least four letters.
For a simple output of degree $n$ in §3 its permutation
fixes four letters, and in degree $r$ it fixes $r-4$.
For an $R_n$ output it fixes four letters **in the moved
part** of $\tau$. Indeed the automorphism calculation of
§2 preserves its shape on the $n$ pairs, including exactly
two unflipped fixed pairs. This remains true if the spare
factor is used at the same time. On any $t$-orbit consisting
of a pair the simple-output calculation applies separately
to each member. The previous odd-core argument with $u$
in place of $t$ therefore makes the action of $J$ on every
used component trivial. The product of the unused components
is normal in $C_X(u)$ and has trivial odd core. So $J$
centralizes that product as well.

For clarity we recall why no odd kernel remains in these
action tests. For either involution $h=t,u$, $O(C_X(h))$
centralizes $P_2=O_2(X)$. It centralizes $C_{P_2}(h)$ by
normality of a 2-group and an odd group in $C_X(h)$, and
the fixed-point argument in [outer/Toral §1](../outer/Toral.md)
then gives the assertion. An odd-order element centralizing
$P_2$ and every component is trivial when $O(X)=1$, by
generalized Fitting self-centralization. Here is the short
special proof. Set $L=C_X(P_2E(X))$. It is normal,
$O(L)=1$ and $O_2(L)\le Z(L)$. If $L/O_2(L)$ is nontrivial,
a minimal normal subgroup there is a product of simple
groups. It cannot be a 2-group, nor odd since a central
Sylow 2-subgroup has a characteristic normal odd complement.
Lifting a simple factor and taking the terminal derived
subgroup gives a component of $X$ in $L$, impossible since
$L$ centralizes every component. Thus $L$ is a 2-group.
The first commutator in (9) lies in $O(C_X(t))$ and the
second group is odd, proving (9). Both inclusions (8)
follow by projecting the common centralizers through $O_v$.

## 5. Completing and identifying the odd group

For the elementary eight $E=\langle t\rangle V$ put
$B=C_{O_t}(V)$, and use the seven values
$$
   \Theta_s=O_s\quad(s\in tV),\qquad
   \Theta_v=O_v B\quad(v\in V^\#).                            \tag{10}
$$
These are odd subgroups normalized by $E$. In the second
product $B\le H_v$ normalizes $O_v$. We verify
$C_{\Theta_x}(y)\le\Theta_y$ for each ordered pair.

* For two members of $tV$ use (6).
* For two members of $V^\#$ use the second inclusion of
  (8) and the fact that $B$ is centralized by $V$.
* For $s\in tV$ and $v\in V^\#$, the image of $C_{O_v}(s)$
  lies in the odd core of the group (4) at $s$, which is
  trivial. Thus $C_{O_vB}(s)\le O_s$ by (6).
* Conversely the image of $C_{O_s}(v)$ modulo $O_v$ is
  centralized by $V$ by the first inclusion of (8) at $s$.
  Fixed representatives exist since the fibers have odd
  size. They belong to $C_{O_s}(V)=B$ by (6). Thus
  $C_{O_s}(v)\le O_v B$.

By [OddSpan](../../B4/OddSpan.md) the group generated by
the seven values is odd, with exactly those fixed
subgroups under the seven involutions. For any $v\in V^\#$
the three fixed groups at $t,tv,v$ generate it by
four-group generation for odd groups. Since $B\le O_t$,
this is exactly
$$
                      W(t,v)=\langle O_t,O_{tv},O_v\rangle.   \tag{11}
$$
In particular $W(t,v)=W(t,u)$ for any other member
$u\in V^\#$.

## 6. Changing the moved set

We show that (11) is independent of the chosen matching
$v$ with $n$ pairs, **including its lift**. First $O_t$
lies in (11) and thus normalizes it. All lifts of the
same matching are conjugate by $O_t$, proving independence
of the lift. Two permutations occurring in one frame are
joined by taking simultaneous Sylow lifts through $O_t$.
On matchings in the symmetric group on all letters put an
edge for each such frame.

The stabilizer in $S_m$ of the connected component through
one matching $v$ contains the full stabilizer of $v$ and
that of every neighboring matching $u$. These stabilizers
contain the flips of their matched pairs and all spare
transpositions. In particular two letters of the support
of $v$ have become spare at $u$, and a spare letter is
still spare at $u$. Hence the stabilizer of the connected
component contains a transposition joining a matched
letter to a spare letter of $v$. Conjugating by the
stabilizer of $v$ gives all such transpositions. These
generate $S_m$. This proves connectivity. The use of
$S_m$ here concerns a combinatorial graph, even when
only even permutations act in $H_t$.

Consequently there is a single $W$ in (11) and $H_t$
normalizes it. At $tv$ the same matching $v$ has the
same description by §2, and (11) is symmetric in $t,tv$.
Thus $H_{tv}$ normalizes $W$ and every conjugation
interchanging $t,tv$ and fixing $v$ normalizes it.
This proves (3).

Finally take the full regular-plane space in Fusion or
SplitFusion (4), or the even pair-flip space in
SplitFusion (7), with the elementary lift used there.
Translations by the vectors of shape $n$ are all
induced by elements of $N_G(W)$ by the preceding
paragraph. They span the translation space. In the
first case change one nonzero entry on one of the
$n/2$ active planes to obtain all weight-one
differences. In the second case replace one of the
$n$ pair entries by an unused pair to obtain all
weight-two differences. The translations add as
maps on the elementary group. Every even involution
of $T$ lies in a conjugate of the applicable space,
and the odd kernel supplies all conjugate lifts.
This proves the last assertion of §1.

## 7. Scope of the comparison

The only use of (L) is in §3 on components of the actual
odd-core quotient $X_v$. Neither $H_t$ nor any $H_v$
has been assumed to split over an odd subgroup. There
is no restriction to factors individually fixed by the
original $t$. The simultaneous change of $t$ at fixed
$v$ in §2 and the two exceptional pair orbits of each
type in §1 are both needed in this proof.

On a table of size $g$ all the subgroups, quotient tables,
orbits of components and subgroup chains are found in
that table or on permutations of at most $g$ entries.
The graph has at most $m!$ matchings, and $m!/2\le g$.
The only cocycle computation is on a binary module of
length $n\le g$. The order and character-theoretic
inputs through the cited fusion and odd-group arguments
are those of Parts I–III.
