# Excluding pairs through odd kernels

## 1. The configuration

**Theorem H.** Under the hypotheses of [Theorem G](05-Reciprocal.md)
the resulting family is impossible. Hence under the singleton comparison of G §1
there is no reciprocal configuration (G1) satisfying (G2) with
$W$ odd. In particular two such generating elementary subgroups
cannot have one rank at least three, regardless of the odd kernels.

Here are the precise hypotheses about the family used below.
Write $i$ for one of the graph components at the end of G,
$D_i=L_i$ for its group, and $A,B$ for the two preimages of
simple factors. Thus
$$
          D_i/O_i=M\times M,\qquad O_i=O(D_i)=A\cap B,
          \qquad A/O_i\simeq B/O_i\simeq M
$$
with $M$ nonabelian simple. These data are equivariant on an
orbit of size greater than one. Call the involutions of $A,B$
the members of $i$. Each member has a unique $i$ and a unique
factor in it. Write $N_i$ for the stabilizer of $i$ and
$N_i^\circ$ for the subgroup preserving the two factors
individually. Then $D_i\le N_i^\circ$ and $C_G(x)\le N_i^\circ$
for every member $x$ of $i$. This uses the graph action,
including uniqueness of the factor of $x$. The preimages
$A,B$ need not commute in $G$. They commute modulo $O_i$,
and inside each Sylow 2-subgroup of $D_i$ their intersections
commute and give a direct product, by oddness of $O_i$ and
Sylow orders.

Besides these data we use two properties:

* For any Sylow 2-subgroup $S$ of $M$ the centralizers of its
  involutions generate $M$. Indeed the fixed generation in (G2)
  is by **inner** involutions. Conjugate their elementary group
  into $S$.
* No member $x$ of $i$ can stabilize a factor $K$ of another
  $j$ and act trivially on $K/O_j$. Indeed it would fix an
  involution $y$ in the mate $L$ of $K$, by parity. Then
  $K_y\le K$ and $x$ normalizes $K_y$ since it centralizes $y$.
  Hence $[K_y,x]\le K_y\cap O_j\le U_y$ by normality and
  oddness. Thus $x\in R_y$. Now $K_x\cap K_y$ contains a
  subgroup mapping onto $M$ by (C1), impossible by odd
  intersection across graph components.

We shall use the local calculations in
[Paired §§2–3](../../B5/Paired.md) and
[Crossings §§2–7, 9–10](../../B5/Crossings.md), specifying
the substitutions. A new use of [Theorem S](02-Separation.md)
avoids the action on odd complements in Crossings §6.4,
which would otherwise require commuting factors upstairs.

For $i\ne j$ and $A$ in $i$, $K$ in $j$ the image of
$U_K=K\cap N_i^\circ$ in $K/O_j$ is **proper**.
Otherwise take an involution $k\in U_K$ and an involution
$a$ of $A$ fixed by $k$, by parity. Then $a\in N_j^\circ$.
Thus $a$ normalizes $U_K$, and
$[a,U_K]\le A\cap U_K$ is contained in a normal odd subgroup
of $U_K$, since $U_K$ normalizes $A$. Its image on the
putative full simple quotient vanishes, contradicting the
second property. This gives the needed replacement for
factor containment.

## 2. A commuting pair across different graph components

There must be commuting members belonging to different $i,j$.
Here is a detailed argument to allow odd kernels. Suppose no
such members commute. Then no member $x$ of $i$ fixes any
$j\ne i$. Otherwise it must interchange the factors $K,L$
there, since preserving one would give a fixed involution
in it. Take an $x$-invariant Sylow 2-subgroup of $D_j$ by
intersecting a Sylow subgroup of $D_j\langle x\rangle$
through $x$. In its $K$ coordinate take a four $F$,
available by (G1). For $v\in F^\#$ the product $x x^v=v^x v$
is an involution by the direct product in this Sylow subgroup.
Thus $x,x^v$ commute and $i^v=i$ by supposition. The action
of $F$ on the two factors of $i$ has a nontrivial kernel,
so a member of $j$ preserves the factors of $i$ individually,
again giving a commuting pair.

