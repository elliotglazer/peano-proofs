# Larger rank-one centralizers in short alternating degree

## 1. The odd-center hypothesis

Let $G$ be finite nonabelian simple. Suppose $L$ is
a standard component with $L/Z(L)=A_m$ for $m=5,6,7$,
$|Z(L)|$ odd, and $r_2(C_G(L))=1$. Write $C=C_G(L)$.
We prove the following.

**Theorem SR.** In degrees five and seven a Sylow
two-group of $C$ has order two.

We also prepare the inner-pair argument in degree
six. The assumption here is an **actual** normal
perfect cover in an involution centralizer. This
matters in the seven-letter argument.

Take an involution $t\in C$, and write
$$
         H_t=C_G(t),\quad B_t=O(H_t),\quad
         X_t=H_t/B_t,\quad L_t=LB_t/B_t,\quad Q_t=C_{X_t}(L_t).
$$
Here $O$ denotes the largest normal odd-order subgroup.
We have $L\lhd H_t$ by uniqueness of attachment.
Thus $LB_t$ is normal there and $L\cap B_t=Z(L)$,
since this center is odd and characteristic and
the quotient $A_m$ is simple nonabelian. Further
$[L,B_t]=1$ since the commutators are central in
the perfect group $L$. The same displacement
argument shows $Q_t=C_C(t)/B_t$. Indeed a member
of $H_t$ acting trivially on $L/Z(L)$ acts trivially
on $L$. We have
$$
      Q_t\lhd X_t,\qquad O(Q_t)=1,\qquad
               r_2(Q_t)=1,\qquad |Q_t|_2=|C|_2 .               \tag{1}
$$
A Sylow two-subgroup of $C$ through $t$ centralizes
$t$, since otherwise its center supplies a second
commuting involution. Passage through an odd kernel
preserves Sylow two-groups. In particular $t$ is the
unique involution of $Q_t$, identifying it with its
image. Transport this notation to every conjugate
of $t$. Write $\pi_t$ for the action of $X_t$ on
$L_t$ and call a member of $H_t$ inner at $t$ if
its action is inner.

## 2. A commuting pair with inner action

Assume $|C|_2\ge4$. There is a conjugate
$d\in H_t$ of $t$ with $d\ne t$, inner at $t$.
In degrees five and seven this is precisely the
argument of [Roots §4](Roots.md), since every
odd involution on the letters has a different
commuting alternating conjugate. We check that
the same proof applies to degree six. The outer
group has exponent two. Its involutory representatives
are the odd letter involutions and the outer
projective linear involutions of [Six §2](Six.md).
The latter too have different commuting inner
conjugates. In $\operatorname{PGL}_2(9)$ each has
a dihedral centralizer of order twenty, with the
given involution at the center. Among the ten
reflections five have the outer determinant class.
All outer linear involutions are conjugate under
$\operatorname{PSL}_2(9)$, since their trace-zero
representatives are conjugate up to scalar and the
projective centralizer contains an outer element.

For clarity, a distinct commuting conjugate exists
by [III.1, r01:isolated](../../RankTwo/01-isolation.tex).
If all such pairs act by outer automorphisms, choose a
Sylow two-group $P$ of $Q_t$ normalized by $d$.
If $C_P(d)$ has order greater than two then it
contains a square root of $t$. Lifting through the
odd kernel of $H_t$ gives a root in $C_G(t,d)$
as in Roots §2. But then $t$ acts by an inner
automorphism at $d$ since the outer group has
exponent two. Hence $C_P(d)=\langle t\rangle$.
The even number of cosets of this subgroup in $P$
gives another fixed coset, whose representative
conjugates the image of $d$ to that of $dt$.
By lifting, $dt$ is conjugate to $t$. This holds
for every distinct commuting pair in the class.

