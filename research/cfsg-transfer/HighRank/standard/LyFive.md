# The five-local structure at the eleven-letter centralizer

## 1. Input and output

Keep $G,H,t$ of [DoubleEleven](DoubleEleven.md).
Use $M=C_G(r)/\langle r\rangle$ for a single three-cycle $r$
of $H$. We use the following **order hypothesis** on this
proper section, in addition to D11.
$$
                  |M|=898128000=2^7 3^6 5^3\cdot7\cdot11 .     \tag{A}
$$
No ambient order, presentation or character table is assumed.

Let $f,b$ be the odd lifts of disjoint five-cycles, put
$K=\langle f,b\rangle$, $x=fb$, and use the terms single
and double at five for conjugacy to $f$ and $x$ respectively.

**Theorem L5.** We have $|G|_5=5^6$. The only classes at
order five are the singles and doubles, with
$$
  \begin{array}{c|r|l}
     & |C_G| & \text{structure}\\ \hline
    f & 2250000 & 5^{1+4}\rtimes 2.A_6\\
    x &    3750 & \text{normal subgroup of order }5^4
                    \text{ and quotient }S_3.
  \end{array}                                                  \tag{1}
$$
Here the first kernel is extraspecial of exponent five,
and the second is a direct product of a group of order
five and an extraspecial group of order $125$ of exponent
five. All elements of order $25$ are conjugate, centralize
only their powers, and have fifth powers in the single
class. A Sylow group has exponent $25$.

## 2. The smaller group at five

We first need two facts about a group $M$ as in (A)
with involution centralizer $H_0=2.A_8$. For this paragraph
$f$ denotes a five-cycle in this smaller centralizer.
Then
$$
            |C_M(f)|=750,\qquad C_M(f)=U\rtimes C_6,\quad
            |U|=125 .                                         \tag{2}
$$
Moreover if $U$ is abelian, the elements of $U$ conjugate
to $f$ all lie on $\langle f\rangle$.

To prove this let $t$ denote the central involution of
$H_0$. The group $C_{H_0}(f)$ is the product of
$\langle f\rangle$ with a cyclic group of order six, from
the three spare letters. Its Sylow subgroup at two has
order two, thus is Sylow also in $C_M(f)$ by normalizer
growth. This centralizer has a normal odd complement $R$
by transfer. On the five letters take a permutation
powering $f$ by two and correct its parity on the spare
three by a transposition. Its lift $d$ has $d^4=t$,
since the square projects to a double transposition.
It normalizes $R$. No factor at seven or eleven occurs
in $R$. Indeed a characteristic abelian series refined
to elementary factors invariant under $d$ would give
a factor of order that prime by (A). The automorphism
group of this factor has $2$-part two, so $t=d^4$
acts trivially. Fixed-point lifting through odd groups
would make this prime divide $|C_R(t)|=15$.

Only one factor at three occurs. Any element $z$ of
order three centralizing $f$ is of the single type of
[D8](DoubleEight.md), since the other type has centralizer
of order $972$. Its centralizer there is a group
$3^{1+4}\rtimes 2.A_5$. All its five-groups are conjugate
to the one in the spare $2.A_5$ by the order. A nontrivial
five-element acts without fixed points on the four-space
modulo the center, since the action is faithful and
the order of $3\bmod5$ is four. Its centralizer in
$2.A_5$ has order ten by the ordinary five-letter
centralizer. Thus $|C_M(z,f)|=30$. Taking $z$ central
in a Sylow three-group of $C_M(f)$ proves the assertion.

Its Sylow five-group $U$ is normal since it is normal
in $R$ by the index three. It has order exceeding five.
Otherwise the normalizer of $\langle f\rangle$ would
have $5$-part five, contrary to normalizer growth in a
Sylow subgroup of $M$. If $|U|=25$, a spare three-cycle
would act trivially on $U$, since it fixes $\langle f\rangle$
and acts trivially on a quotient of order five. This
contradicts $|C_M(z,f)|=30$. Thus (A) gives $|U|=125$,
proving (2). Also $U/\langle f\rangle$ is elementary
abelian, by the same spare three-cycle which cannot
act nontrivially on a cyclic group of order $25$.

