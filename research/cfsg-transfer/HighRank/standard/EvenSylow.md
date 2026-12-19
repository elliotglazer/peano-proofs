# A common translation group and its shears

Assume the hypotheses of [EvenFour](EvenFour.md), in
particular $q=2^f\ge8$. Thus no involution in a
component $L_i$ is attached. Every four in
$C_i\cap N_j$ for $i\ne j$ acts faithfully on
$L_j$ by translations, and at least one such
four exists.

## 1. The common subgroup

Take such a four. Its action on $L_j$ gives a full
translation group $P_j$ as in EvenFour (2). Write
each member as $x v$ with $x\in P_j$, $v\in C_j$.
Here $x\in N_i$ since $P_j$ centralizes the four.
The second coordinates form a four in $C_j\cap N_i$,
since no nonidentity member of the original four
lies in $L_j$. Hence we have the symmetric conclusions
at $i$ and a full translation group $P_i$. Both
are normal in $N_i\cap N_j$ by their uniqueness in
the corresponding intersections with $L_i,L_j$.

The action of $P_i$ on $L_j$ is faithful by
nonattachment. It is the full $P_j$ by EvenFour (3)
and normalization of that group. Thus $P_i,P_j$
commute, and the analogous action in the reverse
direction is also onto. We claim
$$
                           P_i=P_j=V .                          \tag{1}
$$
If $x\in P_i-P_j$, let its action on $L_j$ be
conjugation by $p\in P_j^\#$. Then $y=xp$ is
a nonidentity element of $C_j\cap N_i$. On
$L_i$ it acts by a nonidentity translation
$b\in P_i$, so $by$ is an involution in $C_i$.
The torus of $L_i$ centralizes $by$ and scales
$b$. Since their product $y$ is attached,
all products of $by$ with nonzero members
of $P_i$ are attached. If $x=b$ then $p=by$ is attached,
impossible. Otherwise $p=(xb)(by)$ is attached
as well. This proves (1).

Every member of $C_i\cap N_j$ centralizes $V$.
Its action on $L_j$ belongs to the translation
group, since the full centralizer of that group
in the semilinear group consists of translations.
Removing the translation gives an element in
$C_j\cap N_i$ and this construction in reverse is
its inverse. It gives an isomorphism between these
two intersections which changes each element by
a translation in $V$. Thus for a Sylow group
$U$ of the first intersection and its image
$U'$ in the second we have
$$
         E=V\times U=V\times U',\qquad
         h=|U|=|U'|=2^d,\quad 2\le d\le f .                    \tag{2}
$$
Here $U$ is elementary by the faithful action on
$L_j$ at two. In fact $U$ is Sylow in $C_i$.
Otherwise take a strictly larger two-group in
$C_i$ normalizing $U$ by normalizer growth.
It fixes a nonzero member of $U$ by parity.
Since it centralizes $V$, it fixes also the
corresponding nonzero member of $U'$ and thus
normalizes $L_j$, contrary to the Sylow choice.
The other assertion follows by symmetry.

All pairs of a Sylow subgroup of $C_i$ and a
Sylow subgroup of $L_i$ are conjugate at a
given point, since the groups commute. All such
pairs over all points are conjugate by point
transitivity. Thus the conclusions about $E$
apply to **every** such pair.

## 2. The graphs and the scalar group

Identify $V$ with the additive group of $K=\mathbb F_q$
using $L_i$. The graph $U'$ over $U$ is given by
an injective linear map into $V$, since different
attachments meet trivially at two. Identify $U$ by
this map with an additive subgroup $A$ of $K$,
rescaling the coordinates so $1\in A$. Use the order
$(u,v)$ of coordinates in $A\times K=E$. Thus
$U=U_0$, $U'=U_1$ in the list
$$
                    U_c=\{(u,cu):u\in A\},\quad c\in K .       \tag{3}
$$
All $U_c$ are attachment groups, by scaling in $L_i$.
Their nonzero elements partition $E-V$. Different
groups in the list have different attachments since
the groups have the full Sylow order of $C_i$ and
commute. All members of $V^\#$ are unattached by
EvenFour. This proves that the normalizer of $E$
preserves $V$ and permutes precisely these graphs.
The translation group $V$ is contained in the
component at every one of these attachments by
the same scaling.

Consider the action of $B=N_G(E)$. On $E$ it
contains **all** the shears
$$
                     (u,v)\longmapsto(u,v+b u),\quad b\in K.  \tag{4}
