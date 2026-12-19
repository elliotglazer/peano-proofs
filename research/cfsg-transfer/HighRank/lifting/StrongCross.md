# A four normalizing another lift

## 1. Statement

Let $G$ be a finite nonabelian simple group and $K$ a
perfect subgroup with $K/O(K)$ a nonempty central
product of quasisimple groups. Write $K_i$ for the distinct conjugates
of $K$, $N_i=N_G(K_i)$, $C_i=C_G(K_i)$, $I_i=O(K_i)$.
Assume

1. $r_2(C_i)\ge2$ and $|C_i\cap C_j|$ is odd for $i\ne j$.
2. $K_i$ is subnormal in $H_t=C_G(t)$ whenever $t$ is an
   involution of $C_i$.

Then some four-group in $C_i$ normalizes a different $K_j$.
In particular this applies to a tight family of universal
canonical lifts in [Universal](Universal.md), without assuming
that any odd core is centralized. It also applies to the
entire active family in §7. There is no rank assumption on
$K$ itself.

The argument excluding a commuting crossing in §§2–5 is
independent of the abelian strong-closure theorem. It uses
only the isolated-involution result of Part III, Part I,
and the elementary lemma on commuting distinct components.
To finish, §6 deals separately with the possibility that
no two involutions of distinct attachments commute.
Odd intersection alone does not assert this latter condition.

Assume for a contradiction that
$$
       C_i\cap N_j\text{ contains no four whenever }i\ne j.     \tag{1}
$$
An involution is called attached to $i$ if it belongs to
$C_i$. It then has unique attachment by hypothesis and
its centralizer belongs to $N_i$ by transport.

## 2. The shared perfect subgroup

Suppose a commuting pair $t\in C_i$, $u\in C_j$ of
involutions with $i\ne j$ exists. The argument of
[Four §§2,6](../standard/Four.md) through the exclusion
of a crossing with even center gives the following
conclusions under (1):

* $w=tu$ is attached at a third point $k$. There are
  elements $r\in C_i$ and $s\in C_j$ acting respectively
  as the transpositions of $u,w$ and of $t,w$.
* $Z(K_i)$ has odd order and $u$ acts trivially on
  $K_i/I_i$. The symmetric conclusions hold at every
  commuting crossing.

For clarity on the premises, the transpositions follow
from the fixed coset argument in [Cross §2](Cross.md).
The odd-center argument needs no assumption that $K_i$
has a noncentral involution. When $Z(K_i)$ has odd order,
if $u$ acted nontrivially on $K_i/I_i$, Part III isolation
in $K_i\langle u\rangle$
gives a distinct commuting conjugate $u^g$ by $g\in K_i$.
Then $uu^g$ is an attached involution of $K_i$, by the
transpositions if the two attachments differ. Such an
involution must be central in $K_i$, since all of $C_i$
normalizes its attachment, contrary to (1) otherwise.
For even center the argument of Four §2 first puts both
members of every commuting crossing in their component
centers. It then puts every attached involution in its
component center and obtains a transposition on a central
four. Its final isolation and nonsquare argument uses
only the nontrivial action on that central four and the
central quotient test, as checked in Four §6. The test
is unchanged for a central product. Its quotient by its
center is a product of centerless simple groups, so a
normal odd subgroup after any central quotient lies in
the residual center. An automorphism trivial modulo the
center acts trivially by perfectness. In particular
nontrivial action on the central four remains nontrivial
on the product of centerless factors. In the nonsquare
argument $K_i/\langle t\rangle$ need only be perfect with
this quotient after removing the odd and central factors.

Put $F=H_t\cap H_u$, the common centralizer of the three
involutions, and write for each of them
$$
            D_u=C_{K_j}(t)^{(\infty)},\qquad
            D_t=C_{K_i}(u)^{(\infty)},\qquad
            D_w=C_{K_k}(t)^{(\infty)}
$$
using the terminal derived subgroup. We prove directly
$$
            D_t=D_u=D_w=D,\qquad K_h=D I_h\quad(h=i,j,k).       \tag{2}
$$
Indeed $D_u$ maps onto $K_j/I_j$ by fixed representatives
in odd fibers and perfectness of the quotient. It is
subnormal in $F$ by hypothesis 2, intersection and
characteristicity. Thus $D_u\cap I_j\le O(F)$ by odd
subnormality, and the image of $D_u$ in $F/O(F)$ is
isomorphic to $K_j/I_j$. Indeed $O(K_j/I_j)=1$ by
definition of $I_j$ and the image of $D_u\cap O(F)$
there is normal odd. Thus this image of $D_u$ is a
product of components, each subnormal in $F/O(F)$ via
the subnormal chain for $D_u$. The same holds at the
other two involutions.

The element $r$ normalizes $F$ and takes $D_u$ to $D_w$.
Moreover $[D_u,r]\le C_i\cap F$ since $F\le N_i$ and
$r\in C_i$. If the two images in $F/O(F)$ were distinct,
some component $J$ in the first would be carried to a
distinct component $J^r$. These commute. Modulo the
normal image of $C_i\cap F$ they would also coincide
by the commutator inclusion, hence be trivial by perfectness.