If $U$ is abelian, it is elementary since its fixed
part under $t$ is $\langle f\rangle$ and its inverted
part identifies with this quotient. In
$N_M(U)/U\le\mathrm{GL}_3(5)$ the centralizer of the
image of $t$ has order $24$. Indeed by fixed-point
lifting it is the image of $N_{H_0}(U)$, which is
$N_{H_0}(\langle f\rangle)$ by the fixed line and
normality of $U$ in the line normalizer. This last
group has order $120$. The action has trivial kernel
modulo $U$ since $C_M(U)\le C_M(f)$ and the order-six
complement in (2) acts faithfully, by the fixed and
inversion tests. The order-eight image of $d$ is
already Sylow in $N_M(U)/U$, by its unique involution
and the order $24$ of that involution centralizer.
No factor at five occurs in the quotient by (A).
Apart from two, the only available prime power is
three, by intersecting (A) with
$|\mathrm{GL}_3(5)|=124\cdot120\cdot100$. Consequently
the quotient has order $24$ and the normalizer preserves
the line. Fusion in an abelian Sylow group is controlled
by its normalizer, since the two Sylow groups through
a conjugated element can be aligned inside its centralizer.
This proves the last claim of §2.

## 3. The odd group at a single five-cycle

Return now to $G$ and write $P=O(C_G(f))$.
We have $C_H(f)=\langle f\rangle\times L$ with $L=2.A_6$
on the spare six letters. Its only involution is $t$.
Thus by [III.1, r01:isolated](../../RankTwo/01-isolation.tex)
$$
       C_G(f)=P\rtimes L,\quad C_P(t)=\langle f\rangle,\quad
       W=P/\langle f\rangle\ \text{is abelian inverted by }t .
                                                                  \tag{3}
$$
Here $C_P(t)$ follows by the odd core in $C_H(f)$ and
the inversion by fixed-point lifting modulo the central
line. In contrast $C_H(x)=K\times\langle t\rangle$,
since exchanging the two five-cycles is odd and the
spare singleton cannot correct parity. In particular
singles and doubles cannot fuse, by the different
Sylow orders at two in their centralizers. The Sylow
assertion follows in both cases by normalizer growth
at the unique involution.

Take the elementary nine-group on the spare six letters.
It has two lines of single three-cycles and two of double
three-cycles. For a single $r$ the centralizer of $f$
inside $C_G(r)$ has order $3\cdot750$ by (2).
The centralizer modulo $\langle r\rangle$ lifts exactly,
since $f$ is the unique five-element over its image
in the given central fiber. For a double $s$, the
centralizer of $f$ inside $C_G(s)$ has order $90$.
In fact in [D11 §§3–5](DoubleEleven.md) its action on
the spare five letters is a five-cycle. In the order
$240$ double cover the centralizer has order ten.
In the $3$-kernel its centralizer has order nine,
since it fixes the center and acts faithfully with
no nonzero fixed vector on the four-space of D11 (5).
Faithfulness follows from the faithful $2.A_5$ action
in D8 and fixed-point-freeness from the degree of the
fifth roots over $\mathbf F_3$.

The centralizers in $L$ of $r,s$ have order $18$ each.
By (3) we obtain
$$
                  |C_P(r)|=125,\qquad |C_P(s)|=5 .
$$
Also the common fixed subgroup is $\langle f\rangle$.
The four subgroups generate $P$ by the elementary
nine-group lemma of [I.2](../../OddOrder/02-solvable.tex),
provided three does not divide $|P|$. This proviso
holds since otherwise a Sylow three-group of $P$ is
invariant under the nine-group by orbit counting and
has a nonidentity common fixed point, contrary to
the calculated fixed orders. The order formula then gives
$$
                        |P|=125^2\cdot5^2/5^3=5^5 .
