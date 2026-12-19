# A bound on the natural action with simple factors

Use [E](Even.md) and [I](Intersection.md) under
$$
            J(T)\le U,\qquad C_G(Z)\le H,\qquad
            Z=\Omega_1 Z(T),\quad U\in\operatorname{Syl}_2(K).
$$
The letters $R$ and $M$ below refer to the escape $X$, and
$R_D=O_3(D)$. We use the given copy of
$(R_D\rtimes\Sigma_0)\times\prod L_a$ in $Y/U$,
$Y=N_H(U)$. The use of $a$ for simple factors and $i$ for
points of a projective line will be consistent throughout.

**Proposition R.** There is a binary module $B$ for that copy,
with a subspace $E$ of dimension $n$ fixed by $\Sigma$ and free
off zero for a Sylow 3-subgroup $P$, with the following bounds.
All factors $L_a=\operatorname{SL}_2(2^{d_a})$ have $d_a\ge3$
odd. The integer $n\ge1$ is odd. Write
$$
 d=\sum_a d_a,\qquad b=r_2(\Sigma_0)\le 3-k,\qquad s=d+b,
 \qquad q=2^n .
$$
There is an integer $m\ge0$ as follows.

* For $q=2$, $m\le s$. In this case every Borel subgroup of
  $L_a$ over $\Sigma_a$ fixes $E$ pointwise.
* For $q\ge8$, $m\le d$. If $k=3$ then
  $m\le\sum_a\max(d_a,n)-n$.

One of the next two cases holds.
$$
 \begin{array}{c|c}
 \text{commuting}&\dim B\le 2n+m+s/2\\
 \text{noncommuting}&\dim B\le 2n+2m .
 \end{array}                                                     \tag{R1}
$$
In equality in the second case $B=U/Z$, with $Z=Z(U)$,
and $U'=Z$. The square map is an invariant quadratic map to $Z$
with commutator as polar form and zero common radical. There is
a totally singular subspace $J/Z$ of dimension $n+m$,
containing $E$. For a subspace $\Delta\le\Omega_1\Sigma$
of dimension $m$ one has
$$
                        [J/Z,\Delta]\le E .                         \tag{R2}
$$
For $q\ge8$ this $\Delta$ has trivial projection on $\Sigma_0$.
For $k=3$, $q\ge8$ and $m=\sum_a\max(d_a,n)-n$, some coordinate
has zero projection from $\Delta$, and $\Delta$ contains both
other full factors $\Sigma_a$.

## 1. The common natural group

By I, $A=Z_U=Z$ and the copy above acts trivially on $Z$.
Thus $C_G(z)\le H$ for each $z\in Z^\#$ by the plane hypothesis.
The full normalizers of $Z$ and $J(T)=J(U)$ lie in $H$ for the
same reason. By [OddNormalizer](../../HighRank/three/OddNormalizer.md)
there is no three in $N_H(T)$. As in E this leaves exactly the
indicated simple families. The bound $b\le r_3(R_D)=3-k$ is the
maximal normal abelian subgroup argument of
[Elementary, §1](../../HighRank/three/Elementary.md) applied to
$\Omega_1\Sigma_0$.

Take the $X$ of I and put
$$
       R=O_2(X),\quad V=\Omega_1 Z(R),\quad M=X\cap H=N_X(T).
$$
Then $T=RU$, $X/R=\operatorname{SL}_2(q)$,
and $V$ is natural, since a nonzero fixed vector in $Z$ would
put $X$ in $H$. In particular $V\le U$ by I. At the $q+1$ points
of the projective line transport the groups $H,T,U,Y,Z,Q=O_2(H)$
by $X$ and give them subscripts $i$. They are well defined since
$M$ preserves these groups. The $Z_i$ are the distinct lines of
$V$. Write $R_i=R\cap U_i$. Different points have different
$H_i$ since $H$ is self-normalizing. For any two distinct
$H$-conjugate labels, even beyond this line, the corresponding
$Z$'s have zero intersection. A common nonzero member has
centralizer in both $H$-labels and divisible by three, against
strong embedding. Thus $V\setminus Z_i$ has $3'$-centralizers
inside $H_i$.

