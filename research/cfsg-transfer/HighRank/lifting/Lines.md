# From one inner line to the whole centralizer

## 1. Setting

Use the conclusions of [Quaternion](Quaternion.md) and
[04-planes §§1–2](../quaternion/04-planes.md), without
actual lifts of any factors. We take the two projective
sides at each point $i$ to be preserved by $H_i$ and
transported under conjugation. The sizes are $q,r$ with
$q\ge5,\ r\ge3$. Only the second side may have size three.
The first is a simple projective group. Write $O_i=O(H_i)$.

We will show

* **Inner balance suffices.** If $C_{O_i}(j)\le O_j$ on all
  inner lines $\langle i,j\rangle$, then $O_i=1$.
* **A pure projection forces a large generated group.**
  Suppose a conjugacy-transported family $P_i\le O_i$ has the
  property that on an inner line $C_{P_i}(j)$ projects in
  $X_j=H_j/O_j$ onto a group containing a nonidentity
  odd-order element in just one special linear factor.
  Write
  $$
                W_E=\langle P_i:i\in E^\#\rangle .
  $$
  For every all-inner eight $A$ through $E$, the subgroup
  $W_E$ contains $A$ and is normalized by $N_G(A)$ and the
  normalizers of all seven lines in $A$. When both
  $q,r>5$, one has $W_E=G$.

In the second assertion the generated subgroup can be large
even though all its specified generators have odd order.
No oddness of $W_E$ is assumed or concluded there.

## 2. A test for odd subgroups in a projective line

Let $B$ be a four in $\mathrm{PGL}_2(s)$ for $s$ odd, and
$U\le\mathrm{PSL}_2(s)$ an odd subgroup normalized by $B$.
Suppose $U$ contains nonidentity odd semisimple elements
centralized respectively by two distinct involutions of $B$.
This is impossible.

Indeed $U$ is soluble by Part I. Take a minimal nontrivial
subgroup of $U$ normal in $UB$. It is elementary abelian.
If its prime is the field characteristic, it has a unique
common fixed point on the projective line. Each of its
nonidentity members has a unique fixed point, and the
others commute with it. The stabilizer of this point cannot
contain $B$, having odd unipotent kernel and cyclic quotient.
Otherwise the minimal subgroup lies in a preserving torus,
by centralizing one of its odd semisimple elements. All
nonidentity members then have the same two eigenlines over
the quadratic extension. The odd group $U$ preserves both
lines individually by normality, and is contained in that
torus. Both indicated involutions would lie in the same
cyclic preserving torus of $\mathrm{PGL}_2(s)$, since a
projective element centralizing an odd semisimple element
of order greater than one cannot exchange its eigenlines.
This is impossible.

## 3. Normalizers from the seven lines

Fix an all-inner eight $A$. Suppose $M\le G$ contains
$N_G(A)$ and $C_G(E)$ for all seven lines $E$ in $A$.
For each $i\in A^\#$ it contains $O_i$ by four generation
under $A/\langle i\rangle$. We show that the image of
$M\cap H_i$ in $X_i$ contains each special linear factor
of field size $s>5$.

Let $L=\mathrm{PSL}_2(s)$ on the chosen side and let $U$ be
the projective semilinear image of $M\cap H_i$ on it.
The image of $A$ is a four $B\le L$. The three nonidentity
elements of $B$ are fused in $U$ by the order-168 action
on $A$, using the stabilizer of $i$ there. For $a\in B^\#$
write $E=\langle i,j\rangle$ with $j$ inducing $a$.
Then $U$ contains the full projective linear centralizer
of $a$, including the outer diagonal elements.

Here is the last assertion on the actual central product.
In $X_i$ the image of $j$ is the product of two order-four
roots of $i$. An element of the projective linear
centralizer on the chosen side either preserves or
interchanges the two eigenlines. On the other side choose
an element with the same behavior and the same determinant
sign. This is possible since each preserving projective
torus has both determinant signs, by the split diagonal
description or the nonsplit norm. The two elements are
realized together by the simultaneous determinant hypothesis.
Their actions on the special linear roots are respectively
both fixing or both inverting. Indeed the projective action
determines the action on the cover, as a central correction
would factor through a homomorphism to the order-two centre,
absent also for $\mathrm{SL}_2(3)$ by its odd abelianization.
Thus the product is fixed. Fixed representatives lift
through $O_i$, so $C_G(E)$ gives the asserted image.

There is a short proof that $L\le U$ if Part IV is used.
Apply the full torus lemma
[IV, Chapter 9](../../FinalRank/09-core.tex) to
$U\cap\mathrm{PGL}_2(s)$. This group contains the full
torus and an interchange, so cannot be a point stabilizer
at a torus eigenline. It also contains the full cyclic
torus of a second involution of $B$. A torus normalizer
of order $2(s-\sigma)$ contains only one cyclic subgroup
of order $s-\sigma>2$, since all interchanges there are
involutions. The two tori are distinct by uniqueness of
their involutions. The full torus lemma therefore gives
the whole projective linear group.

