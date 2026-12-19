# An abelian Sylow subgroup of rank at least four

## 1. The remaining case

Continue [AbelianSlots](AbelianSlots.md). Here $G$ is simple,
$P$ is an abelian Sylow 2-subgroup, $A=\Omega_1(P)$ has
rank $r\ge4$, and we suppose some involution centralizer
is nonsoluble. We derive a contradiction. Together the two
papers prove the reduction of AbelianSlots §1. In particular
every finite nonabelian simple group with abelian Sylow
2-subgroup of rank at least four is $\operatorname{PSL}_2(2^r)$.

Retain $H_x=C_G(x)$, $U_x=O(H_x)$ and $X_x=H_x/U_x$ with
map $\pi_x$, for $x\in A^\#$. The decomposition from
AbelianSlots (8) is
$$
             A=A_0\oplus\bigoplus_{V\in\mathcal V} V,\qquad
             B_V=A_0\oplus\bigoplus_{W\ne V}W.                 \tag{1}
$$
The set $\mathcal V$ is nonempty. Each $B_V$ has rank at
least two. Write $x_V$ for the coordinate of $x$ in $V$.
For $b\in B_V^\#$ there is a component $J_{V,b}$ of $X_b$
with moving space $V$ and fixed summand $B_V$. Use the
identifications of AbelianSlots §4 to write it abstractly
as $J_V$. Its simple type does not depend on $b$. The only
other components possible at a point $x$ are the internal
factors of AbelianSlots §5 from dimension-three summands
with $x_V\ne1$.

We shall distinguish the subcollection
$$
       \mathcal T=\{V\in\mathcal V:\dim V=2,\
             J_V=\operatorname{PSL}_2(q_V),\ q_V>5\}.
$$
Here $q_V\equiv3,5\bmod8$ is odd. Only these summands can
contribute an odd torus to the comparisons below. We
require no splitting of any $U_x$.

## 2. The action seen at another point

For $x,b\in A^\#$ the group $C_{U_x}(b)$ has odd normal
image in $C_{X_b}(x)$, by the common-centralizer maps.
This also holds at $x=b$, with trivial image. We describe
the action of this image on the components at $b$.

First it preserves each component $J$. Indeed the members
on which $x$ acts trivially are centralized by the odd
normal subgroup, since their product is normal in the
centralizer, and is a direct product of nonabelian simple
groups. On each other $J$ the action of $x$ is inner by
a nonidentity involution $u_J\in J$. The $u_J$ are permuted
by $C_{X_b}(x)$ because the decomposition in
AbelianSlots (6) is invariant, and they generate a normal
elementary abelian subgroup of that centralizer. The odd
normal subgroup centralizes it, so cannot move any of the
corresponding components.

For a component $J$ of rank at least three, the odd
image acts trivially. When $u_J\ne1$, commutation with
$C_J(u_J)$ follows since the commutator lies in the odd
normal image and in $C_J(u_J)$, whose odd core is trivial.
Now use AbelianSlots (4) on automorphisms. The same
conclusion holds for $\operatorname{PSL}_2(5)$ since its
involution centralizer in the full automorphism group is
a 2-group, by III.8.

For an internal component from a dimension-three summand
$V$, choose $c\in B_V^\#$. This $c$ centralizes the
internal component at $b$ in the quotient. Hence the
action of $C_{U_x}(b)$ there is already supplied by
$C_{U_x}(b,c)$, lifting fixed representatives in an odd
group. But at $c$ these elements centralize the full
component $J_{V,c}$, by the preceding paragraph. In the
common comparison of $b,c$ they therefore centralize its
retained simple factor. This gives trivial action on the
internal component at $b$, since the common odd quotient
is injective there. Thus internal four-groups require
no additional torus coordinates.

Fix $V\in\mathcal T$ and $b\in B_V^\#$. For each
$x\in A^\#$ we have obtained an action
$$
          f_{x,V,b}:C_{U_x}(b)\longrightarrow
                          \operatorname{Aut}(J_V).           \tag{2}
