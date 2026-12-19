# Controlling a second class of signs through their centralizers

## R1. Result

Retain the notation, proper-section hypothesis and graph hypothesis
of [Normalizer §1](Normalizer.md), and the numerical premise N1.1–2
of [Lower §L1](Lower.md). There is no maximum hypothesis.

**Theorem.** The conclusion that $[K,U_t]=1$ and $K$ is an actual
quasisimple component holds in the following dimensions.

| Family | Field | $a$ | $d_0$ | $d_1$ |
| --- | --- | ---: | ---: | ---: |
| A | $q\ge5$ | 2 | 9 | 11 |
| A | $3$ | 2 | 11 | 13 |
| C | $q\ge7$ | 2 | 10 | 12 |
| C | $5$ | 2 | 12 | 14 |
| C | $3$ | 2 | 18 | 20 |
| O | $q\ge5$ | 4 | 17 | 21 |
| O | $3$ | 4 | 19 | 23 |

In C at three use [Normalizer](Normalizer.md) separately for the
better threshold 18 under N1.1 alone. Under the additional precise
premises of [T06, Three P1](../T06/Three.md) one may instead
replace the entire C at three row in the above table by
$$
                  a=2,\qquad d_0=14,\qquad d_1=16.          \tag{R1}
$$
We indicate the additional application at each use. Neither version
assumes that a literal index is determined by an informal group name.

The change from Lower is that the reserve in $d_1-d_0$ is only
$a$. Direct comparison of the odd completions is needed just
for a single basic sign, also in the exceptional rows of the
table. A second argument using actual centralizers then controls
conjugations of the doubled signs. They need no completion of
their own.

## R2. Single signs

Take the frame assignment of Lower L2 on all the occurrences
meeting the indicated $d_0$. The assertion that an eligible label
is a natural fixed block, or is on an exchanged pair, is unchanged.
For (R1) the extra symplectic labels at three still meet the
hypotheses of the natural comparison there. Use Three P1–P4,
P6 for their completions. On a C at three label we may use five
pure signs on planes, with spare dimension at least four.
Their four-dimensional group of even products determines the
same completion, as does any four of the five positions.
This permits comparison using the even products if the target
is A at three or C at nine. For a same-family split or exchange
take the same pure signs. For an incoming doubled representation
in C at three the dimension is already at least 18 and the
bridge to the original system in Three P6 applies. The images
of the four positions when a four system reaches a larger-field
row, and of five positions for the even system, are those of
[T06, Low D5](../T06/Low.md). Thus on both versions the equality
(4) of Normalizer holds with the indicated common rank four.

Suppose $W=W(t)\ne1$ and keep $N,Q,Y,L,J,n$ of Normalizer §3.
As in Lower L2, $J$ meets the new $d_1$ of its family. For
a square-field change on unchanged dimension the thresholds
only decrease. For doubling in the same family use
$22\ge13,\ 24\ge20,\ 42\ge23$, which cover descent even from
nine to three. From C or O to A on unchanged dimension the
thresholds decrease. From A to C or O use $26\ge20,23$ at
three and $22\ge14,21$ otherwise. The same checks hold for
(R1), including transport from C at three of dimension sixteen
to A at three. The $d_0$ checks of Lower L2 still hold too.

The initial sign $x$ on the original label is good exactly as
in Lower L3, using the complement of dimension $d-a\ge d_0$.
Its support on $J$ has dimension $a_J$ or $2a_J$. In the
second case
$$
                          n-2a_J\ge d_0                       \tag{R2}
$$
still holds for this first sign. In fact support doubles
relative to the propagation size only for a representation
of double dimension, or from O to A. In the former case
$2\cdot11-4\ge18$, $2\cdot21-8\ge19$ cover the same-family
rows. For A into C the field is unchanged and the first
inequality suffices. For A into O the support is actually
a single split four-space. From O to A use $21-4\ge11$.
These checks use only actual representations in the table
of Normalizer §2.

