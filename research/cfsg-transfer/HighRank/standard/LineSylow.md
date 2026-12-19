# Two classes of involutions and the Sylow group on a square line

## 1. The remaining field and determinant signs

Keep exactly the quotient hypotheses of [LineRoots](LineRoots.md),
including (1) there. We use its conclusions and notation.
Thus $q=r^2$, $m=(r-\delta)_2\ge4$ and $Q_t$ is cyclic
of order $m$. Put $E=\langle t,d\rangle$ at the inner
pair there, $z=td$. The group $F=C_G(E)$ has quotient
$P=F/O(F)$ a two-group containing $P_0=A_t\times A_d$,
a product of dihedral groups of order $2m$. As convenient
identify a Sylow group of $F$ through $E$ and its subgroups
with their images in this quotient. Thus $R_t,R_d$ denote
rotation generators of $A_t,A_d$ also in the Sylow lift.

**Theorem LS.** The field projection of $X_t$ has two-part
two and its determinant image is trivial. In fact
$$
   P=P_0,\qquad S\in\operatorname{Syl}_2(N_G(E))
             \ \Longrightarrow\ S\in\operatorname{Syl}_2(G),
       \qquad S\cong (D_{2m}\times D_{2m})\rtimes C_2,         \tag{1}
$$
where the last factor interchanges the first two. We
have $|S|=8m^2$, $Z(S)=\langle z\rangle$, $r_2(G)=4$
and $G$ has exactly two involution classes, represented
by $t$ and $z$. The bit in LineRoots (4) is one.

First consider the action on $Q_t$. Since $Q_t$
is abelian the action factors through the outer image
on $L_t$. Any reflection in $A_d$ acts by inversion on
$Q_t$ by LineRoots (4). Its outer action on $L_t$
is the pure involutory field class by LineRoots §5.
If the field image had order divisible by four there
would be an element of the outer image whose square is
this class. Indeed raise a generator of the field
projection to the power giving order four and take
a preimage in the outer group. Squaring kills the
determinant sign. But inversion on $C_m$ has no square
root among automorphisms, already modulo four. Hence
the field two-part is exactly two.

It follows that $P/P_0$ has order one or two, according
as the determinant image is trivial or full. In fact
$\pi_t(Y_t)$ is the intersection of the image of $X_t$
with the automorphism centralizer of $d$ in LineRoots §4.
It represents every outer class in that image, by
conjugacy of involutions in $L_t$. Its inner part has
Sylow order $2m$. Including the kernel $Q_t$ gives
$|P|=4m^2$ or $8m^2$, as asserted. The map from $P$
to determinant signs at $t$ is trivial on $P_0$ by
LineRoots §5, and likewise at $d$.

## 2. The fixed projective line and the two reflection classes

Use the coordinates of LineRoots (8)–(10). The images
of our Sylow subgroup at $t$ may be read in a Sylow
two-subgroup of the full automorphism centralizer of $d$,
with its generators $c,s,\varphi$, by conjugation in that
centralizer. This is valid because projection over the
odd kernel is injective on the Sylow subgroup of the
image. Here $d$ acts on the large line by $x\mapsto-x$.
Any reflection $y\in A_d$ induces one of
$\tau,d\tau$ on the large line, acting by the field change
of degree two, possibly followed by inversion and a
factor $-1$ in these coordinates. Its fixed group in
$L_t$ is a copy of $\operatorname{PGL}_2(r)$.
More generally we use the following sign rule for
an involutory field change $h$.

If $x$ is an involution of this fixed projective group,
$$
   h x\sim_{L_t} h
        \quad\Longleftrightarrow\quad
         x\notin\operatorname{PSL}_2(r).                      \tag{2}
$$
Otherwise $hx$ is in the other $L_t$-class of field
involutions. To check this make $h$ the pure coordinate
field change by the fixed-basis argument of LineRoots §2.
Write the large field as $K$, the small one as $k$ and
represent $x$ by $X$ over $k$ with trace zero. Then
$X^2=-\det(X)I$. The map $\mu Xh$ squares to one when
$\mu^{r+1}=(-\det X)^{-1}$. It has a fixed basis with
matrix $B$, so $B=\mu X B^{(r)}$ and
$$
       (\det B)^{(q-1)/2}
          =(\mu^2\det X)^{-(r+1)/2}
          =-(\det X)^{-(r-1)/2}.