$$
Use left conjugation for actions. This action is trivial
if $x_V=1$. It is equivariant for $A$ acting on the
target by conjugation by its $V$-coordinate. For two
choices $b,c$ the actions agree on $C_{U_x}(b,c)$
by the simultaneous identifications in AbelianSlots §4.
In fact this is true for the action of any element of
the common centralizer preserving the indicated components.

## 3. A homomorphism on the whole odd group

For fixed $x,V$ put $B=B_V$, $U=U_x$. All actions (2)
agree on $C_U(B)$, defining a map $f_0$ there. We claim
that there is a unique homomorphism
$$
              f_{x,V}:U_x\longrightarrow
                           \operatorname{Aut}(J_V)            \tag{3}
$$
extending all the maps (2). Indeed use the fixed-subgroup
identity of [WeakBalance §§1–2](WeakBalance.md)
$$
 C_{[U,B]}(B)=\left\langle C_{[C_U(D),B]}(B):
                          D\text{ a hyperplane in }B\right\rangle.
$$
Each $D$ contains a nonidentity $b$. The map (2) kills
$[C_U(b),B]$ since the action of $B$ on $J_V$ is trivial.
Thus $f_0$ kills the displayed fixed subgroup. Since
$U=[U,B]C_U(B)$ by odd fixed-point lifting, $f_0$
extends through $U/[U,B]$. On $C_U(b)$ it agrees with
(2) by the same decomposition there. Uniqueness follows
from generation by $C_U(b)$ for $b$ in a four in $B$.
This proves (3) including the case $\dim B=2$.

We shall use repeatedly the identity for $b\in B_V^\#$,
$$
  U_x=[U_x,b] C_{U_x}(b),\qquad
  [U_x,b]\le\ker f_{x,V}.                                    \tag{4}
$$
Consequently an element of $H_x$ fixing just one such
$b$ and preserving $J_{V,b}$ at $b$ normalizes
$\ker f_{x,V}$. On the fixed group in (4) this follows
by conjugation in the automorphism group, and the
commutator subgroup is preserved. If the element acts
trivially on $J_{V,b}$ it preserves the value of (3) on
every member of $U_x$. Also $f_{x,V}$ is $A$-equivariant,
with the action described after (2).

## 4. The balanced kernels

Set
$$
        Y_x=\bigcap_{V\in\mathcal T}\ker f_{x,V}\ \le U_x,
        \qquad W=\langle Y_x:x\in A^\#\rangle.                \tag{5}
$$
An empty intersection means all of $U_x$. For distinct
$x,y$ the image of $C_{Y_x}(y)$ in $X_y$ centralizes
all components by §2 and (2)–(3). It also centralizes
$O_2(X_y)$, since this subgroup is abelian and centralized
by $x$ and the image of $C_{U_x}(y)$ is odd normal in
$C_{X_y}(x)$. By the centralizer calculation in
AbelianSlots §3 the image is trivial. Thus
$C_{Y_x}(y)\le U_y$.

For $V\in\mathcal T$ apply four-group generation to
$C_{Y_x}(y)$ under $B_V$. On members fixed by a nonzero
$b\in B_V$ the values of (3) for $x$ and for $y$ agree,
since both are the action on $J_{V,b}$. One is trivial.
This proves $C_{Y_x}(y)\le Y_y$. Hence by the completion
in AbelianSlots §1,
$$
           |W|\text{ is odd},\qquad C_W(x)=Y_x,\qquad
           W=\langle Y_b:b\in B^\#\rangle
                    \quad\text{for every four }B\le A .       \tag{6}
$$
The definitions are transported by $N_G(P)$ so it
normalizes $W$.

