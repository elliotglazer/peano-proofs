# Simultaneous markings in the two order-27 cases

Work at the [pinned source](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/PartTwo).
File references below are in `Sec21` unless prefixed otherwise. This supplements
the chain and model propositions in §11 and [T23 §§3, 6](../T23.md)
at 22.9 and 23.1–3.

Assume the marked `Sec21Pair` and $|A|=27$. Retain the local conclusions
21.30, 21.31(1), 22.2, 22.8 and the inputs of `Item229Lines` 119–138.
Put $D=d^*(A)$, $I=\langle K(\phi):\phi\in D\rangle$,
$N=N_G(I)$, $W_X=N_X(A)/C_X(A)$ acting on $A$. The two surviving
possibilities for $I$ have the same Sylow 3-group and the same first
$\mathrm{SL}_3(4)$ edge. We show explicitly how to place **all**
$K(\phi)$, the original $A$ with its chosen coordinates, and the
components used for each of its lines in one model.

## Recovering the nodes and the correct join

In `Notation` 106–127, $K_0(\phi)$ is the specified residual of the
layer of $C_G(C_A(\phi))$. The exceptional choice is canonical.
For $K_0\simeq\mathrm{PSU}_3(4)=\mathrm{SU}_3(4)$, the order $62400$
has 3-part three. The action of $A$ on $K_0$ gives $3\mid |C_{K_0}(A)|$
by counting orbits. An element $t$ of order three in this centralizer
belongs to $A$ by maximality, so $A\cap K_0=\langle t\rangle$
(`Item22KDef` 36–81).

Here is a direct proof of uniqueness for `HeringSec23Assembly` 947–955.
Over $\mathbf F_{16}$ the involution fixes $\mu_3$. The two nontrivial
eigenvalues of $t$ pair only with one another, so each occurs once and
its fixed line $L$ is nonsingular. The pointwise stabilizer of $L$ is
$\mathrm{SU}_2(4)\simeq A_5$ and contains $t$. In any $A_5$ containing
$t=(123)$ take $s=(12)(45)$ and $x=(14)(25)$. Then $s$ inverts $t$
and fixes $L$ pointwise, and $x$ commutes with $s$. Each involution
$y$ has $y-1$ self-adjoint of square zero and rank one. Its image is
a singular line and its kernel the perpendicular plane. As $x$ fixes
$\mathrm{im}(s-1)$ pointwise, the two image lines are perpendicular,
hence equal by Witt index one. Thus $x$ also fixes $L$ pointwise.
Since $tx$ has order five, $\langle t,x\rangle$ has order divisible
by 30 and equals $A_5$ by simplicity. This proves uniqueness and
therefore compatibility with conjugation by $N_G(A)$.

For each $\phi$ put $D_\phi=(\phi-1)A$ in additive notation.
`Item22DStar` 90–162, 256–269 and `Item229Gen` 23–62 give
$D_\phi\le K(\phi)$, a representative of $\phi$ in $K(\phi)$,
and $C_A(K(\phi))=C_A(\phi)$. In the coordinates of `Item229Pre`
29–67, $W_G$ acts by signed monomial matrices and $D$ consists of the six signed swaps
or these together with the three coordinate negations. Take
$p_{01},p_{12}$ followed respectively by $m_{01}$ or $d_2$, where
$p$ swaps two coordinates, $m$ swaps and negates both, and $d$
negates one (`../KFacts/KP14Monomial` 148–154). The displacements
$e_0-e_1,e_1-e_2$ and $e_0+e_1$ or $e_2$ span $A$. Every member
of $D$ is conjugate to a chosen one under the group they generate
(`Item229Diagram` 94–197). Lifting a conjugating word inside the
three nodes and using uniqueness proves that their join is exactly
$I$. The fixed hyperplanes give the split and the indices $3,9$
of `Item229Pre` 398–431.

Commuting endpoint reflections require an extra test. For $p_{01},d_2$
the two are nonconjugate in the signed monomial group, so 22.8
gives commutation of the nodes (`Item229Pre` 271–282).
For $p_{01},m_{01}$ the remaining candidate for the endpoint join
$Y$ is $\mathrm{SU}_4(2^b)$ with $b>0$ even. Here $e_2$ centralizes
$Y$ and $F=A\cap Y=\langle e_0,e_1\rangle$. Indeed the displacements
give containment and the center of $Y$ is trivial. There is an
$F$-invariant four-group $V$ in $Y$ with $C_F(V)=\langle e_0\rangle$.
To see this, simultaneously diagonalize $F$ in two hyperbolic pairs.
Characters are paired with their inverses and faithfulness requires
two independent pairs. Write their exponents $u,v$. For kernels of
$u,v$ use a shear of one pair with parameter in $\mathbf F_4$.
For $u+v$ use the shear fixing the first isotropic half and adding
$\left(\begin{smallmatrix}0&t\\t&0\end{smallmatrix}\right)$
from the second half to it, $t\in\mathbf F_4$. The matrix is Hermitian
in characteristic two. Exchanging the second hyperbolic pair's two
vectors gives $u-v$. These are all four kernels. Now $C_A(V)$
is $\langle e_0,e_2\rangle$, contradicting the required vector with
all three entries nonzero (`U4FourGroupLines` 236–249, 545–579,
`Item229Lines` 24–117). Thus the nodes commute in this case too.