We also have $V\le Q$. Here $Z\le Q$ since $O_2(H)\le U$ and
$C_H(Q)\le Q$. The torus in $M$ is transitive on the nonzero
members of $V/Z$. If $V\cap Q=Z$, the elementary group $VQ/Q$
of rank $n$ would have fixed codimension at most $n$ on
$Q/\Phi(Q)$ since $V$ centralizes $R\cap Q$. This contradicts
[Binary](../../HighRank/three/Binary.md) on $K/Q$. Indeed this
$3'$-group has trivial 2-core, acts faithfully by characteristic
two and the Frattini kernel test, has 5-rank at most two since
$Q$ is a 2-group and only three attains odd local rank three,
and has only Suzuki nonabelian simple sections by $K_C(G)$ and
[ThreePrime](../../HighRank/three/ThreePrime.md).
These are also the inputs to [Subspace](../../HighRank/three/Subspace.md)
below.

At $q=2$ we will need $N_H(T)$ to preserve $V$. In fact this
holds at every $q$ in the present situation. Use
[OddNormalizer, §§2–4](../../HighRank/three/OddNormalizer.md)
through (7) for the translates by $N_H(T)$. Explicitly the
odd-index orbit argument (3), the two FieldTranslate consequences
(5) and the equal-join argument through (7) use the natural input,
replacement equality and $M=N_X(T)$, all supplied in I.
Omit the calculation with a three in (6), which is unused in (7).
Here the fixed summand of each translate is zero and
$[V,T]=Z\ne0$. Thus (7) precludes any distinct translates.
When $q=2$, $N_H(T)$ normalizes the translation group on the
binary plane, so acts there by translations and fixes $V/Z$
pointwise. The lifted Borels of the $L_a$ have representatives
in $N_H(T)$ since they normalize the full lifted $\Sigma$
in $Y/U$. This gives the Borel assertion as soon as $E$ is
identified with $V/Z$.

## 2. Passing a largest elementary subgroup across an edge

Set $W=\langle V^Y\rangle\le Q$. Each generator group $V^y$
has $[V^y,U]=Z$. We prove there is an $h\in H$ such that
$$
                 [V,V^h]\ne1,\qquad
                 Z^h=Z,\qquad V^hR=T.                             \tag{R3}
$$
If $W$ is nonabelian, choose $h\in Y$ witnessing noncommutation.
For abelian $W$ we give the transport argument, which avoids an
assumption of a simultaneous invariant triple for all of $\Sigma$.

Use the cosets of $X,Y$ in $\langle X,Y\rangle$ with the cosets
of $T$ as edges, carrying $W$ at the $Y$-vertices. The graph is
connected by generation. All transports of $W$ cannot commute,
since their join would be a nontrivial 2-group normalized by $X$
and a plane of $H$. Choose a closest pair that do not commute.
Transport a member of a generating $V^y$ at the starting vertex.
It lies in a largest elementary subgroup of the incoming edge
group at the next vertex. Indeed $V$ lies in a largest subgroup
of $R$ by I, hence in one of $U$. Every largest subgroup of
$U$ is largest in each incident edge group at that $Y$-vertex.

At each intermediate $X$-vertex the transport commutes with
the local $V$ because the preceding $Y$-vertex carries a group
containing that $V$ and commutes with the original group by
minimality, including the original vertex itself. Hence the
transport belongs to the local $R=C_T(V)$. For a largest
elementary subgroup $F$ of the entering edge which contains it,
either $F\le R$ or $(F\cap R)V$ is largest in $R$ by I.
Thus the element still lies in a largest elementary subgroup of
every outgoing edge. At each intermediate $Y$-vertex all largest
elementary subgroups belong to $U$, so passage through this
vertex preserves the property too. At the opposite end we have
therefore placed the whole original group inside the terminal
$U$. Reverse the argument. Since $[W,U]\le Z$, the nonidentity
commutator lies in both $Z$'s, so the two $H$-labels are equal.
Conjugating back a noncommuting pair of generator groups gives
$h\in N_G(H)=H$ as claimed.

For any such pair $V,V^h\le Q$, both reciprocal actions are
defined since $Q\le T,T^h$. Each nonzero translation has full
displacement line, so $[V,V^h]=Z=Z^h$. Its centralizer on
$V^h$ is exactly that line by the reciprocal action. This
proves (R3). At each label choose such a group $B_i=V^{h_i}$
in its own coordinates. Then
$$
 T_i=RB_i,\quad U_i=R_i B_i,\quad [Q_i,B_i]\le Z_i .
