# The odd kernels of the second paired case

## 1. Statement and input

Use [25-second](../quaternion/25-second.md) in full. We work in
a finite nonabelian simple group $G$, with
$$
 H_i=C_G(i),\qquad O_i=O_{2'}(H_i),\qquad X_i=H_i/O_i
$$
at every involution $i$. A center means a member of the class
$\mathcal Z$. At a center $a$ the quotient $X_a$ has a normal
product $D_a=A_a B_a$ of two isomorphic components with common
central involution $aO_a$. They are $\mathrm{SL}_2(q)$ for
odd $q\ge5$, or $2.A_7$. The centralizer of $D_a$ is generated
by $aO_a$. A crossing is a pair of distinct commuting centers.
There is at least one crossing. Each crossing interchanges
the two components at either end. In $H_a$ the involutions
over $D_a-\langle aO_a\rangle$ form one class of noncenters.

We prove a completion result. For **each** crossing there
exists an odd subgroup $T$ containing the odd cores at both
ends. Its normalizer contains the centralizers of all centers
in their connected component of the commuting graph on
$\mathcal Z$, and contains a subgroup transitive on that component. Thus as
soon as this graph is connected, all $O_a$ for centers $a$
vanish. This implication does not require that all crossings
at $a$ be conjugate under $H_a$.

At a noncenter $u$ which is a product of two commuting
centers we will construct a canonical subgroup
$L_u\triangleleft H_u$ inside $O_u$. The quotient $O_u/L_u$
is cyclic. It can be nontrivial even when the odd cores at
centers are trivial. At centers set $L_a=O_a$.

For quotient notation we often omit the image symbol. All
comparisons of 2-elements in different quotients will be
made on actual 2-subgroups lifting the specified 2-groups or
by Sylow conjugacy in a single odd fiber. A 2-group stabilizing
an odd fiber has a fixed point in it. In particular for
commuting involutions $i,j$ the group $H_i\cap H_j$ maps
onto $C_{X_i}(j)$ with kernel $C_{O_i}(j)$.

## 2. Five centers in a four-dimensional space

Take a crossing $a,b$ and write $u=ab$. By
[25-second §§2,4,5](../quaternion/25-second.md) and
[CommonCentre §6](CommonCentre.md), $u$ is a noncenter
and the following three groups have a common simple diagonal
$\Delta$ in the common quotient modulo odd order of
$H_a\cap H_b=H_a\cap H_u$.

* In $X_a$ and $X_b$ this is the simple diagonal fixed by
  the other center on the two components. Its centralizer
  within the common centralizer in either quotient is
  $\langle a,b\rangle$.
* In $X_u$ the diagonal is an actual **single** simple
  component $\Delta_u$, centralized by $a,b$. In particular
  any 2-element of the common centralizer mapping into the
  diagonal in one description maps into it in the others
  by [CommonCentre §2](CommonCentre.md).

At $a$ and $b$ the centralizer of the other center in the
quotient has trivial odd core. Indeed its normal odd
subgroup centralizes its normal simple diagonal. Thus
$$
        C_{O_a}(b)=O_{2'}(H_a\cap H_b)=C_{O_b}(a).          \tag{1}
$$
The fixed group $C_{O_u}(a)$ is contained in this group.

Lift any four $W$ of the diagonal inside $H_a\cap H_b$.
It meets $\langle a,b\rangle$ trivially, since the simple
diagonal has trivial center. Put
$$
 U=\langle a,b\rangle\times W,\qquad
 \mathcal P=\{a,b\}\cup\{uw:w\in W^\#\}.
$$
Here $W^\#$ means $W-\{1\}$. We record explicitly the
symmetry of this configuration. At $a$, write
$w=rr^b$ for $w\in W^\#$, with $r$ a root of order four
on the first component. The lifts of the four in this
component generate a quaternion eight by the unique
involution and the two independent simple images. Its
product with the mate, extended by $b$, is a 2-group.
Lift that group through $U$ in $H_a$. For $t\in W^\#$
different from $w$ this gives in $G$
$$
      r^2=a,\quad w^r=w,\quad b^r=abw,\quad t^r=ta.
$$
The last equation uses the anticommuting lifts of $w,t$
on the first coordinate. Thus $r$ normalizes $U$, fixes $a$
and induces $(b,uw)(ut,uwt)$ on $\mathcal P$. The same
argument at $b$ gives $(a,uw)(ut,uwt)$ fixing $b$.
In particular these permutations are transitive on ordered
pairs of different points, since the stabilizer of $a$
is transitive on the other four. All five points are centers.
Their product is one and any four are independent, as one
can read off using $a,b,uw,ut$. The ten products of distinct
pairs are different and are noncenters by 25-second. They
exhaust the rest of $U^\#$. Thus $\mathcal P$ is the
five-point ovoid of this binary projective three-space.

In particular we can use the preceding description for
**any** ordering $a,b,c,d,e$ of the points. For $u=ab$
the four $W$ has nonidentity members $uc,ud,ue$, lying
in the diagonal in each of $X_a,X_b,X_u$. At the remaining
center $c$ we have
$$
   cu=de\ \text{in the diagonal at }c,a,\qquad
   u\in D_c-\langle c\rangle\quad\text{in }X_c.            \tag{2}
$$
Indeed for the pair $c,a$ the three diagonal involutions
are $cab,cad,cae$. The first is $cu$. This also shows that
$u$ is conjugate in $G$ to a noncentral involution in
the product at a center, and hence that all noncenters
arising here, across all choices of crossing, are conjugate.

## 3. Which odd groups go into the noncenter kernel

For $u=ab$ the component $\Delta_u$ is the unique component
of $X_u$. In fact $C_{X_c}(u)$ is soluble by (2).
On the two simple coordinates the involution induced by
$u$ is inner and nontrivial, with soluble centralizer.
These centralizers are dihedral in the linear case and
subgroups of the product of the dihedral group of order
eight with $S_3$ in $A_7$. The remaining outer actions
are soluble and the action kernel has order two.
It follows by odd lifting and Part I that $C_{H_c}(u)$
and $C_{X_u}(c)$ are soluble. Every other component
of $X_u$ would centralize $c$, since $c$ lies in
$u\Delta_u$ and $u$ is central. This proves uniqueness,
and in particular normality of $\Delta_u$. It also shows
that all choices of a crossing with product $u$ give that
same component.

Put $R=C_{X_u}(\Delta_u)$, so $R\triangleleft X_u$ and
$O_{2'}(R)=1$. We first prove
$$
                           C_{O_c}(u)\le O_u.              \tag{3}
$$
Let $Y$ be the image of $C_{O_c}(u)$ in $X_u$.
It is odd and normal in $C_{X_u}(c)$, which contains $a$.
Every $a$-fixed member of $Y$ lifts to an $a$-fixed
member of $C_{O_c}(u)$. By (1) this belongs to $O_a$,
hence to $C_{O_a}(b)$ since $b=au$. Its image in $X_u$
centralizes $\Delta_u$, as it belongs to the odd core
of $C_{X_u}(a)$ by (1). Now $a$ centralizes $\Delta_u$,
so it acts trivially on the image of $Y$ in
$\operatorname{Aut}(\Delta_u)$. Every member of this
image has an $a$-fixed representative in $Y$. We conclude
$Y\le R$. Since $R\le C_{X_u}(c)$ by $c\in u\Delta_u$,
we have $Y\triangleleft R$ and $Y=1$, proving (3).

Next
$$
                  C_{O_a}(u)=C_{O_a}(b)=C_{O_u}(a).
                                                               \tag{4}
$$
Only the inclusion in $O_u$ needs proof. The image in
$X_u$ of the middle group centralizes $\Delta_u$ as
just used, so is fixed by $c$. Every image element lifts
to a $c$-fixed element of $C_{O_a}(b)$. This belongs to
$O_c$ by (1) and therefore to $O_u$ by (3).

In fact $O_{2'}(C_{X_u}(a))=1$ by (1) and (4).
We will only need (3) and (4).

## 4. The reverse image is on an antidiagonal

Continue to write $u=ab$ and $c,d,e$ for the other three
centers. Put $P_c=C_{O_u}(c)$, and let $\Gamma_c$ be its
image in $X_c$. Thus
$$
    \Gamma_c\triangleleft C_{X_c}(u),\qquad
    \Gamma_c\cong P_c/C_{O_c}(u)                            \tag{5}
$$
by (3) and fixed lifting. We have
$$
                         C_{\Gamma_c}(a)=1.                \tag{6}
$$
Indeed an $a$-fixed member has a fixed representative
in $P_c$. By (4) the representative belongs to $O_a$,
and by (1) it belongs to $O_c$. The involution $a$
therefore inverts $\Gamma_c$, since the injective map
$g\mapsto g^{-1}g^a$ on this group is onto. In particular
$\Gamma_c$ is abelian.

Identify the two simple coordinates at $c$ by $a$.
By (2), $u$ induces the same inner involution $s$ on
both coordinates. In the linear case put
$$
           \epsilon\in\{1,-1\},\quad \epsilon\equiv q\bmod4,
           \qquad d_0=(q-\epsilon)_{2'} .
$$
The odd subgroup $\Gamma_c\cap D_c$ projects injectively
to the product of the two simple coordinates, since the
kernel has order two. It lies on their preserving tori,
of order $(q-\epsilon)/2$, since the two actions centralize
$s$ and have odd order. Equation (6) puts the image on
the antidiagonal
$$
                              (t,t^{-1}).
$$
In particular $\Gamma_c$ meets either individual component
trivially.

The full special linear torus over the first preserving
torus commutes with $u$ in $X_c$, since it commutes with
the root in its component. Its commutator with $\Gamma_c$
is contained in the intersection just proved trivial,
by (5) and preservation of each component by odd elements.
The same holds on the second coordinate. Consequently
there are no field projections on $\Gamma_c$. In fact at
$q=p^f$ a field power of exponent $0<l<f$ centralizing
a special linear torus generator would give
$q-\epsilon\mid p^l\pm1$ by the eigenvalue pair, whereas
$p^l+1\le q/3+1<q-1$. The determinant signs are trivial
by odd order. By the action kernel at $c$, we have
$\Gamma_c\le D_c$. Thus $\Gamma_c$ is cyclic of order
dividing $d_0$.

The action of $d$ on this antidiagonal is trivial.
Indeed $d=ac\,t_0$ for the diagonal involution $t_0=acd$
at $c,a$. This involution and $cu$ induce distinct commuting
inner involutions on each simple coordinate. The preserving
torus is cyclic, with $s$ its only involution. Therefore
$t_0$ interchanges the eigenlines and inverts each torus.
Composing with $a$ fixes the antidiagonal pointwise.
Likewise $e$ fixes it. Hence the four $W$ of §2,
with members $uc,ud,ue$, acts trivially on $\Gamma_c$.

For $2.A_7$ the odd outer image is trivial and the odd
projection on either coordinate lies in the cyclic three
on the three fixed letters of the double transposition
$s$. This follows from the same centralizer calculation
as in §3. Again the only possible image is antidiagonal.
Relabel so that $s=(12)(34)$. The element
$(1324)(56)$ has square $s$. A lift on the first component
of $D_c$ centralizes the chosen root over $s$, since the
root is its square up to a central sign. This lift lies
in $C_{X_c}(u)$ and inverts the three on that coordinate
alone. By (5) the antidiagonal image must therefore be
trivial. In this case set $d_0=1$.

We have in all cases
$$
    \Gamma_c\text{ cyclic of order dividing }d_0,\qquad
    [\Gamma_c,W]=1,\qquad a\text{ inverts }\Gamma_c.       \tag{7}
$$

## 5. A canonical kernel at a noncenter

Let $J=C_{O_u}(W)$. The subgroups
$J\cap C_{O_c}(u)$ for $c,d,e$ coincide. Indeed $J$
centralizes all three, so (1) applies between any two
of them. Also $P_c=C_{O_u}(uc)$, and similarly for
$d,e$. Thus (5) and (7) give exactly the hypotheses
of [FixedCharacters §1](FixedCharacters.md), in its
kernel form, for the four $W$ acting on $O_u$. We obtain
$$
 \begin{split}
 L_u&=C_{O_c}(u)[O_u,c]\triangleleft O_u,\qquad
                 O_u/L_u\cong\Gamma_c,\\
 C_{L_u}(c)&=C_{O_c}(u).
 \end{split}                                               \tag{8}
$$
The same formulas hold for $d,e$. The displayed product
is normalized by $U$ and by $C_G(u,c)$. The quotient is
inverted by $a$ since its representatives may be taken
in $P_c$ and (7) holds. Thus $C_{O_u}(a)\le L_u$, and
likewise for $b$. Combining with (4) we have
$$
                 C_{L_u}(i)=C_{O_i}(u)
                            \quad(i\in\mathcal P).          \tag{9}
$$

We check that $L_u$ is intrinsic to $u$. In $X_u$ the
class of $c$ is all involutions $uw$ with $w$ an
involution in $\Delta_u$, since this simple group has
one class of involutions. The formula
$K(c)=C_{O_c}(u)[O_u,c]$ makes sense for any involution
over such an element, as it is conjugate to $c$ in
$H_u$ by odd lifting. For different lifts of the same
element the subgroups $K(c)$ agree, since they are
$O_u$-conjugate and normal in $O_u$ by (8).

If $d_0=1$, then $L_u=O_u$. Otherwise the involution
graph of $\Delta_u$ is connected. In fact the only
remaining case is $\mathrm{PSL}_2(q)$ with
$(q-\epsilon)/2\ge6$. The dihedral centralizer of an
involution has two noncommuting reflections, so its
graph has a component which is not complete. In a
simple group with disconnected involution graph every
component is complete by
[II, Chapter 12, e12:read](../../Embedding/12-recognition.tex).

Every edge of this graph is contained in a four. Every
four in $\Delta_u$ can be used in §2 with the original
$a,b$. Indeed it is centralized by $a$ and lifts inside
$C_{H_u}(a)$, and its image in the common quotient is
the indicated four of the diagonal. Use (8) at that
four. It gives equality of $K(c)$ for the lifts of
the two endpoint involutions multiplied by $u$. Along
paths this proves that $K(c)$ is constant on the entire
class. In particular
$$
                            L_u\triangleleft H_u.           \tag{10}
$$
Since $\Delta_u$ is the unique component, (8) uses the
same class also for any other crossing with product $u$.
This proves independence of all choices and transport
by conjugation.

## 6. Two noncenters

We claim that for every two distinct involutions in $U$
we have
$$
                     C_{L_i}(j)=C_{L_j}(i).               \tag{11}
$$
The cases involving a center are (1) and (9). For two
noncenters $u,v$, first assume that their representing
pairs of points are disjoint. Then $i=uv$ is a center.
By (9),
$$
 C_{L_u}(v)=C_{L_u}(i)=C_{O_i}(u)=C_{O_i}(v)=C_{L_v}(u).
$$

In the remaining case write $u=ab,\ v=ac$. Let $Y$ be
the image of $C_{O_u}(v)$ in $X_v$. It is normalized
by $a$. A fixed element for $a$ lifts to an $a$-fixed
element of $C_{O_u}(v)$. By (4) at $u$ and then at $v$
the latter belongs to $O_a$ and then $O_v$. Thus
$C_Y(a)=1$. As $a$ centralizes $\Delta_v$, it acts
trivially on the projection of $Y$ to
$\operatorname{Aut}(\Delta_v)$. Odd lifting forces that
projection to be trivial. Now $b=vw$ in $X_v$ for an
involution $w\in\Delta_v$ by §2. Consequently $u=avw$
acts on $Y$ in the same way as $a$. Yet $u$ centralizes
$Y$ by its definition, so $Y=1$. Reversing $u$ and $v$
gives
$$
                     C_{O_u}(v)=C_{O_v}(u).
$$
On $O_u/L_u$, $a$ inverts and $c$ acts trivially by (8),
so $v=ac$ inverts. Hence the common fixed group is
contained in $L_u$. The reverse argument puts it in
$L_v$ too. This proves (11) in the last case.

## 7. Completing the subgroups and moving the centers

Set $T=\langle L_i:i\in U^\#\rangle$. For **each** four
$F$ in $U$ we have
$$
                         T=\langle L_i:i\in F^\#\rangle.    \tag{12}
$$
Indeed if $j\in U-F$, apply four generation to $F$ acting
on the odd group $L_j$. Its fixed groups belong to the
right side by (11). On any elementary eight in $U$
containing $F$, (11) and normalization of each value by
that eight permit [OddSpan](../../B4/OddSpan.md) with
Part I. Thus $T$ has odd order. By varying the eight,
$C_T(i)=L_i$ for every $i\in U^\#$.

Let $N=N_G(T)$. Then $N_G(U)\le N$ by transport.
Also $C_G(F)\le N$ for every four $F\le U$ by (12)
and normality of the values at the three points.
In particular $O_i\le N$ for **all** $i\in U^\#$,
by four generation using a four disjoint from
$\langle i\rangle$ on $O_i$. Here the individual fixed
groups lie in centralizers of fours containing $i$.

We claim
$$
                              H_i\le N
                              \qquad(i\in U^\#).           \tag{13}
$$
For the center $a$, the image of $N\cap H_a$ in $X_a$
contains the diagonal from $C_G(a,b)$. For $w\in W^\#$
it also contains $C_{X_a}(w)$ from $C_G(a,w)$. In
particular it contains an individual order-four root
in the first component, by $w=rr^b$. Its intersection
with this component projects nontrivially on the
simple coordinate and is normalized by the diagonal,
which induces all inner automorphisms. Thus the
intersection projects onto the simple group and is
the whole component by perfectness. The other component
follows by $b$. Furthermore $C_{X_a}(w)$ covers
$X_a/D_a$ because the noncentral involutions of $D_a$
form one $D_a$-class. This gives $H_a\le N$, since
$O_a\le N$. We may relabel to use any center of $U$.

For $u=ab$, the image of $N\cap H_u$ in $X_u$ contains
$\Delta_u$ from $C_G(a,b)$ and $C_{X_u}(c)$ from
$C_G(u,c)$. This last centralizer covers $X_u/\Delta_u$
because the class of $c$ in $X_u$ is a single
$\Delta_u$-class by §5. Again $O_u\le N$, proving
(13) in the remaining case.

Finally let $b'$ be **any** center distinct from $a$
commuting with $a$. Form the configuration of §2 at
$a,b'$, writing $W'$ for its four, and take
$v\in(W')^\#$. Then $v$ is over a noncentral involution
of $D_a$, hence is conjugate by $H_a$ to $w$ of §2.
It follows from (13) that $H_v\le N$. In the new
configuration, $v$ is the product of two of the three
points other than $a,b'$. By §2 both $a,b'$ belong to
$v\Delta_v$ in $X_v$. Since $\Delta_v$ has one class
of involutions, $a$ and $b'$ are conjugate in $H_v$
by odd lifting. Thus the $N$-orbit of $a$ contains
every neighbor of $a$, without comparing the orbits of
those neighbors in $H_a$.

Apply the same assertion by conjugation at every point
of this orbit. Hence the whole commuting component of
$a$ on $\mathcal Z$ is contained in the orbit, and
the centralizers of all its members are in $N$.
The chosen conjugators of $a$ into that component
stabilize it, as do the elements of $H_a$. Thus the
setwise stabilizer of the component in $N$ is transitive
on it. If the graph is connected, $N$ contains all the
centers, which generate $G$ by simplicity. The normal
odd subgroup $T$ must be trivial, in particular
$O_a=1$. Then (8) gives $O_u$ cyclic of order dividing
$d_0$ for every product of a crossing.

## 8. Scope of the proof

All normality used in the completion is given by (10)
or by the definition of $O_i$. In OddSpan itself the
seven groups only need invariance under the eight and
the fixed-group inclusions (11). The argument uses
Part I for odd-order solvability, Part II for the
one graph assertion about $\Delta_u$, the odd group
lemma FixedCharacters, and the transferred components
of 25-second, with its two order maxima. The former
outer section bound there entered only through
[CommonCentre §2](CommonCentre.md) and is now
dispensed with by [FixedAction §8](../outer/FixedAction.md).
The local calculations use just the
involution, torus and automorphism facts in Parts III
and IV and the quaternion-cover facts used in 25-second.
They include $q=5,9$, where $d_0=1$, and the alternating
option even if it is separately excluded. The graph
of centers in $G$ is a distinct global issue from the
involution graph of $\Delta_u$. Only the last two
sentences of §7 need connectivity of the former.
Everything in the proof is a finite subgroup, image,
class or path calculation. In either graph one can
shorten every path to length at most $|G|-1$.

For the global conclusion, [PairedAlternating](../outer/PairedAlternating.md)
excludes the alternating case using 25-second, and
[26-orbits §§1–5](../quaternion/26-orbits.md) proves
connectivity of the centers in the linear case using
only §§2–4 here. Hence the vanishing of $O_a$ at the
centers and the cyclic bound on $O_u$ for the noncenters
are available in [26-orbits §6](../quaternion/26-orbits.md)
without a connectivity hypothesis.
