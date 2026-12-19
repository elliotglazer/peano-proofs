# The large rank-one centralizer at six letters

## 1. The local conclusion

Continue [ShortRoots §§1–2](ShortRoots.md) in degree
six, assuming $|C|_2\ge4$. In fact the local argument
uses just a group $G$ simple nonabelian, with an
involution $t$ and $X_t=C_G(t)/O(C_G(t))$ containing
a normal $L_t\simeq A_6$ with $Q_t=C_{X_t}(L_t)$
of two-rank one and two-part at least four.
We specify below where an actual normal quasisimple
lift is used for stronger conclusions on the odd kernels.

Call conjugates of $t$ red. No other involution
is called red. This terminology throughout refers
to conjugacy in $G$.

**Theorem SR6.** We have
$$
             X_t=C_4\rtimes S_6,\qquad Q_t=C_4,                \tag{1}
$$
where odd permutations invert $Q_t$ and $t$ is
its involution. A Sylow two-group of $G$ has order
$128$. In $X_t$ all involutions of $L_t$ have red
lifts, and their products with $t$ do not. Further
fusion and the marked Sylow subgroups are specified
in §§4–7.

Use the inner pair of ShortRoots §2. All the
arguments there constructing this pair use only
the quotient hypotheses above. Put
$$
 H_x=C_G(x),\qquad B_x=O(H_x),\qquad X_x=H_x/B_x,\qquad
 F=C_G(t,d),\qquad B=O(F).
$$
We denote actions on the two copies of $A_6$ by
$\pi_t,\pi_d$, and often omit bars for the images
of two-elements. In particular $\pi_t(d)=a$ is
a double and $\pi_d(t)$ is a double too. We have
the two disjoint commuting normal subgroups
$Q_t,Q_d$ in $F/B$, as in ShortRoots (2).
Each has its indicated unique involution.

## 2. The full automorphism centralizer

Identify $A_6$ with $\operatorname{PSL}_2(9)$,
as in [Six §2](Six.md). We recall explicitly the
centralizer of a double in the full automorphism
group. It is
$$
 K=\langle r,s,f\rangle,\qquad
 |r|=8,\quad s^2=f^2=1,\quad [s,f]=1,\quad
                   r^s=r^{-1},\quad r^f=r^3 .                 \tag{2}
$$
Use the map $x\mapsto-x$ on the projective line
for $a=r^4$, multiplication by a primitive scalar
for $r$, inversion for $s$ and cubing for $f$.
A projectivity centralizing $a$ preserves its pair
of fixed points, proving exhaustion after allowing
the field operation. The inner part is
$A=\langle r^2,s\rangle$, dihedral of order eight.
Write $\sigma=sf$. Then
$$
 C_K(A)=\langle a,\sigma\rangle,\qquad
 C_K(\sigma)=A\times\langle\sigma\rangle.                       \tag{3}
$$
Both follow by multiplication in (2). This last
group is the intersection of $K$ with the letter
group $S_6$. Indeed the latter contains the field
involutions by Six §2 and has index two in the
automorphism group. The outer involution $\sigma$
on the letters is the transposition on the spare
pair of the double, or that transposition times $a$.
We shall use the actual spare transposition, denoted
$\tau$, so $\langle a,\tau\rangle=\langle a,\sigma\rangle$.

Since $F$ maps onto $Y_t=C_{X_t}(d)$ and the image
of this last group under $\pi_t$ lies in the two-group
$K$, its odd core is contained in $Q_t$ and is
therefore trivial. Thus $F/B=Y_t=Y_d$ under the
two natural identifications. Each of $Q_t,Q_d$
acts faithfully under the **opposite** projection,
by disjointness. In particular they are two-groups
and $P=F/B$ is a two-group. It is a Sylow group of
$X_t$, and likewise of $X_d$. In fact the involutions
of $A_6$ are a single class of odd size $45$, and
$Y_t$ is the centralizer of $a\in L_t$, since
$d=a t^\epsilon$. Put
$$
       A_t=C_{L_t}(a)\lhd P,\qquad
       A_d=C_{L_d}(\pi_d(t))\lhd P .
