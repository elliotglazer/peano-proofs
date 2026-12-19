# The two odd kernels on a square projective line

## 1. The groups to be determined

Under [LinePair §§4–8](LinePair.md), $q=r^2$,
$r\ge5$ odd, and the normal simple subgroup of
$X_t$ has an actual normal quasisimple lift
$\mathcal L_t$ of odd center in $H_t=C_G(t)$.
In fact this lift is simple, by
[III.8, r08:central](../../RankTwo/08-four-recognition.tex)
since $q>9$. We write $L_t$ for the actual lift from
now on. It maps isomorphically to the designated
simple group in $H_t/B_t$, where $B_t=O(H_t)$.

Keep the commuting red involutions $t,d$ with
$z=td$ nonred, and put
$$
 E=\langle t,d\rangle,\quad F=C_G(E),\quad
 H_z=C_G(z),\quad B_z=O(H_z),\quad
 m=(r-\delta)_2,\quad k=(r-\delta)/m,\quad
 n=(r+\delta)/2,\qquad r\equiv\delta\bmod4 .
$$
Both $k,n$ are odd and $\gcd(r-\delta,n)=1$.
The capital $D$ in LinePair denoted a dihedral
two-group. Here we use $A_t,A_d$ for those
dihedral groups as in LineSylow and introduce
their larger counterparts
$$
 D_t=C_{L_t}(d),\qquad D_d=C_{L_d}(t).
$$
They are dihedral groups with rotation orders
$(q-1)/2=mkn$. Their rotation subgroups are
$T_t,T_d$ respectively. They contain $A_t,A_d$
as their Sylow groups.

**Theorem LO.** In this notation
$$
 \begin{gathered}
       \langle L_t,L_d\rangle=G,\qquad
                  L_t\cap L_d=B_z,\qquad B_z\simeq C_n,\\
       B_t\le L_d,\quad B_d\le L_t,\qquad
       B_t\simeq B_d\simeq C_k,\qquad
       C_G(L_t)\cong C_{r-\delta} .
 \end{gathered}                                                  \tag{1}
$$
The central product $J_1J_2$ of LinePair (9) lifts to
two commuting actual copies of $\operatorname{SL}_2(r)$
in $H_z$, each with central involution $z$.

## 2. Generation

Set $N=N_G(\langle L_t,L_d\rangle)$. All involutions of
$L_t$ are conjugate under $L_t$. Hence their attached
groups are conjugate to $L_d$ there, showing $H_t\le N$.
More explicitly $H_t$ preserves $L_t$ and sends $d$
to an involution in $L_t$, which suffices. Likewise
$H_d\le N$, and $N_G(E)\le N$ by the two red letters
of $E$.

In fact $H_z\le N$. Use the quotient $\widehat X$
and its normal product $J=\widehat D_1\times\widehat D_2$
from LinePair (7). Its kernel from $H_z$ is $B_z Z$,
$Z=\langle z\rangle$, contained in $N_G(E)$ by LinePair
(10). Let $u$ denote the image of $t$. The image of
$N_G(E)$ is the full centralizer of $u$ by LinePair
(4) and lifting over $O(X)$. The element $u$ has a
nonidentity involution in each coordinate by LinePair
(5). Thus this centralizer contains the independent
centralizers in the two factors, and its product with
$J$ is the full $\widehat X$ by the single class
of involutions in each simple factor and the preserved
pair of factors.

Take the single red element $y=(x,1)$ of LinePair.
Its centralizer in $G$ lies in $N$, since $y$ is
conjugate to $d$ in $L_t$ and $H_d\le N$. The image
of $C_{H_z}(y)$ contains the diagonal $C_J(\widehat{\bar
y})$ by the proof of LinePair (8). That diagonal
generates $J$ together with the separate centralizers
of the two coordinates of $u$. Indeed conjugating
a nontrivial element supported on one factor by the
diagonal gives its whole normal closure in that
simple factor. This proves $H_z\le N$.

The group $N$ is transitive on the red involutions of
$S$ in the sense that they are all $N$-conjugate to
$t$. For paired lifts this follows from $H_z\le N$
and transport of ordered pairs. All other red members
are in $A_t$ or $A_d$, so use the simple groups
$L_t,L_d$ and interchange. All nonred involutions
in $S$ are $N$-conjugate to $z$ by [LineSylow §4](LineSylow.md).
Indeed for six red members the necessary actions on
a space $W$ are induced by $H_t,H_d$. For ten these
two stabilizers already generate the full permutation
action.