For an alternative using only Part II, first observe that
$$
             C_{\langle L,U\rangle}(a)\le U .          \tag{1}
$$
For any given field projection appearing in $H_i$, a
representative in $C_G(E)$ exists. Starting with the given
element, restore $j$ by the two inner factors and an
odd-kernel adjustment. This is possible because all
noncentral involutions of the inner product at $i$ are
conjugate under the product itself, by the two trace-zero
conjugacies. Therefore a member of the left side of (1)
can first be multiplied by a member of $U$ centralizing
$a$ to remove its field projection. Apply the linear
assertion to the remainder.

Put $L_0=L\cap U$. It contains $C_L(a)$ and hence a
Sylow 2-subgroup of $L$, since $s-\sigma$,
$\sigma\equiv s\bmod4,\ \sigma=\pm1$, is the order of
that dihedral centralizer and has the full 2-part.
Every involution of $L_0$ is conjugate under $U$ to $a$.
Indeed use Sylow conjugacy inside $L_0$ to put it into
$C_L(a)$. Apart from $a$, the involutions there are the
inner interchanges. They are all conjugate under the full
preserving projective torus in $U$, since conjugation by
a generator changes an interchange by a generator of the
inner preserving torus. One of them belongs to $B-\langle
a\rangle$, where fusion has already been proved.

If $L_0$ were proper, it would be strongly embedded in $L$.
In fact for $g\in L$ and an involution in $L_0\cap L_0^g$
conjugate both copies to $a$ by members of $U$. The resulting
product with $g$ centralizes $a$ in $\langle L,U\rangle$,
giving $g\in U$ by (1). This contradicts Part II. The
Sylow 2-subgroups here are dihedral, including a possible
four. The models of Part II with these Sylow groups give
only $\mathrm{PSL}_2(4)$, whose order is too small.
Thus $L_0=L$.

To isolate the desired factor in $X_i$ take the intersection
of the image of $M\cap H_i$ with that special linear factor.
Its projection to $L$ is normal in $U$, and contains the
three preserving tori on this side from the lines through
$i$, since those tori centralize the line already on the
cover. In particular this projection is nontrivial, so is
all of $L$ by simplicity. Perfectness gives the full
special linear factor on the cover.

If this holds for both sides, then $H_i\le M$.
Indeed $C_G(E)$ already covers the outer quotient by the
inner conjugacy and odd adjustment used in (1). As in
[Three §3](Three.md), the inclusions $H_i\le M$ for all
points of $A$ imply $M=G$ by transitivity on inner neighbors
and connectedness of the inner graph.

## 4. Pure projections

Suppose the second hypothesis of §1 holds. It applies at
every ordered inner pair by conjugacy, with the same
chosen side. Fix $E$ and an all-inner $A$ through it.
For each $j\in A\setminus E$ the group $W_E\cap H_j$
contains $C_{P_i}(j)$ for all three points $i$ of $E$.
Consequently its image in $X_j$ contains in the chosen
special linear factor the order-$p$ subgroups of the three
preserving tori for some common odd prime $p$. Indeed take
an order-$p$ power of a given pure image and transport to
the other ordered pairs. Its centralization of the relevant
line puts it in the preserving torus, where the subgroup
of order $p$ is unique.

On projecting further to $L=\mathrm{PSL}_2(s)$ the group
$T$ generated by these three subgroups is normalized by
$N_L(B)$ where $B$ is the four induced by $A$ at $j$.
It is even by §2. Thus it contains $B$. To see this,
take a $B$-invariant Sylow 2-subgroup of $T$ by the odd
Sylow count. In its centre there is an involution fixed
by $B$, by applying the same parity argument to central
involutions. It belongs to $C_L(B)=B$. The centralizer
identity follows from preserving or interchanging the
eigenlines for one involution and then commuting with a
second interchange. On the preserving side only ratios
of square one remain, and on the interchanging side their
coset. Finally $N_L(B)$ contains a cycle of the three
involutions. For example in the special linear group let
$u,v$ be roots of two of them, so $u^2=v^2=-1$ and
$uv=-vu$. The element $(1+u+v+uv)/2$ has determinant one
and cycles the three projective images by direct
multiplication, in either orientation as needed. Hence
$B\le T$ as claimed.

Back on the cover, the generated group in this one factor
is even, so contains the unique involution $jO_j$. Thus
$j\in W_E$, since any element of $jO_j$ has 2-part $j$.
This holds for each of the four $j$ outside $E$, so
$A\le W_E$. Moreover the group on the cover contains
an order-four root of any nonidentity member of $B$ on
the chosen side alone. Conjugating $A O_j/O_j$ by that
root fixes a hyperplane and adds $jO_j$ to the remaining
elements. On the three points of $E$ it fixes one and
adds $jO_j$ to the other two, by anticommutation of
distinct quaternion axes. In particular it moves the line
corresponding to $E$. This action lifts to $N_{W_E}(A)$.
Indeed conjugate by a representative in $W_E\cap H_j$.
The two eights lie in $A(W_E\cap O_j)$ and are Sylow
there, so an adjustment in the odd kernel restores $A$.