$$
Thus $A_t,A_d$ are two copies of the inner group
of (2) in their respective coordinates.

The group $A_t$ cannot centralize $Q_d$. Otherwise
$Q_d$ would embed into the elementary group in (3).
The nontrivial commutator $[A_t,Q_d]$ lies in
$A_t\cap Q_d$, so contains $d$. Thus
$$
       d=a\in L_t,\qquad t=\pi_d(t)\in L_d,\qquad
                  P_0=A_t\times A_d\lhd P .                   \tag{4}
$$
For the direct product, a nontrivial intersection
normal in $A_t$ would contain its central involution
$d$, which does not belong to $L_d$. The two
normal factors must then commute.

The argument works for **any** commuting red pair
with inner action. Thus all involution lifts from
$L_t$ are red by conjugacy and none of their products
with $t$ is red, by applying (4) to such a purported
product. In particular $z=td$ is not red. Conversely,
if two distinct commuting red involutions $x,y$
have nonred product, then they are inner at each
other. Indeed, if neither action were inner, the
fixed-root and fixed-coset argument of ShortRoots §2
for this one pair would give $xy$ red, and if one
action is inner the other is too. We will use
$$
 \begin{gathered}
 x,y\text{ distinct commuting red},\\
 xy\text{ nonred}\quad\Longleftrightarrow\quad
                 \bar y\in L_x
      \quad\Longleftrightarrow\quad \bar x\in L_y .
 \end{gathered}                                                \tag{5}
$$

## 3. The two factors in the pair centralizer

Under $\pi_t$, $A_d$ maps into the first group
of (3). Its image is not contained in $\langle a\rangle$.
Otherwise $A_d\le Q_t\times\langle d\rangle$ would
have at most three involutions. Thus the image contains
$\tau$ or $a\tau$. As $Q_d$ centralizes $A_d$, its
image belongs to the second group of (3). A subgroup
of $D_8\times C_2$ of two-rank one and order at least
four is cyclic of order four since it projects injectively
onto the first factor. Indeed its involution maps
to $a$ on the four moved letters. Consequently $Q_d$
and $Q_t$ are cyclic of order four.

Conjugation on $Q_t$ defines a sign on the outer
image of $X_t$, since $L_t\times Q_t$ centralizes
$Q_t$. The sign is negative on the letter-odd
coset, since $A_d$ acts nontrivially on $Q_t$ by
§2 and has image in $\langle a,\tau\rangle$.
By (2) of ShortRoots, $Q_d$ therefore projects
into $A$. The order-four image is the rotation
group of $A$. Let $R_t,R_d$ be generators of the
respective rotation groups of $A_t,A_d$. Correct
their orientations if needed. By (4), a root of
$d$ in $Q_d$ differs from $R_t$ by a member of
$Q_t$ of square one. We obtain
$$
 Q_d=\langle R_t t^\epsilon\rangle,\qquad
 Q_t=\langle R_d d^\epsilon\rangle,\qquad
                        \epsilon\in\{0,1\}.                    \tag{6}
$$
The exponents agree because some transporter
interchanges $t,d$. Indeed transport $t$ to $d$,
then adjust in $H_d$ by the one class of lifts
of involutions from $L_d$, using (4).
This also identifies the signs on corresponding
outer cosets at the two points. In particular the
diagonal and the letter-odd outer cosets are identified
individually. The change of labeling is an automorphism
of $A_6$, whose outer group is abelian.

Now $P_0$ maps onto $A\times\langle\tau\rangle$
at $t$ and contains $Q_t$. Thus $P=P_0$ or
$[P:P_0]=2$ according as the outer image is the
letter subgroup of order two or the full four.
In the former case (1) follows already. Indeed
$A_d$ contains an involution outside $Q_t$
inducing $\tau$ or $a\tau$. It splits the letter
extension over $L_t$, by acting on it as that
odd letter involution, and inverts $Q_t$.