$$
The quotient $W$ is elementary. Each of the two larger
fixed groups modulo $\langle f\rangle$ is of order
$25$, with a complementary three-cycle acting without
fixed points. Thus it is elementary, and they generate.
Finally all elements of $P$ have exponent dividing five,
since fifth powers belong to $\langle f\rangle$ while
$t$ inverts them by (3).

## 4. The four-dimensional action

On $W$ consider a subgroup $L_0=2.A_5\le L$ fixing one
of the six letters. We claim the representation is its
irreducible symmetric cube in characteristic five. In
particular every five-cycle in $L$ acts by a single
block of length four, and the action is absolutely
irreducible. We supply the small representation argument
to avoid an implicit modular table.

Identify $L_0$ with $\mathrm{SL}_2(5)$ by the uniqueness
of the perfect double cover of $A_5$. For this point
the relations with a common pair of letters in
[Covers §2](Covers.md) work on five letters. The
odd lifts of the generating three-cycles have order
three, and the products of two different generators
square to the central involution since the products
are double transpositions. The order bound modulo
this involution is $60$ by the coset calculation in
[Alternating §5](Alternating.md). The same relations
hold in $\mathrm{SL}_2(5)$ using the identification
$\mathrm{PSL}_2(5)=A_5$ in
[III.4](../../RankTwo/04-tori.tex). This proves the
identification.

Here are the simple modules in characteristic five
on which the central involution is negative. Work
over any sufficiently large finite splitting field.
Let $J_i$ consist of functions on nonzero column vectors
$v$ of $\mathbf F_5^2$ satisfying $F(\lambda v)=\lambda^i F(v)$
for $\lambda\in\mathbf F_5^\times$. Its dimension is
six. Any simple module in question is a quotient of
$J_1$ or $J_3$. Indeed an upper unipotent group fixes
a nonzero vector by the nilpotence of its generator
minus one. Choose a diagonal eigenvector there. The
weight on the line stabilizer has odd exponent by
the central sign. The orbit of this vector defines
the required map from the six-dimensional module:
the basis of functions supported on individual
lines is permuted with these scalars for one of
the two exponents, as checked on the first line.
The map is onto by simplicity.

For $i=1,3$ the subspace of binary forms of degree
$i$ inside $J_i$ has dimension $i+1$ by evaluation
on $(1,z)$ and polynomial interpolation. It is
irreducible. From a nonzero form one can extract
a pure power by a shear, taking the coefficient
of its largest exponent in the shifted variable
by interpolation in the shear parameter. Shearing
that power in the other direction gives every
monomial by the nonzero binomial coefficients.
Pair $J_1$ with $J_3$ by summing the products on
one representative per line. This is invariant
and perfect. The two subspaces of forms annihilate
each other. On a monomial of total degree four this
is the sum over $(1,z)$ plus the term at $(0,1)$;
only the fourth power of $z$ gives a nonzero sum
over $z$, canceled by the last term. Thus the
remaining quotient of each function module is
the dual of the opposite space of forms. This
gives all the claimed small simple factors, the
natural module and the symmetric cube or their
duals. The natural module is self-dual by determinant
and the symmetric cube also by the induced pairing,
since $3!$ is invertible. Either convention suffices.

A three-cycle of $L_0$ has fixed dimension two on $W$
by §3. On the natural module its fixed dimension is
zero. Fixed dimensions add through a filtration for
this cyclic group of order three. Hence the dimension
four at hand requires the simple cubic module, even
over the splitting field. On cubics a nonidentity
shear has a single Jordan block, as seen by taking
three successive differences of a cube. The full
group $L$ thus acts faithfully on $W$ since its
central involution acts as minus one and $L$ is
perfect over the simple $A_6$.

## 5. Common fixed points of disjoint five-cycles

