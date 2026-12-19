# Comparing the projective actions over a central four

## 1. Compatible actions in an elementary subgroup of order sixteen

Continue [FourLocal](FourLocal.md) in a least counterexample,
with the same notation. Suppose $u$ is active and $C_P(u)$
contains an involution outside $A\langle u\rangle$.
Multiply that involution by its projected member of $A$
in FourLocal (3) to obtain $v$. Then
$$
        F=A\times B,\qquad B=\langle u,v\rangle,\qquad
             B\le\ker\phi_u .
$$
Here $F$ is elementary abelian of order sixteen.

We first verify a transport statement. For any active
$x\in F-A$ put $B_x=F\cap\ker\phi_x$.
This is a complement to $A$ containing $x$. Every
$z\in B_x^\#$ is active, $B_z=B_x$, and the groups
$J_z$ on this plane identify consistently, including
their common $A$ and the actions on them of the common
centralizers.

To prove it, for $z\ne x$ use
$H_{x,z}=C_G(x,z)$ and
$L=\langle A^{H_{x,z}}\rangle$. The common centralizer
maps onto $C_{X_x}(z)$ and $C_{X_z}(x)$ by matching
representatives through the respective odd kernels.
Since $z$ centralizes $J_x$ in $X_x$, the image of $L$
there is $J_x$, so $L/O(L)=J_x$. Examine the other
image by FourLocal §1. If $A$ is normal in $X_z$ the
image is $A$, impossible. Otherwise it is contained in
the simple factor containing $A$, and centralizes the
action of $x$ there. If that action is trivial it equals
the entire factor, giving exactly $J_z\simeq J_x$.
If nontrivial on a projective factor the fixed subgroup
is soluble by the inner action in FourLocal. The small
projective factor of order 60 is too small in any event.

On the unitary factor at four the involution fixes $A$
pointwise. By [UnitaryLines §1](UnitaryLines.md) it lies
in $Q\rtimes(T_1\rtimes\langle\tau\rangle)$. An inner
root involution has soluble centralizer. Otherwise correct
its dihedral image to $\tau$ by a scalar. A remaining
element $U(s,h)\tau$ which is involutory has $s=\bar s$,
$h+\bar h=s^2$. In the coordinates there
$$
         U(v,w)^{-1}\overline{U(v,w)}=U(v+\bar v,\bar v^2).
$$
Choose $\bar v=\sqrt h$, $w+\bar w=N(v)$, so this
involution is conjugate to $\tau$. Its fixed group
preserves the plane of the fixed circle. That plane
stabilizer is $\mathrm{SL}_2(4)\times T_0$ and $\tau$
inverts $T_0$, so the fixed group has order 60. This
again cannot supply $J_x$. This proves the asserted
identification via $L/O(L)$ and shows that both $x,z$
are killed at $z$. Hence $B_z=B_x$. The identifications
are equivariant for $H_{x,z}$. They agree around the
plane since centralizing two distinct nonzero members
of a four is the same as centralizing the entire four.

Let $\mathcal B$ be the set of planes $B_x$ for the
active $x$ in $F-A$. It includes $B$. Distinct planes
in the list intersect trivially. Given a second plane
$B'$ its graph over $B$ is an isomorphism $B\to A$,
by trivial intersection with both $A$ and $B$.
An element of $N_G(F)$ rotates $A^\#$ and fixes $B$
pointwise. Indeed lift the three-cycle in $J_u$
normalizing $A$, which fixes $B$ in $X_u$, adjusting
the lift by $U_u$ using Sylow conjugacy in the preimage
of $F$. Thus a second plane gives three more planes
besides $B$ by rotating its graph. These exhaust $F-A$.
In particular $\mathcal B$ has size one or four.

## 2. Extending the actions to the odd groups