Apply the nested-support argument of Normalizer §3 to obtain
a good pure single sign in $L$. For the first sign of size
$2a_J$ use (R2), and for one of size $a_J$ use $n-a_J\ge d_0$.
Using the determinant and spinor corrections of Normalizer §4
now gives
$$
 \begin{gathered}
 |i|=2,\quad i\in N,\quad \bar i\in N_Y(L),\\
 \bar i\text{ acts on }J\text{ as the identity or a single basic sign}\\
                  \Longrightarrow\quad W(i)=W .                \tag{R3}
 \end{gathered}
$$
An eligible occurrence at $i$ is part of this conclusion. We have
not asserted (R3) for any further support. There is no restriction
on the action away from $L$.

## R3. Transport between small actions

Let $\mathcal D$ consist of the involutions $b\in N$ whose
images normalize $L$ and act on $J$ as the identity or as a
sign of size $a_J$ or $2a_J$. In O require the support to
be split. We prove
$$
 \begin{aligned}
       & H_b\le N &&(b\in\mathcal D),\\
       & g\in N &&(g\in G,\ b,b^g\in\mathcal D).
 \end{aligned}                                                 \tag{R4}
$$

For $b\in\mathcal D$ put $F_b=C_N(b)$. In $C_Y(\bar b)$ use
the natural complementary block on $J$ or all of $L$ for
the identity action. Its simple label $R_b$ has dimension
at least $n-2a_J$. These minima are
$$
   \begin{array}{c|ccc}
              &\mathrm A&\mathrm C&\mathrm O\\ \hline
    q\ge5     &7&8&13\\
    q=3       &9&16&15 .
   \end{array}
$$
At (R1) replace 16 in the last line by 12. The bounds in
[Lower L4](Lower.md) therefore apply. Let $T_b$ be the canonical
lift in $F_b$ over this block, and choose the signs of E2 in
it as in Normalizer §5. **All are single on $J$**, since
the complementary block is on an ordinary eigenspace in the
same family over the same field. By (R3) each has its whole
centralizer in $N$. The argument of Normalizer §5 and Lower
L4–L6 through generation now gives
$$
 U_b\le F_b,\qquad O(F_b)=U_b,\qquad
 \{\text{canonical lifts in }F_b\}
       =\{\text{canonical lifts in }H_b\}.                     \tag{R5}
$$
Specifically (8) of Normalizer requires only the centralizers
of these single signs. The complementary label, valuation,
characteristic and generation checks of Lower L4–L6 then
put $O_2(X_b)E(X_b)$ in $F_b/U_b$. The normalizer lemma in
Normalizer §7 gives (R5) before any assertion that $H_b\le N$.
This proves (R5) independently at every $b\in\mathcal D$.

Now take $b,c=b^g\in\mathcal D$ and choose one of the E2 signs
$u$ in $T_b$. By (R5), $T_b^g$ is a canonical lift in $F_c$.
Its image in $Y$ is on a single orbit of $\bar c$. If that
orbit misses $L$, then $\bar u^g$ in the sense of the image
$\overline{u^g}$ acts trivially on $J$. This uses only
$u^g\in N$, with no assumption about the action of $g$ on
$Y$. If the orbit contains $L$ it is a singleton. The block
on $J$ must be the large complementary block for $c$,
of exactly the dimension of $R_b$. Indeed the other summand
has dimension at most $2a_J$ and is smaller than $n-2a_J$.
Even its full group has smaller defining part by the pair
counts. Among the complementary groups the defining part
strictly increases with dimension at fixed family and
parameter. The natural automorphisms used in Lower L6 take
the sign to another single sign, with the same lifting
check as Normalizer §7. Thus $u$ and $u^g$ both satisfy (R3).
Equivariance gives $W^g=W$, proving the second part of
(R4). Its first part follows by taking $c=b$.

## R4. Reduction at an arbitrary involution

For $b\in N$ of order two take $F,X,U,T,D,R,h,k=p^e$ as
in Normalizer §5, choosing a largest fixed block of the
action of $\bar b$ on the coordinate of $L$, or the full
diagonal on an exchanged pair. We now have

