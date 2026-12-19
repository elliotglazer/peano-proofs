# A crossing forces a four acting on a simple section

## 1. Setting and conclusions

Take the rank-at-least-two case of [Universal](Universal.md).
Denote the conjugates of
the chosen canonical lift by $K_i$, and put
$$
 I_i=O(K_i),\quad C_i=C_G(K_i),\quad N_i=N_G(K_i).
$$
Assume the centralizers are tight in the following precise sense.
If $i\ne j$ then $C_i\cap C_j$ has odd order. Hence if $s$ is an
involution of $C_i$ then $H_s\le N_i$ by uniqueness of the index.
In particular $C_i\cap H_s\triangleleft H_s$. The whole $K_i$ is
the canonical lift of its image in $X_s=H_s/O_s$ by universality.
This implies $I_i\le O_s$.

Consider commuting involutions $t\in C_i$ and $u\in C_j$ with
$i\ne j$. Assume the following hypotheses from the crossing
analysis of [Four](../standard/Four.md), here taken explicitly.

1. The centralizers $C_i$ have 2-rank at least two, and for
   distinct indices $i,j$ no four in $C_i$ lies in $N_j$.
2. For every such commuting pair, each acts trivially on the
   other's quotient $K_j/I_j$ or $K_i/I_i$ as appropriate.

The conclusions below concern exactly this case. Neither the
tightness assumption nor conditions 1 and 2 are asserted for
arbitrary canonical lifts.

**Common subgroup.** The third involution $w=tu$ has yet another
index $k$. There is one perfect subgroup $D$ such that
$$
 D=C_{K_i}(u)^{(\infty)}=C_{K_j}(t)^{(\infty)}
   =C_{K_k}(t)^{(\infty)},\qquad K_h=D I_h
       \quad(h=i,j,k).                               \tag{1}
$$
It has the same 2-rank and the same quotient modulo its odd core
as $K_i$. It commutes with $C_i,C_j,C_k$.

**Active simple section.** For some involution $a$ of a four in
$D$, the following configuration occurs in $X=H_a/O_a$. Let
$U$ be the image of $C_j$. There is a nonidentity element $y$
of odd order with
$$
 [y,U]=1,\qquad
 y\in\bigcap_{f\in U,\ |f|=2}O(C_X(f)).
                                                        \tag{2}
$$
The images of $t,u$ are distinct commuting involutions. We use
the same letters for them. There are an involution $b$ and a
2-element $x$ with
$$
 [b,t]=[b,U]=[b,C_i^{\,*}]=1,\qquad
 y^b=y^t=y^{-1},\qquad
 x\in C_U(u),\quad t^x=tu,                            \tag{3}
$$
where $C_i^{\,*}$ denotes the image of $C_i$. Here $U$ contains
a four through $u$, and $C_U(f)$ is normal in $C_X(f)$ for
every involution $f\in U$. The element $y$ normalizes every
component of $X$ and has nontrivial action on at least one.
Call these latter components active.

