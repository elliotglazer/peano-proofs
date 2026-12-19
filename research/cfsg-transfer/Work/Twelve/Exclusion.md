# Two counts for the centralizer of order 192

## 1. Statement

We use right conjugation $x^g=g^{-1}xg$, so
$[x,g]=x^{-1}x^g$. An eight here is elementary abelian.
For a group $H$ the characteristic two condition means
$C_H(O_2(H))\le O_2(H)$.

**Proposition.** No finite group $G$ has the following data.

1. Let $T$ be a Sylow $2$-subgroup of order $64$, $z$ a central
   involution of $T$, $Z=\langle z\rangle$, and $C=C_G(z)$.
   The group $Q=O_2(C)$ is extraspecial of order $32$ with
   center $Z$. There is a normal eight $A$ of $C$ in $Q$,
   containing $Z$, with $C_Q(A)=A$. The quotient $C/Q$
   is the full linear group on $A/Z$, of order six.
2. For a four $Z<V<A$ let $M=N_G(V)$ and $N=C_G(V)$.
   The group $M$ induces the full symmetric group on
   $V^\#=\{z_0,z_1,z_2\}$ where $z_0=z$. We have
   $T=C\cap M$ and $|N|=32$.
3. Inside $N$ there are involutions $w_0,w_1,w_2$ such that
   $A=\langle V,w_0\rangle$, the $w_iV$ form a basis
   of $N/V$, and $M$ permutes them as it permutes the $z_i$.
   For distinct $i,j,k$ the commutator rule is
   $[w_i,w_j]=z_k$.
4. The whole centralizer in $G$ of the involution
   $\delta=w_0w_1w_2$ has characteristic two.

The statement uses no hypothesis of simplicity. We will prove
that the conjugacy class of $z$ must have at least $97$ and at
most $93$ elements.