Call an involution of $D_i$ with both simple coordinates
nontrivial a full product. It is the product of two commuting
members of opposite factors in a common Sylow subgroup and
cannot be a member since it fixes $i$. Every involution of
$D_i$ is either a member or a full product, distinguished
already modulo $O_i$.

Take members $a,b$ in different $i,j$. If $|ab|=2d$ the
midpoint $w=(ab)^d$ centralizes both and lies in $N_i\cap N_j$.
The involutions $aw,bw$ are members by dihedral conjugacy
and lie in $N_i,N_j$ respectively. Hence $w$ is a full
product in both groups, since a member cannot fix the other
component. Suppose $a\in A,b\in K$. Choose $c\ne a$ another
involution of $A$ commuting with $a,w$ in a Sylow subgroup
of $D_i$ through both. This is possible by rank at least
two in the $A$ coordinate. Then $cw$ is full but $bw$ is
a member. Hence $c,b$ are not conjugate in $C_G(w)$.
Their product also has even order and its midpoint $v$
is full in both groups and commutes with $w$. The
$K$-coordinates of $v,w$ both equal the image of $b$,
so $vw$ is either trivial or a member in $L$ fixing $i$.
The latter is impossible, as is equality by the different
$A$-coordinates. This proves odd order for every such $ab$.

No involution $w$ can be full in two groups, since the same
choice of $c$ and $b$ then gives members with odd product
which cannot be conjugate in $C_G(w)$. In fact no member
$b$ of a different $j$ centralizes a full product $w=xy$
in $D_i$. Otherwise $x,b$ are conjugate inside $C_G(w)$
by odd product, so $wb$ is a member as $wx=y$ is. It lies
in $j$ by commutation with $b$, forcing $w$ to be a member
or full in $D_j$. Consequently $C_G(w)\le N_i$ by acting
on $x$. Nor can $w$ fix a different $j$. If it did, it
would have to swap $K,L$. In a $w$-invariant Sylow of
$D_j$ choose a four $F$ in the $K$ coordinate as before.
The products $v v^w$ for $v\in F^\#$ are full in $D_j$ and
together with the identity form a four in $C_G(w)\le N_i$.
Some nonidentity one therefore fixes both factors of $i$
and centralizes a member there, impossible.

Finally take $w$ full in $D_i$ and $b$ a member of a
different $j$. They are not conjugate, so have even
product order. Its midpoint $v$ fixes both $i,j$ by the
centralizer properties. Of $wv,bv$ one is a member by
dihedral conjugacy. If it is $wv$, that member fixes $i$
and belongs to $D_i$, so $v\in D_i$. If it is $bv$ we
obtain $v\in D_j$ instead. Both give the contradiction
that a member or full product fixes a different graph
component. This proves the assertion of this section.

## 3. Local Sylow groups and displacements

Start with a commuting pair as in §2. Use $U_K$ from §1
and define $U_A,U_B,U_L$ by symmetry. They all have even
order. Indeed the two chosen members preserve the opposite
factors individually since they centralize a member there.
Parity on the involutions of each such factor supplies
the other intersections. The four $U$ groups are normal in
$N_i^\circ\cap N_j^\circ$, so intersect with one Sylow
2-subgroup there to obtain Sylow subgroups $P_A,P_B,P_K,P_L$
at two in these four groups. They commute pairwise by
normality and odd intersections. Choose a Sylow 2-subgroup
of $D_j$ through $P_K P_L$ invariant under $P_A P_B$ by the
Sylow argument in their product with $D_j$. Write its two
coordinates as $S_K,S_L$. In particular $S_K$ centralizes
$P_L$ exactly. Make the symmetric choice at $i$. For each
$1\ne p\in P_A$ we have
$$
                         C_{S_K}(p)=P_K.                      \tag{H1}