Now $N_G(E)$ normalizes $W_E$ by transport, and its
intersection with $N_G(A)$ induces the full line stabilizer
on $A$. Together with the element just found it induces
the full $\mathrm{GL}_3(2)$, since that group is doubly
transitive on lines and a point stabilizer in a doubly
transitive action is maximal. The kernel on $A$ belongs
to $N_G(E)$. Thus $N_G(A)\le N_G(W_E)$. Conjugating the
line stabilizer gives $N_G(F)\le N_G(W_E)$ for every
line $F$ of $A$. When $q,r>5$, §3 gives $N_G(W_E)=G$,
and simplicity and nontriviality give $W_E=G$.

## 5. From inner balance to diagonal balance

Assume instead the first hypothesis of §1. For an inner
line $E$, take $P_i=O_i$. In an all-inner eight containing
$E$, the seven $O_i$ are balanced. By Part I and
[OddSpan](../../B4/OddSpan.md) their generated group is
odd. It equals $W_E$, by four generation under $E$ on
the four other values. In particular $W_E$ is odd.

Suppose diagonal balance fails. At some ordered diagonal
pair $h,j$ the image of $C_{O_h}(j)$ at $j$ is a nontrivial
odd normal subgroup of the centralizer of $hO_j$ in $X_j$.
Normality follows from normality in $C_G(\langle h,j\rangle)$
and odd fixed-point lifting. On at least one side it has
a nontrivial odd **linear** element in its projection. To
check this even in the presence of fields, a nonidentity
field action of odd order induces a nonidentity action
on the preserving special linear torus for $h$. Indeed,
on the side $s=p_0^f$ this torus has order $s+\sigma$.
A field exponent $0<d<f$ centralizing it would require
$s+\sigma\mid p_0^d\pm1$ on the eigenvalues of a generator,
contrary to $s/p_0+1<s-1$ for the field sizes with a
nonidentity odd-order field action. Commuting with this
torus thus gives a nontrivial odd linear element, still
in the given normal subgroup. If there is no field action,
the paired projection has kernel of order two, and the
assertion is immediate. In either case the odd linear
element is semisimple in the preserving projective torus.

Take an inner line $E=\langle w,h\rangle$ in a mixed
eight with distinguished point $w$ and $j$ outside $E$.
By conjugacy the preceding nontrivial projection applies
to both ordered pairs $h,j$ and $wh,j$, on the same side.
Their two fixed groups lie in the odd group $C_{W_E}(j)$.
It is normalized by the mixed eight, since $W_E$ is
normalized by $N_G(E)$. Intersect its projected image on
the indicated side with the inner projective group. This
gives an odd group normalized by the projected four of
the mixed eight at $j$, containing two odd semisimple
elements centralized respectively by the distinct
involutions from $h,wh$. This contradicts §2. Thus all
diagonal pairs are balanced.

## 6. Finishing with the small sides

Fix an all-inner eight $A$ and its odd group $W=W_E$.
By full balance, the values on any mixed eight sharing
a line with $A$ generate $W$ as well, since the values on
any one line generate those on the eight. Thus $M=N_G(W)$
contains the normalizers of all lines in these eights
and $N_G(A)$. Section 3 gives the assertion when both
sizes exceed five.

When a side has size five, the argument of
[FiveThree §3](FiveThree.md) gives that special linear
factor in the image of $M\cap H_i$. Indeed the inner
preserving tori provide a four projectively, and a diagonal
line of a mixed eight through $i$ with a different
distinguished point supplies a subgroup of order three
inverted by a member of that four. Their generated order
is a multiple of twelve in order sixty, and order twelve
is impossible since its normalizer of the subgroup of
order three has order at least six but the ambient one
has order six.

When the second side has size three, its projective
four is normal in $A_4$ and the first side now occurs
in full. To obtain the second side adjust its action on
the graph of the two projected fours for $A$ by the
inverse permutation on the first side, using the
three-cycle of §4. The two actions must agree under the
graph isomorphism, so either orientation is allowed
for the adjustment. Lift through $O_i$ by Sylow
conjugacy and use $N_G(A)\le M$. This gives the second
factor as well. Now §3 gives $M=G$ in every case, and
$W=1$ by simplicity. Thus $O_i=1$.

The argument uses solely the specified local quotient
and incidence data, the low-rank results cited above and
odd-span completion on seven values. All choices other
than this completion are subgroup, order and orbit tests
inside the given groups and their specified quotients.