We have $S\le H_z\le N$ and $S$ is Sylow in $G$.
Thus the full centralizer in $G$ of every involution
of $N$ is in $N$, by Sylow conjugacy in $N$ and the
two classes just checked. Also involutions of $N$
conjugate in $G$ are conjugate in $N$. If $N$
were proper it would be strongly embedded, since a
conjugator of two such involutions can be adjusted
in $N$ to centralize the first. This contradicts
[II.1, e01:points](../../Embedding/01-reduction.tex)
since there are two involution classes. Therefore
$N=G$, and simplicity proves generation. In particular
$$
  C_G(L_t)\cap C_G(L_d)=1,\quad B_t\cap B_d=1,\qquad
                              [B_t,B_d]=1 .                    \tag{2}
$$
The last equality uses $B_t,B_d\le F$ normal there.

## 3. The common rotation group

Both $D_t,D_d$ are normal in $F$. Their intersection
is $L_t\cap L_d$. This intersection has odd order
by normality in $F$. A Sylow subgroup of the
intersection is its intersection with $A_t A_d$,
hence is in both $A_t$ and $A_d$. These have trivial
intersection. Thus
$$
            I=L_t\cap L_d\le T_t\cap T_d,\qquad
                             [D_t,D_d]\le I .
$$

For a reflection $y\in A_d$ its action on $T_t$
is the power $\delta r$ by LineRoots (10). Indeed
on the split linear rotations it is the field change
followed by inversion when $\delta=-1$, and any
additional half-turn is in the rotations. Consequently
$$
    |[T_t,y]|=\frac{(q-1)/2}{\gcd((q-1)/2,\delta r-1)}
                    = n .
$$
This group is contained in $I$. Conversely $y$
inverts $I$ inside $D_d$, so every element of $I$
is in $[T_t,y]$ by oddness. We have
$$
        I=[T_t,y]\cong C_n,\qquad
                 T_t=\langle R_t\rangle\times I\times U_t,
                   \qquad |U_t|=k ,                            \tag{3}
$$
and analogously at $d$. Here $R_t$ is the rotation
generator in $A_t$ as in LineRoots.

For later use note that $R_d$ acts at $t$ exactly
as $d$, since $R_d d$ in the Sylow lift has trivial
action there by LineRoots (4) and LineSylow §3.
In particular it centralizes $T_t$. The statement
in the actual group follows since the action on
$L_t$ factors through $X_t$.

## 4. The two red kernels

We use two elementary tests for odd field automorphisms.
Write $r=p^a$. An odd-order subgroup of the semilinear
centralizer of $d$ on the large line acts on its
rotations by field powers, since the sign interchanging
eigenlines is trivial. If it fixes the subgroup of
order $n$, it has no field part. Indeed otherwise
a power has field exponent $2a/\ell$ for an odd
prime $\ell\mid a$. One would need
$n\mid p^{2a/\ell}-1$. But $r\ge27$ then and
$$
                  p^{2a/\ell}\le r^{2/3}<(r-1)/2 .
$$
The same argument works for the subgroup of order
$r-\delta$. At $a$ without odd prime factors neither
test needs an inequality.

Every member of $B_t$ centralizes $I\le L_t$.
Apply the first test to the action of $B_t$ at $d$.
It lies in the linear rotations on that side. Moreover
this action is faithful by (2). It centralizes any
reflection of $A_t$, so by the power $\delta r$
on the opposite torus its order divides $k$.
Indeed the odd part of the fixed group on rotations
is cyclic of that order.

Conversely $U_d$ centralizes $A_t$ by §3, since a
reflection in $A_t$ acts by $\delta r$ and $R_t$
centralizes $T_d$. Being in $T_d$, it centralizes
$I$ as well. At $t$ the same field test places
$U_d$ in the rotations, where it also centralizes
a reflection. Its odd image there is trivial.
Thus $U_d$ maps into $Q_t$ in $X_t$, hence trivially.
We conclude
$$
                     B_t=U_d,\qquad B_d=U_t .                  \tag{4}