All subscripted $P_z$ in what follows mean $O(C_G(z))$
for a single five-cycle or a conjugate of one, so
$P_f=P$. The centralizer of $b$ on $W$ is a line.
It lifts pointwise to fixed elements in $P_f$.
Indeed every coset modulo $\langle f\rangle$ contains
a unique representative inverted by $t$, by correcting
by the unique power of $f$ whose square removes the
central displacement. Since $b$ commutes with $t$,
it preserves such representatives. Thus
$$
          C_{P_f}(b)=\langle f\rangle\times D
$$
for a group $D$ of order five inverted by $t$.
The centralizer of $b$ in $L$ has order ten, so
$$
    C_G(K)=(K\times D)\rtimes\langle t\rangle,\qquad
    D\le P_f\cap P_b.                                          \tag{4}
$$
For the last inclusion interchange $f,b$. The
subgroup $D$ is intrinsic as the inverted part of
the abelian odd core of this centralizer.

Write $D=\langle d\rangle$. Then $fd$ is conjugate
to $f$ by an element $q\in P_b$ centralizing $d$.
Indeed in $P_b/\langle b\rangle$ the action of $f$
has one block of length four. Choose $q$ over a
vector in the kernel of $(f-1)^2$ whose displacement
gives the desired $d$ modulo $\langle b\rangle$,
and take its inverted representative. It commutes
with $d$. To see this, the commutator pairing into
$\langle b\rangle$ on the four-space is invariant
under $f$. Its fixed line is perpendicular to the
image of $f-1$, which contains the indicated kernel
by the single block. This works also if the pairing
is zero. Thus $[f,q]\in d\langle b\rangle$ commutes
with $q$. It is inverted by $t$ since $t$ fixes $f$
and inverts $q$. This gives $[f,q]=d$ and $f^q=fd$,
with commutators $[g,h]=g^{-1}h^{-1}gh$.

## 6. Excluding an abelian kernel

Suppose $P_f$ abelian. The conjugate $P_{fd}$ is
abelian of order $5^5$ and contains $f$, since it
contains $fd$ and the unchanged $d$ from §5.
It lies in $C_G(f)$ and must equal $P_f$. Otherwise
its image in $L$ has order five, so its intersection
with $P_f$ has order $5^4$. But any element over a
nonidentity member of that image fixes only $5^2$
elements of $P_f$ by §4 and the central line.
Thus $q$ normalizes $P_f$.

Consider $A=N_G(P_f)/P_f$, acting faithfully on $P_f$
by §3 and the faithful action on $W$. Here we identify
$W$ with the inverted summand and write
$P_f=\langle f\rangle\oplus W$.
By parity on odd fibers
$$
             C_A(t)=N_H(\langle f\rangle)/\langle f\rangle ,
$$
because $C_{P_f}(t)=\langle f\rangle$ and normalizing
the line preserves $P_f$. This centralizer has trivial
odd core. Its subgroup $L$ is normal of index four,
since one realizes all powers on the five letters
by correcting parity on the spare six. The unique
involution of $L$ is $t$.

In fact $t$ is isolated in $A$. Any other involution
of $C_A(t)$ lifts to an involution in $H$ normalizing
the line, and has to invert $f$. On its five letters
this permutation is a double transposition. Since
the lift is an involution it has another double
transposition on the six spare letters. Write it
as a product of commuting lifts on these two supports.
The first acts on $W$ by a scalar, since it centralizes
$L$ and the action is absolutely irreducible. That
scalar squares to $-1$. The second has eigenvalues
$2,-2$ twice each, as its square is $t$ and it is
conjugate in $L$ to its product with $t$ by the other
pairing of its four letters. Hence this involution
has fixed dimension two on $P_f$, whereas $t$ fixes
dimension one.