Let $\widehat P$ be a Sylow group of $F$, identified
with $P$ by projection. It contains $t,d$. Use
the corresponding lifts of $P_0,A_t,A_d$ in it
when working in $G$. If the initial $L_t$ comes
from an actual normal quasisimple $L$ with odd
center as in ShortRoots, then
$$
              B=B_t=B_d,\qquad [B,\widehat P_0]=1 .            \tag{7}
$$
Indeed every involution over a double of $L_t$ is
the unique involution lift in $L$. A lift there exists,
and $B_t$ centralizes $L$, so Sylow conjugacy over
the odd kernel gives uniqueness. Thus $d\in L$ and
$B_t\le F$, giving $B=B_t$ by the two-group quotient.
The Sylow lift of $A_t$ in $LB_t$ lies in $L$,
again by centralization and Sylow conjugacy. Apply
the same proof at $d$ to get (7).

## 4. Four binary spaces in the base

From now on write $P,P_0,A_t,A_d$ also for their
chosen lifts. Computations with them can be made
in either quotient $X_t,X_d$. For each factor
$A_t$ of the direct product in (4) there are two
elementary subgroups of order four. In the letter
action at $t$ one, denoted by $D_0$, is regular on
the support of $d$. The other, $D_1$, consists of
the even flips on the two pairs of $d$ and the spare
pair. Their common element is $d$ off the identity.
Use $D'_0,D'_1$ for the two fours of $A_d$ in any
order. The four elementary subgroups of order
sixteen in $P_0$ are exactly
$$
                            W_{ij}=D_i\times D'_j .
$$
Indeed each projection has rank at most two.
Their common intersection is $E=\langle t,d\rangle$.
Write $x_i\in D_i-\langle d\rangle$ and
$y_j\in D'_j-\langle t\rangle$. The two choices of
$x_i$ differ by $d$ and those of $y_j$ by $t$.
By (3)–(6) there are bits $\eta_j$ such that
$$
              \pi_t(y_j)=a^{\eta_j}\tau,\qquad
                         \eta_0+\eta_1=\epsilon\pmod2 .
$$
For the sum use $y_0y_1=R_d^{\pm1}$ and (6).

Both coordinate fours of $W_{ij}$ consist of red
involutions off the identity. Among the nine remaining
vectors the five
$$
                  td,\quad t x_i,\quad td x_i,\quad
                             d y_j,\quad dt y_j                 \tag{8}
$$
are nonred by (4)–(5). The four products
$x_i y_j \langle t,d\rangle$ are all red or all
nonred. In fact $x_i y_j$ has letter type at $t$
a triple transposition for $i=0$ and a single
transposition for $i=1$, unchanged by multiplication
by $d$ or $t$. If this is the type of $y_j$ it is
conjugate to $y_j$ under $L_t$. Otherwise it is
conjugate to $dy_j$ there. This compares the
actual quotient elements, since they lie in the
same coset modulo $L_t$ and the conjugating
permutation can be chosen even by changing parity
in the centralizer. For the products with $d$
the same coset comparison applies. Multiplication
by $t$ is realized separately by conjugating
with a generator of $Q_t$, since each element in
question inverts $Q_t$. Conjugacy of involutions
lifts through the odd kernel. This proves
$$
 \begin{array}{c|cc}
      &i=\eta_j&i\ne\eta_j\\\hline
    \#\text{ red in }W_{ij} & 6 & 10 .
 \end{array}                                                   \tag{9}
$$
Call the spaces of these two kinds respectively
six and ten, referring throughout to the number
of red members. Each occurs twice.

Put $W=W_{ij}$, $\Gamma=N_G(W)/C_G(W)$.
For the stabilizer of $t$ we have
$$
                     |\Gamma_t|=12,\qquad
                      C_G(W)=W O(C_G(W)).                     \tag{10}