$$

In fact $C_G(L_t)\le H_t$. To see this take any
$c_0\in C_G(L_t)$, which belongs to $H_d$ as
$d\in L_t$. It centralizes $R_t\in L_t$, whose
action on $L_d$ is that of $t$ by §3. Thus
$[c_0,t]$ centralizes $L_d$ as well as $L_t$.
Apply (2). The whole centralizer of $L_t$ is
therefore the preimage of $Q_t$ in $H_t$. By
(4) it is generated by $U_d$ and $R_d d$.
These groups commute and have coprime cyclic orders
$k,m$. This proves the red part of (1).

## 5. The nonred kernel

Use $Y=H_z/B_z$, $\widehat X=Y/Z$ and the two normal
factors of $J\triangleleft\widehat X$ as in LinePair.
By LinePair (10) we have $B_z\le F$. Choose a product
$v=x_0y_0$ of matched reflections in $A_t,A_d$.
Its image in $\widehat X$ is in $J$, since it is
paired. It inverts $U_t U_d$ by §3. Hence $U_t U_d$
intersects $B_z$ trivially since paired lifts centralize
$B_z$. This product is normal in $F$ by (4), and
therefore
$$
                         [U_t U_d,B_z]=1 .
$$
Its image in $\widehat X$ lies in $J$, since the
product is generated by its displacements under $v$.

It centralizes the image $u$ of $t$, so in each
projective factor the image lies in the odd rotations
of a dihedral involution centralizer of order
$r-\delta$. Their product has odd part $k^2$.
Hence $U_t U_d$ maps onto the full product of
these two odd cyclic groups. The two rotations in
LinePair (1) project in the respective factors to
torus generators at two of order $m/2$. Together
these groups fill the two projective tori of order
$(r-\delta)/2$.

Now $I$ centralizes this whole product, by (3)
and its version at $d$. Its odd image preserves
the two factors, and has no field part on either.
Indeed a nontrivial field action has a power with
exponent $a/\ell$ for an odd prime $\ell\mid a$.
Fixing a generator of the projective torus would
require $p^{a/\ell}\equiv\pm1\bmod (r-\delta)/2$
by its eigenvalue ratio, impossible since
$r\ge27$ gives $r^{1/3}+1<(r-1)/2$. Thus it lies
in the linear involution centralizers and has
order dividing a power of $k$. Since $(k,n)=1$,
its image is trivial by faithfulness of the
action of $\widehat X$ on $J$. This proves
$I\le B_z$.

Conversely $B_z$ acts faithfully on $L_t$. Indeed
$B_z\cap B_t=1$ by (4) and the intersection with
$U_tU_d$ above, and the remaining kernel in $X_t$
is a two-group. The subgroup $B_z$ centralizes
both $U_t$ and $R_t$, the latter because
$B_z\le O(F)$ by normality and LinePair §4
applies. Hence its action at $t$ has no field
projection by the second test of §4. It is in
the odd rotations, and it centralizes $v$.
On $T_t$ this product of reflections acts by
$-\delta r$, with fixed odd subgroup of order
$n$. We obtain $|B_z|\le n$, proving $B_z=I$.

## 6. Lifting the two factors

By LinePair §8 the terminal derived group of the
preimage of $J_1J_2$ centralizes $B_z$. In particular
the corresponding terminal derived groups above $J_i$
are perfect central extensions by odd kernels
dividing $n$. They commute. Indeed their images
commute modulo $B_z$, and perfectness removes
central commutators. To see that each maps onto
$J_i$ with trivial odd kernel use
[III.8, r08:central](../../RankTwo/08-four-recognition.tex)
after dividing by the central involution. Here
$z$ belongs to each lift since each maps onto
an even group with central involution $z B_z$,
and $z$ is the unique involution in that coset.
The only possible nontrivial odd kernel in the
resulting perfect cover of $\operatorname{PSL}_2(r)$
is a three-group at $r=9$, whereas $n=5$ there.
This proves the final claim of LO.

Every group used in this argument is determined
inside the ambient finite table or by lifts from
one of the stated quotients. The subgroup and
normalizer constructions stabilize in at most
$|G|$ strict enlargements. No assumption on the
simple sections of proper subgroups is needed.