By [III.1](../../RankTwo/01-isolation.tex), $t$ is
central modulo $O(A)$. The latter has no nontrivial
$t$-fixed member by the centralizer above, so is
abelian inverted by $t$. In particular the nonidentity
image of $q$ is in $O(A)$ by inversion modulo the
odd core. The Sylow five-group of $O(A)$ has a
nonzero common fixed subspace on $P_f$ by orbit
counting. This subspace is invariant under $t,L$,
does not contain $f$ by the action of $q$, and so
must equal $W$ by irreducibility. Thus this Sylow
group acts by translations $f\mapsto f+w$ fixing
$W$ pointwise. All $w\in W$ occur since the subgroup
of translations is nonzero and $L$-invariant.

Take a nonzero $w$ fixed by a spare three-cycle $r$,
available by §3. The conjugacy from $f$ to $f+w$
can be realized inside $C_G(r)$. In fact both
centralize $r$ and every conjugate of $r$ in
$C_G(f)$ is conjugate to $r$ there. To check the
last assertion, all elements of order three in
$P_f\rtimes L$ conjugate into $L$ by Sylow conjugacy,
and the single and double triples in $L$ are
distinguished in $G$ by D11. In $M=C_G(r)/\langle r\rangle$
we therefore have two conjugate elements with the
second off the line of the first, in the abelian
Sylow group given by $C_{P_f}(r)$ of order $125$.
This contradicts §2.

The commutator form on $W$ is consequently nonzero,
hence nondegenerate by irreducibility. This proves
that $P_f$ is extraspecial and establishes the
first order in (1).

## 7. The direction $D$ and the other lines

The element $d$ of (4) is a single. Indeed $fd$ is
a single by §5, and conjugation by $P_f$ translates
$d$ through all central multiples by nondegeneracy.
Furthermore
$$
                         K\le P_d .                            \tag{5}
$$
For example $C_{P_f}(d)$ has order $5^4$ by
nondegeneracy. Its intersection with $P_d$ has order
at least $5^3$ since the quotient of $C_G(d)$ by
$P_d$ has $5$-part five. If $f$ were outside $P_d$,
its action would have fixed subgroup on $P_d$ of
order at most $5^2$, by §4 on $P_d/\langle d\rangle$.
But it centralizes the indicated intersection as
the center of $P_f$, a contradiction. The same
argument applies to $b$.

Here is a count on any one of the four-spaces
$P_f/\langle f\rangle$ using the group $L=2.A_6$.
There are $36$ subgroups of order five in $L$, from
the $144$ five-cycles. There are also $20$ subgroups
generated by single three-cycles in $L$. Their
respective fixed spaces are lines and planes by
§§3–4. These spaces are pairwise disjoint off zero.
The stabilizer of a nonzero vector has odd order
since the unique involution acts by minus one. Its
image in $A_6$ is faithful and of order dividing
$45$. As in [DoubleEight §4](DoubleEight.md) an odd
subgroup involving five has order at most five,
by the five-cycle normalizer and Sylow counting.
Two different subgroups of order three would
generate the elementary nine on two triples, which
has no fixed vector by §3. Thus these spaces
account for precisely
$$
                  36\cdot4+20\cdot24=624=5^4-1
$$
vectors. Every nonzero vector on the first set
of lines lifts to singles by §5 and the preceding
central translation, transported in $L$.

At the single $d$, the vector of $x=fb$ in
$P_d/\langle d\rangle$ is nonzero and cannot be
one of the first set of lines. Thus the stabilizer
in the corresponding $2.A_6$ is a group of order
three of single three-cycle type. Indeed the
stabilizer of odd order is contained in a single
three-group by the count. At this stage the orbit of size
$720/3=240$ does not exhaust the $480$ nonzero
vectors of this type. Section 9 will fuse the
two orbits in $G$. Every
element fixing the vector can be corrected by an
inner element of $P_d$ to fix $x$, by surjectivity
of the pairing. Hence
$$
                 |C_G(d,x)|=5^4\cdot3 .                       \tag{6}
$$

## 8. The full double centralizer