$$
Indeed centralizing the involution power of $p$ implies
membership in $N_i^\circ$. The opposite inclusions and all
symmetric forms follow at once. There is no assumption on
other 2-elements of $K\cap N_i$ which might swap the factors.

Not all four $P$ groups can be full in their $S$ groups.
Otherwise $Y=P_A$ acts on $K$ centralizing its Sylow subgroup
$S_K$. For each involution $p\in Y$, $C_K(p)\le N_i^\circ$
gives $[Y,C_K(p)]\le A\cap K$ of odd order. For nonabelian
$Y$ apply the automorphism lemma of
[Paired §2](../../B5/Paired.md) with $X=K$ and $R=A\cap K$.
The lemma is for arbitrary $X$ and uses III.1. It gives
$[Y,K]\le O(K)=O_j$, contrary to §1. For abelian $Y$ its
involutions induce inner automorphisms on $K/O_j$ by the
abelian argument of [T05.N §3](../T05/NormalClosure.md),
which uses only III.1. They centralize the projected abelian
Sylow group and are therefore represented by its involutions.
The representation is injective by §1 and bijective by
equality of the Sylow types. For every such $p$ the image
of $C_K(p)$ is the corresponding full fixed group by odd
lifting. All these centralizers are in $U_K$, so the first
property of §1 contradicts proper image.

Suppose $P_K<S_K$. On $N_{S_K}(P_K)/P_K$ choose an involution
$wP_K$ fixed by $P_A P_B$, by parity. As these operators
centralize $P_K$, there is a homomorphism
$$
 P_A P_B\longrightarrow Z(P_K),\qquad p\longmapsto w^{-1}w^p .
                                                               \tag{H2}
$$
Its values centralize $P_K$ because $w$ normalizes $P_K$.
Each restriction to one of $P_A,P_B$ is injective by (H1).
Thus each opposite group is proper as well by the common
Sylow orders. Repeating on those sides proves that all four
are proper of the same order, abelian, with both restrictions
of (H2) bijective. Each such $w$ inverts $P_K$ by applying
$p$ to $w^2\in P_K$.

Take a commuting pair of graph components with this common
order largest. We next detail the use of
[Crossings §§3–7](../../B5/Crossings.md) to conclude that
$S_K$ is dihedral, including the four-group.

## 4. The nondihedral possibilities

For a nonelementary $P=P_K$ use Crossings §3 with $S=S_K$,
$Y=P_A$. Its first part is a calculation in $S$ under $Y$
using only (H1) and (H2). Here are the steps. A larger
$C_S(P)$ would supply an inverting $w$ there, impossible.
Then $N_S(P)/P$ embeds into $\operatorname{Aut}(P)$ and is
fixed by $Y$. Every $w\in N_S(P)-P$ therefore gives the
bijection (H2) on $Y$. If $w^2\notin P$ the same bijection
at $w^2$ would have image in the proper image of
$p\mapsto p^w p$, so $w^2\in P$. Thus $N_S(P)$ has index
two over $P$ and acts by inversion outside it.

Write $D=N_S(P)$, $z=w^2$. Then $D=S$ by the three-line
argument of Crossings §3. Indeed if $P$ is characteristic,
normalizer growth gives equality. Otherwise another
automorphic abelian subgroup of index two meets $P$ in
$\Omega=\Omega_1(P)=Z(D)$ of index two in $P$. In
$D/\Omega$ the group $Y$ interchanges two lines by (H2)
and fixes $P/\Omega$. A larger $N_S(D)$ would induce a
2-group moving this last line and normalized by $Y$,
impossible on three lines. In this case $D'=P^2$ has
order two, and the square of elements outside $P$ is its
generator by comparing the squares in the automorphic
abelian subgroup. Thus if $z\ne1$ it is characteristic
in $S$ in either case. All involutions would then be
central in $S$, so $z$ would be isolated in $K$ by central
Sylow fusion, contrary to III.1 since $K/O_j$ is simple.
Hence $z=1$ and $P$ is characteristic.