$$
Here it is important that the two original field
structures on $V$ need not initially coincide.
A transformation arising from $B$ and acting
trivially on $E/V$ has the form
$(u,v)\mapsto(u,\beta(v)+a u)$ by the image of
$U_0$. The invertible binary map $\beta$ satisfies
$\beta(cu)=\beta(c)u$ for all $c\in K,\ u\in A$,
since it carries each graph to a graph after
subtracting $a u$, and $1\in A$. In particular
$\beta$ commutes with multiplication by any element
of $A$.

The tori of $L_i,L_j$ normalizing $V$ give two
cyclic groups of this kind, each acting regularly
on $V^\#$ and fixing $U_0,U_1$ pointwise,
respectively. The centralizer on $V$ of such a
regular cyclic group consists of that group itself.
Indeed the image of one nonzero vector determines
a commuting permutation. Choose $c\in A-\{0,1\}$.
Both cyclic groups therefore contain on $V$ the
same operation of multiplication by $c$. On $E$
the two operations are
$$
             (u,v)\mapsto(u,cv),\qquad
             (u,v)\mapsto(u,cv+(1+c)u).
$$
They give a nonzero shear. Scaling by the first
torus gives (4).

After removing a shear, any normalizer element
preserves $U$. It belongs to $N_i$ by attachment,
and its action on $V$ is semilinear by the
automorphisms of $L_i$. Preservation of $U_1$
as a member of the list determines the same
field power on $U$ up to a scalar. Thus the full
action of $B$ is contained in
$$
        (u,v)\longmapsto(a u^\sigma,b v^\sigma+c u^\sigma),
       \quad a,b\in K^\times,\quad a A^\sigma=A,\quad
              c\in K,\quad \sigma\in\operatorname{Gal}(K).      \tag{5}
$$
In particular the group of shears is normal. The
centralizer is
$$
        C_G(E)=E\times T,\qquad T=O(C_{C_i}(U)).
                                                                    \tag{6}
$$
Indeed centralizing $U$ puts a member in $N_i$,
and centralizing $V$ gives a translation there,
leaving a member of $C_{C_i}(U)$. This last
group has central Sylow subgroup $U$ by (2),
so splits as asserted by central Sylow transfer.

## 3. The group above the shears

Take a Sylow two-group $Q$ of the preimage of
(4) in $B$. Then
$$
        |Q|=q^2 h,\quad E\le Q,\quad B=T N_B(Q),\quad
                          N_T(Q)=C_T(Q).                       \tag{7}
$$
Indeed the preimage is $TQ$ and is normal in $B$.
Apply Sylow conjugacy there and use normality
of $T$ for the final equality. The subgroup
$V$ is central in $Q$. The square of an element
inducing a nonzero shear lies in $E$ and is fixed
by that shear, hence belongs to $V$. Thus $Q/V$
is elementary abelian. Squaring into $V$ has
commutator as its polar map. The pairing between
$U$ and $Q/E$ is $u x$ with $x\in K$ the shear
coordinate. In particular $Q'=Z(Q)=V$.

The rotation $(u,v)\mapsto (u,bv)$ on $E$ for a
generator $b$ of $K^\times$ lifts to $N_B(Q)$
by (7). On $Q/V$ it has order $q-1$ since its
$(q-1)$-st power belongs to $E C_T(Q)$. It acts
trivially on $E/V$ and by multiplication by $b$
on $Q/E$. Its displacement is therefore a linear
complement to $E/V$, with coordinate $x$.
On this complement the alternating polar map
vanishes. In the linearized polynomial description
of EvenFour §1 the possible coefficients for
$i\ne j$ would require
$$
                    2^i+2^j\equiv1\bmod(q-1),
$$
impossible since $3\le 2^i+2^j<q-1$.
Consequently the square map on the complement
is additive and commutes with all multipliers,
so it has the form $x\mapsto\gamma x$ for a
single $\gamma\in K$. In the resulting coordinates
on $Q/V$ we have
$$
 \begin{aligned}
          (u,x)^2&=(u+\gamma)x\in V,\\
          [(u,x),(u',x')]&=u x'+u' x\in V .
 \end{aligned}                                                   \tag{8}
$$
Here each formula is independent of the individual
lifts, and $\gamma$ is allowed to lie outside $A$.

If $\gamma\ne0$, the only elementary abelian
subgroup of $Q$ of rank at least $f+d$ is $E$.
Indeed an involution outside $E$ has $u=\gamma$,
if it exists at all. The sum of distinct such
vectors with different $x$ has nonzero square,
and no such vector commutes with a nonzero
element of $E/V$. Hence an elementary group
outside $E$ has rank at most $f+1$.

If $\gamma=0$ the maximal elementary groups
are $E$ and
$$
                    E'=\{u=0\}\quad\text{of order }q^2,         \tag{9}