But two distinct commuting components contain a four
in their product. This is immediate if either does so
or if central involutions of Sylow subgroups in the two
components can be chosen distinct. Otherwise those Sylow
subgroups have the same unique involution $z$. Neither
is cyclic by transfer and perfectness. By
[II.1, the noncyclic possibility](../../Embedding/01-reduction.tex)
each contains a noncentral element of order four squaring
to $z$. Their product is an involution outside $\langle z\rangle$
since the two components intersect centrally. Thus the
image of $C_i\cap F$ contains a four. Lifting through its
odd kernel gives a four in $C_i\cap N_j$, contradicting (1).
This proves equality of the images.

In the preimage of this common product each of the two
perfect subnormal subgroups is the terminal derived
subgroup. In fact intersect its subnormal chain with
the preimage. Each successive quotient is a quotient
of an odd subgroup since the bottom group already covers
the component. Hence $D_u=D_w$. Using $s$ as well gives
(2). In particular for **every** such crossing,
$$
         \text{every 2-element in }C_{K_j}(t)
                           \text{ belongs to }K_i .            \tag{3}
$$
Indeed $D$ is characteristic in $C_{K_j}(t)$, whose
quotient by $D$ has odd order by (2). Assertion (3)
is an inclusion of actual elements, without choosing
a representative in an odd quotient.

## 3. Strong closure in the ambient group

For any subgroup $B$ containing $C_j$, every Sylow
2-subgroup $T$ of $B\cap N_j$ is Sylow in $B$. Indeed
$T\cap C_j$ contains a four. If $g\in N_B(T)$, then
$T\le N_{j^g}$, so $j^g=j$ by (1). Normalizer growth
in a larger Sylow subgroup is impossible.

Take $P$ Sylow in $N_j$, hence in $G$. We claim
$$
                           P\cap K_j\text{ is strongly closed
                           in }P\text{ for }G.                 \tag{4}
$$
Pick an involution $v\in Z(P)\cap C_j$, possible by
normality of $P\cap C_j$ in $P$. Let $x\in P\cap K_j$
and $x^g\in P$. Then $v^{g^{-1}}$ centralizes $x$.
The group $B=C_G(x)$ contains $C_j$. Choose $T$ as
in the preceding paragraph and $h\in B$ such that
$$
                          v^{g^{-1}h}\in T .
$$
There is an involution $e\in Z(T)\cap C_j$ by the same
normality argument. Thus $v^{g^{-1}h}$ commutes with $e$.
If its attachment is $j$, then $x\in K_{j^{g^{-1}h}}$
already. Otherwise apply (3) to this pair: the 2-element
$x$ belongs to $K_j$ and centralizes $v^{g^{-1}h}$, so
again $x\in K_{j^{g^{-1}h}}$. Since $h$ centralizes $x$,
conjugating by $h^{-1}g$ gives $x^g\in K_j$. This proves (4).

## 4. A largest witness to nontrivial action

Return to $t,u,D$ of (2). Choose a 2-subgroup $R$ of
$D$ of largest order for which there is
$S\in\operatorname{Syl}_2(N_D(R))$ satisfying
$$
       [Y,S]\not\le N_i,\qquad Y=C_{I_j}(R).                   \tag{5}
$$
Such a witness exists for $R=1$. Indeed the conjugates of
a Sylow 2-subgroup of $D$ generate $D$, since their normal
closure has odd quotient, soluble by Part I and perfect.
If $[I_j,S]\le N_i$, then $[I_j,D]\le N_i$ by conjugating
with $D$ and multiplying displacements. The subgroup
generated by $D,[I_j,D]$ is the normal closure of $D$
in $K_j=D I_j$ and has soluble quotient, so equals $K_j$.
Thus $K_j\le N_i$. Then $K_j\cap K_i$ is normal in $K_j$
and contains $D$, so again equals $K_j$. Equality of the
orders of $K_i,K_j$ gives a contradiction.