For precision, the last fusion calculation of Crossings §3
still applies with $K$ in place of a quasisimple group.
The actions of $Y$ on $S$ give all additions $w\mapsto wp$,
$p\in P$, fixing $P$ pointwise. The commutator of such
an action with any automorphism induced by $N_K(S)$ lies
both in the group of additions and in the induced automorphism
group, so is inner, since this intersection is a normal
2-subgroup of the induced group with inner Sylow subgroup.
The inner additions have parameters in $P^2$. Hence the
normalizer fixes $P/P^2$ pointwise. Odd-order automorphisms
doing this are trivial on $P$ by successive power quotients.
Thus all its involutions are fixed by the normalizer and
are pairwise nonconjugate in $K$ by central fusion.
The transitivity of $Y$ outside $P$ allows at most one
involution of $P$ to fuse there. Any other one would be
isolated, impossible by III.1 again. This proves $P$
cyclic, giving dihedral $S$.

If $P$ is elementary of rank one, (H1) gives dihedral $S$
directly by [Crossings §7](../../B5/Crossings.md). The
argument uses only the involutory action on the 2-group
$S$ with exactly two fixed elements and $r_2(S)\ge2$.
For elementary rank $e\ge2$ we give the remaining calculation,
including the changes required for the preimages.

## 5. Elementary intersections

Write $V=P_A+P_B+P_K+P_L$ additively. The sum within
each pair is direct. For each position, illustrated by $K$,
put
$$
 D_K=\{w\in C_{S_K}(P_K):[w,P_A P_B]\le P_K\}.
$$
Then $D_K/P_K$ is an elementary abelian group of positive
rank $r_K$ by (H2): the assignments on the two opposite
positions are linear in $w$ modulo $P_K$ and injective
there by (H1). Positivity follows since the $w$ from §3
inverts an elementary group. Every nonzero assignment
gives a linear isomorphism from each opposite position to
$P_K$. These elements act on $V$ fixing $P_K+P_L$, by
our **joint** choice of $S_K,S_L$.

Use the argument of Crossings §4. Its two preliminary
observations hold as follows. First $V\cap K=P_K$ by
centralizing a member of $P_A$. Second a member in
$P_K+P_L$ lies in one of these two summands. Otherwise it
belongs to some other graph component $h\ne j$, and
$D_K$ centralizes it. Thus $D_K\le K\cap N_h^\circ$,
contradicting maximality since $D_K>P_K$. Here there
is a commuting pair across $h,j$ as needed, and point
centralizers already preserve both factors. Apply these
observations also in the other positions.

For completeness the diagonal in that argument comes from
$w_K\in D_K-P_K$ and $w_A\in D_A-P_A$. On $P_A+P_K$
they give two transvections in blocks, fixing $P_K,P_A$
respectively and adding invertible maps from the other
summand. Their product has odd order on a nonzero common
invariant subspace, by taking the fixed space of its
2-part. On that space the two maps are conjugate by a
power of the product. Thus some word $g$ in them takes
a nonzero member of $P_A$ to one of $P_K$. It takes
$A,B$ to $K,L$ by unique membership, so takes $P_A,P_B$
to $P_K,P_L$ by the first observation. The kernel on
$P_A+P_B$ of (H2) for $w_K$ is fixed by both maps and
projects bijectively onto each summand. Therefore it lies
in $(P_A+P_B)\cap(P_K+P_L)$, which in turn is fixed
by $w_K$, so equality holds. Applying $g$ gives both
other bijective projections as well.

Identify the four summands with a common binary space $E$
of dimension $e$ by this diagonal, writing
$$
                 t(x)=a(x)+b(x)=k(x)+l(x).