$$
Indeed $\pi_t(W)$ is a regular four times the
spare transposition, or the full group on three
independent pairs. These groups are self-centralizing
in $S_6$ and have normalizers of order $48$, by
the two orbit decompositions. No additional
automorphism can normalize $\pi_t(W)$, since
its intersection with $A_6$ is one specified
four and a nonletter automorphism changes its
type by [Six §2](Six.md). In $X_t$ the preimage
of $\pi_t(W)$ is $Q_t W$. In it $W$ has index
two, and is characterized by the given parity
of the exponent of a generator of $Q_t$ over
the odd letters. More explicitly, modulo
$\langle t\rangle$ the subgroup over $S_6$ splits
as $C_2\times S_6$ by the involution of §3.
The image of $W$ there is the graph of a multiple
of the sign, since it contains $D_i$ and the other
generator projects to an odd permutation. Thus
the whole preimage of the letter normalizer of
order $48$ normalizes $W$ in $X_t$. Its centralizer
there is exactly $W$, since the generator of $Q_t$
does not centralize $y_j$. Sylow adjustment through
$B_t$ lifts the action and the centralizer. This
gives (10). The odd kernel of the centralizer is
a direct factor, since $W$ is central in it.
The same argument works at $d$.

## 5. The action on a space with ten red vectors

Take any of the two spaces with ten red members.
Its five nonred vectors (8) have just the single
relation given by their total sum. Indeed the
second and third have sum $d$, the last two sum
$t$, and these pairs recover $x_i,y_j$ as well.
Thus $\Gamma$ acts faithfully on the five symbols,
and the ten red vectors are the sums of distinct
pairs. By (10) the stabilizers at $t$ and $d$
are the full pair stabilizers in $S_5$. Together
they generate $S_5$, since the two pairs are
disjoint and the transpositions in their stabilizers
join all five symbols. Consequently
$$
                              \Gamma=S_5 .                     \tag{11}
$$

In fact $\epsilon=1$. Suppose $\epsilon=0$, and
let $q=R_d$ in $Q_t$. Both $q$ and the reflection
$x_{1-i}$ induce transpositions on the five nonred
vectors. In the first case only the $y_j$ coordinate
changes, by addition of $t$. In the second only
the $x_i$ coordinate changes, by addition of $d$.
The two cosets $qW$ and $x_{1-i}W$ must therefore
contain the same number of red involutions.
To justify this through an odd kernel, pass in
$N_G(W)$ to the quotient by the characteristic
odd core of $C_G(W)$. By (10) the cosets there
above transpositions are conjugate. The displayed
cosets map bijectively onto them, preserving
orders and the test for being red on involutions
by Sylow lifting.

The involutions in $qW$ are
$qy_j D_i\langle t\rangle$, since $q^2=t$
and $y_j$ inverts it. Here $qy_j$ is a reflection
in the other four of $A_d$, and $\eta_{1-j}=\eta_j$.
By (9) the six red members include two in the
second four and four mixed. The involutions in
$x_{1-i}W$ are $x_{1-i}\langle d\rangle D'_j$,
since $x_{1-i}$ interchanges $x_i$ and $dx_i$.
In the space $W_{1-i,j}$ there are just six red
elements, all in the coordinate fours, so this
coset has only two. This contradiction proves
$$
                             \epsilon=1.                       \tag{12}
$$
In particular each row and each column of the
array of spaces has one of each kind. In the
coordinates at $t$, the two kinds of red outer
involutions are the transpositions with one
parity of the $Q_t$-exponent and the triples
with the opposite parity, by the two $y_j$ and
their products with $t$. The other lifts of
these types are nonred by $dy_j$. This describes
all red tests over the letter subgroup, again
using conjugation by $L_t$.

## 6. The Sylow subgroup of the ambient group

