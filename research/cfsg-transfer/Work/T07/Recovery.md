# Recovering a small fixed block

## K1. Local configuration

Use [FirstSign A1](FirstSign.md), assuming $W\ne1$, and set
$Q=O_{2'}(N)$, $Y=N/Q$. Use bars for images in $Y$. Let
$b\in N$ be an involution and set
$$
         F=C_N(b),\quad H=H_b,\quad U=U_b,\quad X=X_b.
$$
Thus $F$ maps onto $C_Y(\bar b)$ with odd kernel. Specify a
natural fixed block in that centralizer as in
[Normalizer §5](Normalizer.md), with canonical lift $T$ in $F$
and simple label $R$ of dimension $h$ and odd parameter $k=p^e$.
We allow a full coordinate fixed pointwise. The minimum $h$ is
five in A, six in C and nine in O. As in Normalizer a block
is used through its actual quasisimple lift in $Y$. Its
image in $F/O(F)$ is a component with central 2-kernel over $R$.

Use on this component the four of
[ShortExchange V1](ShortExchange.md) in A or O and the
five signs of [Exchange E2](Exchange.md) in C. At $h=6$
in C the two exchange planes leave a plane spare and the
proof of E2 is unchanged. Take involution lifts simultaneously
in $T$ through the odd kernel, preserving the relation of
length three or seven. Denote the list by $\mathcal I$,
its 2-group by $B$. Require that
$$
                       H_u\le N\quad(u\in\mathcal I).         \tag{K1}
$$

We also allow **two** principal blocks of the same family
and field, in separate components of $Y$, in dimensions
$d-a,d$ respectively as in FirstSign, with $k=q$. In this
case put the same lists on corresponding coordinates in
the two blocks, using only the first $d-a$ coordinates for
the construction. Multiply corresponding operators before
applying (K1). The relation persists because the two components
commute, including for the central product, and the product of
the operator groups is still a 2-group. Use a simultaneous
Sylow lift in $T_1T_2$. Its existence follows also from
the normality of each $T_j$ in the preimage of the product
of the two components modulo $O(F)$. The lifted operators
belong to $T_1T_2$ since this subgroup maps onto the product
with odd kernel. Each operator induces the prescribed single
action on each principal block.

## K2. Containments before the numerical tests

Under just (K1), $U\le F$ by [Exchange E1](Exchange.md)
and $C_X(u)\le F_1=F/U$ for every listed $u$, by parity on
the odd fibers. For each principal block and each listed
operator the complementary group on $h_0=h-a_R$ coordinates
in $R$ is quasisimple. Here $a_R$ is $2,2,4$ respectively,
so the minima are $3,4,5$. Use the small cases of
[SeveralTests §4](../../HighRank/outer/SeveralTests.md) and
[TypeAFactors §2](../../HighRank/outer/TypeAFactors.md).
At these minima the two subspaces in the decomposition are
unequal, and at equal dimensions the possible interchange
still leaves the group subnormal. As in Normalizer §5 the
complement gives a canonical lift $Z_u$ in $C_F(u)$ lying
in the particular $T$ and projecting to the entire special
complement. This uses only central displacement on the
perfect subgroup modulo $O(F)$ and odd fibers through $O(F)$.
Its image in $C_X(u)$ is canonical because
$C_F(u)\to C_X(u)$ is onto with odd kernel. Thus $Z_u$
maps into $E(X)$ by [LocalTransfer (2)](../../HighRank/outer/LocalTransfer.md).
The normal closure of $Z_u$ in $T$ is all of $T$ by the
soluble kernel to $R$ and perfectness. Consequently
each $T$ maps into $E(X)$, every $u$ does as well, and
$O_2(X)\le F_1$.

In fact each $T$ maps inside a **single** component of
$X$. Each $u$ now acts by inner automorphisms on the simple
coordinates, preserving them individually. Hence the
nontrivial image of $Z_u$ lies in one component by
LocalTransfer (3). The normal closure just used stays
in that component since $E(X)$ normalizes it.

Suppose $L_*$ is a component of $X$ not contained in $F_1$.
Write $J_*=L_*/Z(L_*)$. Each $u$ must induce a nonidentity
inner involution on $J_*$, since acting trivially there
centralizes $L_*$ by perfectness. Thus at least one
principal $T$ projects nontrivially to $J_*$. Use such
a principal block. Its projection kernel is contained
in the kernel to $R$, by normality and the same perfect
quotient argument as above. In particular $R$ is a section
of $J_*$, and each $Z_u$ projects to a canonical lift over
the complementary label $R_0$ in $C_{J_*}(u)$ by
LocalTransfer (3).

The operators centralize a nontrivial $p$-subgroup on
$J_*$. Indeed the spare in V1 or the symplectic spare plane
in E2 supplies a nonidentity $p$-element of $R$. Take its
unique $p$-element lift in $T/O(T)$. The operators normalize
$T$ and fix that lift by uniqueness, also on a matched list
since the other component acts trivially on this projection.
Lift next in $C_T(B)$ by odd fibers and take the $p$-part.
Its projection to $J_*$ remains nontrivial by the kernel
inclusion. As a result a missing $J_*$ **cannot** be a
classical group of characteristic $p$ in the dimensions
of [Exchange E3](Exchange.md), or an ordinary exceptional
group of that characteristic. The fixed $p$-elements given
by E3 lift uniquely through the central 2-kernel in $L_*$
and generate $L_*$ by perfectness. This contradicts
$C_X(u)\le F_1$. In particular a component of $X$ over
the original $S$ cannot be missing. Here $p$ is the
original defining prime even under field changes.

This last conclusion is useful independently of all the
remaining tests.

## K3. An additional smaller component

When required below, take another natural fixed block of
dimension $h'$ on the other side of an ordinary split.
Write $R'$ for its simple label in the same family and
parameter as $R$ and $T'$ for the canonical lift in $F$.
It is quasisimple modulo the odd kernel in $F$, with
$h'\ge4$ in A or C or $h'\ge8$ in O. In this application
there is only one principal block. Assume a basic sign
$w$ in $T'$ satisfies $H_w\le N$. This is the only
extra condition beyond the specified numerical or central
sign conditions below.

For any one principal $u$, the other component in $F/O(F)$
is fixed pointwise. Hence a canonical lift in $C_F(u)$
surjects onto it and lies in $T'$. Indeed the fixed map
through $O(F)$ is onto and its odd kernel does not alter
the terminal derived preimages. By the proof of K2,
$T'$ also maps inside a single component of $X$.
Moreover $C_X(w)\le F_1$ by odd fibers, so $T'$ projects
nontrivially to any missing $J_*$. Now $R\times R'$ is
a section of that same $J_*$, by
[TwoStep R5](TwoStep.md). Explicitly a kernel on $TT'$
projecting nontrivially to either simple quotient has
commutators with that factor still in the kernel and
in the factor, projecting nontrivially there. This
contradicts the kernel inclusion of K2 for that factor.

In particular, if $b\in T'$, a missing $L_*$ must have
nontrivial center. Indeed $b$ maps to a nonidentity
central involution of $X$ and the **whole image** of
$T'$ lies in $L_*$. This uses the singleton support of
K2, even though there may be other components of $X$.

## K4. Full recovery and literal tests

For full recovery impose the following restrictions. The
last column lists sufficient additional conditions at the
smallest parameters. A requirement of $h'$ includes K3.
Write $m_{25}$ for the order at literal position 25 using
the exact comparison in [T06](../T06/README.md).

| Family | Parameter $k$ | Dimension $h$ | Additional condition |
| --- | --- | --- | --- |
| A | 3 | 5 | $h'\ge4$, and $m<m_{25}$ if $h'\le5$ |
| A | 3 | 6 | $h'\ge4$ or $m<m_{25}$ |
| C | 3 | 6 | $h'\ge6$, with $m<m_{25}$ if $h'=6$, or the special case below |
| C | 3 | 8 | $h'\ge6$ or $m<m_{25}$ |
| C | 5 | 6 | $h'\ge4$ |
| O | 3 | 9 | $h'\ge8$ |
| O | 3 | 10 | $h'\ge8$ or $m<m_{25}$ |

All larger dimensions and all unlisted parameters need
no additional condition. For the special case in C at
three take $h=6,h'=4$, $b\in T'$ and
$m=|\operatorname{PSp}_{10}(3)|$. In the case of two
principal blocks every possible received label meets
the corresponding test individually, since the smallest
dimensions are $7,8,13$, and at C of dimension eight
and parameter three the matching full source is exactly
the indicated ten-space. K3 is not required in that case.

**Claim.** Under these conditions
$$
             O(F)=U,\qquad
        \{\text{canonical lifts of } F\}
              =\{\text{canonical lifts of } H\}.              \tag{K2}
$$

For a missing $J_*$ first exclude the literal witnesses.
Apply [T06 N1–N2](../T06/Numerical.md), the exact upper
multiples in its ledger and the order bound $|J_*|\le m$.
For $k\ne3$ the single-label bounds suffice by the
calculations of N2, except in C at five and dimension six,
where the second factor raises the valuation to at least
13. In particular at nine one uses factors 61 or 1181
in A of dimension five and 73 in C of dimension six.
At three use the following comparisons.

* In A of dimension five or six, valuation at least ten
  and divisor $11^2$ or 61 leave only position 25 by
  [T06 B2](../T06/Endpoints.md). In the cases without
  its order exclusion the product valuation exceeds
  twenty.
* In C of dimension eight and O of dimensions nine and
  ten, the divisor $3^{16}\cdot41$ again requires 25,
  by the same ledger. Without its order exclusion the
  respective product valuations are at least 25, 28
  and 32.
* In C at six the two six-spaces give valuation 18,
  excluding all but 25, and if the other dimension is
  larger the sum exceeds twenty. In the special case
  six and four give 13. At that maximum only 19 and
  20 remain by [T06 X1](../T06/Ten.md). The nontrivial
  center required by K3 contradicts
  [T10 Perfect M1](../T10/Perfect.md).
* All remaining dimensions give valuation at least 21
  by the displayed formulas of N2.

## K5. Alternating, even and half indices

Use [TwoStep R5](TwoStep.md) at the inner action of K2.
The even indices have no component there, by the proof
of [MarkedAction §2](../../HighRank/outer/MarkedAction.md).
A nonabelian factor at an inner involution of an alternating
group is alternating by the two-cycle action. The
valuation and rank tests of R5 exclude this for the
complement $R_0$ except for the following additional
small parameters or dimensions.

In A take $h_0=3$ or four over three, in C take four
over three or five, in O take five or six over three.
For degree $j$ of a proposed alternating isomorphism
use $j\le3h_0+3$ in A or C and $j\le2h_0+3$ in O.
For C over five the bound $j\le15$ gives $v_5(j!)\le3<4$.
For the other cases the required 3-valuations are
three at A of dimension three, four at C of dimension
four or O of dimension five, six at A of dimension four
or O of dimension six. These require respectively
$j\ge9,9,15$. In A of dimension three the orders are
5616 or 6048, in C of dimension four and O of dimension
five the order is 25920. These are all less than $9!/2$.
In A of dimension four and O of dimension six the orders
are below $2\cdot3^{15}<15!/2$. These comparisons follow
from TypeAFactors §2 and SeveralTests §4. For A of
dimension three with $k\ne3$ the bound $j\le12$ gives
$v_p(j!)<3e$, and for O of dimension five or six at
$k\ne3$ use $j\le13,15$ giving $v_p(j!)<4e,6e$.
This covers the new minima. Every principal $R$ has
factor five by N3, excluding the odd half index.

## K6. The remaining odd cases

For a classical $J_*$ and a principal block in A or O
the three actions of V1 form a four, since every member
of the list acts nontrivially. Use
[FixedGeneration §1](../../HighRank/outer/FixedGeneration.md)
on $L_*$ itself. A projective line or
$\operatorname{PSp}_4(3)$ is impossible because its
inner involution centralizers are soluble, as in
[MarkedPairs §7](../../HighRank/lifting/MarkedPairs.md).
All other degrees are covered. This excludes such a
missing component independently of its characteristic.

When the principal block is C, an odd classical host in
the same characteristic is excluded already in K2. Its
degree is at least four by the three quaternion planes,
and a quadratic index starts at seven. For another odd
characteristic use TwoStep R6 on $R_0$. When $h_0=6$
and $k=3$ the cubic section already gives degree at
least thirteen, so the reverse rank argument of
[Lower L5](Lower.md) applies. At $h_0=4$ and $k\ge5$
the quadratic section there gives degree at least twelve
and reverse rank at least ten, too large. At $h_0=4$
and $k=3$ necessarily the other characteristic is five
by $|R_0|=25920$. The full source $R$ contains the
section $\operatorname{PSL}_2(27)$ by the trace
construction, forcing ambient degree at least thirteen.
The natural inner centralizer description then applies.
In characteristic five every nonabelian block apart
from a projective line has defining valuation at least
three, whereas $v_5(25920)=1$. Projective lines have
sectional 2-rank at most three and the tested four-space
has at least four by the quaternion quotient.

For an ordinary exceptional host of another odd
characteristic use the abelian-index bound of TwoStep R6.
In A the exponent in base $k$ is at least $2h-6$,
in C at least $h-3$ with one further contribution of
one at dimension eight, and in O at least $h-4$.
This exceeds the Weyl bound (in base $p$ five at three,
two otherwise) except at $k=3$ in A of dimension five,
C of dimension six and O of dimension nine. On products
add the exponents, by taking the two independent test
groups and bounding the order of any abelian subgroup
by the product of its projection orders. In A the other
factor gives at least two by its first line radical.
In O the other gives at least four by its two-space
radical. In C two six-spaces give at least six. Thus
only the special six and four case remains.

There $J_*$ has sectional 2-rank at least ten by the
product of the quaternion quotients. The absolute small
ranks have at most eight by [Fixed D2](Fixed.md).
In any $E_6,E_7,E_8$ row in odd characteristic other
than three the host has order greater than $5^{78}/6$
by [EndpointBlocks M3](EndpointBlocks.md) for either
$E_6$ row and by the opposite cells in the larger
systems. This exceeds $3^{55}>m$. This removes the
last possibility, proving $O_2(X)E(X)\le F_1$.
Now [FourGeneration §2](../../HighRank/outer/FourGeneration.md)
gives (K2) exactly as in Normalizer §7.

All order and rank comparisons have the finite bounds
of TwoStep R7 and EndpointBlocks M6, using at most two
principal blocks or one principal and one additional
block in the same fixed group. The use of actual
components in K2–K3 is over $U$ and over $O(F)$ in
their respective quotients only. Equality of these
kernels is a conclusion of full recovery.