$$
For example $D_A$ acts by adding $a(fx)$ to each of
$k(x),l(x)$ and fixing $P_A+P_B$. The parameters $f$
form a linear space of dimension $r_A$ with all nonzero
members invertible. For nonzero parameters $f,g$ at $A,B$
with $fx=gx$ at some $x\ne0$, the product action takes
$k(x)$ to $k(x)+t(fx)$. By the second observation this
must be $l(x)$. The product thus interchanges $K,L$
and takes $P_K$ to $P_L$, forcing $f=g=1$ by all entries.
Its commutator with a transformation at $K$ of nonzero
parameter $h$ adds $t(hx)$ to $a(x),b(x)$ and fixes
$P_K+P_L$, as follows by multiplying the four additions.
By the same argument $h=1$. Use also $L$ and reverse
the roles. Thus either all four parameter ranks are one,
or evaluation at any nonzero $x$ gives disjoint subspaces
for each pair, so
$$
                   r_A+r_B\le e,\qquad r_K+r_L\le e.          \tag{H3}
$$
These inequalities also hold when all ranks are one.

Here $D_K=S_K$. Write $S=S_K,P=P_K,D=D_K,Y=P_A$.
To check membership in $D$ on $C_S(P)$ one only needs
the commutators with $Y$, since the common diagonal is
centralized there. If $D<S$, choose an involution $wD$
in $N_S(D)/D$ fixed by $Y$. The homomorphism
$Y\to D/P$ given by displacements has nonzero kernel
by $r_K<e$. For $y\ne0$ in its kernel let $c=w^{-1}w^y\in P$.
For $z\in Y$ put $d=w^{-1}w^z\in D$. Comparing the actions
of $yz$ and $zy$ on $w$ gives $dc=cd^y$, hence $d^y=d$
and $d\in P$ by (H1). Thus the displacements are all in
$P$ and give a bijection onto $P$. Applying the action to
$w^2\in D$ gives $p^w p\in P$ for every $p\in P$, so
$w$ normalizes $P$. This last map on $P$ has a nontrivial
kernel by parity. Consequently $w^2\in P$, since otherwise
(H2) for $w^2$ is onto. Then $p^w p=1$ for every $p$,
putting $w\in D$ after all.

Thus $P\le Z(S)$, the quotient $W_0=S/P$ is elementary
abelian of rank $r$, the same for all four positions by
Sylow orders, and $2r\le e$. The map
$$
     W_0\times Y\to P,\qquad f_w(y)=[s,y]\quad(sP=w)
                                                               \tag{H4}
$$
is bilinear, and every nonzero $w$ gives an isomorphism
$Y\to P$. These are exactly the hypotheses for the next step.

## 6. Two disjoint strongly closed subgroups

Project $K$ onto $J=K/O_j\simeq M$. This retains $S,P,Y$
and (H4), regarding $Y$ as a group of operators. The new
proof below uses the automorphism calculations in
[Crossings §§6.1–6.2](../../B5/Crossings.md) and stops
before its study of odd normal complements.

First $N_J(P)$ controls fusion in $S$. For $P\le D\le S$
let $X$ be the automorphism group induced on $D$ by $N_J(D)$.
As $D$ is normal in $S$, $S$ induces an elementary abelian
Sylow group $B$ in $X$, of rank at most $r$.
The group $Y$ acts on $X$ centralizing $B$ by $[S,Y]\le P$.
On $X/O(X)$ each involution of $Y$ acts as conjugation by
a member of the image of $B$. To see this, use the abelian
argument of [Paired §3](../../B5/Paired.md) on $X/O(X)$,
up to the use of quasisimplicity. Explicitly an involutory
operator $t$ centralizing an abelian Sylow group $B$ in an
odd-core-free group acts on its normalizer modulo the odd
core of $C(B)$ by a displacement into $B$. It is a cocycle
on the odd automizer since $C(B)=B\times O(C(B))$ by
central Sylow transfer. Averaging over the odd automizer
makes it inner by an involution or identity of $B$.
After this correction the operator is isolated in the
external extension by an involution. Indeed the normalizer
of the abelian Sylow in the extension fixes the corrected
involution modulo the odd kernel, hence exactly, and
controls fusion by Sylow matching. Apply III.1 since the
extension still has trivial odd core. Thus some $1\ne y\in Y$
acts trivially on $X/O(X)$ by $e>r$.