The first edge in `Item228Closed` 21–165 is actually special linear
(`Item22Statements` 16). The next product has order three for the
six swaps and four for the nine reflections. The order-three case
gives a second special linear edge over the same field, by strict
increase of $u(u^2-1)$ for the middle node. In the order-four case
`Item229` 19–98 gives a symplectic edge or the two unitary orientations.
For $p_{12},d_2$, the displacement $e_2-e_1$ is moved by $d_2$
and $e_2$ by $p_{12}$. This verifies both directed noncentrality
tests on the actual intersections in `Item228Closed` 140–158.
Use the first four rows of the chain proposition on $I$. Here the
simply connected groups mapping onto the join already have trivial
center for $q=2^m$, $m>0$ even, including $(6,q+1)=1$ in the
unitary case. Retain the supplied anisotropic plane in minus type.

For clarity, the local-rank exclusions of `../KFacts/KS21LocalRank229`
18–71 are internal to these groups. For $m\ge4$ one of the coprime
odd factors $2^{m/2}\pm1$ of $q-1$ has a prime divisor $p>3$.
Use the rank-three split torus in the linear, symplectic and minus
orthogonal cases. At $q=4$ in minus type fix one hyperbolic plane
and rotate three orthogonal anisotropic planes independently at five.
These rotations belong to the derived group by inversion and odd order.
In degree-six unitary type choose $p\mid q+1$, necessarily $p>3$.
In an orthonormal basis the determinant-one norm-one diagonal group
with first two entries equal has $p$-rank four and fixes the isotropic
line spanned by the sum of the first two basis vectors. In each case
a line stabilizer has a nontrivial normal unipotent 2-subgroup $T$,
so $N_I(T)\le N_G(T)$ contradicts the ambient local bound.
This leaves $\mathrm{SL}_4(4)$ and $\mathrm{Sp}_6(4)$ respectively.

## One identification for every mark

Choose a generator of $\mathbf F_4^\times$ and write diagonal entries
by exponents in $\mathbf F_3$. In the linear group simultaneous
diagonalization puts $A$ onto the full determinant-one diagonal group
by its order. In the symplectic group the three independent inverse
pairs of weights required by faithfulness fill dimension six, giving
a symplectic eigenbasis and the full diagonal torus. In both cases
the six or four weights are distinct, so the centralizer is $A$.
Its normalizer acts by all permutations of the four linear coordinates
or all signed permutations of the three hyperbolic pairs, respectively.
Permutation signs in the field are trivial. In linear type identify
the determinant hyperplane with the source three-space by
$$
 (x,y,z)\longmapsto (x+y+z,\ x-y-z,\ -x+y-z,\ -x-y+z).
$$
The columns are orthonormal modulo three. The ordered triple of
reflections acts by $(23),(34),(14)$ on the four displayed entries
numbered from one. The four rows are permuted
by all even sign changes and all permutations of $x,y,z$, giving
the full $S_4$. In symplectic type use exponents $(x,y,z,-x,-y,-z)$.

In these respective coordinates $W_I$ equals $\langle D\rangle$
by containment and order (`Item231Card` 23–58). An arbitrary
torus identification and the one prescribed above therefore differ
on $A$ by a linear map normalizing the applicable signed group.
Its largest normal 2-subgroup is the diagonal signs in that group,
since the quotient is $S_3$. Even the even-sign subgroup has three
distinct common eigenlines. The map must be monomial. Every such
map is realized by the symplectic normalizer, and in the linear
case by the permutation group together with the field involution
acting as $-1$. Postcompose to obtain the exact original coordinates.
This uses a model automorphism, with no claim that this automorphism
extends to $G$.

For each $\phi$, the derived group of $C_I(C_A(\phi))$ in these
coordinates is a **single** $\mathrm{SL}_2(4)$. A linear transposition
gives one repeated weight and two singletons. A symplectic signed
swap gives a repeated pair of dual weights and another inverse pair,
hence a $\mathrm{GL}_2(4)$ block with its dual. A coordinate negation
gives a fixed hyperbolic plane and two remaining inverse pairs.
In every case $K(\phi)$ is perfect in this centralizer and has order
60 by node fusion. Thus it is precisely that derived group. All
nodes have been recovered with the same map, even if one started
only with an abstract isomorphism of $I$.

## The marked line and Sylow tests

