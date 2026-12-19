# The quotient of order 108

Let $E$ be the extraspecial group of order $27$ and exponent three. Thus $Z=E'=Z(E)$ has order three and $E/Z$ is a plane over $\mathbf F_3$. Let $B=\langle t\rangle$ have order four and act on $E$ irreducibly on this plane. In particular $t^2$ induces $-1$ on the plane, $t$ has determinant one there, and $B$ fixes $Z$ by the commutator pairing.

**Theorem.** Let $G$ be a finite nonabelian simple group and $H$ strongly 3-embedded. Suppose $P$ is a Sylow 3-subgroup of $H$ with
$$
                      r_3(P)\ge3,\qquad |P:\Phi(P)|=9 .
$$
Then there is no epimorphism
$$
                              H\longrightarrow E\rtimes B .          \tag{1}
$$

We give an ordinary character proof. The rank-three hypothesis concerns subgroups and the two-generator hypothesis concerns a quotient. Both are used. Neither a condition on 2-locals nor a catalogue of simple sections is assumed. The three independent steps are a short integral Gram calculation, a signed degree equation from products of involutions, and a lower bound on the degree of a faithful row.

## 1. The small rows and their inductions

Suppose (1) holds, and put $D=E\rtimes B$. The image of $P$ is $E$. In particular the natural map from $P/\Phi(P)$ to $E/Z$ is an isomorphism. Some $t_0\in N_H(P)$ maps to $t$. Indeed use Sylow conjugacy inside the preimage of $E$ to lift a generator modulo $E$, and multiply by a member of $P$ to adjust the image. Thus $t_0$ acts irreducibly on $P/\Phi(P)$.

We use the ordinary character list, induction with trivial intersections, cyclotomic substitutions and restriction to a normal subgroup in [Volume I, Chapter 3](../../OddOrder/03-characters.tex). Write $\beta_j$, for $j=0,1,2,3$ modulo four, for the linear characters of $B$ indexed by a fixed primitive fourth root, also inflated to $D$. The nonprincipal linear characters of $E$ have two orbits of length four under $B$, since the eigenvalues of $t$ have order four. Write $\lambda_1,\lambda_2$ for the characters of degree four obtained by inducing from the respective orbits. They are irreducible and distinct by restriction and adjunction. Their restrictions to $B$ are regular.

There are two other irreducible characters of $E$, one for each nonprincipal character $h$ of $Z$. Each has degree three, restricts on $Z$ to $3h$ and vanishes off $Z$. For example induce an extension of $h$ to an abelian subgroup of order nine through $Z$. The three conjugate extensions are distinct by the commutator pairing and exhaust the extensions. The induced row has the asserted values and norm one. The degrees account for all rows by the regular-character sum. Each nonlinear row is invariant under $t$. It extends to $D$ by taking an intertwining matrix and scaling its fourth power to identity, since that power is scalar by irreducibility.

There is a unique such extension having restriction to $B$ the regular character minus $\beta_0$. In fact the endomorphism module of any extension restricts to the regular action of $E/Z$ by the squared character values. Every nonidentity power of $t$ therefore permutes the eight nontrivial weight lines without fixed line and fixes the scalar line pointwise. Its trace on the endomorphism module is one. Thus the restriction of the degree-three extension to $B$ has squared norm $(9+3)/4=3$. Its three weights are distinct. Twisting by the four linear characters gives the four choices of missing weight, and these are all extensions by the scalar ambiguity of the intertwiner. Denote by $\theta_{h,j}$ the one missing $\beta_j$.

Take the ten virtual characters
$$
        f_i=\lambda_i-\sum_k\beta_k,\qquad
        g_{h,j}=\theta_{h,j}-\sum_{k\ne j}\beta_k .
$$
They vanish on $B$, hence on every element of $D$ of order prime to three by Sylow conjugacy. Inflate to $H$ and induce to $G$, writing $F_i,G_{h,j}$ for the results. The support in $H$ has trivial intersections with its translates from outside $H$, since all elements there have order divisible by three. Induction on these rows is an isometry and the induced values on the translates are just the original values. In particular all rows vanish on involutions and at the identity.

## 2. The integral Gram calculation

We prove that there are fourteen distinct signed irreducible characters of $G$, denoted
$$
               A_0=1,\quad A_1,A_2,A_3,\quad D_1,D_2,\quad
                    T_{h,j}\quad(h\ne1,\ 0\le j\le3),