The pair stabilizer $N_G(E)$ has $F$ of index two,
by (4) and the interchange proved there. Choose
$S$ Sylow at two in this normalizer through $P$.
Then $P$ is normal in $S$, and $S$ permutes the
two factors $A_t,A_d$ with kernel $P$. This follows
from the definitions of their images in $F/B$
and the isomorphism $P\to F/B$. In particular
$P_0\lhd S$. Each element of $P-P_0$, when
present, acts on both factors by interchanging
their two fours. Indeed at both points its
projection is a nonletter automorphism by §3.
All elements of $S$ permute the four $W_{ij}$.
Those in $S-P$ exchange the factors, and preserve
the two kinds of spaces by (9). The group $S/P_0$
has order two or four.

All elementary groups of order sixteen in $S$
are already in $P_0$. For a group projecting
nontrivially into $P/P_0$, the fixed group of an
involution in $P-P_0$ in each factor $A_t,A_d$
is just its center. In a dihedral eight the two
fours are interchanged, so the automorphism fixes
no reflection. It must invert the rotation, since
a rotation-preserving automorphism interchanging
the fours multiplies a reflection by an odd power
of that rotation and has order four. Hence the
common fixed group in $P_0$ has rank at most two,
and at most one if an interchange of factors is
also present. If the projection is generated by
an interchange only, its fixed group in $P_0$ is
contained in a graph between the factors and has
rank at most two. The rank bound in all three
cases is therefore three.

It follows that $E$ is characteristic in $S$ as
the intersection of all its rank-four elementary
subgroups. Normalizer growth gives
$S\in\operatorname{Syl}_2(G)$.
In the case $P=P_0$, the interchange preserves
one space of the ten kind, hence both of that
kind. Indeed in (11) an element preserving $z$
interchanges $t,d$ (the two complementary pairs
within the four symbols giving $z$ as their sum).
Its inverse image in $N_G(W)$ normalizes $E$.
The intersection of that normalizer with
$N_G(E)$ has odd index in $N_G(E)$ because
$P_0$ preserves $W$ and the interchange occurs.
We may therefore choose a Sylow group with this
property. Equivalently all choices through $P_0$
induce the same action on the spaces, since
$N_{F}(P_0)$ acts through $P_0$ when $P=P_0$.
For this last assertion the odd kernel normalizing
$P_0$ centralizes it. The other two spaces are
then interchanged by the factor exchange.

## 7. Excluding the full outer action

Suppose $P>P_0$, so $|P|=128$, $|S|=256$.
Let $\chi:S\to\{1,-1\}$ be the sign of its
action on the **two spaces with ten red members**.
It is negative on $P-P_0$, since these elements
exchange the two fours in each factor simultaneously.

We need four precise facts for transfer.

**First**, there is $\gamma\in P-P_0$ of order
eight with $\gamma^4=d$. Take a lift of $r$ in (2)
at $t$, which preserves the rotation in $A_t$ and
swaps its two fours. Its action on $A_d$ swaps
the fours too. By multiplying by a reflection
of $A_d$ arrange that it inverts the rotation
in $A_d$. The action on $A_t$ is unchanged.
Its square belongs to $P_0$, with first component
a generator of the rotation group of $A_t$
(the projection on the letters at $t$ differs
from $r^2$ at most by $a$). The second component
is central in $A_d$, since an automorphism of
a dihedral eight inverting its rotation has
square one. This gives the asserted fourth power.

**Second**, no element $w$ of order four in
$P-P_0$ has red square. In fact the square lies
in $P_0$. The action of $w$ on either dihedral
factor swaps its two fours. Whether preserving
or inverting the rotation, the square of this
action is trivial or conjugation by a generator
of the rotation group. Since $w^2$ is an involution
in $P_0$ only the trivial action is possible.
Thus $w^2\in E$, and $w$ inverts both rotations.
By (6) it inverts both $Q_t,Q_d$.