For each active $L$ put $S=L/Z(L)$. Every involution of $U$
normalizes $L$ and induces a nonidentity automorphism of $S$.
For a four $V\le U$, its image $V^*$ is a four in
$\operatorname{Aut}(S)$. The image $y^*$ is nonidentity, centralizes
$V^*$, and satisfies
$$
 y^*\in\bigcap_{f^*\in (V^*)^\#} O(C_B(f^*)),
 \qquad B=\langle S,V^*,y^*\rangle\le\operatorname{Aut}(S).
                                                        \tag{4}
$$
Here we identify $S$ with its inner automorphism group. The
following extra restrictions separate two cases.

* If there is more than one active component, then
  $[C_L(f),V]\le O(C_L(f))$ for every $f\in V^\#$.
* If just one is active, $U,t,x,b$ all normalize it.
  The actions of $U,t,x,b$ on $S$ satisfy
  (2) as to commutation, and the relations (3) involving those
  four objects. In particular the image of $u$ is a nonidentity
  commutator of 2-elements generating a 2-group.

These are necessary conditions for a crossing. They reduce the
remaining simple-group tests to sections of proper subgroups.
The tests are not assumed solved here.

## 2. Three attached involutions and a common perfect subgroup

Choose a Sylow subgroup $P$ at two of $C_i$ containing $t$ and
normalized by $u$, by intersecting $C_i$ with a Sylow subgroup
of $C_i\langle u\rangle$ containing both. Since
$C_P(u)\le C_i\cap N_j$, it has just the one involution $t$.
In particular $t\in Z(P)$ by finding a nonidentity involution
fixed by $u$ in $Z(P)$. As $P$ contains a four, $C_P(u)<P$.
The even set of cosets of $C_P(u)$ has a second fixed point
under $u$. A representative $r$ outside $C_P(u)$ therefore has
$r^{-1}r^u\in C_P(u)$ nonidentity and inverted by $u$. It equals
$t$, so $u^r=ut$ and $t^r=t$. Thus $w=ut$ is attached to an
index $k$. If $k=i$, then $u\in C_i$, and if $k=j$, then
$t\in C_j$, both impossible. By symmetry there is a 2-element
$x\in C_j\cap H_u$ with $t^x=tu$. The permutations induced
on $\{t,u,w\}$ generate the full symmetric group.

Put $F=H_t\cap H_u=H_t\cap H_w=H_u\cap H_w$. For each of
these three involutions $v$, with attached index $h$, let
$D_v=C_{K_h}(\langle t,u\rangle)^{(\infty)}$.
By [Universal §§1–2](Universal.md#1-the-component-of-the-common-centralizer)
each $D_v$ is perfect and subnormal in $F$ and maps onto
$K_h/I_h$ with odd kernel. In $X_t$ the image of $D_u$ is
either a component fixed pointwise by the image of $u$ or
the full diagonal in a pair interchanged by that image. The
same holds for $D_w=D_u^r$, with the same action on the
components since $w=ut$ and $t$ is central in $H_t$. Thus the
two supports are orbits of one permutation. They are equal or
disjoint.

If disjoint, the image of $r$ moves each component in the first
support. But $C_i\cap H_t$ is normal in $H_t$ and contains $r$.
Its image in $X_t$ therefore contains each moved component by
the component dichotomy for a normal subgroup. It contains the
image of $D_u$, forcing $D_u\le C_i\cap H_t$ by perfectness
and the solvable kernel. Since $D_u$ centralizes $u$, this
puts a four in $C_i\cap N_j$, a contradiction.

If the supports agree, the images coincide. In the paired
case they are the image of the same diagonal, which depends
only on the action swapping the pair. Thus $D_u=D_w$. Indeed
both are perfect and subnormal in $F$, and coincide modulo a
normal odd subgroup of $F$. In the common preimage, intersect
each subnormal chain as in Universal §3. The factors above the
bottom group are solvable, so each bottom group is the last
derived subgroup of that preimage. Symmetry under the two
transpositions now gives (1).

## 3. An odd group factorization

Let a four $A=\langle p,q\rangle$ act on any odd group $R$.
Write $R^-(p)$ for the set inverted by $p$. Then every element
of $R^-(p)$ is of the form
$$
                s h s,\quad s,h\in R^-(p),\quad
                s^q=s,\quad h^q=h^{-1}.               \tag{5}
$$
The inverted sets need not be subgroups. For $z\in R^-(p)$
solve $c(z^q)^{-1}c=z$. There is a unique solution since
$c d c=e$ is equivalent to $(cd)^2=ed$ and squaring has a
unique inverse in an odd group, given by taking one fixed
power. The same equation with $z,z^q$ interchanged is equivalent
by inversion and rearrangement, so $c^q=c$. Also $c^p=c^{-1}$
by uniqueness. Take $s^2=c$ and put $h=s^{-1}zs^{-1}$.
This has the required properties.

Since $[R,p]$ is generated by $R^-(p)$ by taking square roots
and using $r^{-1}r^p\in R^-(p)$, it follows from (5) that
$$
 [R,p]=\langle[C_R(q),p],[C_R(pq),p]\rangle .          \tag{6}
$$
The same proof of (5) works for any two commuting involutory
operators, including degenerate actions.

## 4. Locating a nontrivial odd element

Choose a four $P\le D$ with nontrivial image in
$(D/O(D))/Z(D/O(D))$. For this choice we use the noncentral
involution assertion for the corresponding quasisimple quotient,
as in [Noncentral](../../B5/Noncentral.md). A noncentral
involution is in a four when the 2-rank is at least two.
In a Sylow subgroup take a different central involution if
available. If the chosen involution is the unique central one,
use any other involution in the Sylow subgroup. Lift the four
through the odd kernel by a Sylow subgroup of its preimage.

The $D$-conjugates of $P$ generate $D$. Their normal closure
projects onto $D/O(D)$ by quasisimplicity and noncentrality,
so has solvable quotient in the perfect $D$. If
$[I_j,P]\le N_i$, conjugation by $D\le N_i$ and commutator
expansion give $[I_j,D]\le N_i$. Thus $K_j\le N_i$. Indeed
$\langle D,[I_j,D]\rangle$ is the normal closure of $D$ in
$D I_j$ and has solvable quotient, so equals $K_j$. Then
$K_i\cap K_j$ is normal in $K_j$ and contains $D$, forcing
$K_j\le K_i$ and equality by equal orders. This is impossible.

Consequently (6) supplies generators $a,b$ of $P$ with
$[C_{I_j}(a),b]\not\le N_i$. Some element of $C_{I_j}(a)$
inverted by $b$ lies outside $N_i$. The involution $t$
normalizes $I_j$ since $t\in H_u\le N_j$, and commutes with
$P$. Apply (5) with the commuting operators $b,t$. The part
fixed by $t$ lies in $H_t\le N_i$. We obtain
$$
        y_0\in C_{I_j}(a)-N_i,\qquad
        y_0^b=y_0^t=y_0^{-1}.                         \tag{7}
$$

Both $C_i,C_j$ centralize $a$. For a four $V_i\le C_i$ the
three groups $C_{O_a}(f)$ for $f\in V_i^\#$ generate $O_a$
by four generation in an odd group. Each lies in $H_f\le N_i$,
so $O_a\le N_i$. The same gives $O_a\le N_j$. The image $y$
of $y_0$ in $X$ is nonidentity by (7). For every involution
$f_0$ of $C_j$ we have $I_j\le O_{f_0}$. Hence $y_0$ belongs
to $C_{O_{f_0}}(a)$, a normal odd subgroup of $H_{f_0}\cap H_a$.
This intersection maps onto $C_X(f)$ for $f$ the image of
$f_0$, by the odd fiber argument. Every involution of $U$
has such a lift by Sylow, giving (2). Further the image of
$C_{C_j}(f_0)$ is $C_U(f)$ by fixed representatives, and
$C_{C_j}(f_0)$ is normal in $H_{f_0}\cap H_a$. This proves
the normality in §1. All relations in (3) are inherited
since $b\in D$, $x\in C_j$, and the kernel is odd.

## 5. Passing to an active simple section

Fix an involution $f\in U$. Since $y\in O(C_X(f))$,
it centralizes $C_Q(f)$ for $Q=O_2(X)$ and hence centralizes
$Q$ by the commuting automorphism lemma in
[Components §3.1](../../B5/Components.md#31-first-pass-to-the-odd-core-quotient).
It normalizes every component of $X$ by the odd support
argument of [Universal §2](Universal.md#2-entry-into-the-other-layer),
applied with $f$ in place of $v$ and $y$ in place of $j$.
Indeed every relevant commutator with $C_{E(X)}(f)$ belongs
to $O(C_X(f))$ here. If $y$ acted trivially on every component
the elementary self-centralizer lemma would put it in the
centre of $Q E(X)$, a 2-group. Thus some component is active.

Let $L$ be active. If $f$ interchanged $L,L^f$, the perfect
diagonal in $C_X(f)$ would be a component there, as the
derived group of the fixed subgroup in the subnormal product
$LL^f$. It centralizes $O(C_X(f))$. Projection to the
$L/Z(L)$ coordinate would make $y$ trivial on that quotient,
and hence trivial on $L$ by the central correction argument.
If $f$ centralized $L$, then $L$ itself would be a component
of $C_X(f)$ giving the same contradiction. Thus every
involution of $U$ normalizes and acts nontrivially on $L$.
Every four in $U$ acts faithfully.

We verify (4), including the issue that fixed points in a
central 2-quotient need not have fixed lifts. Write $Z=Z(L)$,
$S=L/Z$, $T=C_S(f^*)$, $P$ the image of $C_L(f)$ in $S$,
and $J=O(P)$. For a lift $l$ of a member of $T$,
$l^f=l c_l$ with $c_l\in Z$. These corrections multiply
homomorphically on the full preimage of $T$. It follows that
$P\triangleleft T$ and $T/P$ is a 2-group. Since $y$ centralizes
$Z\le Q$ and commutes with $f$, the corrections of $l$ and
$l^y$ are equal, and $[T,y^*]\le P$. Also $[P,y^*]\le J$.
Indeed $[C_L(f),y]$ lies in $O(C_X(f))\cap C_L(f)$,
normal of odd order in $C_L(f)$.

Now $J$ is invariant under $T,V^*,y^*$. Modulo $J$, for each
$d\in T$ the element $d^{-1}d^{y^*}$ centralizes $P/J$
since $y^*$ centralizes $P/J$ and $d$ normalizes it. It
belongs to $P/J$, so is in its centre and fixed by $y^*$.
Iteration shows its order is odd. The centre of $P/J$ has no
nonidentity odd element by the definition of $J$. Thus
$[T,y^*]\le J$. Since $C_B(f^*)=T\langle V^*,y^*\rangle$,
the subgroup $J\langle y^*\rangle$ is normal of odd order
in that centralizer. This proves (4). In particular the
argument gives the more precise conclusion
$$
                   [C_S(f^*),y^*]\le O(C_S(f^*)).
                                                        \tag{8}
$$

For two or more active components, $C_U(f)\cap L$ is odd.
Any involution there would centralize the other active
component, impossible. This intersection is normal in $C_L(f)$.
Since $V$ lies in $C_U(f)$ and normalizes $L$, it follows that
$[C_L(f),V]\le O(C_L(f))$, as claimed. For a single active
component its preservation by $U,t,b$ follows since all
normalize $\langle y\rangle$. The elements $x,t$ generate
a 2-group since $x^t=xu$ and $u$ centralizes them both.

## 6. Normalized odd subgroups and the transposition constraint

Write $B_j$ for the image of $C_{K_j}(a)$ in $X$ and
$Y_j$ for the image of $C_{I_j}(a)$. Both commute with
$U$, with $b\in B_j$ and $y\in Y_j\triangleleft B_j$.
The group $Y_j$ is odd. For each $f\in U$
of order two,
$$
             C_X(f)\le N_X(B_j)\cap N_X(Y_j).           \tag{9}
$$
Indeed $H_{f_0}\le N_j$ for the lift $f_0\in C_j$ and
$H_{f_0}\cap H_a$ maps onto $C_X(f)$. Further
$$
       |Z(K_j)|\text{ odd}\quad\Longrightarrow\quad
                       |B_j\cap U|\text{ odd}.          \tag{10}
$$
An involution in the intersection would have involution lifts
in both subgroups upstairs. These lifts are conjugate by
$O_a$ inside the preimage of the order-two group by Sylow
conjugacy. But $O_a\le N_j\cap H_a$ normalizes both
$C_{K_j}(a)$ and $C_j$. This yields an involution in
$C_{K_j}(a)\cap C_j\le Z(K_j)$.

Neither (9) nor (10) requires uniqueness of the active component.
In particular for **every** active $L$, every four $V$ of $U$,
and every $f\in V^\#$, one has
$$
 [C_L(f),y]\le Y_j\cap L\le C_L(V),\qquad
 [[C_L(f),V],y]=[[C_L(f),b],V]=1.
$$
For the first containment use (9) and normalization of $L$
by $y$. In the two commutators the inner groups lie respectively
in $C_U(f)$ by its normality in $C_X(f)$, and in $B_j$ by
(9). If $b$ moves $L$, the second equality forces $V$ to
centralize the image of $C_L(f)$ in $S$ pointwise. Indeed for
$l\in C_L(f)$, the product $l^{-1}l^b$ is centralized by $V$,
and $V$ normalizes both distinct components. Projection to
$L/Z(L)$ gives the claim.

As a consequence $L$ cannot be generated by the three
$C_L(f)$, $f\in V^\#$. Otherwise $L$ would normalize $Y_j$,
so $Y_j\cap L$ would be an odd normal subgroup of $L$.
It is trivial since $O(X)=1$ and $L$ has 2-group centre.
Then $[L,y]=1$, contrary to activity.

Finally suppose only one component is active and take the
image, again called $r$, of the first
transposition element in §2. It centralizes $b,t$ and
$u^r=ut$. If $r$ moves the unique active $L$, then
$$
                         [b,C_L(t)]\le Z(L).           \tag{11}
$$
Indeed $r$ belongs to the image of $C_i\cap H_t$,
normal in $C_X(t)$, and $b$ centralizes that image.
For $l\in C_L(t)$ the element $l^{-1}l^r$ is in this
image. The $L$ and $L^r$ coordinates are preserved by $b$.
Hence $[b,l]\in Z(L)$, where $b$ need not act trivially.
In particular the action on the image of $C_L(t)$ in
$S$ is trivial. In applications of (11) here $Z(L)=1$.

The argument for this crossing is local. Subgroups and their
quotients all have order bounded by that of the given table,
and the action groups on the simple sections can be searched
among at most $n^n$ permutations for a table of size $n$.
The choices in (5) use a bounded power in an odd subgroup.
Each use of the catalogue is on the simple quotient of a
component of $X_a$, hence on a proper section of $G$.