For $B'\in\mathcal B$ write $J(B')$ for the common group
over $B'$, using §1. For $x\in F^\#$ and $b\in B'^\#$
there is an action
$$
                 C_{U_x}(b)\longrightarrow
                    \operatorname{Aut}(J(B'))                \tag{1}
$$
given by $\phi_b$. It is trivial when $x=b$, and
its values agree for two choices of $b$ on the common
domain, by §1. The equivariance for $F$ is via the
projection to $A$ along $B'$.

These maps have a unique extension
$$
         f_{x,B'}:U_x\longrightarrow\operatorname{Aut}(J(B')),
           \qquad [U_x,B']\le\ker f_{x,B'}.                  \tag{2}
$$
Here is the needed argument from
[AbelianSylow §3](AbelianSylow.md). Use
[WeakBalance §§1–2](WeakBalance.md) for the identity
$$
     C_{[U_x,B']}(B')
        =\left\langle C_{[C_{U_x}(b),B']}(B'):
                               b\in B'^\#\right\rangle .
$$
On $C_{U_x}(B')$ all the maps agree and kill the right
side, since $B'$ centralizes $J(B')$ at every such $b$.
The common map therefore extends via
$U_x/[U_x,B']$ by coprime fixed lifting. Its restriction
to $C_{U_x}(b)$ is (1) by the same fixed lifting there.
Four-group generation gives uniqueness. In particular
(2) is $F$-equivariant by uniqueness. Define
$$
                f_x=\prod_{B'\in\mathcal B}f_{x,B'},
                     \qquad Y_x=\ker f_x.                    \tag{3}
$$
The product means the map to the direct product of the
automorphism groups. If $x\in B'$ then the corresponding
coordinate is trivial by using $b=x$.

Two consequences will be used below.

* An element of $H_x$ which centralizes at least one
  nonidentity member of **each** $B'$ normalizes $Y_x$.
  For a chosen $b$ in that plane use
  $U_x=[U_x,b]C_{U_x}(b)$ and (1)–(2), since conjugating
  the action by an automorphism preserves its kernel.
* On $U_x\cap U_z$ the maps $f_x,f_z$ agree. Indeed
  the intersection is invariant under each $B'$ and
  hence generated by its fixed groups for that four,
  where the coordinate comparison is literal.

## 3. The common fixed part

Fix any $t\in F-A$ and put $E=A\times\langle t\rangle$,
$D_t=C_D(t)$, $V_t=O(D_t)$ as in FourLocal. Each $B'$
has a unique point $b_{B'}$ in $tA$. In particular
$D_t$ centralizes all these points. On $V_t$ define
$$
             f_t^0=\prod_{B'\in\mathcal B}\phi_{b_{B'}}|_{V_t},
                 \qquad V_t^*=\ker f_t^0.                    \tag{4}
$$
The entire group $F$ fixes the values of $f_t^0$ since
each projection of $F$ to $A$ centralizes the action
of $D_t$. On $V_t\cap U_x$, (4) agrees with $f_x$
by the definition of the coordinates at $b_{B'}$.

For $a\in A^\#$ and $x\in tA$ set $T=C_{U_a}(x)$.
As in FourLocal §3,
$$
     C_{H_a}(x)=T D_t,\qquad C_{U_x}(a)\le T V_t .
$$
If $x$ is inactive we have equality $C_{U_x}(a)=TV_t$
by FourLocal (4), whose proof applies separately at
any inactive $x$. If $x$ is active, we have instead
$$
             C_{U_x}(a)=\ker(\phi_x|_{T V_t}).                 \tag{5}
$$
Indeed the left side acts trivially on $J_x$. For the
reverse inclusion the indicated kernel is normal odd
in $T D_t$ and centralizes $J_x$ modulo $U_x$.
Its image in $X_x$ is normalized by the image of $D_t$,
namely $C_{X_x}(A)$. As $X_x=J_x C_{X_x}(A)$, this
image is normal odd in $X_x$ and is trivial.

The key comparison is
$$
                  C_{Y_x}(a)=C_{Y_a}(x)\,V_t^* .              \tag{6}
$$
First, an element $h$ of $C_{U_x}(a)$ can be written
$h=pv$ with $p\in T$, $v\in V_t$. We claim
$$
                      f_x(h)=f_a(p)f_t^0(v).                  \tag{7}
$$
The right side is well defined and multiplicative on
$T V_t$. Indeed on $T\cap V_t$ the two maps agree,
and $V_t$ normalizes $T$ with equivariance in every
coordinate, using $U_a=[U_a,b_{B'}]C_{U_a}(b_{B'})$
and the action of $D_t$ at that point. To compare a
coordinate $B'$ on $C_{U_x}(a)$ it suffices by four
generation to take $h$ fixed by some $b\in B'^\#$.
All the groups in the decomposition $TV_t$ are
$B'$-invariant. We can choose $p,v$ fixed by $b$,
since the fiber of choices is odd. On $p$ the coordinate
is then $\phi_b$. On $v$ the values of $\phi_b$ and
$\phi_{b_{B'}}$ agree by §1. This proves (7), including
the coordinate of an active $x$ where the left side
is automatically trivial.

Suppose the product in (7) is identity. Then $f_a(p)$
is fixed by $F$, so there exists $p_0\in C_{U_a}(F)$
with $f_a(p_0)=f_a(p)$, lifting in the odd group.
But $C_{U_a}(F)\le C_V(t)\le V_t$ by FourLocal (2).
Hence $p p_0^{-1}\in C_{Y_a}(x)$ and $p_0v\in V_t^*$.
Conversely all these factors lie in $C_{U_x}(a)$
by (5) in the active case and by equality in the
inactive case. Equation (7) proves (6).

## 4. Odd completion and its normalizers

For the same $t$ put on the seven nonidentity members of
$E$ the following groups
$$
                  Y_a V_t^* \quad (a\in A^\#),\qquad
                  Y_x \quad (x\in tA).
$$
They are odd and $E$-invariant. The group $D_t$
normalizes every $Y_a$ by §2 since it centralizes
each $b_{B'}$. By (6) the groups are balanced between
the two parts of the list. For the comparison inside
$A^\#$, observe that
$$
        C_{Y_a}(A)=\ker(f_a|_V)
$$
is independent of $a$, by the second consequence in
§2 since $V$ is contained in all $U_a$. For two
points $x,xa$ outside $A$, compare both with $a$
as in FourLocal §3. This proves balance everywhere.
By [OddSpan](../../B4/OddSpan.md) we obtain an odd
group $W(t)$ generated by these values, with the
specified fixed groups. Four generation on $A$ gives
$$
      W(t)=D_0 V_t^*,\qquad D_0=\langle Y_a:a\in A^\#\rangle
                     \triangleleft W(t).                     \tag{8}
$$
In particular $D_0$ is odd, independent of $t$, and
$A$ acts trivially on $W(t)/D_0$. Notice that the
construction was made for every choice $t\in F-A$.

We prove
$$
                D_0\triangleleft N,\qquad
                 N=\langle U_a:a\in A^\#\rangle .             \tag{9}
$$
Fix $a$, $B'\in\mathcal B$, and $h\in C_{U_a}(B')$.
It suffices to show that $h$ preserves $C_{D_0}(v)$
for every $v\in B'^\#$, since $B'$ normalizes $D_0$.
Use $t=v$ in (8). Then $C_{D_0}(v)\le Y_v$,
and $[Y_v,a]\le C_{D_0}(v)$ since $Y_v\le W(v)$
and $a$ centralizes $v$. Also $h$ normalizes $Y_v$:
it fixes $B'$ and centralizes a nonidentity member
of every other plane, since each such plane meets
the three-space $\langle B',a\rangle$ nontrivially.
Thus it preserves the subgroup $[Y_v,a]$.
For the other factor in
$Y_v=[Y_v,a] C_{Y_v}(a)$ we have
$$
             [C_{Y_v}(a),h]\le Y_v\cap U_a\le Y_a .
$$
Here normality of $U_a$ in $H_a$ gives the first
inclusion together with $h$ normalizing $Y_v$.
The last inclusion follows by equality of the maps
on the intersection in §2. Therefore $h$ normalizes
$C_{D_0}(v)$, as claimed.

It remains to see that these $h$ together with $Y_a$
generate $U_a$. The group $F$ acts on the image of $f_a$.
In the coordinate $B'$ it acts via $F/B'=A$ by
conjugation, so the kernel of that action contains
$\langle B',a\rangle$ as $U_a$ centralizes $a$.
The three-spaces $\langle B',a\rangle$ need not give
independent actions on an arbitrary subgroup of an
automorphism product. Here each two such three-spaces
are distinct: otherwise a three-space would contain
two disjoint planes. For clarity we give the isolation
argument.

Let $Z=f_a(U_a)$, which is odd, and decompose first
under $a'\in A^\#-\{a\}$ as $Z=[Z,a']C_Z(a')$.
The fixed group is fixed by $F$ since the projection of
$a'$ is $a'$ in every coordinate and $a,a'$ generate
$A$. Thus its members lift to $C_{U_a}(F)$.
For each coordinate $B'$ the commutator with $a'$
lands in the odd rotation torus of the projective
involution centralizer. Indeed the image of $U_a$
there is an odd subgroup of the dihedral normalizer
extended by the field group fixing the four, and
$a'$ inverts the rotations and commutes with that
field group. Hence $[Z,a']$ is abelian in the product
of the rotation tori. The action of $F$ on each
torus has kernel $\langle B',a\rangle$ when nontrivial.
By averaging over each such three-space, its fixed
subgroup on $[Z,a']$ is supported only at the
corresponding coordinate. The projections obtained
this way give every component of any member of
$[Z,a']$ because the other coordinates are inverted
by some element of the averaging subgroup. Thus this
commutator is generated by members fixed by one of
the planes $B'$, and these lift into $C_{U_a}(B')$.
This proves the required generation and (9).

In particular $D_0\le O(N)$ without needing $D_0$ to
be invariant under all conjugations of $F$ in $D$.
This distinction will allow the reduction even when
the commuting graph in $D$ outside $A$ is disconnected.