$$
Thus the conjugator is inner on the large line just
when $x$ has nonsquare determinant on the small one.
The parity of the conjugator is unambiguous since the
projective linear centralizer of $h$ is the subfield
group, contained in $L_t$. All field involutions are
conjugate under the full projective linear group by
the same fixed-basis argument. This proves (2).

In particular $A_t$ is Sylow in this fixed group since
it has order $2m$. Its rotation generator $R_t$ has
nonsquare determinant there, since the two torus orders
in $\operatorname{PSL}_2(r)$ have two-parts at most $m/2$.
Thus $d=R_t^{m/2}$ lies in $\operatorname{PSL}_2(r)$,
and the two reflection classes of $A_t$ have different
determinant signs there. The entire argument applies
at the other point also.

## 3. A pattern on the elementary subgroups

For $i,j\in\{0,1\}$ choose reflections $x_i\in A_t$,
$y_j\in A_d$ of the indicated parities. Here parity
just means the two classes in each dihedral group,
as measured by the parity of the rotation exponent
multiplying a fixed reflection. Put
$$
    D_i=\langle d,x_i\rangle,\qquad
    D'_j=\langle t,y_j\rangle,\qquad W=D_i\times D'_j .
$$
These are all elementary groups of order sixteen in
$P_0$ as the reflections vary, since each projection
has rank at most two. Their four $P_0$-orbits are
indexed by $i,j$. Both coordinate planes have all
nonidentity members red by LineRoots (2), and
$$
                 z,\ tx_i,\ tdx_i,\ dy_j,\ dty_j               \tag{3}
$$
are nonred. The other four members $x_i y_j E$
are red together or nonred together. More precisely
they are red precisely when $x_i$ has nonsquare
determinant in the subfield group fixed by $y_j$.

To verify this work in $X_t$. By (2), $x_i y_j$ in
its action is conjugate under $L_t$ to $y_j$ or
$d y_j$ according as $x_i$ has nonsquare or square
determinant in that subfield group. This identifies
the elements themselves up to the same conjugation,
since they lie in the same coset modulo $L_t$ and
$L_t$ acts faithfully. The test is unchanged upon
multiplying $x_i$ by $d$, and multiplying by $t$
is effected by conjugating by a square root of $t$
in $Q_t$ since $y_j$ inverts that group. This gives
the assertion, with conjugacy lifting through the
odd kernel.

For each $j$ exactly one $i$ yields ten red members,
the other giving six. The transpose argument gives
the same conclusion for each $i$. Thus the ten-member
cases make a matching on the two parity sets. In
particular the bit $\lambda$ in LineRoots (4) is
one. Indeed if zero, every reflection of $A_d$
would act on $L_t$ by exactly the same field
involution, since $R_d\in Q_t$. Then for fixed
$x_i$ the test would be independent of $j$,
contrary to the transpose argument.

The distinction between actual fours and their two
dihedral conjugacy classes matters here as soon as
$m>4$. The matching concerns the classes.

## 4. Normalizers and the ambient Sylow group

Each of the two coordinate planes admits all six
permutations of its nonzero members by conjugation
in $N_G(W)$. For $D_i$ use $N_{L_t}(D_i)$ in $X_t$.
The corresponding inner four in $\operatorname{PSL}_2(q)$
has centralizer that four, and its normalizer gives
the full permutations. This follows by the two axes
of a quaternion eight upstairs, with their third
axis, as in [projective 22 §1](../projective/22-dihedral.md).
Equivalently the dihedral rotation of order four
induces a transposition, and the order-three element
on the quaternion axes induces the cycle. An element
of the normalizer sends $y_j$ into $y_j D_i$, since
the quotient of the two field actions belongs to
$L_t$ and centralizes $D_i$. Thus it preserves $W$.
We also have the independent action fixing $D_i$
pointwise and adding $t$ to $y_j$, induced by
a generator of order four in $Q_t$. These calculations
in $X_t$ lift by Sylow conjugacy in the preimage
of $W$. Interchange the two points for the other plane.

If there are six red elements, the two planes are
distinguished as a pair by the red set, and these
actions give independent $S_3$ on each. In fact
in the first action $y_j$ must stay fixed as no
other member of $y_jD_i$ is red. The nine nonred
mixed products are transitive. If there are ten red
elements, the five nonred elements of (3) have just
one relation, given by their total product. They
span $W$, and the red elements are the products
of distinct pairs. Thus
$$
                          \operatorname{Aut}_G(W)=S_5.          \tag{4}