| Family of $R$ | General minimum $h$ | Minimum at $k=3$ |
| --- | ---: | ---: |
| A | 6 | 7 |
| C | 6 | 10 |
| O | 11 | 12 |

In (R1) replace 10 in C by 8. If $k=5$, the minimum in C
is 8. These follow by halving at most once and rounding up
to an even dimension for C, using the original parameter
or its square. For the unchanged dimension cases use the
bounds on the full coordinate, including descent from
nine to three and the A polarities. In particular the
minimum C dimensions six and eight at $k=3$ cannot arise
by field descent or a polarity. At (R1), C of dimension
eight at three can occur only on an $8+8$ nondegenerate
split of a symplectic group of dimension sixteen at three.
For this Table the split case on a smaller-dimensional
quadratic space is not being used. A quadratic host has
dimension at least 21, and the A and C hosts have
dimension at least eleven.

The proof of [Exchange E2](Exchange.md) works unchanged at
$6,6,11$. Two disjoint basic blocks leave at least two, two
and three dimensions respectively, so every constructed
sign and quaternion word has the same support property.
The signs $\mathcal I$ on the fixed block all belong to
$\mathcal D$ by the representation table of Normalizer §2.
They need not have been assigned an odd completion.
By (R4) their full centralizers lie in $N$. This gives
$U\le F$ and (8) of Normalizer as before. The complementary
dimensions
$$
  h_0=h-a_R\ge4,\ 4,\ 7\qquad\text{in A, C, O respectively}    \tag{R6}
$$
still give perfect special groups simple modulo scalars.
Consequently the entire proof of Normalizer §5 puts $T$
in the layer after projection to $X$, gives $O_2(X)\le F/U$
and gives the following data at any missing component of $X$.

* Its simple coordinate $J_1$ receives a homomorphism from
  $T$ with soluble kernel contained in the kernel to $R$.
  In particular $R$ is a section of $J_1$.
* For every $i\in\mathcal I$ the induced operation on $J_1$
  is a nonidentity **inner** involution, and $C_{J_1}(i)$
  has a canonical lift with complementary label $R_0$ of
  dimension $h_0$.

## R5. The literal and alternating tests

In A the defining valuation of $R$ is at least 15, and at
$k=3$ at least 21. In O it is at least 25. In C of dimension
at least eight use the bound 16, improving to 32 at $p=3$,
$k\ne3$, and to 25 at $k=3$ except for the special split
in (R1). In C of dimension six we have $k\ge7$. Use N1.2
for the valuation $9e$ when $p\ge5$, including $e\ge2$
at five. For $p=3$ use N1.1 except at nine, where N1.2
excludes the simultaneous valuation 18 and divisor 73 by
N2. These checks remove every literal $J_1$ except for
the one special split.

In that split use the two canonical lifts $T_1,T_2$ in $F$
from the two distinct eight-spaces. Both give components in
$F/O(F)$ up to interchange in the full fixed group. The
argument of R4 applies to both, so both map to $E(X)$ and
to the **same** missing $J_1$ with soluble kernels contained
in their kernels to the simple labels. Their images in
$F/O(F)$ commute with at most a central intersection. Hence
every nontrivial simple label survives simultaneously. To
see this directly put $D'=T_1T_2$, a subgroup since each
lift is characteristic in its full preimage, normal in the
preimage of the product of the two components. Map $D'$
onto $R_1\times R_2$ by removing the odd kernel and the
central intersection and centers. If the kernel of the map
$D'\to J_1$ projects nontrivially to either $R_j$, commute
it with $T_j$. The commutator lies in $T_j$ and in that
kernel, and projects nontrivially since $R_j$ is centerless.
This contradicts R4. Thus $|J_1|$ is divisible by
$|R_1||R_2|$, of 3-valuation 32, impossible at any literal
index. This argument uses the additional (R1) premises only
to obtain the smaller starting threshold.