Put $Y_B=E(C_I(B))$ for a line $B\le A$. Under either action the
orbits are classified by support size $s$ in the original three
coordinates. In linear type an overall minus on a representative
does not change its line. The rows below follow by grouping equal
weights, using dual pairs in symplectic type. All entries are over
$\mathbf F_4$.

| $s$ | Number of lines | $Y_B$ in linear type | $Y_B$ in symplectic type |
|---|---|---|---|
| 1 | 3 | $\mathrm{SL}_2\times\mathrm{SL}_2$ | $\mathrm{Sp}_4$ |
| 2 | 6 | $\mathrm{SL}_2$ | $\mathrm{SL}_2\times\mathrm{Sp}_2$ |
| 3 | 4 | $\mathrm{SL}_3$ | $\mathrm{SL}_3$ |

For $s=1,2,3$ the linear multiplicities, in increasing order
including zero multiplicities, are $(0,2,2),(1,1,2),(0,1,3)$.
The symplectic fixed space has dimension $6-2s$ and the other
two eigenspaces have dimension $s$ each.
The factors are normal quasisimple blocks with abelian quotient.
Each component contains one of the recovered nodes. In linear type
swap two positions of the corresponding repeated weight. For a
symplectic factor negate one zero coordinate, and for a linear
factor on dual spaces use a signed swap of equal or opposite nonzero
coordinates. The preceding centralizer calculation puts **every**
perfect subgroup of $I$ centralizing that fixed plane inside the
selected component. This also gives the full quantifier in
`Item233OneProofStatements` 33–44. A conjugation-stable generating
set of reflections contains all swaps in linear type. In symplectic
type it must contain both classes, since swaps generate only the
even-sign subgroup and negations only the diagonal subgroup.
See `Item233OneProofRoots` 19–31, `Item233RootsL44` 1215–1251.

For $s<3$, $A$ acts on $Y_B$ by inner automorphisms, since a
two-dimensional general linear block can be scaled to determinant
one by bijectivity of squaring. At $s=3$ keep $\mathrm{SL}_3(4)$
itself with its diagonal automorphisms. The diagonal subgroup modulo
inner automorphisms has order three and the residual field and graph
quotient is a 2-group, as used in `Item233InnerDiagonal` 193–250.
The following witnesses work for both models in `Item233Pieces` 45–55.
At $s=1$ we have $A\le Y_B B$. At $s=2$ take $B=\langle e_0\pm e_1\rangle$.
Then $Y_B$ contains $\langle e_0\mp e_1\rangle$, so $Y_B B$
contains $\langle e_0\rangle$. At $s=3$ take $B=\langle(1,1,1)\rangle$.
Then $Y_B$ contains $\langle e_0-e_1\rangle$. Thus in at most two
steps $B\mapsto B'\le Y_B B$ one reaches a line of support one.
Repeat a line to pad the chain. Pull the whole chain back by the
same coordinate change. Compare `Item233TablesL44` 695–714,
`Item233TablesSp64` 811–826 and `Item233Skeleton` 140–162.
This computation concerns $C_I(B)$. The separate ambient component
input at `Item233Skeleton` 149 is still required.

Both group orders have 3-part $3^4$. A coordinate cycle on $x,y,z$
therefore gives $P=A\rtimes C_3\simeq C_3\wr C_3$ Sylow. Any
element outside $A$ in $P$ fixes just a line on $A$, so elementary
abelian subgroups outside $A$ have rank at most two. In particular
$A=J_e(P)$, and by Sylow conjugacy this holds for **every** Sylow
of $I$ containing $A$. Every elementary abelian 3-subgroup of $I$
can be conjugated into this $A$ by the same eigenbasis argument,
allowing a nondegenerate trivial weight space in symplectic type and
correcting determinant by rescaling one eigenvector in linear type.

Finally $C_N(I)$ has order prime to three by maximality of $A$
and $Z(I)=1$. The outer groups here are 2-groups
(`../KFacts/KS21AutThreeL44` 71–73, `../KFacts/KS21AutThreeSp64`
78–93). Hence $P$ is Sylow in $N$. Since $N_G(P)\le N_G(A)\le N$
by characteristicity and node equivariance, the normalizer condition
in a larger 3-group shows that $P$ is Sylow in $G$. This verifies
the markings of `Item232Of` 19–38 and `Item233` 93–127. Only if
$I=G$ is the ambient catalogue conclusion drawn from this model,
with tag-2 tuple $(0,3,2,2)$ or $(2,3,2,2)$, respectively
(`Item231` 39–56, 66–105 and [T24 §1](../T24.md)).

All placements after recognition are choices among finite maps.
For $n=|G|$, subgroup masks have $n$ bits, identifications between
equal-order tables of size at most $n$ use at most $n^n$ trials,
and coordinate adjustments use at most $3^9$ matrices. In particular
no compatibility of independently chosen isomorphisms is presumed.