The group $O(X)$ preserves $P$: it is generated by the
fixed groups of a four in $Y$, and any element fixed by
$z\in Y^\#$ preserves $C_D(z)=P$ by (H4).
For $n\in X$, $y^n$ on $D$ differs from $y$ by a member
of $O(X)$. It therefore preserves $P$ and acts there with
odd order, so fixes $P$ pointwise. Its fixed group $P^n$
is thus $P$, proving $N_J(D)\le N_J(P)$. This implies
fusion control as in Crossings §6.1. In detail every
conjugation in $J$ between subgroups of $S$ decomposes
into restrictions of normalizer actions at domains $D$
where $N_S(D)$ is Sylow in $N_J(D)$. To obtain the
decomposition, send both subgroups to a conjugate $D$
having largest normalizer in $S$, adjusting the two maps
by its normalizer so that they extend over the two Sylow
normalizers in $S$. This is possible by Sylow conjugacy
and maximality. Descend on domain size, using normalizer
growth. If $D$ does not contain $P$, then $C_S(D)$ is
Sylow in $C_J(D)$, so each normalizer action extends
after centralizer adjustment to $D C_S(D)$ containing $P$.
That larger subgroup is normal in $S$, and each such
extension preserves it. This proves the claim.

The fusion induced on $P$ by $N_J(P)$ is induced by $N_J(S)$
since $S$ is Sylow at two in $C_J(P)$. We claim that **each**
subspace
$$
                 T_y=\{f_w(y):w\in W_0\},\qquad 0\ne y\in Y
                                                               \tag{H5}
$$
is invariant under this normalizer. Here are the details,
including why a correction by inner automorphisms disappears.
Take $n\in N_J(S)$ of odd order. Denote its actions on
$P,W_0$ by $\tau,\sigma$. The actions of $Y$ on $S$ lie
in the elementary abelian group adding a linear map
$W_0\to P$. This group is normalized by $N_J(S)$. Thus
commutators of $Y$ with $n$ act on $S$ by inner automorphisms,
since the intersection of the addition group with the induced
automizer is a normal 2-group in the latter, whose Sylow
subgroup is inner. In particular
$$
       \tau f_w(y)-f_{\sigma w}(y)\in [s^n,S]\quad(sP=w).
                                                               \tag{H6}
$$
For $w\ne0$ the right side has rank at most $r-1$ since the
commutator factors through $W_0$ and kills $\sigma w$.
If $\sigma$ fixes $w\ne0$, then $(\tau-1)P$ has rank at
most $r-1$. A moved vector $v$ would put all the values
of $f_{v+\sigma v}$ in the sum of this image and a space
of dimension at most $r-1$, impossible by $2r\le e$.
Hence $\sigma=1$. Then $(\tau-1)P\le S'$ is fixed by
$n$ pointwise by bilinearity of the commutator, giving
$\tau=1$ by oddness.