The marks in the proposition are precisely available in
[T19 §1](../T19/13-neighbor.md#L10-L30),
[§§3–4](../T19/13-neighbor.md#L68-L85) and
[§6](../T19/13-neighbor.md#L102-L113).
In that notation $Q=Q_0=P$, $A=U_C$, $N=J$ and $M=YT$.
Indeed $[M:T]=3$ by the action on $V$, and the kernel
$D=C_G(V)$ lies in $C\cap M=T$, so $N=T\cap D=D$.
The independent involution cosets give $N/V$ as in (58)–(60).
The action on $A/Z$ is [(5)](../T19/01-four.md#L78-L87), and the commutator description
gives $C_Q(A)=A$. Finally $C_G(\delta)=N_G(\langle\delta\rangle)$
is an entire 2-local as required by the [ambient hypothesis](../T19/PROJECT.md#L3-L5).
No condition on the characteristic of a proper subgroup of
this centralizer is substituted for it.

## 2. Involutions in the two local groups

The group $V$ is central in $N$, and the commutators of the
three generators lie in $V$. The square on $N/V$ is well
defined. It is one on the three basis vectors and has
value $z_k$ on the sum indexed by $i,j$ with missing index
$k$. On the sum of the three basis vectors it is
$z_0z_1z_2=1$. This proves $\delta^2=1$, and gives
$[\delta,w_i]=z_i$ for each $i$. Hence
$$
                      \delta^N=\delta V=\delta^M.             \tag{1}
$$
For the last equality the sum of the three permuted basis
vectors is fixed by $M$.

As $Q'\le Z$ and $w_0\in Q$, the commutators of $w_1,w_2$
with $w_0$ show $w_1,w_2\notin Q$. Since $Q$ has index
two in $T$, $r=w_1w_2$ lies in $Q$ and
$$
           Q\cap N=A\langle r\rangle,\qquad r^2=z,\qquad
                  [r,w_0]=z,\qquad \delta=w_0r .
$$
Indeed the right side has order $16$, and $Q,N$ are
distinct subgroups of index two in $T$. Of the eight
elements in $rA$, precisely the four in $\delta V$ are
involutions.

The pairing by commutators is a $C$-equivariant bijection
$$
               Q/A\longrightarrow\operatorname{Hom}(A/Z,Z).
$$
It is a homomorphism because the values are central, its
kernel on $Q$ is $A$, and both displayed groups have
order four. The action is transitive on the three nonzero
cosets in $Q/A$. Conjugating the calculation in $rA$ and
using (1), we find **twelve** involutions in $Q-A$,
all in $\delta^C$. There are no further elements in
this orbit since $A,Q$ are normal in $C$. In $A-Z$
the six involutions are conjugate under $C$, since
$C/Q$ is transitive on the three nonzero vectors of
$A/Z$ and $Q$ can interchange the two lifts of any one
of them by the pairing. The two in $V-Z$ are
conjugate to $z$ under $M$. It follows
that every member of $A^\#$ is conjugate to $z$ in $G$.

Next take the involutions of $T-Q$. Every such involution
lies in $N$. Indeed an element of $T$ outside both $N$
and $Q$ sends $v$ to $vz$ for $v\in V-Z$, while its
nonidentity action on $A/Z$ fixes $vZ$. Thus it sends
$w_0$ to $w_0 v z^\epsilon$ with $\epsilon\in\{0,1\}$.
Its square sends $w_0$ to $w_0z$, excluding an involution.
By the square function, the involutions of $T-Q$ are
exactly
$$
                            w_1V\ \cup\ w_2V .                \tag{2}
$$
All eight are conjugate to $z$ in $G$ by permutation
of the three basis cosets and the result for $A^\#$.
Every involution of $C-Q$ belongs to exactly one Sylow
2-subgroup of $C$. In $C/Q\simeq S_3$ its projection
determines the order-two subgroup, whose inverse image
is that Sylow subgroup. Thus there are **twenty-four**
such involutions, and all are conjugate to $z$ in $G$.

## 3. Separation of the two classes

Put $I=C_G(\delta)$, $P=C_Q(\delta)$. We have
$$
                 C_C(\delta)=P,\qquad |P|=16,\qquad P'=Z .
                                                               \tag{3}
$$
Indeed the class of size twelve in $C$ gives
$|C_C(\delta)|=192/12=16$. The map $q\mapsto[\delta,q]$
on $Q$ has image $Z$ by the commutator at $w_0$, so
its kernel $P$ has this same order. To see $P'=Z$, the
form on $Q/Z$ defined by commutation is alternating and
nondegenerate since $Z(Q)=Z$. Its dimension is four.
The subspace $P/Z$ is the perpendicular hyperplane to
$\delta Z$ and cannot be totally isotropic since its
own perpendicular space has dimension one. Thus some
commutator in $P$ is nonidentity.

Every member of $N_I(P)$ now preserves $P'=Z$ and so
centralizes $z$. By (3), $N_I(P)=P$. A larger 2-subgroup
of $I$ containing $P$ would give a strictly larger
normalizer of $P$, by the normalizer condition for
2-groups. Consequently $P$ is Sylow in $I$. The
2-parts of the two centralizer orders are $16$ and
$64$, proving that $\delta$ and $z$ are not conjugate.

Write $\mathcal Z=z^G$, $\mathcal D=\delta^G$.
Every involution is conjugate into $T$, so §2 gives
exactly these two classes. In particular
$$
         |C\cap\mathcal Z|=7+24=31,\qquad
         |C\cap\mathcal D|=12.                               \tag{4}
$$

## 4. The other centralizer

Set $F=V\langle\delta\rangle$, an eight. Since
$|M|=6|N|=192$, equation (1) gives
$|C_M(\delta)|=192/4=48$, and
$C_N(\delta)=F$ by the same orbit size. In particular
$C_M(\delta)$ induces $S_3$ on $V$ with kernel $F$.

We have $O_2(I)\le P\le Q\le T\le M$. Thus $O_2(I)$
is a normal 2-subgroup of $C_M(\delta)$.
Its projection to $S_3$ is trivial,
hence $O_2(I)\le F$. As $F$ is abelian it centralizes
$O_2(I)$. The characteristic two hypothesis gives
$F\le O_2(I)$, proving equality. Therefore $I$ preserves
$F$, and inside it preserves
$F\cap\mathcal Z=V^\#$ by (1) and the separation just
proved. It follows that
$$
                 I=C_M(\delta),\qquad |I|=48 .                \tag{5}
$$
This is the only use of characteristic two.
Moreover $I\cap\mathcal Z=V^\#$. Indeed every
involution of $I$ is conjugate in $I$ into $P$.
In $P\le Q$ all members of $\mathcal Z$ belong to $A$
and $C_A(\delta)=V$ by $[\delta,w_0]=z$.
Use $V\triangleleft I$.

## 5. Counting products

Let $n=|\mathcal Z|$. Then $|\mathcal D|=4n$ by (5)
and the order $192$ of $C$.

First consider ordered pairs of elements of $\mathcal Z$
whose product squares to $z$. In (2) choose one entry
in each coset, in either order. All $2\cdot4\cdot4=32$
choices work since $[w_1,w_2]=z$ and $V$ is central
in $N$. Each of the three Sylow 2-subgroups of $C$
gives the same number by conjugacy in $C$. There
is no overlap since each entry is outside $Q$ and
belongs to just one such Sylow group. Transport to
each member of $\mathcal Z$. Different squares give
disjoint sets of pairs, and equal entries never
qualify. Thus
$$
                         n(n-1)\ \ge\ 96n.                    \tag{6}
$$

Now take $(x,y)\in\mathcal Z\times\mathcal D$. The
order of $xy$ is even. Otherwise conjugating $x$ by
a suitable power of $xy$ gives $y$, by
$x^{(xy)^a}=x(xy)^{2a}$. Assign the pair to the
unique involution in $\langle xy\rangle$. Both $x$
and $y$ centralize it, since each inverts $xy$.

* For an assignment to $z$, (4) gives at most
  $30\cdot12$ choices. The case $x=z$ cannot work,
  since then $y$ commutes with $z$ and the involution
  power is $zy\ne z$.
* For an assignment to $\delta$ we must have $x\in V^\#$
  by §4. As $V$ is normal in $I$ and $y$ is an
  involution, $(xy)^2\in V$. Thus the product has
  order two or four. Its involution power equals
  $\delta\notin V$ only if $xy=\delta$, giving
  $y=x\delta$. All three choices work by (1).

These bounds hold throughout the two classes by conjugation.
They imply
$$
                  4n^2\ \le\ 360n+3\cdot4n=372n,
              \qquad n\le 93 .
$$
But (6) gives $n\ge97$. This proves the proposition.

## 6. Arithmetic and use in the classification

For a group table of size $m$ all the hypotheses and
constructions are finite tests of the kind in
[Part I, Chapter 1](../../OddOrder/01-arithmetic.tex#L86-L207)
and the [elementary group arguments](../../OddOrder/02-solvable.tex).
In detail, take subgroups as masks on $m$ labels and
test normality, Sylow order and cores by quantification
over at most $2^m$ masks at a time. Take cosets by
least representatives and orbits by applying each table
entry once. The commutator form on $Q/Z$ gives a
four by four binary matrix. One may test every vector
and the ranks directly, or use finite row reduction.
To assign mixed pairs use the order of the product
found by its first $m$ powers. The pair lists have
length at most $m^2$ and the two counts use just
disjointness, conjugation bijections, and arithmetic
on their lengths. The 2-group normalizer condition
used in (3) follows also by counting the fixed cosets
in the action of a proper subgroup on its cosets by
translation. The fixed coset count is positive and
even. These constructions and the proof by contradiction
therefore apply uniformly in $I\Sigma_1$ without a
fixed-instance reduction.

In the [T19 branch](../T19/13-neighbor.md#L102-L113)
the assumptions imply a contradiction on the original
group table. Hence this branch entails the indexed
catalogue assertion by elimination of the impossible
case. No model, index, presentation or quotient witness
is passed back from it. The case $|T|=128$ uses
[a separate transfer argument](../T19/13-neighbor.md#L87-L100).
The proposition does not assert the same configuration
from an order bound alone.