$$
Indeed the stabilizer of $t$ in this action contains
at least $6\cdot2=12$ elements as just shown, so is
the full pair stabilizer. The same holds at $d$.
Those two pairs are disjoint by (3), and their two
stabilizers generate $S_5$ by the transpositions.
In either kind of space all nonred involutions
are therefore conjugate to $z$.

Choose $S$ Sylow in $N_G(E)$ containing $P$.
We have $[S:P]=2$ by LineRoots (2) and the
interchange there. Conjugation by $S$ preserves
$P_0$ and exchanges its two factors outside $P$.
Indeed these factors were defined in $F/O(F)$
by transport, and the identifications with the
Sylow lift respect its normalizer. If $P>P_0$
then every member of $P-P_0$ exchanges both
pairs of reflection classes. At either point
its action on the dihedral group is given by
an odd power of $c$ followed by a possible
reflection and a possible field involution,
in the coordinates of LineRoots §4. Only the
first of these changes reflection parity.
Consequently $S$ acts on the rectangle of four
$P_0$-orbits of spaces of §3 with kernel $P_0$.
An interchange of factors cannot fix all four
ordered pairs. The action preserves the partition
into two orbits of each color count, so $S/P_0$
has exponent two.

Every elementary group of order sixteen in $S$
is contained in $P_0$. Indeed an involution of
$P-P_0$, if present, fixes just the central
involution in each dihedral factor. To see this,
its action on a rotation is identity or inversion
by the allowed field involution. If it fixed the
rotation then the odd shift on a reflection
would give order $m>2$. It therefore inverts
the rotation and fixes no reflection by parity.
Thus its fixed subgroup in $P_0$ has rank two,
cut to one by any exchange of factors. If the
image in $S/P_0$ has order two and only exchanges
the factors, its fixed subgroup in $P_0$ is
contained in a graph of an isomorphism, of rank
at most two. These bounds prove the assertion
for both possible image ranks. Thus $E$ is the
intersection of all elementary groups of order
sixteen in $S$. Normalizer growth gives
$S\in\operatorname{Syl}_2(G)$, and the two-rank
is four.

We will use
$$
                     C_G(W)=W\times O(C_G(W)).                 \tag{5}
$$
It is contained in $F$ since $E\le W$. In $P_0$
the two coordinate planes are self-centralizing
in their factors, and elements of $P-P_0$ change
their parities. Hence $W$ is central Sylow in
its centralizer. This proves (5) by transfer.

## 5. Excluding the determinant image

Suppose $P>P_0$. We use the sign $\chi:S\to\{\pm1\}$
of the action on the **two** $P_0$-orbits of spaces
with ten red members. The sign is negative on $P-P_0$.
This extends the transfer of [SixRoots §7](SixRoots.md)
from $m=4$ to arbitrary rotation length.

First there is $\gamma\in P-P_0$ of order $2m$ with
$\gamma^m=d$. Take an element projecting at $t$
to $c$ of order $2m$ in LineRoots (8), possible
since the full determinant sign is available and the
pure field involution occurs. More precisely the
two-part of the outer image is the full product
of these two signs, so the Sylow image at $t$ in
the indicated coordinates contains $c$. The action
on $A_t$ preserves the rotation and has odd shift
on a reflection. By multiplying by a reflection in
$A_d$ arrange inversion on the rotation of $A_d$,
without changing the action on $A_t$. Its square
lies in $P_0$ with first coordinate a generator of
the rotation group of $A_t$ and second coordinate
central in $A_d$. For the first assertion, squaring
an odd shift fixing rotations gives conjugation
by an odd rotation, up to a central factor. For
the second, a reflection shift with rotation
inversion squares to the identity as an action.
This gives the required $\gamma$ since $m\ge4$.

Every $w\in P-P_0$ preserving a rotation in one
of the factors has order $2m$ by the same square
calculation. If it inverts both, then $w^2\in E$.
In this case the square cannot be $t$ or $d$.
For example, if $w^2=t$ its action at $t$ is
an involution with nonsquare determinant, hence
has no field part. Indeed a semilinear involution
with field part is conjugate to the pure field map
and has square determinant. At $d$ its action has
order four, also with nonsquare determinant. In
the linear part of (8) such elements are odd
rotations of order $2m$ or reflections, so this
one has the field part. The two outer signs act
differently on the respective cyclic kernels,
since the field involution inverts them by §1
and the sign tables agree by transport between
the two points. This contradicts inversion on
both kernels, which follows from LineRoots (4).
The case $w^2=d$ follows by interchange.