$$
with signs included in the notation and with
$$
           F_i=D_i-\sum_k A_k,\qquad
           G_{h,j}=T_{h,j}-\sum_{k\ne j} A_k .                      \tag{2}
$$
Distinctness refers to the underlying irreducibles. We work with integer vectors in the orthonormal basis of ordinary rows.

The two $F_i$ have norms squared five, inner product four and principal coefficient $-1$. Their difference has norm squared two and degree zero. Since degrees are positive, its two unit coordinates have opposite signs and equal underlying degrees. The coefficient pairs of the two rows in these coordinates have the form $(r+1,r)$ and $(r,r+1)$, by their inner products with the difference. Their squared sum is at most four after removing the principal coordinate, so $r$ is zero or $-1$. In either case we have the first decomposition in (2), since the remaining three units of squared norm are on distinct common coordinates in addition to the principal coordinate. At this stage $A_1,A_2,A_3$ are unordered.

For a row $G_{h,j}$ its norm squared is four and its inner product with each $F_i$ is three. It has equal coefficients $c$ on $D_1,D_2$ in the signed coordinates. The sum of its coefficients on the four $-A_k$ is $3-2c$. Its principal coefficient is zero when $j=0$ and $-1$ otherwise. Thus $c=0$ or $1$, since the squared cost of the two $D$ coordinates and the four common coordinates is at least $2c^2+|3-2c|$. For $c=0$ the row consists of three distinct $-A_k$ and a signed unit outside these six coordinates. Indeed coefficients summing to three have squared sum three or at least five. For $c=1$ it consists of $D_1+D_2$, one $-A_k$ and a signed unit outside the six coordinates, since a sum one has squared sum one or at least three.

Two different rows $G_{h,j}$ have inner product three for equal $j$ and two otherwise. In particular for each fixed $j$ the two choices of $h$ have the same $c$, since unlike types have inner product at most two.

For $j\ne0$ a pair of type $c=1$ would have common part $D_1+D_2-A_0$ and two orthogonal outside units. No other nonzero index is then possible. A row of type $c=0$ at that index would have to share both outside units to reach inner product two with both rows of the pair. A row of type $c=1$ would have to be opposite to both units on its outside coordinate. These are impossible. Thus all six rows at nonzero indices have $c=0$. If a row with $j=0$ had $c=1$, all six would have to share its outside unit. But in that event any two of the six would share at least two common $-A_k$ and that unit, contradicting inner product two across distinct indices. This proves $c=0$ throughout.

For $j=0$ the omitted common coordinate is $-A_0$. For $j\ne0$ it is one of the other three. We show that for each fixed nonzero index the two rows omit the same coordinate. If they omitted different coordinates they would share their outside unit, by the inner product three. A row at either remaining nonzero index cannot omit just the first or just the second of those coordinates. Its required two inner products would agree on the outside coordinate and differ by one on the common coordinates. So all four remaining rows would omit the third coordinate. But the two at one such index must have orthogonal outside units, and a row at the other index must have an outside unit opposite to both. This is impossible. Each pair thus omits a single coordinate and has orthogonal outside units. Different pairs omit different coordinates, by that same last argument. This labels the $A_j$ uniquely. All outside units are on distinct coordinates by the required inner products. This proves (2).

The construction is unique in the given labels. In particular $D_i$ is the signed term of $F_i$ outside the common support, and $A_j$ is read from the omitted coordinate. Hence it respects all cyclotomic substitutions. The $D_i$ are rational because the linear orbits are closed under inversion. A substitution fixing the fourth roots preserves $j$ and can only permute the two $h$ labels, by the uniqueness of the degree-three extensions with the specified missing weight. It therefore fixes every $A_j$. Thus **all** $A_j$ are rational on 3-elements by independent substitutions on roots of coprime orders. Complex conjugation interchanges $A_1,A_3$, so they have the same signed degree and the same value on any involution.

## 3. Missing products and the degree equation

Put
$$
               a_j=A_j(1),\qquad d=\sum_j a_j=D_i(1).
$$
The equality follows by evaluation at the identity. Likewise $T_{h,j}(1)=d-a_j$. All these signed degrees are nonzero. We have $a_0=1$, $a_1=a_3=a$ and $a_2=b=d-1-2a$.