Otherwise $\sigma-1$ is invertible. In the external extension
by $Y$, factor the subgroup generated by $S,Y,n$ and
$R=O(C_J(S))$ by this normal $R$. The relation
$[Y,n]\le S R$ follows from the inner action just proved,
since $C_J(S)=Z(S)\times R$ by central Sylow transfer.
Thus $n$ acts on the embedded $S\rtimes Y$ trivially
modulo $S$. Modulo $P$ this product is $W_0\oplus Y$.
For each $y$ there is a unique $v_y\in W_0$ with
$v_y+y$ fixed by $n$, giving a linear assignment of
rank at most $r<e$. Take nonzero $y_0$ in its kernel.
Then $w\mapsto f_w(y_0)$ intertwines $\sigma$ and $\tau$,
by applying $n$ to the commutator with $y_0$ fixed modulo
the central $P$. Its image belongs to $(\tau-1)P$ since
$\sigma-1$ is onto. But $f_{v_y}(y_0)$ is fixed by $\tau$
as a commutator of two fixed vectors modulo $P$. Averaging
over this odd-order operator gives $f_{v_y}(y_0)=0$,
so $v_y=0$ by (H4). This holds for every $y$. Consequently
$\tau f_w(y)=f_{\sigma w}(y)$ for all $w,y$, proving the
invariance of (H5) under odd-order elements. It also holds
under $S$, hence under $N_J(S)$ by its Sylow orders.

Each $T_y$ is therefore strongly closed in $S$ for $J$.
Its rank is $r$ by (H4). For a fixed nonzero $y_*$ the
number of nonzero $y$ for which $T_y$ meets $T_{y_*}$
nontrivially is at most $(2^r-1)^2$: choose nonzero
$w,w'$ and solve $f_w(y)=f_{w'}(y_*)$, uniquely by (H4).
This bound is strictly less than $2^e-1$ by $2r\le e$.
Thus two nontrivial disjoint strongly closed groups exist,
contrary to [Theorem S](02-Separation.md) in the simple $J$.
This finishes the nondihedral cases without using T05's
classification of the elementary abelian closure.

## 7. Dihedral Sylow groups