$$
In the noncommuting case we have also $[U_i,B_i]\le Z_i$ by
the choice inside $Y_i$. Below, when using conjugates to
generate a normal subgroup of $X$, use the entire $X$-family
of choices of $B_i$. Every transported choice has the same
displayed properties at its point.

## 3. A two-axis calculation

We record a calculation for the natural group $S=\operatorname{SL}_2(q)$.
Suppose there is an $S$-module of elementary binary groups with
subspaces $D_i$ permuted as the $q+1$ points, disjoint in pairs,
and the translations $T_i/R$ fix $D_i$ pointwise and have
displacements in $D_i$. The same conclusion applies if we start
with an abelian 2-group, the indicated properties hold and the
$D_i$ generate. Each displacement is killed by two since each
translation fixes its displacements. Thus the squares in $D_i$
are fixed by the translations at **every** point, so vanish
by transitivity and disjointness.

For opposite points $\infty,0$, let $w$ interchange the axes
by the coordinate swap. The join $D_\infty+D_0$ is invariant
under both root groups. Identify the axes by $w$. In left actions
write $u(t)$ for the upper translation and $l(t)=w u(t)w$.
By $w=u(1)l(1)u(1)$, acting on the first axis shows
$l(1)$ adds the first coordinate to the second, and $u(1)$
adds the second to the first. Indeed in this identity the second
coordinate on an input $(x,0)$ is precisely the displacement of
$l(1)$ there, and the final first coordinate must vanish.
The diagonal $h(a)=\operatorname{diag}(a,a^{-1})$ acts as
$D(a),D(a^{-1})$ on these identified axes. By
$u(a^2)=h(a)u(1)h(a)^{-1}$, the upper parameter $a^2$ adds
$D(a)^2=D(a^2)$ times the second coordinate to the first.
Thus the multiplicative action extended by $D(0)=0$ is additive
as well. This makes $D_\infty$ a vector space over $\mathbf F_q$,
and the whole generated module a sum of natural modules. This
also holds at $q=2$.

In either use below, $m=\dim_{\mathbf F_2}D_i$,
and the action of the two-point torus on $D_i$ is a section of
its action on $T_j/U_j$ for $j\ne i$. In particular $m\le s$.
For $q>2$ a generator acts by copies of **one** irreducible
binary type of dimension $n$ and of order $q-1$. The section
is taken from a torus-invariant subgroup of $T_j/U_j$.
On its projection to $\Sigma_0$ the action is trivial by the
abelian complement quotient of $R_D\rtimes\Sigma_0$ in E.
So we may bound $m$ by the dimension of this type on
$\bigoplus_a\Sigma_a$. In passing to a section of a subgroup
of an abelian 2-group, this follows also by filtering by
intersection with the other direct factors and splitting the
odd torus action. This proves $m\le d$.

Here is the sharper bound when $k=3$. Choose a prime $r\mid q-1$,
necessarily different from three. For some $a$, $r\nmid 2^{d_a}-1$,
or the three split tori in $H/K$ would give a section whose
preimage in $H$ requires more justification. In fact the three
tori lie in the copy in $Y/U$ of E, so a Sylow $r$-subgroup
lifts isomorphically through the **2-group** $U$. That would
give local rank at least three. On this selected $\Sigma_a$
the order-$r$ element of the two-point torus acts either
trivially or by a field automorphism times a multiplier of
order dividing $2^{d_a}-1$. This follows from the semilinear
action in E on the corresponding translations. In the latter
case it is conjugate by a scalar to a field automorphism of
order $r$. Indeed the multiplier has norm one and all such
multipliers are the powers $x^{2^e-1}$ in the cyclic field group
for that Frobenius power $e$, by counting its kernel.
On scalar extension each eigenvalue of this field action has
multiplicity $d_a/r$. To see this, identify the extended field
algebra with the product over its $d_a$ distinct embeddings,
using a primitive element and the factorization of its
separable minimal polynomial. The field action permutes the
coordinates in $r$-cycles.