At an even Lie index the inner involution centralizer has
trivial odd core and no components by [MarkedAction §2](../../HighRank/outer/MarkedAction.md)
and its proof. This already contradicts R4. At an alternating
index the inner centralizer has only alternating nonabelian
composition factors, by permutation of the two-cycles and
the unused letters. If $R_0$ were alternating of degree $j$,
even products of disjoint transpositions and the matrix
bound of [SeveralTests §2](../../HighRank/outer/SeveralTests.md)
give $j\le3h_0+3$. In O one has $j\le2h_0+3$ by
[T14, Blocks (2)](../T14/Blocks.md). For $h_0\ge9$ use
T14 Blocks §3. In A for $4\le h_0\le8$ use
$$
    v_p(j!)\le (j-1)/(p-1)
                  < e h_0(h_0-1)/2 .
$$
At four this uses $k\ge5$, so $p\ge5$ or $e\ge2$.
In C at four we have $k\ge7$, and the same bound is
strictly less than $4e$ since $j\le15$ and either $p\ge7$
or $e\ge2$. In C at six or eight it is less than
$9e$ or $16e$ except possibly at six over three. There
$v_3(21!)=9$. But $3^9$ requires $j\ge21$, and
$21! /2>3^{21}>|\operatorname{PSp}_6(3)|$ by the order
product. In O at seven or eight use $j\le17,19$ and
$8<9,\ 9<12$ respectively. The factorial estimate follows
by summing the integer quotients by successive powers of $p$,
or writing $j$ in base $p$. This excludes alternating $J_1$.

## R6. Wrong characteristic

The odd half case is excluded by the factor five of $R$.
In another characteristic the exceptional groups have the
following stronger version of the abelian-index bound of
Lower L5. Every $p$-subgroup of every section has an abelian
subgroup of index at most $p^5$ if $p=3$ and at most $p^2$
if $p\ge5$. Use field size $w\equiv1\bmod p^6$ and the
same split torus normalizer. The Weyl valuations at three
are at most five by the orders in Exceptional §2 and Fixed D2.

In A and C use twice the three-block $p$-subgroup of Lower
L5, taking the second in the middle space of the first.
The first is normalized by the second by the block formula,
and the intersection is trivial. The index of any abelian
subgroup in this product is the index of its intersection
in the first group times the index of its image in the second.
The lower bounds are therefore
$$
                    k^{2h-6}\quad\text{and}\quad k^{h-3}
$$
respectively. They contradict the preceding upper bounds,
using $h\ge8$ in C at three except that here $k^{h-3}=3^5$
when $h=8$. At that endpoint of (R1) use one further
middle space, of dimension four. Its line group contributes
another factor $k$, giving the strict inequality again.
For O use a singular two-space and its dual with middle
Gram matrix $H$ of dimension $h-4$. In the upper
unitriangular group of these three blocks put successive
entries $-V^{\mathsf T}H,V$, with $V$ an arbitrary
$(h-4)$ by 2 matrix. The final corner $Z$ must satisfy
$Z+Z^{\mathsf T}=-V^{\mathsf T}HV$. Taking half gives a
solution. The corner commutator is
$V'^{\mathsf T}HV-V^{\mathsf T}HV'$. Its $(1,2)$ entry
is a nondegenerate alternating form on the two columns,
by nonsingularity of $H$. Thus an abelian subgroup has
index at least $k^{h-4}$ as in Lower L5. The group survives
scalar projection and belongs to the derived group since
it has odd order. This also gives a strict contradiction.