Now choose an $L_t$-conjugate of the image of $d$
with a different commuting action as above.
The two images commute since their commutator
belongs to $L_t$ and centralizes $L_t$. Lift the
second to an involution $d'$ in $C_G(t,d)$ by
Sylow adjustment as in Roots §1. Then $dd'$ is
conjugate to $t$ by the previous paragraph yet
induces a nonidentity inner automorphism at $t$.
This proves the assertion.

Fix such an inner pair, and use
$$
       F=C_G(t,d),\quad J=F/O(F),\qquad
                  Y_t=C_{X_t}(\bar d),\quad
                  Y_d=C_{X_d}(\bar t).
$$
The bars indicate the respective quotients.
As in [Roots §2](Roots.md), the image of $d$
in $X_t$ is $a t^\epsilon$ with $a\in L_t$
a double. The image of $t$ in $X_d$ is inner
since a root in $Q_t$ lifts through the odd
kernel to a root in $F$. Write this image as
$b d^\delta$ with $b\in L_d$ a double. The
maps from $F$ onto $Y_t,Y_d$ have odd kernels.
Both $Q_t$ and $Q_d$ embed in $J$ as normal
subgroups by (1). Their intersection is trivial,
since an even intersection would identify the
two distinct involutions and a normal odd
intersection is trivial. In particular
$$
            [Q_t,Q_d]=1\text{ in }J .                         \tag{2}
$$

## 3. Four moved letters

In this and the next section take $m=5$ or $7$.
The image of $Y_t$ on the four letters moved
by $a$ lies in the dihedral group of order eight
centralizing $a$. It thus factors through $J$.
The induced action of $Q_d$ there is faithful.
Its kernel is odd, since $d$ acts as $a$, so
the kernel is trivial by (1). A subgroup of the
dihedral eight of order at least four with only
one involution is the rotation group. Thus
$$
                 Q_t\simeq Q_d\simeq C_4 .
$$
Choose $u$ the unique involution lift in $L$
of either of the two other doubles on those same
four letters. It centralizes $d$ and hence belongs
to $F$. Indeed $d$ acts on $L$ by the double $a$,
whose lift as an involution in $L$ is unique by
centrality of the odd kernel. Thus it fixes the
unique chosen lift $u$ as well.

On the four moved letters $u$ inverts the rotation
group. It therefore inverts $Q_d$ in $J$. Hence
$u$ induces an odd permutation at $d$. Otherwise
its image in $Y_d$ would lie in $L_d\times Q_d$,
which centralizes $Q_d$. On the four letters moved
by $b$ at $d$, however, $u$ centralizes the rotation
group induced by $Q_t$, since $u\in L$. Being an
involution, it acts on these four letters as the
identity or $b$. Both are even. This is already
impossible for $m=5$, which leaves just one spare
letter.

## 4. The spare triple

For $m=7$ the involution $u$ must therefore act at
$d$ as a transposition on the three spare letters
of $b$. In $Y_d$ the rotations of these three
letters form a normal group of order three. Indeed
they lie in $L_d$ and are normalized by the full
permutation centralizer of $b$. Thus they lie in
$O(Y_d)$ and are inverted by $u$.

We claim instead that $u$ centralizes all of $O(F)$.
Project at $t$. The odd image of $O(F)$ on the
letters of $L_t$ is contained in the spare rotations
at $a$, since the centralizer on its four moved
letters is a two-group. Thus each member of $O(F)$
acts on $L/Z(L)$ as a permutation centralizing the
double below $u$. It fixes $u$ by uniqueness of
the involution lift. This proves the claim. But
$O(F)$ maps onto $O(Y_d)$, since the surjection has
odd kernel. This contradicts the inversion just
obtained and proves SR.

Here the spare-rotation argument uses the actual
lift $u$ inside a normal perfect group. It makes
no assertion that a lift through a noncentral
odd kernel would behave the same way. The reasoning
requires only the bounded group operations of
[Roots §5](Roots.md), the six-letter and nine-element
field tables, and the stated versions of Sylow
conjugacy and isolation. It does not identify an
ambient group from its order.