Let $f$ be the order of two modulo $r$. It is odd, divides $n$
and $r\ge 2f+1$. The prescribed type on restriction to this
order-$r$ element uses just $f$ distinct nontrivial eigenvalues.
Thus its contribution from this factor is either zero or at
most $f d_a/r<d_a/2$. A positive contribution is at least $n$,
so in that case the deficit from $d_a$ is greater than $n$.
A zero contribution has deficit at least $n$ from
$\max(d_a,n)$. This proves the sharper bound, including that
in equality the selected factor has zero contribution and
the other two are used in full. In the application with
$D_i$ embedded into $T_j/U_j$, its projections then have
the asserted description of $\Delta$.

## 4. The commuting case

Here $W$ is abelian, hence elementary, and $W\le R$ by
$C_T(V)=R$. Transport it to $W_i$ at the points, well defined
since $M$ normalizes $U$ and therefore $Y$. Each $W_i$ lies in
$J(R)$, since every generator element lies in a largest subgroup
of $T_i$ and belongs to $R$ as in §2. Hence $W_i\le U_j$
for all $i,j$ by I. Consequently the $W_i$ commute pairwise
by the distinct displacement lines. Put $W_*=\bigcap_i W_i$.
We have
$$
       W_j\cap Q_i=W_* \quad (i\ne j),\qquad
       c=\dim W_j/W_*\le n+s/2.                                     \tag{R4}
$$
Indeed translations at $i$ lifted in $B_i\le Q_i$ move
$W_j\cap Q_i$ only by $Z_i\le V$, reaching all points
other than $i$. Apply this again at a third point to get
membership in $W_i$ as well. Conversely $W_i\le Q_i$.
The image of $W_j$ of rank $c$ in $K_i/Q_i$ acts quadratically
on $Q_i/\Phi(Q_i)$ since the $W$-join is elementary and
normalized by $Q_i\le X$. The image of $Q_i\cap U_j$ has
codimension at most $n+s$. Intersect first with $R$, and
then with $U_j$, losing in the second step at most the
generator number $s$ of the abelian Sylow image, even if the
exponent exceeds two. Displacements there lie in the image of
$Z_j$ by $[W_j,U_j]\le Z_j$. Apply Subspace to obtain (R4).

Let $D_i$ be the image of $R_i$ on $W_*$. It consists of shears
from $W_*/V$ to $Z_i$. Their join is elementary and the groups
are pairwise disjoint. On these shears $B_i$ acts as a translation
on the target and trivially on the source since $W_*\le Q_i$.
More precisely, to obtain the $S$-action consider the subgroup
$O$ generated by the $X$-transports of the $B_i$. It acts
trivially on $W_*/V$, and projects onto $S$. Hence its action
on the shear space factors through $S$. The transport of
$R_i$ by $O$ carries the displayed family with it.
For each $i$, translation displacements on the shears belong to
$D_i$ by $[R,B_i]\le R_i$. The two-axis calculation applies,
and $D_i$ is a torus section of the image of $R_i$ in $T_j/U_j$
since $R_i\cap R_j$ has displacements in disjoint lines.
For the torus action here, the two-point stabilizer in $X$
induces the same action on the shears as its representatives
in $O$ provided $R$ centralizes the shears. If it does not,
the following argument supplies this point before the bound
of §3 is used.

Write $D_+=\sum_i D_i$. We have
$$
                  C_{W_*}(D_+)=V,\qquad \dim W_*/V\le m .           \tag{R5}
$$
The centralizer is $R$-invariant, since $R_i\triangleleft R$.
If it were larger, take a member $w$ fixed modulo $V$ by $R$
with $w\notin V$. For $b\in B_i$, $[w,b]\in Z_i$,
and $[R,b]\le R_i$ centralizes $w$. Thus every $[w,r]$
for $r\in R$ lies in $V$ and is fixed by each $B_i$, hence
vanishes. This would put $w$ in $\Omega_1 Z(R)=V$.
The commutator now embeds $W_*/V$ into
$\operatorname{Hom}_S(D_+,V)$ by $O$-equivariance. The space of
maps has binary dimension $m$, since a map on a natural summand
preserves the two fixed lines, commutes with their interchange
and all scalar parameters, hence acts by a field scalar.
This proves (R5).

The $R$-action on $D_+$ centralizes $S$, because $[R,O]$
acts by shears on $W_*$ and thus centralizes $D_+$.
Indeed $O$ centralizes $W_*/V$ and $R$ centralizes $V$,
so $[R,O]$ is trivial on both. Thus the $R$-image is a
2-group commuting with the $S$-action. An odd-order element
of the two-point stabilizer in $X$ has on $D_+$ precisely
the action obtained via $O$. To see this, its action is a
commuting product of an $S$-element of odd order and a member
of this 2-group. The second must be trivial. One can lift
the generator of the two-point torus to such an element by
taking the odd part of a cyclic lift through $R$. This justifies
the torus comparison in §3.