Write $R=O(C_G(x))$. Since $C_H(x)=K\times\langle t\rangle$
has Sylow group of order two, so does $C_G(x)$
by normalizer growth. It follows by transfer that
$$
          C_G(x)=R\rtimes\langle t\rangle,\qquad C_R(t)=K .
$$
Put $S=C_{P_d}(x)$, of order $5^4$. Since the
centralizer in (6) is odd it is exactly $C_R(d)$.
The group $S$ is its normal Sylow five-group and
$$
           S'=\langle d\rangle,\qquad Z(S)=\langle x,d\rangle .
                                                                  \tag{7}
$$
These follow by restricting the symplectic form to
the hyperplane perpendicular to the vector of $x$.
Lifting a nondegenerate pair in that hyperplane also
gives the direct product description in §1. By (5)
we have $K\le S$.

The subgroup of order three in (6) acts irreducibly
on $S/Z(S)$. Indeed on $P_d/\langle d\rangle$ it
fixes the plane containing the vector of $x$ and acts
without fixed points on the complementary plane.
These are perpendicular nondegenerate planes by
the invariant pairing, so the latter plane is the
module on the indicated quotient.

We show $O_{5'}(R)=1$. The group $J=O_{5'}(R)$ is
inverted by $t$ by the given fixed group. Thus $t$
acts as an automorphism central on $J$. Since $d$
is inverted by $t$, its action on $J$ equals its
inverse and is trivial. By (6), $J$ then has order
at most three. The group $K$ would centralize it
and $C_R(K)=K\times D$ by (4), proving the assertion.

Consequently $F=O_5(R)$ is the Fitting subgroup of
the solvable group $R$, with $C_R(F)\le F$ by
[I.2](../../OddOrder/02-solvable.tex). This use of
solvability is justified by the odd-order theorem
of [I.11](../../OddOrder/11-conclusion.tex).
The group $F$ contains $x$. By (6)–(7), either
$F\cap S$ lies in $Z(S)$ or $S\le F$. In fact its
image in $S/Z(S)$ is invariant under the irreducible
action just described. A full image contains $S'$
by taking commutators, and together with $x$ this
gives the entire group.

Suppose $F\cap S\le Z(S)$. Then $C_F(t)=\langle x\rangle$
since $K\cap Z(S)=\langle x\rangle$. Thus $t$ inverts
$F/\langle x\rangle$. As in the proof for $J$ the
element $d$ acts trivially on this quotient. Its
commutator on $F$ is therefore a homomorphism into
$\langle x\rangle$, giving
$$
             |F|\le 5 |C_F(d)|=5 |F\cap S|\le125 .
$$
If $|F|\le25$, the injection of $R/F$ into
$\operatorname{Out}(F)$ is impossible since the
image of $S$ there has order at least $25$ and
the $5$-part of the automorphism group is at most
five. For order $125$ we must have $d\in F$ and
$F$ nonabelian, as $C_F(d)$ has order at most
$25$. A nonabelian group of order $125$ has center
of order five and elementary abelian quotient of
order $25$. Its outer automorphism group has
$5$-part at most five as well. Indeed automorphisms
acting trivially on the quotient fix the center
by commutators and give at most $25$ central
displacement homomorphisms, all supplied by inner
automorphisms. This again contradicts the image of $S$.

Now $S\le F$. If the containment were strict its
normalizer in $F$ would grow, yet every such
normalizer centralizes $S'=\langle d\rangle$ by
odd order and so lies in $S$ by (6). Thus $F=S$.
Now $R$ centralizes $S'$ by the same argument and
equals $C_R(d)$. This proves the second order and
structure in (1). The quotient $R/S$ has order
three, inverted by $t$ since $C_R(t)=K\le S$,
giving the indicated symmetric quotient.

## 9. Sylow order and coverage

Take $R_f=P_f\langle b\rangle$. Its center is
$\langle f\rangle$ by the nontrivial action of $b$
on $W$ and the extraspecial structure. Its normalizer
therefore preserves this line, whose normalizer has
$5$-part $5^6$ by (3). Since $|R_f|=5^6$ the
normalizer condition makes it Sylow in $G$.