Put $M=N_G(W)$. We claim that
$$
                            U_x\le M\qquad(x\in A^\#).         \tag{7}
$$
First $C_G(A)\le M$. Its elements preserve each $J_{V,b}$
because they fix the actual nonidentity elements of $V$
in that component. Now use (4) for every point $x$.

Modulo $Y_x$, the group $U_x$ is generated by the images
of $C_{U_x}(A)$ and $C_{U_x}(B_V)$ for $V\in\mathcal T$
with $x_V\ne1$. To see this, embed the quotient in the
product of the targets of (3). The $A$-fixed elements
lift into $C_{U_x}(A)$. By (1) the commutator subgroup
with $A$ is generated by displacements with the individual
$V$'s in this list, because the other summands act
trivially. Each such displacement has only its $V$-coordinate
possibly nonidentity, so is fixed by $B_V$ and lifts into
$C_{U_x}(B_V)$. This proves the generation assertion by
the fixed-point decomposition of the odd quotient.

For $h\in C_{U_x}(B_V)$ with $x_V\ne1$, the element $h$
centralizes also $x_V$ since it centralizes $x$. To show
that it normalizes $W$ it suffices by (6) to treat $Y_b$
for $b\in B_V^\#$. In (5) at $b$ the coordinate $V$ is
trivial. For each other $V'\in\mathcal T$ we have
$x_V\in B_{V'}^\#$ and $V'\le B_V$. Thus $h$ fixes
$x_V$ and preserves $J_{V',x_V}$ by fixing $V'$ pointwise.
Apply (4) to $Y_b$ with this fixed point for every
$V'$. This proves (7) since $Y_x\le W$.

## 5. The normalizer of the completion

For any component at $s$ with pair $(T,B)$, its whole
image is supplied by elements of $C_G(B)$. Indeed
$s\in B$ and in $X_s$ the component centralizes $B$.
Lift fixed representatives as for the simultaneous
comparison in AbelianSlots §4. In order to have $H_s\le M$
it suffices by (7) and AbelianSlots (6) to supply each
component by elements in $M$, since $N_{H_s}(P)\le M$
and the Sylow normalizer lifts through $U_s$.

For a maximal pair $(T,B_T)$, we have
$$
    C_G(B_T)\le M\quad\text{if}\quad
    B_T\cap B_V\ne1\text{ for all }V\in\mathcal T,\ V\ne T .
                                                               \tag{8}
$$
In fact for $b\in B_T^\#$, only these other coordinates
can matter in $Y_b$. For such $V$, each element of
$C_G(B_T)$ fixes $V$ pointwise, and therefore preserves
$J_{V,c}$ for $c\ne1$ in the indicated intersection.
Apply (4) and then (6). For an internal component under a
three-space $T$, its fixed summand $B$ contains $B_T$
and one extra nonzero vector of $T$. This vector lies in
every $B_V$ for $V\in\mathcal T$, and $B$ contains each
such $V$. The same proof gives $C_G(B)\le M$.

If (8) applies throughout, all $H_s$ are in $M$. This
forces $W=1$ by the graph argument of AbelianSlots §1,
since some $H_s$ is nonsoluble.

The only exception to (8) has
$$
                  A=T\oplus V,\quad V\in\mathcal T,\quad
                  T,V\text{ the two maximal summands}.        \tag{9}
$$
In this case neither can be interchanged by the odd
automizer of $P$. We first show that
$$
         H_y\le M\quad(y\in T^\#),\qquad
         H_z\le M\quad(z_T,z_V\ne1).                           \tag{10}
$$
For the second assertion only internal components can
occur. For the first we must in addition supply $J_{V,y}$.
This follows from (8) unless $T\in\mathcal T$ as well.
In that last case $C_G(T,u)\le M$ for each $u\in V^\#$.
Indeed use (6) on $T$ and (4) for the only coordinate $T$
at its nonzero points, with the additional fixed vector
$u\in B_T^\#$. The images of these groups supply
$C_{J_{V,y}}(u)$ by simultaneous fixed representatives.

We verify that the three centralizers generate
$J_{V,y}=\operatorname{PSL}_2(q)$ for $q=q_V>5$.
Write $L$ for the generated subgroup. It contains $V$,
and $N_{\operatorname{PSL}_2(q)}(V)$ normalizes $L$ and
induces a three-cycle on $V$. Also $L$ contains a
nontrivial odd torus at each involution of $V$. By the
four-group argument of [EightBalance §§2–3](EightBalance.md)
it has a characteristic simple subgroup
$J=\operatorname{PSL}_2(a)$ containing $V$ as Sylow,
with $L/J$ odd. Each odd torus is inverted by another
member of $V$, so lies in $J$ by commutation. Hence
$q-\epsilon\le a-\delta$ by centralizer orders, where
$\epsilon,\delta$ are the signs of $q,a$ modulo four.
If $a<q$ we need $a=q-2$. But $q\ge11$ and
$q(q+1)<2(q-2)(q-3)$, so the ratio of the two simple
orders is strictly between one and two. This is impossible
for a subgroup. Thus the three centralizers generate the
whole simple group, proving (10).

Choose $x\in V^\#$ and $y\in T^\#$. No conjugate $x'$
of $x$ can be conjugate to $y$ by fusion on $P$. Hence
$y x'$ has even order $2d$, since two involutions with
odd product are conjugate. Its 2-part has order at most
two, because an inverting involution together with that
2-part generates a 2-group, necessarily abelian. Thus
$d$ is odd. The involution $z=(yx')^d$ centralizes both
factors, and $yz$ is conjugate to $x'$ by the elementary
dihedral calculation. In $H_y\le M$ put $z$ into $P$.
Then $yz$ lands in $V^\#$ by fusion control. Thus $z$
has both coordinates nonidentity in these coordinates,
so $H_z\le M$ by (10) and conjugation inside $M$. We
obtain $x'\in M$ for every conjugate of $x$. This
forces $M=G$, again giving
$$
                                  W=1 .                      \tag{11}
$$

## 6. Disjoint supports

It follows from (11) that the combined map (3) on each
$U_z$ is injective. Suppose there are two nonzero
summands $A',A''$ of $A$ with $A=A'\oplus A''$ obtained
by partitioning (1) and preserved by $L=N_G(P)/C_G(P)$.
For $x\in (A')^\#$ and $y\in (A'')^\#$ take an arbitrary
conjugate $x'$ of $x$. As at the end of §5 we have
$$
         |yx'|=2d,\qquad d\text{ odd},\qquad z=(yx')^d
$$
and $yz$ is conjugate to $x'$ inside $H_z$. Adjust
inside $H_y$ to have $z\in A$. Then $yz\in A'$ by
fusion. In particular on each $V$ the coordinate of $y$
is either trivial or equal to that of $z$.

The image of $y$ in $X_z$ lies in $O_2(X_z)$. Indeed
it centralizes every full component there, since $z_V=1$
implies $y_V=1$. It centralizes each internal component
as well since the internal fixed summand contains
$\langle z_V\rangle$ along with $B_V$. Use AbelianSlots
(6). The same holds for $x'$ by conjugacy from $yz$.
Consequently $yx'=za$ for $a\in U_z$, since this product
maps into a 2-group.

But $y$ centralizes $U_z$. Under each map (3) the
conjugation action is either trivial or the one induced
by $z$, which centralizes $U_z$. Use injectivity of
the combined map. Thus $a$ is centralized by $y$,
whereas $y$ inverts $yx'$. Hence $a=1$ and $y$ commutes
with $x'$. This holds for all conjugates of $x$, contrary
to simplicity.

We conclude that $A_0=1$ and $L$ is transitive on
$\mathcal V$. There is more than one summand since each
$B_V$ is nontrivial, and the orbit has odd cardinality.
Hence there are at least three summands. In particular
for two distinct summands $V,T$ the common complement
$B_V\cap B_T$ contains a four.

## 7. Actual components on the separate summands

For $V\in\mathcal V$ put
$$
                          K_V=C_G(B_V)^{(\infty)},
$$
where the superscript denotes the terminal derived
subgroup. For any $b\in B_V^\#$,
$$
                             \pi_b(K_V)=J_{V,b}.              \tag{12}
$$
Indeed $C_G(B_V)$ maps onto $C_{X_b}(B_V)$ by the
simultaneous lifting argument. The latter group contains
$J_{V,b}$. Its intersection with each other component is
soluble, since $B_V$ contains that component's whole
Sylow subgroup and the centralizer of an abelian Sylow
subgroup has a normal odd complement by transfer.
The remaining quotient is soluble by AbelianSlots (6),
proving (12).

In fact
$$
                           [K_V,U_b]=1
                         \qquad(b\in B_V^\#).                \tag{13}
$$
In (3) for $U_b$ the coordinate $V$ is trivial if
present. For another coordinate $T$, choose a nonzero
$c\in B_V\cap B_T$. The group $K_V$ centralizes $c$,
and has image $J_{V,c}$ there by (12), centralizing
$J_{T,c}$. By (4) it fixes each value of $f_{b,T}$.
Thus (13) follows from (11). In particular $K_V$ is the
terminal derived subgroup of $\pi_b^{-1}(J_{V,b})$,
since this preimage is $K_V U_b$, with $U_b$ soluble,
$K_V$ perfect and the two commuting. It is quasisimple
with odd central kernel. This is where actual lifting
is obtained.

For $V\ne T$ choose $b\in(B_V\cap B_T)^\#$.
Both groups $K_V,K_T$ are in $H_b$ and their images
commute. Each normalizes the other by the terminal
derived description, so their commutator lies in both
and in $U_b$. As $U_b$ centralizes them, each displacement
on one by a member of the other is a homomorphism into
its center. Perfectness gives
$$
                             [K_V,K_T]=1.                    \tag{14}
$$

## 8. The last normalizer

Let $N$ normalize the product of the $K_V$, taking its
full normalizer in $G$. This product is nontrivial and
proper by (12) and (14) since there are at least two
nonabelian commuting factors and $G$ is simple.
The group $N$ contains $N_G(P)$ by (1).

We have $U_x\le N$ for every $x$. Indeed by the
generation in §4 and (11) it suffices to take $C_{U_x}(A)$
and $C_{U_x}(B_T)$ for the indicated $T$. The first
normalizes every $K_V$ by definition. The second normalizes
$K_T$. For each $V\ne T$ take $b\in(B_V\cap B_T)^\#$.
The second group lies in $H_b$ and fixes $V$ pointwise,
so preserves $J_{V,b}$ there. By the terminal derived
description it normalizes $K_V$ as well.

At $x$ the full components for $V$ with $x_V=1$ are
supplied in $N\cap H_x$ by (12). To supply an internal
component under a three-space $V$, take $b\in B_V^\#$.
The group $K_V$ is normalized by $x$, which centralizes
$B_V$. Its fixed group $C_{K_V}(x)$ maps onto
$C_{J_{V,b}}(x_V)$ by odd fixed-point lifting. Hence
$C_{K_V}(x)^{(\infty)}$ supplies the internal simple
factor there. By the comparison of $x,b$ this perfect
subgroup has image in $X_x$ mapping onto the desired
component modulo $O(C_{X_x}(b))$. The component itself
is present in $C_{X_x}(b)$ and centralizes that odd core,
since it is a factor of the terminal derived group there.
Indeed the odd core centralizes the whole such product
by normality and trivial intersection. Therefore the
preimage of its image is the component times the commuting
soluble kernel. Our perfect image equals the component
itself.

This puts every $H_x$ in $N$ by the generation argument
at the start of §5. The proper subgroup $N$ now gives the
same graph contradiction as in AbelianSlots §1. This
completes the reduction.

## 9. Uniformity and scope

Induct through the orders of the simple sections of the
original finite table. The alternatives in AbelianSlots §1
are bounded tests. In (1) of that paper all fields have
orders bounded by the group order, and an involution
centralizer is compared by a finite isomorphism list.
The rank-three case uses [EightBalance](EightBalance.md)
as a separate theorem with its own bounded induction.
The rank-two theorem of III uses no assertion here.
The rotation and eigenspace arguments in
[AbelianFusion](AbelianFusion.md) have the finite bounds
specified there. All the centralizer comparisons use
subgroups and images of the input table, each homomorphism
(3) is a finite table of automorphisms determined by
fixed-group values, and terminal derived series take at
most the ambient order in strict steps. These are the
bounded operations of I.1–3. The odd completion uses the
rank-three theorem [OddSpan](../../B4/OddSpan.md) and the
fixed-subgroup identity of [WeakBalance](WeakBalance.md).

No classification input on proper sections has been
assumed apart from the preceding parts. The only remaining
recognition problem in the reduction is the elementary
eight with nonsoluble involution centralizers of the
explicit form AbelianSlots (1).
