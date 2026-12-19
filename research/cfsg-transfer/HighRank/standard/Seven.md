# A seven-letter component centralized by a four-group

## 1. Result

**Theorem S7.** Let $G$ be finite nonabelian simple,
$L$ perfect with $L/Z(L)\simeq A_7$ and $|Z(L)|$ odd.
Put $C=C_G(L)$. Suppose
$$
   r_2(C)\ge2,\qquad N_G(C)=N_G(L),\qquad
           |C\cap C^g|\text{ odd for }g\notin N_G(L),
$$
and no conjugate of $L$ commutes with $L$. Then $G$ is
$A_{11}$, $L=A_7$ on seven letters and $C=A_4$ on the
other four. In particular the initially permitted odd
central kernel is trivial.

This is a boundary case of the question considered by
[Aschbacher](https://doi.org/10.1016/j.jalgebra.2006.09.033).
The proof here works from [Four](Four.md). In the argument
for [eight or more letters](Alternating.md) one can retain
two common letters while using a double that crosses two
four-sets. With seven letters only one common letter can
be retained in that construction. We will first construct
a copy of $A_9$ for each choice of that letter, and then
identify the $A_8$ common to all three of these copies.

Write $L_i,C_i,N_i$ as in Four, with one point $i$ for
each conjugate. An involution in $C_i$ is attached only
to $i$, so its centralizer is contained in $N_i$.
The kernel of the action of $N_i$ on $L_i/Z(L_i)$
is $C_i$ by the perfect-group displacement argument.
The action on seven letters is available by
[the automorphism calculation](../../B5/Alternating.md#1-elementary-facts-used-in-recognition).
Any elementary abelian two-group in $A_7$ lifts uniquely
to an isomorphic subgroup of $L_i$. Indeed a Sylow
lift exists and every involution has a unique involution
lift through a central odd kernel. Likewise for an
involutory automorphism of $L_i$ a centralizing element
downstairs has a centralizing lift, by parity on the
odd fiber.

By Theorem F of Four, some distinct $i,j$ have a four-group
$U\le C_i\cap N_j$. Its action on the letters of $L_j$
is faithful by tight embedding. The bounds on the
center and outer automorphism group in F hold because
the center has odd order, doubles lift to involutions,
and the outer group has order two.

## 2. The only support for an attached four

Use such $i,j,U$ throughout this section. For subgroups
of $L_j$ take the projection onto $A_7$ and put
$$
 D=\text{image of }C_i\cap L_j,\qquad
 M=\text{image of }N_i\cap L_j.
$$
Then $D\lhd M<A_7$. Indeed $M$ is proper by
Four §5 and central lifting for the fixed groups of
the three involutions of $U$. More explicitly their
generated group is proper by Four. Its projection is
also proper since $L_j$ is perfect. If $M=A_7$ then
$L_j\le N_i$ by the same perfectness and the last
argument of Four §5 gives a contradiction.

A double $x\in D$ has its unique involution lift in
$C_i\cap L_j$ by taking an odd power. Its whole
centralizer in $A_7$ belongs to $M$. In fact any lift
of a commuting permutation centralizes the unique
involution lift. Also for $a\in U^\#$ and $b\in U$
the induced permutations satisfy
$$
                H_a=C_{A_7}(a)\le M,\qquad [b,H_a]\le D.     \tag{1}
$$
For the latter use the fixed lifts of $H_a$ in $L_j$,
lying in $N_i$, and the facts that $b$ belongs to $C_i$
and normalizes $L_j$.

Any two doubles in $D$ have the **same** support.
First suppose their supports $B,B'$ are different and
the complementary triples meet. The two alternating
groups on the complements lie in $M$ and generate the
alternating group on their union. The group
$C_{A_7}(x)$ of the first double is transitive on
$B$ and preserves its complement. Conjugating the
union by that group gives all of $A_7$ inside $M$.
Here we use the intersecting-set generation rule
of Alternating §2. If the complementary triples are
disjoint, $B,B'$ meet in one letter. The product of
the doubles has a three-cycle through that letter
and two disjoint transpositions. Its cube is a double
in $D$ whose support meets $B$ in two letters. The
first case again applies.

We classify $U$ on seven letters.
There can be no transposition. For such an element
$a$, an independent $b$ acts nontrivially on its five
fixed letters. By (1) the commutators with the alternating
group on those five letters give a nontrivial normal
subgroup there, since $D$ is normal in $M$ and the
centralizer there in $S_5$ is trivial. Hence $D$ contains
that $A_5$, violating the support conclusion.

If there is no regular four-orbit, all nonsingleton
orbits have size two. With no transposition there must
be three pairs with three different kernels. Indeed
each pair contributes two transpositions to the sum
of the three weights and each nonidentity element
must have weight at least two. Thus each element
flips two pairs. An independent $b$ flips just one
of the pairs of $a$. Interchanging these two pairs
by an even permutation in $H_a$ gives $a$ as its
commutator with $b$. This puts all three doubles
in $D$, again with different supports.

Finally suppose a regular four-orbit $B$ occurs.
Choose $a\in U^\#$ fixing the complementary three-set
pointwise. An independent $b$ interchanges the two
pairs of $a$. Flip one of those pairs, correcting
parity by a transposition on the complement commuting
with $b$. The correcting transposition exists whether
$b$ acts there or not. By (1) the commutator gives
$a\in D$. If $b$ moves the complement, it has three
pairs and $H_b$ contains all even exchanges of whole
pairs. In particular exchanging a pair in $B$ with
the pair outside $B$ gives a conjugate of $a$ in $D$
on a different four-set, impossible. Therefore $U$
acts as the regular four on $B$ fixing the three
other letters, and the argument for $a$ works for
all its members.

Write $V_B$ for the regular four in the letter
group, or its unique lift when there is no ambiguity.
We have proved $V_B\le C_i\cap L_j$. Consequently
$C_j\le N_i$ by centralizing an attached involution.
Interchange $i,j$ and repeat with any four of $C_j$.
There is a corresponding $V_A\le C_j\cap L_i$ on a
four-set $A$ and $C_i\le N_j$ as well.

## 3. The two centralizers and the common odd subgroup

Every involution of $C_i$ belongs to a four of $C_i$.
Take a Sylow group containing the involution. If the
involution is not central there, use a central involution.
If it is central, use another involution in the Sylow
group, available by the rank assumption. Every such four
acts on $L_j$ as the same $V_B$ by §2. Put
$$
                              T=C_i\cap C_j .
$$
This odd group is the kernel of $C_i$ on the letters
of $L_j$ and centralizes $V_B$ upstairs. Thus every
involution of $C_i$ belongs to $V_B$ itself. Denote
this intrinsic four by $V_i$. It is characteristic
in $C_i$ and its normalizer is $N_i$ by attachment.
Similarly $V_j=V_A$ and $N_G(V_j)=N_j$.

The image of $C_i/T$ preserves $B$. It normalizes the
four whose three involutions have this common support.
In $S_B\times S_{B^c}$ it contains $V_B$ and no
other involutions, by involution lifting through $T$.
In particular its image in
$$
                    (S_B/V_B)\times S_{B^c}=S_3\times S_3
$$
has odd order. Indeed a point stabilizer in $S_B$
splits the first map, so any involution in the displayed
image would lift to an involution outside $V_B$ in
the subgroup containing $V_B$. We conclude that the
letter image of $C_i$ is in $A_B\times A_{B^c}$.

Now $N_i$ acts on $V_i$ as the full $S_3$. The elements
of $L_j$ over the stabilizer of $B$ normalize $V_i$,
and in particular realize all permutations of its
three involutions by correcting parity on the spare
triple. Since $L_i$ centralizes $V_i$ and $C_i$ induces
at most $A_3$, while $|N_i:L_iC_i|\le2$, we have
$$
  |N_i:L_iC_i|=2,\qquad
  \operatorname{sgn}_{V_i^\#}(n)
          =\operatorname{sgn}_{L_i/Z(L_i)}(n)\quad(n\in N_i). \tag{2}
$$
The second sign means the parity on the seven letters.
The action of $C_i$ on $V_i^\#$ is the full $A_3$.
The symmetric assertions hold at $j$.

To eliminate a possible action on the spare triple
choose $x$ in $L_i$ lifting a transposition in $A$
times one in its complement. It normalizes $V_j$
and induces a transposition on $V_j^\#$. Hence by (2)
at $j$ its action on the letters of $L_j$ is odd.
It centralizes $C_i$, in particular $V_i$. Thus on
the letters of $L_j$ it acts in $V_B\times S_{B^c}$
and its spare action is a transposition. No nontrivial
spare rotation can commute with it. This gives exactly
$$
 \begin{array}{c|c|c}
       &\text{letter image on opposite component}&
                         \text{image of intersection there}\\ \hline
       C_i&A_B&\text{image of }C_i\cap L_j=A_B\\
       C_j&A_A&\text{image of }C_j\cap L_i=A_A .
 \end{array}                                                  \tag{3}
$$
For the last column use
$[C_i,N_{L_j}(V_i)]\le C_i\cap L_j$.
On $B$ the commutators give $[A_4,S_4]=A_4$,
since they contain the normal four and invert a
rotation modulo that four. This proves (3), including
the exclusion of any diagonal coupling to the spare
three letters. In particular $Z(L_i)\le T$, since
its image belongs to the center of $A_B$, and likewise
$Z(L_j)\le T$.

Join two different points by an edge when $V_j\le L_i$.
The preceding conclusions apply to **every** such pair
by §2 with the initial four $V_j$. The relation is
therefore symmetric. At $i$ its neighbors correspond
bijectively to the $35$ four-sets on its letters. Indeed
each determines the unique regular four with those
letters, all of them occur by $L_i$-conjugation, and
attachment determines the neighboring point. Thus $L_i$
is transitive on the neighbors and centralizes $C_i$
pointwise. It follows that $T=C_i\cap C_j$ is independent
of the neighbor. By symmetry it is the same throughout
the connected component $\Sigma$ containing $i,j$.

Put $H=\langle L_k:k\in\Sigma\rangle$. Then $T$ centralizes
$H$. The graph is invariant under $G$, so $N_i$ normalizes
$H$. For the next two sections work in $HT/T$. For
clarity write $L_i,V_i$ for the images and $K_i=C_i/T$.
These are groups in $HT/T$, since $C_i=(C_i\cap L_j)T$
by (3). We have
$$
                 L_i=A_7,\qquad K_i=A_B\le L_j,\qquad
                 K_j=A_A\le L_i.                              \tag{4}
$$
Here and below an equality to a permutation group uses
the indicated letter identification. Also $K_i\cap K_j=1$.
A lift in $HT$ of an element normalizing the image of
$V_i$ normalizes the original $V_i$. Indeed $T$ centralizes
that four and is odd, so the involutions in each relevant
fiber are unique. The lift therefore normalizes the
original component by attachment, and the kernel on
the seven letters in $HT/T$ is precisely $K_i$.
This justifies use of the attachments, signs and
centralizer tests on the quotient. The same justification
applies at any point of $\Sigma$.

## 4. Consistent labels on the common three letters

Let $R_i=A_{A^c}$ in $L_i$ and $R_j=A_{B^c}$ in $L_j$.
The first group centralizes $V_j$, so normalizes $L_j$.
Its action is faithful by (4). It centralizes $K_i$,
so its action is exactly the rotations of $B^c$.
Here the centralizer of $A_B$ on its own four letters
is trivial. Consequently
$$
                   R_i\le R_j K_j,\qquad R_j\le R_i K_i .
$$
Take $x$ as in §3. It inverts $R_i$ and acts on the
letters of $L_j$ by a transposition of $B^c$, hence
inverts $R_j$. But it centralizes $K_i$. Comparing in
the direct product $R_i K_i$ shows $R_j=R_i$.

Label the two spare triples with the same set $D$.
One can choose the identification so every element
of $N_{L_i}(V_j)$ acts on $L_j$ by precisely its
permutation of $D$, fixing $B$ pointwise. Indeed the
image centralizes $K_i$, and its kernel in $L_i$ is
$A_A$ by (4). We are therefore identifying two copies
of $S_3$ by an isomorphism, necessarily realized by
a bijection of the three letters. This identifies
the two rotation groups with their actual actions
on $D$. It works in the opposite direction as well.
For a transposition of $D$, lift it on both sides by
correcting with a flip on $A$ or on $B$. The first
lift centralizes the second by the identified action.
Thus the second acts in $L_i$ by a transposition of
$D$ commuting with the given one, which is that same
transposition. This proves the matching in both
directions.

Use this identification at every edge, with the
following consequence. Let $s$ be a double in $L_i$
and $L_s$ the component at the attachment of $s$.
It has letters $B$ and the three letters of $L_i$
outside the support of $s$. It contains $K_i=A_B$
and the rotation group on these three letters.
Every element of $L_i$ preserving the support of $s$
acts on $L_s$ by its actual permutation of those
three letters, fixing $B$ pointwise. To see this,
transport the preceding labeling by an $L_i$-element
carrying $V_j$ to the regular four on the support
of $s$. The action on $K_i$ is unaffected since $L_i$
centralizes $K_i$.

## 5. Keeping one letter

Write $D=\{d,e,f\}$ and take distinct $u,v\in A$.
Write $A-\{u,v\}=\{a,a'\}$. The double
$$
                             s=(a\,a')(e\,f)
$$
gives $L_s$ on the letters $B\cup\{d,u,v\}$, with
its actual $A_B$ and $A_{\{d,u,v\}}$ as just shown.
Moreover
$$
                    A_{B\cup\{d\}}\text{ of }L_j\le L_s.       \tag{5}
$$
Indeed $s$ acts on $L_j$ by $(e\,f)$, so the group
on the left centralizes $s$ and normalizes $L_s$.
It already contains $A_B\le L_s$, so its intersection
with $L_s$ is nontrivial and normal in this simple
five-letter group. To check labels, the element
$(a\,a')(u\,v)\in K_j$ centralizes the group on the
left, and acts on $L_s$ by $(u\,v)$. In the alternating
group on seven letters the centralizer of that
transposition preserves the two letters and has
derived group precisely $A_{B\cup\{d\}}$. This
identifies the five letters in (5). The identification
agrees pointwise on the group $A_B$. An automorphism
of $A_5$ fixing that subgroup elementwise is trivial.
For example conjugating the five Sylow four-groups
gives the letter action and a permutation commuting
with $A_B$ must fix every letter. The action on
the triple $d,u,v$ has already been aligned by §4.

We write the next permutations as maps composed from
right to left. Fix $b_1,b_2\in B$ distinct. For
$w\in(B-\{b_1,b_2\})\cup\{d\}$ take
$p_w=(b_1\,b_2\,w)$ in $L_j$. For $u\in A$ put
$$
          p_u=x p_d x^{-1},\qquad x=(d\,u\,v)\in L_i,
                              \quad v\in A-\{u\}.             \tag{6}
$$
This does not depend on $v$. For another choice $x'$
the element $x'^{-1}x$ fixes $d$ and belongs to $A_A$,
which centralizes $L_j$. In $L_s$ the element (6)
is $(b_1\,b_2\,u)$. For distinct $u,v\in A$ use
the same $L_s$ with the two choices $x,x^{-1}$ to
check the relation on $p_u,p_v$. Thus all the
common-pair relations hold, giving
$$
              H_d=A_{A\cup B\cup\{d\}}                     \tag{7}
$$
inside $HT/T$, by the presentation in
[Alternating §5](Alternating.md#5-constructing-a-larger-alternating-group)
and simplicity. This is an identification including
the actual copies $A_{A\cup\{d\}}$ from $L_i$ and
$A_{B\cup\{d\}}$ from $L_j$. For the first assertion
use the triples on $d,u,v$ as $u,v$ vary. Each is
already identified in $L_s$, since the five generators
in (6) and (5) on $B\cup\{d,u,v\}$ give that entire
$A_7$ by the same presentation. The second assertion
is immediate from the original generators. In particular
$H_d$ is generated by these two alternating groups
meeting in the single letter $d$.

## 6. Aligning the three copies of nine letters

First,
$$
                         C_{HT/T}(H_d)=1.                     \tag{8}
$$
An element centralizing $H_d$ centralizes $V_i,V_j$,
so normalizes both components. Its action on $L_i$
centralizes $A_{A\cup\{d\}}$ pointwise, so only a
transposition of $e,f$ could remain. By (2) its action
is even since it centralizes $V_i$. Thus it belongs
to $K_i$ and by symmetry also to $K_j$. This proves (8).

For two-element sets $\{a,a'\}\subset A$ and
$\{b,b'\}\subset B$ take the involutions
$$
          X=(a\,a')(e\,f)\in L_i,\qquad
          Y=(b\,b')(e\,f)\in L_j .
$$
They commute by §4. On $H_d$ they induce the separate
transpositions $(a\,a')$ and $(b\,b')$ by the two
generating groups of (7). Their product is therefore
the **actual** mixed double
$$
                          (a\,a')(b\,b')\in H_d               \tag{9}
$$
by (8). Replacing $(e\,f)$ by either other
transposition of $D$ in both formulas has no effect
on the product. Indeed both factors are then
conjugated by a common rotation of $D$ and the product
centralizes that rotation since each factor inverts it.

Thus the same mixed double occurs in all three copies
$H_d$. Its attachment determines its whole regular
four. More explicitly in each $H_d$ it is conjugate
to a member of $V_i$ by an element carrying the
four-set $B$ onto the support of (9). The transported
$V_i$ is precisely the regular four on that support.
The involution has only one attachment, also in
the quotient by the uniqueness of its lift over
$T$, so the transported four is independent of $d$.
Here conjugation by $H_d$ stays among points of
$\Sigma$ since $H$ preserves $\Sigma$.

In each $H_d$ the groups $A_A,A_B$ and that mixed
four generate $A_{A\cup B}$. Indeed a second double
in the four carries two letters of $A$ to $B$,
so conjugating $A_A$ by it gives an alternating
group on four letters meeting both original blocks.
Thus the three copies of $A_{A\cup B}$ coincide.
Their labels agree too. The discrepancy would be an
automorphism of $A_8$ fixing $A_A,A_B$ pointwise,
hence a permutation centralizing both, necessarily
the identity. This step needs both mixed pairs
in the regular four, since the single double (9)
alone would preserve the partition.

Now take the common-pair generators on all eleven
letters through $b_1,b_2$. Those from $A\cup B$ are
in this common $A_8$, and those indexed by $D$ are
in $L_j$. All relations involving one index from
each set hold in the relevant $H_d$. This gives a
group $H_*=A_{11}$ containing the three copies
$H_d$ and $L_j$. It contains $L_i$ since the
$A_{A\cup\{d\}}$ as $d$ varies generate $L_i$.
Every other component in $\Sigma$ lies in $H_*$
as well. Along any path a component already reached
is transitive on its neighbors, one of which is
already present. Start with the original edge
$i,j$. This proves $HT/T=H_*$.

## 7. The central kernel and exhaustion

Return to $G$. The group $H$ is perfect, being
generated by perfect groups, and $H\cap T$ is an odd
central subgroup with quotient $A_{11}$. The center
is exactly this kernel since the quotient is
centerless. By [Covers §2](Covers.md) a perfect
central cover here has kernel of order at most two.
Thus $H=A_{11}$ and in particular the original
centers of the components are trivial.

Its centralizer in $G$ is $C_i\cap C_j=T$, since
$T$ centralizes the whole generated group. Also
$N_i\le N_G(H)$ as observed in §3. For any double
in $V_i^\#$ the centralizer is in $N_i$ by attachment.
This is a double on the eleven letters by (7).
The [short overgroup test](ShortOvergroup.md)
now gives $G=H$. The centralizer of $A_7$ in that
alternating group is precisely $A_4$ on the other
letters. This proves S7.

All orbits of components are coset lists bounded by
$|G|$, and all subgroup projections and graph paths
can be taken on tables of that size. The only new
presentation tests have at most eleven letters.
The paired permutation bound and output construction
in [Alternating §§5–6](Alternating.md) apply unchanged.
There is no smaller-section or character-table input.