We finish the coverage on $P_f$. For a single
three-cycle $r$ from §7, $C_{P_f}(r)$ is extraspecial
of order $125$ because its fixed plane is
nondegenerate. In $M=C_G(r)/\langle r\rangle$ it
is the Sylow five-group of (2). On this extraspecial
group the normalizer of its center induces a group
of order $24$ on the quotient plane. Indeed its
centralizer of $f$ acts by a six-group as in (2),
and the line normalizer realizes all four
automorphisms of $\langle f\rangle$. This action on the plane is faithful
modulo the Sylow group, since an element acting
trivially fixes the center by the form, and the
centralizer quotient acts faithfully there.
It acts freely off zero. In fact a lift in $H_0$
of the powering by two has fourth power the central
involution, so the Sylow two-groups are cyclic of
order eight. All involutions are conjugate and
act by minus one. No order-three element fixes
a nonzero vector either, by the five-group order
in the centralizer of a mixed pair in §2. Consequently
all $24$ nonzero vectors are conjugate, and central
translations by the Sylow subgroup give all the
noncentral elements in one class. This fusion lifts
to $C_G(r)$ because there is a unique five-element
in each central fiber. Since the single three-cycle
subgroups of $L$ are conjugate, all lifts of vectors
on the $20$ planes of §7 are conjugate in $G$.
One such lift is conjugate to $x$ by the calculation
at $d$ there. This gives all remaining noncentral
elements of $P_f$ the double type.

For the coset $P_f b$ use the additive symplectic
coordinates of [DoubleEight §6](DoubleEight.md)
with prime five, normalized by the unique inverted
lifts at $t$. The action of $b$ is linear with no
central correction since it commutes with $t$.
Write $B$ for this action by conjugation on the
left and $J=B-1$. Then $J^4=0$, $J^3\ne0$.
If $g=(v,s)b$, its fifth power has zero vector
component since $1+B+\cdots+B^4=J^4$, and its
central coordinate is
$$
         \frac12\sum_{k=1}^4 (5-k)[v,B^k v]
                    =\frac12[v,J^3v].                         \tag{8}
$$
Indeed $-\sum k X^k=-X(1+X+\cdots+X^4)'=X(X-1)^3$
in characteristic five, and $B J^3=J^3$.
Since $\operatorname{im}J^3=\ker J$ is a line
and its perpendicular is $\operatorname{im}J$,
this coordinate vanishes exactly on $\operatorname{im}J$.
These elements of the coset are conjugate by $P_f$
to $b$ times a power of $f$. They therefore give
only singles and doubles. The three other choices of
nonidentity quotient generator have the same calculation.
This proves coverage at order five and the exponent bound.

Finally $2.A_6$ has $144$ elements of order five.
For each such quotient value the coset in $C_G(f)$
has $5^5-5^4=2500$ elements of order $25$ by (8).
Thus there are $360000$ in $C_G(f)$, each with
nontrivial fifth power in $\langle f\rangle$.
All four such powers occur equally often by the
realized automorphisms of the line. For $g$ with
$g^5=f$, its centralizer lies in $C_G(f)$. We have
$C_{P_f}(g)=\langle f\rangle$ since a fixed vector
must be in $\ker J$ and pair trivially with $v$,
which is off $\operatorname{im}J$. Its centralizer
image in $2.A_6$ lies in the order-ten centralizer
of the image of $g$, and cannot contain $t$, which
negates the nonzero class of $v$ modulo
$\operatorname{im}J$. Hence $|C_G(g)|=25$ and
the orbit in $C_G(f)$ has length $2250000/25=90000$.
This exhausts the roots and proves (1).

All checks here are on the specified subgroups and
actions of dimensions at most six. The only arithmetic
hypothesis additional to D11 is (A). In particular the
nonabelian kernel in the smaller group was obtained
at the point of use, without using a characterization
or presentation of that group.