Put $Y_0=Y\cap N_i$. Both $Y,Y_0$ are $S$-invariant.
The action of $S/R$ on the set of cosets $yY_0$ in
$Y$ is faithful. Indeed let $R'\ge R$ be the full kernel
in $S$, normal in $S$. Each coset has odd size and is
$R'$-invariant, so has a representative fixed by $R'$.
If $R'>R$, some such representative is still moved
to a different coset by a member of $S$, by (5).
As $S\le N_D(R')$ and $C_Y(R')=C_{I_j}(R')$, this gives
a larger witness on extending $S$ to a Sylow subgroup
there. Consequently $R'=R$.

In fact $S/R$ has 2-rank one. Suppose $V/R$ were a four
in it. For each $vR\in (V/R)^\#$ the subgroup
$R\langle v\rangle$ is normalized by $V$, so maximality gives
$$
                       [C_Y(v),V]\le Y_0 .
$$
Every coset represented by $C_Y(v)$ is therefore $V$-fixed
and has a $V$-fixed representative by odd size. Consequently
$$
              |C_Y(v):C_{Y_0}(v)|=|C_Y(V):C_{Y_0}(V)|.
$$
Apply the four-group order formula to $Y$ and $Y_0$ under
$V/R$, dividing the two identities:
$$
 |Y:Y_0|=
 \frac{\prod_{vR\in(V/R)^\#}|C_Y(v):C_{Y_0}(v)|}
      {|C_Y(V):C_{Y_0}(V)|^2}
 =|C_Y(V):C_{Y_0}(V)|.
$$
The formula follows by the four sign spaces on elementary
sections of an invariant series and coprime fixed lifting
as in [OddSpan §1](../../B4/OddSpan.md). Thus $V$ fixes
all cosets, contradicting faithfulness. This step does
not presume $Y_0$ normal in $Y$.

## 5. Isolation in a normalizer

We have
$$
                       S\in\operatorname{Syl}_2(N_{K_j}(R)).
$$
Indeed in $K_j/I_j$ the image of $N_D(R)$ contains
the full normalizer of the image of $R$. Lift a normalizer
element to $D$ by (2), then adjust in $I_j\cap D$ by
Sylow conjugacy over the image of $R$. Both normalizers
have odd kernels, so their 2-parts are equal.

Put $B=N_G(R)$. It contains $C_j$, so a Sylow subgroup
$T$ of $B\cap N_j$ through $S$ is Sylow in $B$ by §3,
and $T\cap K_j=S$. Extend $T$ to a Sylow subgroup of
$N_j$. Applying (4) there shows $S$ strongly closed in
$T$ for $B$. This passes to $S/R$ in $T/R$ for $B/R$,
since a conjugate mapping into $T/R$ already lies in $T$.

The nontrivial 2-group $S/R$ of rank one has a unique
involution $hR$, since a central involution would form
a four with any other. Therefore $hR$ is central in $T/R$
and has no distinct conjugate there. A commuting conjugate
could be brought there inside the centralizer of $hR$
by Sylow conjugacy. By [III.1](../../RankTwo/01-isolation.tex)
$hR$ is central modulo $O(B/R)$.

Let $B_0$ be the preimage of that odd core. Now
$$
                [Y,h]\le B_0\cap C_G(R),\qquad [Y,h]\le Y .
$$
The first intersection has central Sylow subgroup $Z(R)$
because $B_0/R$ is odd. Its characteristic normal odd
complement exists by transfer and is normal in $C_G(R)$.
Thus all the odd displacements in $[Y,h]$ lie in
$O(C_G(R))$. This odd group is contained in $N_i$:
take a four in $C_i$, which centralizes $R\le D\le K_i$,
and generate the group by its fixed subgroups there,
each contained in the centralizer of an involution of $C_i$.
Consequently $[Y,h]\le Y_0$, contradicting faithfulness
of the action of $S/R$ in §4. This rules out the commuting
crossing under (1).

## 6. Conclusion and scope

Under (1) there are consequently no commuting involutions
from distinct $C_i,C_j$. This is exactly the extra
noncommutation hypothesis in
[StrongAttachments §§2–4](StrongAttachments.md). It is
impossible since $K_i$ is an even perfect normal subgroup
of the nonsoluble $N_i$, centralizing $C_i$. There is
more than one conjugate since otherwise $K=G$, contrary
to $C_G(K)$ even. This proves the assertion of §1.

All normalizer and closure tests use subgroup masks on
the original group and its sections. The maximization
in (5) ranges over pairs of 2-subgroups of $D$. The
kernel is taken on an actual finite coset set of size
at most $|G|$, and the four-group order formula needs
only a series of the odd group, of length at most its
order. No bound on an outer automorphism group or a test
on the odd core of an individual simple involution
centralizer enters §§2–5.

## 7. A whole family with noncentral odd kernels

Use the setting of
[DefectNormalizer §§1–3](../outer/DefectNormalizer.md) with
$B\ne1$ and $H=C_G(B)$ containing a four. Take
$K=D$ of that note, the product of the active canonical
lifts at the maximum. Its assertion (5) and the odd
abelian quotient $H/C_G(D)$ give
$$
       N_G(D)=N_G(B),\qquad
       C_G(D)\le H,\qquad I_2(C_G(D))=I_2(H),
$$
where $I_2$ denotes the set of involutions. In particular
$C_G(D)$ has rank at least two and the different
conjugates of this centralizer intersect in odd groups,
by [Defect §4](Defect.md). For each involution $t$ of
$C_G(D)$, $D$ is the product of the active lifts at $t$,
so is normal in $H_t$. The quotient by its odd core is
the product of the corresponding components in $X_t$
and $D$ is perfect. Thus the theorem applies, even when
there are several active lifts with nontrivial mutual
commutator in the odd core. It gives a four in $C_G(D)$
normalizing a different conjugate of this **product**.
No inference that each component of the second product
is preserved individually is made here.