Fix any involution $y$ of $G$, which exists already in $H$ by (1). Write $v_j=A_j(y)$ and $u=\sum_j v_j=D_i(y)$. Again $T_{h,j}(y)=u-v_j$. We will use the pointwise identity on products of any two members of its class,
$$
                             3G_{h,j}=F_1+F_2 .                     \tag{3}
$$
Indeed if any term is nonzero, the product can be conjugated into $H$ with image of order divisible by three in $D$. Both factors are then in $H$, as they normalize the nontrivial cyclic 3-subgroup of their product. Their images are involutions, since otherwise the product has order at most two in $D$. Both project to $t^2$ modulo $E$, so their product is in $E$. It is nonidentity and cannot belong to $Z$, since both invert the product whereas $Z$ is central in $D$. On $E\setminus Z$ the degree-three characters vanish, so $g_{h,j}=-3$. The sum of the nonprincipal linear characters of $E/Z$ is $-1$ there, whence $f_1+f_2=-9$. This proves (3), since the induction preserves the values on each translate.

Average (3) over ordered pairs of elements of the class of $y$. For any signed row the average of its values on products is the square of its value at $y$ divided by its signed degree, by [Dihedral, (2)](Dihedral.md). We obtain
$$
      3\left(\frac{(u-v_j)^2}{d-a_j}+\frac{v_j^2}{a_j}
                                         -\frac{u^2}{d}\right)
                             =\sum_k\frac{v_k^2}{a_k}-\frac{u^2}{d}. \tag{4}
$$
Write $e_j=v_j-a_j u/d$. The left side is $3d e_j^2/(a_j(d-a_j))$. In particular $e_0=1-u/d\ne0$ by faithfulness of the nonprincipal row underlying $D_i$. With $x=e_1/e_0=e_3/e_0$ we have $e_2/e_0=-1-2x$. Comparing (4) for the three distinct indices with its instance at zero gives
$$
            x^2=\frac{a(d-a)}{d-1},\qquad
                (1+2x)^2=\frac{b(d-b)}{d-1}.
$$
Subtracting four times the first equality and using $b=d-1-2a$ gives
$$
                4x=\frac{-2a(d+2)}{d-1}.
$$
Squaring and cancelling $a\ne0$ yields $a(d+2)^2=4(d-a)(d-1)$. Since $d\ne0$ we have
$$
                     a(d+8)=4(d-1),\qquad
                       a=4-\frac{36}{d+8}.                          \tag{5}
$$
In particular $d=-8$ is impossible. The signs of the rows have not been assumed positive at any step.

## 4. A degree bound for faithful restrictions

We prove two elementary bounds. Suppose an ordinary representation of $G$ is faithful, with character rational on $P$. Its restriction to $P$ has degree at least twelve. If it contains at least four linear constituents of order three counted with multiplicity, its degree is at least sixteen.

Assume the smaller degree in either assertion. The group $P$ is nonabelian by (1), so some nonlinear irreducible of $P$ must occur. Any such degree is a power of three by the ordinary degree divisor theorem. The constituents occur with their duals, since the restriction is rational, and a nonprincipal irreducible of a 3-group is never equal to its dual. Indeed its nontrivial image has a central element of order three, acting by a nonidentity scalar. Thus the nonlinear part has degree exactly six, consisting of a pair of dual three-dimensional irreducibles, each occurring once. The remaining linear characters all have order dividing three. A character of order at least nine would require at least six linear constituents by the cyclotomic substitutions, in addition to the four prescribed ones in the second assertion.

Let $J$ be the image of $P$ in either three-dimensional irreducible. The two kernels are identical by duality and are invariant under $t_0$ since $t_0$ permutes the two constituents. We may use a 2-element for $t_0$, by taking an odd power killing its odd part and chosen congruent to one modulo four. The Frattini quotient of $J$ is the same plane as that of $P$ because it is a noncyclic quotient and $P$ has two generators. Thus $t_0$ is irreducible on it.

We include the small monomial argument for $J$. It acts faithfully and irreducibly in dimension three as a nonabelian 3-group. Choose a noncentral element central modulo $Z(J)$ using the nontrivial centre of $J/Z(J)$. It generates with $Z(J)$ a normal nonscalar abelian subgroup. Its simultaneous eigenspaces are permuted transitively by $J$, by irreducibility, and there is more than one since that subgroup is nonscalar. There must be three lines and the permutation group is cyclic of order three. The kernel is diagonal, hence an abelian maximal subgroup of $J$.

