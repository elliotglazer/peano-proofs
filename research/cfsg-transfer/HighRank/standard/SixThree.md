# Three-elements and a four-dimensional section

## 1. The three local classes

Use [SixCentral](SixCentral.md), including the full
centralizers and their fusion as in §§7–10 there.
Thus
$$
        |G|=6065280=2^7\,3^6\,5\,13 ,
$$
with involutions called red (class of $t$) and
nonred (class of $z$). Put $H_i=C_G(i)$ for an
involution $i$. The two local descriptions we
use are
$$
 \begin{aligned}
    H_t&=C_4\rtimes S_6\quad\text{with the sign action},\\
    H_z/\langle z\rangle
         &=\{(a,b)\in S_4\times S_4:\operatorname{sgn}a
             =\operatorname{sgn}b\}\rtimes\langle e\rangle ,
 \end{aligned}                                                  \tag{1}
$$
where $e$ exchanges coordinates. In particular the
preimage in $H_z$ of a regular four in one factor
is quaternion of order eight, by the lifts in
SixCentral §8.

Let $V$ be Sylow at three in $H_z$, elementary
of order nine. Work in the quotient in (1) for
odd-order elements of $H_z$. They lift uniquely
as odd-order elements through the central kernel,
and centralizers of these elements lift onto the
corresponding centralizers. Choose $x,x'$ generating
the two coordinate groups of order three in $V$.
Within $H_z$ the elements of $V^\#$ have three types
$$
 \begin{array}{c|l}
     \text{single}&x^{\pm1},(x')^{\pm1}\\
     \text{first mixed}&(xx')^{\pm1}\\
     \text{second mixed}&(x(x')^{-1})^{\pm1}.
 \end{array}                                                   \tag{2}
$$
Indeed the two triples in the symmetric factors can
be inverted simultaneously, or exchanged, and
normalizing their product of order nine allows no
other operation. This describes fusion inside
$H_z$ as well, since a normalizer of an abelian
Sylow group controls fusion in it.

For the single elements we have
$$
                  |C_{H_z}(x)|=72 .
$$
Modulo $z$ the centralizer is $C_3\times A_4$
and a Sylow two-group upstairs is quaternion
of order eight, with unique involution $z$.
It is Sylow in $C_G(x)$ by normalizer growth,
since its center has generator $z$. Consequently
only nonred involutions centralize $x$. Every
mixed element $y$ has
$$
                   |C_{H_z}(y)|=36 .
$$
The quotient centralizer in (1) is $V$ extended
by an exchange fixing $y$ and inverting the other
mixed line. Its three involutions are exchanges,
each lifting to one red and one nonred involution
by SixCentral §8.

At any red involution $t$ every element $y$ of
order three has centralizer of order $72$ in $H_t$,
since both the single and double triples of $S_6$
have centralizer of order eighteen. That letter
centralizer is an elementary nine extended by an
odd involution. Its three involutions are of
one common type, single transpositions in the
single-triple case and triple transpositions in
the double-triple case. Thus the group
$C_{H_t}(y)$ has a dihedral Sylow eight, centered
at $t$, among whose four reflections two are red
and two nonred by [SixRoots §5](SixRoots.md).
It follows already that every three-element of
order three centralizing any involution belongs
to a class represented in (2).

## 2. The order at a mixed element

For $y$ mixed put $M=C_G(y)$. Its Sylow two-group
is the dihedral eight just found. Indeed choose
a red involution $t$ in $M$ and apply normalizer
growth at that eight using its center $t$.
All its red involutions are conjugate in $M$,
since the centralizer in $M$ of each has two-part
eight, so each is central in a Sylow subgroup
of $M$. The nonred involutions too form one
class in $M$, since the two nonred reflections
in the eight are conjugate by a rotation.

Consequently the two mixed classes in (2) do
not fuse in $G$. A transporter would match
the two nonred commuting involutions by adjustment
in the target $M$, giving a transporter in $H_z$.
This also justifies using the three types in
every conjugate of $H_z$, with the same global
class labels and the same distinction of the
two mixed lines.

Apply the two-class formula of [SharedLocal §5](SharedLocal.md)
inside $M$. At $t$ the six red and six nonred
lifts over the three odd letter involutions
give all $36$ contributing ordered pairs.
Indeed their kernel exponents have opposite
parities, and the product on letters has odd
order since the three involutions are in the
same coset of the normal nine. Their product
therefore has $t$ as a power. Pairs with first
entry $t$ do not contribute. At $z$ we have
three lifts of each kind above the three
exchanges, with all nine products contributing
because they have odd order modulo $z$ and
even order upstairs. Again the central involution
does not contribute. Thus
$$
             |M|=36\cdot36+72\cdot9=1944=2^3 3^5 .            \tag{3}
$$

## 3. The normal elementary group

Put $D=O(M)$. We show
$$
                D\simeq\mathbf F_3^4,\qquad M/D=S_4.            \tag{4}
$$
First $M$ is soluble. Indeed the Sylow two-groups
of its sections are cyclic or dihedral, possibly
a four. A simple nonabelian section is impossible
by [III.14](../../RankTwo/14-dihedral.tex). The
odd-field projective alternatives of order divisible
only by two and three would have to be at $q=3^f$
with $f\ge2$. Both $q-1$ and $q+1$ would be powers
of two, impossible. Odd-order sections use Part I.

Thus $M/D$ has a nonidentity normal two-group.
Any such group meets the center of a containing
Sylow eight nontrivially. It contains the images
of all red involutions, hence the red four in
the eight. It cannot contain the whole eight
since the central involution of a normal Sylow
group would not fuse to a reflection. Thus
$O_2(M/D)$ is this four. Its centralizer has
that four as central Sylow subgroup by inspection
inside the eight, so has a characteristic normal
odd complement and this complement is trivial.
The action on the four is transitive on nonzero
members by fusion and contains a transposition.
It is the full $S_3$. The normalizer of a Sylow
three-group in $M/D$ complements the four by
Sylow conjugacy, since this three-group centralizes
no nonidentity member of the four. This gives
$M/D=S_4$ and $|D|=81$.

In this action red involutions project to doubles
and the nonred ones to transpositions. For both
kinds $C_D(i)$ has order nine by the two known
centralizer orders and Sylow lifting over $D$.
Take an actual four $W$ of red involutions in $M$.
We have $C_D(W)=\langle y\rangle$ by
$|D||C_D(W)|^2=9^3$ from [I.2, c02:hyperplanes](../../OddOrder/02-solvable.tex).
Modulo $\langle y\rangle$ there is no further
common fixed element by odd lifting. Each single
fixed group there has order three.

Write $D_0=D/\langle y\rangle$. If its Frattini
group were nontrivial it would have a nontrivial
fixed subgroup under some member of $W^\#$ by
four-group generation. By conjugacy of the
three nonidentity members under $N_M(W)$, it
would contain all three individual fixed groups
and hence $D_0$, impossible. That conjugacy
follows by lifting the action on the normal four
of $M/D$ via Sylow adjustment. Thus $D_0$ is
elementary with three distinct nontrivial
one-dimensional simultaneous characters of $W$.
The commutators of their lifts give a $W$-invariant
alternating pairing into $\langle y\rangle$,
necessarily zero since each character has
multiplicity one. Thus $D$ is abelian. Cubing
from $D_0$ into $\langle y\rangle$ is now a
$W$-invariant homomorphism and must vanish.
This proves (4).

The action of $M/D$ on $D$ has a distinguished
basis. The first coordinate is the fixed line
on $y$. The other three form the invariant
complement $[D,W]$, with the three characters
just obtained. The quotient $S_4$ acts faithfully
on them as the group of signed permutations
of three coordinates of determinant one.
Indeed $W$ acts by all even sign changes and
the quotient $S_3$ permutes its three characters.
A transposition in $S_4$ swaps two characters and
on their sum fixes a line. Its whole fixed space
on $[D,W]$ has dimension one by $|C_D(i)|=9$.
It therefore negates the third coordinate and
has determinant one. This proves the assertion
since transpositions generate and the indicated
matrix group has order $24$.

In particular the single fixed lines on the
three coordinates correspond to the three
doubles, and the six lines of vectors with
exactly two nonzero coordinates correspond to
the six transpositions. Also $C_G(D)=D$, since
any centralizer belongs to $M$. Finally $D$ is
the only elementary group of order $81$ in $M$.
Another would project to a three-group of order
at most three with fixed group in $D$ of order
at least $27$. But the nontrivial order-three
actions cycle the three coordinates up to signs
and have only nine fixed elements in $D$.

## 4. The normalizer of $D$

Write $N=N_G(D)$ and $R=N/D\le\operatorname{GL}(D)$.
For any mixed element $w$ in $D$, the centralizer
$C_G(w)$ has normal elementary group exactly $D$,
since $D$ is elementary of order $81$ and §3
applies at $w$. Thus $C_G(w)\le N$, every fusion
between members of $D$ of a given mixed class
is realized by $N$, and $R_w$ has order $24$.

Both mixed classes occur in $D$. To see this, take
a nonred involution $z$ centralizing $y$. Then
$C_D(z)$ has order nine, hence is a Sylow group
$V$ of $H_z$ as in (2). It contains the other mixed
line, which must be the line in $[D,W]$ fixed by
the transposition induced by $z$. Indeed the
exchange in $C_{H_z}(y)$ inverts the other mixed
line. It belongs to $M$, which fixes the first
coordinate of $D$ also as a linear functional.
Consequently the inverted line has first
coordinate zero. This argument works on all six
of the indicated lines. In the basis of §3 we
now know the following.

* The twelve vectors with first coordinate zero
  and two other coordinates nonzero are of the
  second mixed class, naming $y$ in the first.
* The twenty-four with first coordinate nonzero
  and two other coordinates nonzero are single.
* The two vectors of the first line and the
  eighteen vectors with exactly one nonzero
  coordinate among the last three, allowing any
  first coordinate, are mixed. Indeed they
  centralize red involutions by §3 and §1.

Let $m=|R|/24$. There are exactly $m$ elements
of each mixed class in $D$ by the fusion assertion.
We have $16\le m\le28$, by the preceding counts
and $|D^\#|=80$.

We count the transpositions in the action at $y$
together with all their conjugates in $R$.
Precisely, let $\mathcal Z$ be the set of images
in $R$ of those nonred involutions of $N$ whose
fixed subgroup in $D$ has order nine. For each
such image all involution lifts are conjugate by
$D$ and have the same linear action. Its fixed
plane is again $V$ as in (2). Conversely any
nonred involution in $N$ fixing a mixed vector
gives such an image by §3, and the six transpositions
at each vector are realized by involution lifts.
Each plane contains two elements of each mixed
type. Thus
$$
                          |\mathcal Z|=3m .                     \tag{5}
$$
The set is one orbit since $R$ is transitive on the
first mixed class in $D$, and each stabilizer on
the six transpositions. For such an involution
its centralizer in $R$ acts transitively on
the four singles of its plane. Indeed the
normalizer of $V$ in $H_z$ acts transitively on
them by (2). It normalizes $D$ since the image
of $y$ belongs to $V$ and its mixed centralizer
has $D$ as its unique elementary group of
order $81$.

For one of those four singles $x$, $R_x$ has
order $2\cdot3^j$, $0\le j\le2$. To justify
this restriction, $C_G(x)$ has Sylow quaternion
of order eight by §1. By [III.1, r01:isolated](../../RankTwo/01-isolation.tex)
it equals $O(C_G(x)) C_{H_z}(x)$. In its odd
core $B_x$, $C_{B_x}(z)=\langle x\rangle$,
since the odd core of $C_{H_z}(x)$ has order
three. Hence $B_x/\langle x\rangle$ is inverted
by $z$ and abelian. This follows from the
fixed-point-free involution on this quotient,
using fixed-point lifting. Any prime five or
thirteen dividing $B_x$ would supply a
characteristic subgroup of that quotient
of order the prime, since $|G|$ has only
one copy of each. The quaternion group acts
on it by an abelian group of automorphisms,
so $z$ would act trivially as a commutator.
This is impossible. Thus $C_G(x)$ has order
dividing $8\cdot3^6$.

The subgroup $C_N(x)$ contains $D$ and $z$.
Its Sylow two-group through $z$ centralizes $z$,
since every two-group here embeds in a quaternion
eight with unique involution. But
$C_{H_z}(x)\cap N$ must normalize the Sylow
three-group $V=C_D(z)$ of $C_{H_z}(x)$.
Modulo $z$ its ambient centralizer is $C_3\times A_4$,
where that Sylow group is self-normalizing.
This proves the stated order bound for $R_x$.
In particular the orbit of $x$ has size
$12m/3^j$, with $j$ positive since $12m>80$.
The case $j=1$ is impossible from $4m+2m>80$.
Thus $j=2$. The orbit contains all twenty-four
singles already exhibited, by transitivity on
the incident pairs counted in (5). Therefore
$$
    18\le m\le24,\qquad 3\mid m,\qquad
        m\mid |G|/(81\cdot24)=3120 .
$$
The only possibility is $m=24$. We have proved
$$
                  |R|=576,\qquad
                  |C_N(x)|=2\cdot3^6,\qquad
                  |C_G(x)|=8\cdot3^6 .                        \tag{6}
$$
There are $32$ singles in $D$, forming one orbit.
The $32+24+24=80$ elements exhaust $D^\#$.

## 5. Determining the form

In our basis $y,e_1,e_2,e_3$ the single vectors
are exactly the nonzero singular vectors of
$$
                    q(a)=a_0^2+a_1^2+a_2^2+a_3^2 .             \tag{7}
$$
In fact we already have twenty-four with support
of size three including the first coordinate.
Of the remaining vectors whose type has not
been assigned, eight have first coordinate zero
and last three nonzero, and sixteen have all four
nonzero. Each of these sets is transitive under
$R_y$ together with negation by the signed actions
of §3. Exactly eight more singles are required,
so they are the vectors of support three omitting
the first coordinate. This is precisely (7).

Any quadratic form vanishing on all these vectors
is scalar times $q$. Vary the signs on each
three-element support independently to force
all cross coefficients zero, then subtract
the equations on two supports to force all four
diagonal coefficients equal. Thus $R$ acts by
similitudes. For every mixed vector $w$, its
stabilizer acts by isometries, since $q(w)\ne0$,
and has determinant one by §3 at $w$.
It is the full determinant-one stabilizer in
the isometry group. Indeed at $y$ the complement of
its line has just the six signed unit vectors
of norm one, giving at most $24$ operators of
determinant one. At a vector $u=(0,1,-1,0)$
of norm two use the two by two blocks with rows
$(1,1),(1,-1)$ on disjoint pairs of coordinates
and a permutation of coordinates to get a
similitude from $y$ to $u$ with multiplier two.

The two stabilizers at $y,u$ generate a subgroup
of order greater than $288$. To verify this, the
second stabilizer takes $y$ to $e_3$ by a signed
quarter turn. It also takes $y$ to $(-1,1,1,1)$.
Indeed the difference between this vector and $y$
is nonsingular, so reflection in the difference
interchanges the two vectors and fixes $u$.
Correct its determinant first by a reflection
fixing both $y$ and $u$, for example in $e_3$.
Under the first stabilizer these images give
orbits of sizes six and eight. Together with $y$
this gives order at least $15\cdot24$. By (6)
the generated subgroup is all of $R$.

Identify the four-space with two by two ternary
matrices by a linear map taking $q$ to the
determinant. To construct this map, observe that the
determinant $ad-bc$ is the sum of a positive and
a negative square for each of the two pairs of
coordinates by taking sums and differences.
On the two negative squares use the two by two
block above, since its multiplier is $-1$.
In these coordinates the determinant-one
isometry group is exactly
$$
           M\longmapsto U M V^{-1},\qquad
       U,V\in\operatorname{GL}_2(3),\qquad \det U=\det V .       \tag{8}
$$
Indeed these operators have size $48^2/4=576$,
dividing by two for the determinant condition
and by two for the common scalar kernel.
The full determinant-one isometry group has
order at most $24\cdot24$, since there are
twenty-four vectors of norm one and the above
stabilizer bound. This proves (8) for $R$.

The proof used only the tables (1), order
arithmetic, Sylow conjugacy and groups acting on
a fixed ternary space. In particular no
identification of a parabolic subgroup or
of a finite projective space was assumed.