Take $B=W/Z$, $E=V/Z$. Then $\dim B\le n+m+c$, proving
the first inequality of (R1). This $B$ is a module for the
copy in E because $[U,W]\le Z$. A member of $P$ fixing a
nonzero element of $E$ must fix its representative since it
fixes $Z$ pointwise and has odd order. The centralizer test in
§1 excludes it.

## 5. The noncommuting case

Put $J=\bigcap_i R_i$. It contains $V$, and $R/J$ is abelian
since it embeds in a product of the quotients $T_i/U_i$.
Put $D_i=R_i/J$. Distinct $D_i$ have trivial intersection.
Indeed $B_i$ fixes $D_i$ by $[U_i,B_i]\le Z_i\le J$,
and opposite translations generate $S$ on $R/J$, so a common
member belongs to all the $D_i$. Translation displacements
are in $D_i$ by $[R,B_i]\le R_i$. This gives §3, with
$D_i$ actually embedded in $T_j/U_j$. Write $R^+=\langle R_i\rangle$
and $O$ for the group generated by all transported $B_i$ as
above. Then
$$
               R^+\le [R,O]J,\qquad [J,O]\le V .
$$
The first follows since the natural summands are generated by
translation displacements, the second by $[J,B_i]\le Z_i$.

The group $J$ is elementary. Each $B_i$ centralizes $\Phi(J)$
because it changes elements of $J$ only by central involutions.
Thus $[R,O]$ also centralizes $\Phi(J)$ by normality of $J$
in $X$. A nonzero member of $\Phi(J)\cap\Omega_1 Z(J)$
would therefore centralize $R^+$ and all $B_i$, so lie in
all $Z_i$ by $U_i=R_i B_i$ and $Z_{U_i}=Z_i$. This is impossible.

Now $[R^+,J]\le V$ since $[R,O]$ acts trivially on $J/V$.
The commutator on $R^+/J$ into $J/V$ is well defined and
alternating bilinear. It is invariant under the natural group
via $O$. On one axis $D_i$ it vanishes. Indeed applying an upper
translation of parameter one to a pairing of one vector from
each axis adds an arbitrary upper vector to the lower-axis
input while fixing the upper input. This proves $R_i'\le V$.
It is centralized by $B_i$ since $[R_i,B_i]$ is central in $U_i$,
whence $R_i'\le Z_i$. Consequently $U_i'=Z_i$ by the natural
displacements on $V$.

The argument for (R5) applies to $J$ and $R^+/J$ in place
of $W_*$ and $D_+$. In detail $C_J(R^+)=V$ by testing an
$R$-fixed coset modulo $V$ as there, and the commutator embeds
$J/V$ into $\operatorname{Hom}_S(R^+/J,V)$. Thus $\dim J/V\le m$.
With $C_0=Z(U)$ we obtain
$$
 \log_2 |U:C_0|\le\log_2|U:Z|
       = n+m+\log_2|J:Z|\le2n+2m .
$$
The group $B=U/C_0$ is elementary since $U'=Z$ has exponent
two and is central. It is a module for the copy in E.
The image $E$ of $V$ identifies with $V/Z$ by $C_V(U)=Z$.
Every element of $P$ fixes $C_0$ pointwise by fixing its
involutions and having odd order. Thus $E$ is free off zero
by the same test as in §4.

Equality requires $C_0=Z$ and $\dim J/V=m$. The square and
commutator assertions follow from $U'=Z$ and the elementary
centre. The copy in E fixes $Z$ pointwise. The elementary
subgroup $J$ gives the indicated totally singular subspace.
At the original point $j$, take $\Delta$ to be the image of
$D_i$ in $T_j/U_j$ for $i\ne j$. Then (R2) follows from
$[J,R_i]\le V$. This proves R.

The coset graph and all its translates have at most $2|G|$
vertices. The modules, shear spaces, function spaces and field
tables above use finite products of sets of size bounded by powers
of $|G|$, followed by finite lists of maps. No section of an
arbitrary odd kernel was counted as an elementary subgroup
without its indicated lift.