This maximal subgroup has a distinct $t_0$-conjugate since its image in the Frattini quotient is a line. The intersection of the two abelian maximal subgroups is central, since together they generate $J$. It has index nine. Consequently it equals both $\Phi(J)$ and $Z(J)$, since $J/Z(J)$ cannot be cyclic. The commutator subgroup is central of exponent three by the class-two identity and centrality of all cubes. It is cyclic since it is generated by the commutator of a generating pair. Cubing is a homomorphism $J\to Z(J)$ by the class-two product law. The centre is cyclic as it acts by scalars. Thus $t_0^2$ centralizes it, since the 2-part of the automorphism group of a cyclic 3-group has order at most two. But $t_0^2$ inverts the Frattini quotient and hence $[J,t_0^2]=J$ by the Frattini test. Cubing is therefore trivial. We conclude
$$
                          |J|=27,\qquad Z(J)=J'.
$$

All remaining linear constituents of the given restriction kill $\Phi(P)$, and the common kernel of the nonlinear pair is contained in $\Phi(P)$ by the isomorphism on Frattini quotients. Thus the kernel of $P\to J$ is killed by **every** constituent, so it is trivial by faithfulness. But the nonabelian group $J$ of order $27$ cannot have elementary rank at least three. This proves the two bounds.

## 5. Finishing the contradiction

The row underlying $A_1$ is faithful by simplicity, and is rational on $P$ by §2. Thus $|a|\ge12$. The rows underlying $D_i$ are also faithful and rational there. On $P$ we have
$$
                         D_1-D_2=\lambda_1-\lambda_2
$$
with the right side inflated via $P\to E$, by trivial-intersection induction and (2). The two signed rows on the left have the same sign since their degrees equal $d$. Each underlying row therefore contains four distinct order-three linear constituents on $P$. For a positive common sign use the corresponding orbit on the right, and for a negative common sign interchange the two orbits. The second degree bound gives $|d|\ge16$. This contradicts (5) since $|d+8|\ge8$ and $4+36/8<12$. The theorem follows.

## 6. A direct application at 2-part four

Assume the hypotheses of [TwoPart](TwoPart.md) and suppose
$$
               H/O_{3'}(H)=P\rtimes\langle t\rangle,\quad
                          |t|=4,\quad |P:\Phi(P)|=9
$$
where the image of a Sylow 3-subgroup and the Sylow subgroup are identified. By [Dihedral, §3](Dihedral.md), $t$ has neither a fixed nor a sign quotient on $P/\Phi(P)$. Thus it acts irreducibly there with determinant one. We explain why the quotient in (1) is present without assuming $P$ has class two.

The group $P$ is nonabelian by its elementary rank. Pass first to $P/P_3$, where $P_3=[P',P](P')^3$. The commutator subgroup of this quotient is nontrivial by nilpotence and the elementary quotient of the nontrivial abelian group $P'/[P',P]$. It is central of exponent three, cyclic since $P$ is two-generated. The commutator pairing comes from the Frattini plane, so $t$ acts trivially on its image by the determinant. Cubing on $P/P_3$ is a homomorphism into its centre by the class-two law. The cube subgroup meets the commutator subgroup trivially. Indeed it is a quotient of the abelianization under cubing, and $t^2$ inverts the abelianization by the sign projections and the Frattini test. Thus it inverts every cube, whereas the commutator subgroup is fixed. On factoring out the cubes we obtain exactly the nonabelian group of exponent three and order $27$ with the given action of $t$. This gives (1), impossible by the theorem.

The calculation uses ordinary representations only over the finite extensions of the rationals used as splitting fields in Volume I. Matrix scaling for the order-four extension, diagonalization and restriction are the constructions of that volume. The signed row coefficients are integers and the comparisons of (4) and (5) use rational numbers. No computation with approximate character values or with a stored character table is required.

The point where the rank hypothesis matters is §4. The small monomial image itself has rank two. The point where the number of generators matters is the irreducible action on the whole Frattini plane of that image. The theorem does not yet exclude the corresponding four-generator case.