For $w\in S-P$ of order at least eight, its square
is in $P_0$ with coordinates corresponding under
the isomorphism of factors given by $w$. These
are rotations of the same order at least four.
Thus the involution power of $w$ is $z$, nonred.
It follows in particular that all conjugates of
$\gamma$ in $S$ have negative sign. For a proper
power $\gamma^{2^j}$ of order at least eight
every conjugate in $S$ belongs to $P_0$, since
in $P-P_0$ these orders can only be $2m$.

For a conjugate of the power of order four,
its square is red. This precludes $P-P_0$ as just
proved. If in $S-P$, its square must be a product
of one reflection in each factor. Indeed central
coordinates on both sides would give $z$. A
product of two reflections is in a unique space
$W$ of §3, since each reflection determines a
unique four in its dihedral group. That space
has ten red members. The order-four element
preserves this space, so has positive sign.

Moreover there is no red involution of negative
sign in $S-P$. Such an involution $w$ would
preserve a space $W$ with six red members. Choose
any four in the first factor and its image in
the second. The resulting $W$ is invariant and
cannot have ten red members because of the sign.
Its fixed graph $D$ under $w$ is precisely the
image of the displacement on $W$. Therefore the
four commuting involutions in $wD$ are all red,
with the product of any distinct two nonred,
since the nonzero graph vectors lie off the
coordinate planes. In $X_w$ the other three
members belong to $L_w$ by (2) of LineRoots.
Their product $w$ cannot belong to $L_w$,
a contradiction.

Transfer $\chi$ to $G$ at $\gamma$. For the
transfer formula see [I.2](../../OddOrder/02-solvable.tex).
All fixed cosets contribute $-1$ and their number
is odd. Cycles of length strictly between one
and $m$ contribute $1$ by the power calculations,
as do cycles of length $2m$. On a cycle of length
$m$ a negative contribution must come from a
red involution $u\in P-P_0$. The number of cosets
fixed by $\gamma^m$ with image in its $S$-class is
$$
                         |H_d|/|C_S(u)|.
$$
This counts transporters, with $|S|$ elements per
coset. None of those cosets has shorter cycle
since all squares of members of $S$ lie in $P_0$.
The class is constant around each cycle. But
$|C_{P_0}(u)|=4$ by §4, so $|C_S(u)|\le16$
while $|H_d|_2=8m^2$. Thus after division by
$m$ the count is still even since $m/2$ is even.
This proves that transfer at $\gamma$ gives $-1$,
contrary to perfectness. We have $P=P_0$.

## 6. Outside the base

Choose $S$ as in §4. Any member of $S-P$ exchanges
the direct factors of $P$. If its square has
coordinates $a,b$ it takes $a$ to $b$ by conjugation.
Multiplying by $(a^{-1},1)$ gives an involution
$\rho$ outside $P$. Identify the two factors by
this involution. Thus $S=P\rtimes\langle\rho\rangle$
with plain exchange, all outside involutions are
$P$-conjugate to $\rho$, and $Z(S)=\langle z\rangle$.

One can choose $S$ so that the two parity orbits
with ten red members are individually preserved.
Indeed an interchange of $t,d$ preserving $W$ of
this type is available by (4), by permuting their
two corresponding disjoint pairs, and normalizes
$E$. In $F$ the normal odd kernel and the subgroup
$P$ generate $F$, so at the level of the two parity
orbits in $F/O(F)$ the interchange has that same
preserving property in each Sylow lift. Equivalently
one may lift the action on the four-spaces in the
quotient by Sylow conjugacy in $F$. Consequently
in our identifications two reflections are matched
when their parities agree.

It remains to show $\rho$ red. Fix either four
$D$ in the first factor and its copy in the second,
giving $W=D\times D$. The action of $\rho$ on
(3) is a double transposition, interchanging the
two pairs of noncentral symbols in that display.
Choose a rotation $v$ of order four in the common
dihedral group. Conjugation by $(v,v)$ is also
a double transposition there, since $v$ interchanges
both reflections of $D$ and $v^2$ is the central
involution. That coset $(v,v)W$ contains involutions
which are products of two matched reflections,
for instance $(v x,v x)$ for a reflection $x\in D$.
They are red by §3. The cosets above these two
double transpositions in $N_G(W)/O(C_G(W))$
are conjugate by (4)–(5). Each actual coset in
$S$ projects bijectively onto the corresponding
quotient coset, distinguishing orders and
involution conjugacy by Sylow lifting. Finally
all involutions in $\rho W$ are outside $P$
and thus conjugate to $\rho$. This proves the
claim. Together with §4 it gives precisely
two involution classes and completes LS.