$$
where the inverse image in $Q$ is intended.
Indeed the square vanishes precisely on those
two axes, and vectors on opposite axes off
zero do not commute. The normalizer of $Q$
preserves $E$ unless $\gamma=0,\ h=q$ and
the two axes are exchanged by some member.

## 4. The Sylow enlargement

In $N_B(Q)$ the action (5) induces on $Q/V$
and on $V$ respectively
$$
        (u,x)\mapsto(a u^\sigma,(b/a)x^\sigma),\qquad
                              v\mapsto b v^\sigma .             \tag{10}
$$
The quotient coordinates follow from conjugating
shears. A possible additional linear term from
$x$ to the first coordinate would by (8) have
to be the constant $\gamma+a\gamma^\sigma$
for all nonzero $x$. There are more than two
elements in $K$, so the constant and the term
both vanish. In particular the square equations
are respected even for $\gamma\notin A$.
The kernel on $Q/V$ is exactly $Q C_T(Q)$.
A kernel element fixes $V=Q'$ pointwise and acts
by a shear on $E$. Now use (6)–(7).

In the exchange case $A=K$, $\gamma=0$. A
map interchanging the axes of $Q/V$ has the
form (10) preceded by interchange of the two
inputs. Indeed the three additive bijections
on the two axes and on the center have to
preserve the product by the commutator in (8).
Normalize the images of one on each axis by
their respective multipliers. The product
identity gives the same additive multiplicative
map on all three spaces. Since (10) already
includes the multipliers on the second axis,
exchange gives all independent multipliers.

Take $S$ Sylow in $N_G(Q)$ with $Q\le S$.
Its quotient $Y=S/Q$ embeds in the product
of the cyclic field group with the group
of order two recording exchange. This follows
from the kernel just computed and oddness of
all multipliers. Every elementary abelian subgroup
of $S$ of rank at least $f+d$ is already in $Q$.
To see this suppose such a group projects
nontrivially. A projected field involution
without exchange fixes at most $\sqrt q$
elements on each of the three coordinates,
since a map $y\mapsto a y^{\sqrt q}$ has at
most that many fixed elements. In the quotient
$Q/V$ its fixed subspace meets any totally
singular subspace in dimension at most $f/2$.
Indeed that subspace is in one axis when
$\gamma=0$, and otherwise is in the first axis
or has dimension at most one. Including $V$
gives rank at most $f$ for the intersection
with $Q$. If an exchange occurs, no nonzero
singular vector of $Q/V$ is fixed by it, so
the intersection lies in $V$. A projection
of rank two includes both an exchange and a
field involution, restricting this intersection
to rank at most $f/2$. Thus the whole elementary
group would have rank at most $f+1$, too small.

It follows that $S$ is Sylow in $G$. When
$\gamma=0$ the elementary subgroups of rank
at least $f+d$ generate $Q$ by (9), so $N_G(S)$
normalizes $Q$. When $\gamma\ne0$ the unique
such subgroup is $E$, so $N_G(S)\le B$.
Then $S\le B$ is Sylow there by (7). Either
case gives the claim by normalizer growth.

## 5. Attachment in the centralizer of $V$

Put $M=C_G(V)$ and $N=N_G(V)$. If an involution
$y\in M$ is attached at $k$, then $V\le L_k$.
Indeed $V\le N_k$, and its action on $L_k$ is
faithful by nonattachment of $V^\#$. By EvenFour
(3) it projects onto a full translation group
$P_k$. Any element of $V^\#$ is thus a nonzero
translation times a member of $C_k$ of order
at most two. If the latter is nonidentity the
product is attached by (2)–(3), applied to a
Sylow group of $C_k$ containing it and to $P_k$.
This proves $V=P_k$.

Consequently $y$ is $N$-conjugate into $U$,
since all pairs of a component and a Sylow group
inside it are conjugate, and $C_i$ then adjusts
the image of $y$ into $U$. Assume first there
is **no exchange**. Then $S\le N$ and $S\cap M=Q$
by (10). In particular $Q/V$ is abelian Sylow
in $M/V$. Fusion between members of $Q/V$
by $N/V$ is controlled by $N_G(Q)/V$. Indeed
the transported Sylow group and $Q/V$ both lie
in the centralizer of the target in $M/V$, and
Sylow conjugacy there makes the adjustment.
Since $N_G(Q)$ preserves $E$, the only attached
involutions in $Q$ are exactly $E-V$ in this
case. If there is an exchange, both $E-V$ and
$E'-V$ consist of attached involutions by transport.
All involutions of $V$ remain unattached.

These arguments determine $Q$, its square map,
the possible enlargements and the attachments in it
without a hypothesis on odd cores of proper sections.