If $w^2=t$, its image under $\pi_t$ is an
involution outside the letter subgroup, hence
in the diagonal outer coset by Six §2. Under
$\pi_d$ its image has order four and lies outside
the letter subgroup. In (2) this forces the
product of the diagonal and field outer cosets.
Indeed the nonletter projective elements have
form $r^k$ or $r^ks$ with $k$ odd, of orders
eight and two respectively. The two outer
cosets in question have opposite signs on the
cyclic kernel since the letter coset has negative
sign, and the sign tables agree at the two ends
by §3. This contradicts inversion at both ends.
The argument for $w^2=d$ is identical.

**Third**, every conjugate of $\gamma$ in $S$
lies in $P-P_0$, and every conjugate of $\gamma^2$
in $S$ has positive sign. Here one must allow the
latter elements to be outside $P$. In fact
$S/P_0$ has exponent two. Its permutation action
on the four spaces $W_{ij}$ preserves the partition
into the two kinds, and the action is faithful
since an exchange of factors cannot fix all four
ordered choices of planes while $P-P_0$ swaps
both rows and columns. For an element of order
eight in $S-P$, its square belongs to $P_0$ and
its fourth power lies in $E$. Being fixed by
the exchange of $t,d$, the fourth power is $z$.
This excludes a conjugate of $\gamma$, and $P_0$
has exponent four. The second fact excludes any
conjugate of $\gamma^2$ in $P-P_0$.

Suppose $x\in S-P$ is conjugate to $\gamma^2$.
Its square $y$ is a red involution in $P_0$.
The two coordinates of $y$ correspond under
the isomorphism of factors given by $x$, since
$x$ centralizes $y$. If either is central,
both are central and $y=z$. Otherwise $y$ is
a product of two reflections in the two factors,
so lies in a unique $W_{ij}$, which $x$ must
normalize. By (9) this space has ten red members.
Thus $\chi(x)=1$ as required.

**Fourth**, there is no red involution of negative
sign in $S-P$. Any such involution $x$ preserves
a space $W$ with six red members. Indeed an exchange
of factors acting as an involution on the rectangle
of planes has exactly two fixed spaces, by freely
choosing the first plane and using its image for
the second. Neither fixed space can be of the ten
kind, by the sign. On $W$, $x$ exchanges the two
coordinate planes, and its fixed graph $D$ equals
the image of $1+x$ on $W$. Hence the four elements
of $xD$ are conjugate under $W$. They are commuting
red involutions with every pair product nonred,
since the nonzero members of that graph lie off
both planes. By (5) the other three elements all
have image in $L_x$. Their product is $x$, whose
image does not lie there. This proves the fourth
fact.

Transfer $\chi$ to $G$ and evaluate at $\gamma$,
using [I.2, c02:transfer](../../OddOrder/02-solvable.tex).
The fixed cosets contribute $-1$ each by the third
fact and there are oddly many. Two-cycles contribute
$1$ by the same fact. An eight-cycle contributes $1$.
It remains to check the four-cycles with negative
sign, for which the image of $\gamma^4$ by a coset
representative lies in $P-P_0$ by the fourth fact.

Fix an $S$-class of such images, represented by $u$.
The number of cosets fixed by $\gamma^4$ giving
this class is
$$
                         |H_d|/|C_S(u)| .
$$
Indeed there are $|H_d|$ transporting elements
per target, and $|S|/|C_S(u)|$ targets, with $|S|$
choices per coset. None of these cosets can come
from a cycle shorter than four. A conjugate of
$\gamma^2$ in $S$ has square in $P_0$ by the
exponent of $S/P_0$. The class is constant on
each cycle. By §6 we have
$|C_{P_0}(u)|=4$, hence $|C_S(u)|\le16$, while
$|H_d|_2=128$. Thus the count is divisible by
eight, giving an even number of four-cycles.
This also handles all possible negative
four-cycles without assuming any extra relation
on their fusion.

The transferred sign is now $-1$ at $\gamma$,
contrary to perfectness. Hence $P=P_0$, proving
(1) by §3. By §6, $|S|=2\cdot64=128$.
All the arguments concern the given finite
group, its sections and the fixed binary spaces
in (8)–(9). No hypothesis on smaller simple
groups or on odd-core vanishing entered SR6.