For a classical host of a different odd characteristic $s$,
use Lower L5 when $h_0\ge6$ in A or C, or $h_0\ge9$ in O.
This leaves $4,5$ in A, four in C and $7,8$ in O.
At $k\ge5$ each such $R_0$ has a section
$\operatorname{PSL}_2(k^2)$. In A and C use four dimensions
with the scalar restriction or trace pairing as in Lower L5.
In O take the determinant on Hermitian two-by-two matrices
over the quadratic field, as in T14 Blocks §2. Thus the
degree of the supplying block in characteristic $s$ is
at least twelve. Its sectional rank in characteristic $s$
is at least ten. This is greater than the matrix bounds
$h_0+\lfloor h_0/s\rfloor$ for $s\ge5$, and for $s=3$
except possibly at $h_0=8$. In that last case the reverse
bound is ten. A contributing quadratic block of degree twelve
and minus type is the only possibility at equality. The
$k^2$ test forces $k=5$, since at $k\ge7$ the degree is
at least 24. Use instead the extra section on the original
$R_0$ in this last case as follows. For $R_0$ over five,
the coefficient field has order five, of order two modulo
three. The stronger linear bound of
[TypeAFactors §4](../../HighRank/outer/TypeAFactors.md)
gives $\rho_3(R_0)\le 2\lfloor8/2\rfloor=8$.
This excludes the equality. All these uses of a block
first apply the degree bound to the whole host and then
to the block, just as in Lower L5.

Finally at $k=3$ the small labels remaining are A of
dimension five and O of dimension eight. Their order factors
away from two and three are respectively
$$
 \begin{array}{c|l}
 \mathrm{PSL}_5(3)&5\cdot 11^2\cdot13\\
 \mathrm{PSU}_5(3)&5\cdot7\cdot61\\
 \mathrm{P}\Omega_8^+(3)&5^2\cdot7\cdot13\\
 \mathrm{P}\Omega_8^-(3)&5\cdot7\cdot13\cdot41 .
 \end{array}
$$
These follow from TypeAFactors §2. Each $s$-valuation
is at most two. The whole section $R$ already gives degree
at least thirteen in the ambient host using the cubic
restriction or fourth-power section of Lower L5. In the
inner fixed group any nonabelian factor except a projective
line has defining valuation at least three, by the small
block calculations of SeveralTests §4 and the natural table.
The projective lines have sectional 2-rank at most three
by the two-dimensional linear bound, whereas these four
labels have rank at least four by two quaternion planes
or one split four-space. This rules out the last cases.

## R7. Generation, conjugation and conclusion

Only an odd classical or ordinary exceptional coordinate
in characteristic $p$ remains. The classical degree is at
least four by the six quaternion quotient coordinates of
$R$, and a quadratic index starts at seven. Use E3. The
two exchange blocks leave at least two dimensions in A
or C, or three dimensions in O. In the first cases take
a plane addition. In the last there is a hyperbolic pair
and a nonzero middle vector, so the operation $T_e(z)$
of [FixedGeneration §3](../../HighRank/outer/FixedGeneration.md)
gives a nonidentity $p$-element. In each case the element
centralizes the exchange group on $R$. The lift in Lower
L6 gives the required nontrivial $p$-subgroup in $J_1$
centralized by the operators. Thus E3 excludes every missing
component and (R5) holds at this arbitrary $b$.

Take $g\in H_b$. The block comparison for $T^g$ is that
of Lower L6, including dimensions six in A and C. For
a lone block or diagonal its automorphisms are natural
in these dimensions by the same references. For a split
the other block has the same parameter and family, so
only equality of dimensions can give another copy of
the simple label by the defining part. Consequently the
conjugate of an E2 sign $u\in T$ again belongs to
$\mathcal D$. It acts trivially on $J$ if the new support
misses $L$, and otherwise with one of the two allowed sizes.
Now $u,u^g\in\mathcal D$, so (R4) gives $g\in N$.
This is where the second assertion of (R4) is needed.

The commuting path and simplicity argument of Normalizer §7
now forces $W=1$. Displacement in Low D3 or Three P4 gives
the required lift. The only extra searches in (R4) use
one conjugating element, and at most two canonical lifts
at each of two centralizers. The finite fields used in R6
can be enlarged by degree at most $p^6$ over the indicated
split field. All other operations have the arithmetic bounds
in Normalizer §8 and Lower L6, with the fixed numerical
comparisons recorded in [Checks](Checks.md). Thus the
conclusion is on the given table in $I\Sigma_1$ with exactly
the specified conditional inputs.