By [III.14.10](../../RankTwo/14-dihedral.tex#L561) we now
have $M\simeq A_7$ or $M\simeq\operatorname{PSL}_2(q)$
for odd $q\ge5$. We use the automorphism calculations of
[Crossings §10](../../B5/Crossings.md) on these **simple**
quotients. We give details of both the comparison and the
change needed for the last torus argument.

The group $P_A$ is cyclic, either of order two or of index
two in $S_A$ by §4. Its action on $K/O_j$ embeds it in
$\operatorname{Out}(M)$. Otherwise its involution $a$
acts by a nontrivial inner involution by §1. Its representative
in $M$ normalizes and hence belongs to the projected $S_K$,
since adjoining a normalizing involution gives a 2-group.
The representative is $a$-fixed, hence lies in the projected
$P_K$ by (H1) and injectivity on $S_K$. But the sole
involution of $P_K$ is central in $S_K$ by parity for $a$
on the central involutions of $S_K$. This contradicts (H1).
The same argument applies at $B$.

For $A_7$ the automorphisms come from permutations by the
triple reconstruction in Crossings §10. The two kinds of
three-cycles and double three-cycles have centralizer orders
$36,9$. Thus the triple supports are permuted, with disjoint
supports detected by commutation. Two supports meet in two
letters exactly when they have a common disjoint triple.
Cliques of size five for this relation are the triples
containing a fixed pair, since triples on a four-set give
only four. The incidences recover the pairs and then their
stars of size six, hence the seven letters. The action is
faithful. Thus $|P_A|=2$ and the inducing odd permutation is
a transposition or a triple transposition. Its fixed group
in $A_7$ contains a four on the spare letters or from even
products of its transpositions. Fixed lifting through $O_j$
puts a four in $C_K(a)\le U_K$, impossible.

For the projective line one has the projective semilinear
automorphisms. Indeed Sylow subgroups in the field characteristic
are the translation groups at the points. Correct a normalizing
permutation by a projective linear one to fix infinity, zero
and one. It is additive by the translations and preserves
multiplication by squares by the two-point stabilizer,
so is a field automorphism since every field element is a sum
of two squares by counting. Thus for $q=p^f$ the outer exponent
divides $\operatorname{lcm}(2,f)$. If $|P_A|\ge4$ then its
order is the 2-part of $q(q^2-1)/4$. This is too large for
odd $f$, and also for $f=2^h f_0$ with $h\ge1$, $f_0$ odd,
since $2^{h+2}\mid q-1$ by successive squaring.

It remains that each intersection has order two at two.
The common diagonal argument in §5 used no lower bound
$e\ge2$ up to and including its construction, so the
nonidentity elements $a,b,k,l$ of $P_A,P_B,P_K,P_L$
satisfy
$$
                             ab=kl.                            \tag{H7}
$$
The actions of $a,b$ on $K/O_j$ are outer with fixed groups
of 2-part only two by fixed lifting. Neither has a field part.
Otherwise $q=t^2$ and the action is induced by $D\sigma$
with $\sigma$ the $t$-power map. Scale $D$ by norm surjectivity
so that $D D^\sigma=1$ since its initial scalar is fixed.
The vectors $v+(D\sigma)v$ and $c(v-(D\sigma)v)$ for
$c^\sigma=-c\ne0$ are fixed and span over the large field,
so the action is a field map in a fixed basis. Its fixed
group contains a four in $\operatorname{PSL}_2(t)$, a
contradiction.

The action of $a$ is therefore given by a projective involution
with nonsquare determinant. Represent it by a matrix $D$ with
$D^2=\lambda I$, $\det D=-\lambda$. In the projective torus
$\mathbf F_q[D]^\times/\mathbf F_q^\times$ the determinant-square
subgroup $T_a$ has odd order $(q-1)/2$ or $(q+1)/2$ and is
nontrivial. Indeed the split case has $-1$ nonsquare, and
the nonsplit case $-1$ square. The image of $k$ centralizes
$D$ projectively, so it conjugates $D$ to $-D$ since exact
commutation would put it in the odd $T_a$ by the commuting
algebra of a nonscalar quadratic matrix. Thus $k$ inverts
$T_a$. So does $b$ by (H7), because $l$ acts trivially on
$K/O_j$. Reversing gives a nontrivial $T_b$ inverted by $a$.

Both tori lie in the image of $U_K$ by fixed lifting from
$C_K(a)$ and $C_K(b)$, and hence in the image $R$ of its
characteristic normal odd complement by
[I.2.19](../../OddOrder/02-solvable.tex#L941), since $P_K$
of order two is central in its normalizer in $U_K$.
This $R$ is normalized by $k$. We show it is
abelian, allowing for the odd kernels in place of exact
commutation of $A,B$.

Take a minimal nontrivial normal subgroup in $R\langle
\bar k\rangle$ contained in $R$. It is elementary abelian
for an odd prime by I.11 and solvability,
where $\bar k$ is the image of $k$. In field characteristic
it would fix just one projective point, by the translation
Sylow groups. This point would be fixed by $T_a,\bar k$,
impossible since a nonsplit torus has no rational fixed
point and $\bar k$ exchanges the two eigenlines of the
split torus. At any other prime take a nonidentity element
of this elementary subgroup. It has two eigenlines over
the quadratic extension, since its projective order is
prime to the characteristic. Every member of the elementary
group preserves both lines individually by commutation and
oddness. Hence the unordered pair of lines is intrinsic
and preserved by $R$. Oddness gives individual preservation,
so $R$ is abelian by diagonalization. The centralizer of
$T_a$ inside $M$ is $T_a$ by its two eigenlines and odd
nonidentity order (a line swap inverts it). Consequently
$T_b\le T_a$, impossible since $a$ fixes one torus and
inverts the other. This proves Theorem H.

## 8. Scope

All normalizers, pairs of graph components and Sylow
subgroups are on the finite input table. The only numerical
actions on simple groups in the last step come from the
internal conclusion of III.14.10 and the elementary
calculations above. No list of sporadic groups, upper bound
on outer automorphism orders in general, or identification of
the ambient group is needed. Further bounds and source checks
are in [03-Transfer](03-Transfer.md).
