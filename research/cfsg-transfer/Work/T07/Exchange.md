# Small signs without a simultaneous negative character

This note proves the generation step in [the normalizer argument](Normalizer.md).
It also treats an obstruction for a symplectic space obtained by restriction
of scalars. A pair of disjoint plane signs can have a product with twice
the permitted support. The generating involutions below all have just one
plane of negative support on the source.

## E1. Generation in odd groups

Suppose a 2-group $B$ acts on an odd group $U$. Let $\mathcal I$ be a
set of involutions generating $B$, with a relation of odd length in
those generators. Then
$$
                     U=\langle C_U(i): i\in\mathcal I\rangle.
                     \tag{1}
$$
This also applies when the action has a kernel. For an elementary
abelian $U$, its underlying field has odd characteristic. A linear
functional vanishing on all $C_U(i)$ is negated by every generator,
by applying it to $u+u^i$. The odd relation forces it to be zero.
For arbitrary $U$ take a minimal nontrivial $B$-invariant normal
subgroup of $U$. It is elementary abelian by odd-order solvability.
Its fixed groups are included, and fixed elements in the quotient
lift by parity on each invariant fiber. Induction proves (1).

## E2. A relation in the actual cover

Take $R$ the projective simple quotient in one of the following
odd-parameter families, with parameter $q=p^f$. A block comes with a
specified complement, perpendicular and nonsingular for a form.

| Family | Dimension $h$ | Basic block dimension $a$ |
| --- | ---: | ---: |
| linear, unitary | $\ge7$ | 2 |
| symplectic | $\ge8$ | 2 |
| quadratic | $\ge13$ | 4 |

Use a split basic block in the quadratic case. A basic sign is $-I$
on the block and $I$ on its complement. In an arbitrary perfect
central cover $D$ of $R$, take the lift given by the commutator of
lifts of quaternion generators on that block. The quaternion is
the one of [MarkedClassical §1](../../HighRank/lifting/MarkedClassical.md)
on a plane, or acting on the left in the determinant four-space.
The central sign prescription works also at $q=3$ because no
perfectness of the plane group is required. Indeed if $\tilde x,\tilde y$
lift the quaternion pair, their squares and commutator agree modulo
the center. Thus their commutator commutes with both and squares to
$[\tilde x^2,\tilde y]=1$. Central changes to the lifts do not change
the commutator.

Choose two disjoint isometric basic blocks, allowing ordinary bases
in linear type, and identify them. The exchange $s_0$ of the two
blocks is a basic sign on the negative graph $(v,-v)$. Its complement
is the positive graph with the remaining coordinates. The two graphs
are nonsingular in formed type, since their forms are the original
one scaled by two. In particular split four-spaces stay split.
The sign belongs to the required special or derived group by its
quaternion description. Take its prescribed involution lift $s$
in $D$.

Let $x,y$ lift a quaternion pair supported on the first block.
Use $u^s=s^{-1}us$ and $[x,y]=x^{-1}y^{-1}xy$. We have
$[x^s,y]=1$ **exactly**. In fact the rank-one groups on separate
blocks commute modulo the central kernel. The cross-commutator
pairing of their preimages descends to a homomorphism in each
variable with values in that kernel. Each plane group is generated
by odd-order elementary additions, whereas the element in the
other variable has 2-power image. The pairing vanishes on this
element. The argument works even when $D$ has an odd central
subgroup.

Put $\delta(u)=s^u s=u^{-1}u^s$. Then
$$
   (s^x s)(s^y s)(s^{xy}s)^{-1}
       =\delta(x)\delta(y)\delta(xy)^{-1}
       =x^{-1}x^s y^{-1}(x^s)^{-1}xy
       =[x,y]=z .                                             \tag{2}
$$
In particular $\mathcal I=\{s,s^x,s^y,s^{xy},z\}$ consists entirely
of prescribed involution lifts of basic signs and has a relation of
length seven. The subgroup $B$ they generate is a 2-group. Its
projection lies in the product of the two quaternion eights extended
by their exchange. In a central extension of any 2-group a Sylow
2-subgroup maps onto the quotient, and the whole extension is the
product of this Sylow subgroup and the central kernel. Hence the
Sylow subgroup is unique and contains all the displayed involutions.

For any further extension by an odd kernel lift $B$ as a whole by
Sylow conjugacy in its preimage. This preserves (2). In particular
no splitting of a central extension of the entire classical group,
and no choice of signs up to an undetermined central factor in (2),
is being assumed.

## E3. Generation on a simple coordinate

Suppose $J$ is an indexed simple classical or ordinary exceptional
group in odd characteristic $p$. In classical type we only need the
result in dimensions where the elementary generating sets of
[B5, Generators §§2–5](../../B5/Generators.md) and
[B5, Orthogonal §1](../../B5/Orthogonal.md) apply, in particular
in dimension at least four for linear, unitary and symplectic groups,
and at least seven for quadratic groups. Let $B$ be any 2-group acting by inner
automorphisms of $J$, generated by involutions $\mathcal I$ with
an odd-length relation. Suppose it normalizes a nontrivial
$p$-subgroup $P$ of $J$. Then
$$
    J=\langle\,u\in C_J(i): i\in\mathcal I,\ |u|
                          \text{ a power of }p\,\rangle .      \tag{3}
$$

In classical type pass to the natural matrix group covering $J$.
Its scalar kernel has order prime to $p$. The preimage of $P$
therefore has a unique Sylow $p$-subgroup $\tilde P$, as in E2.
The inner 2-group image can likewise be represented by a 2-subgroup
of the preimage normalizing $\tilde P$. We only need invariant
subspaces for this latter choice. On the natural module the fixed
space $F$ of $\tilde P$ is nonzero by orbit counting and proper by
faithfulness. For a linear space take $A=F$. For a formed space the
radical $A$ of $F$ is nonzero, since otherwise the nonzero invariant
orthogonal complement would contain another fixed vector. This
radical is totally singular, using odd characteristic for quadratic
forms. Thus $A$ is preserved by the operator group.

Choose a complementary space $A'$ in the linear case, or a totally
singular dual to $A$ in the formed cases. The choice can be made
invariant. For linear spaces the possible complements form a list of
$p$-power size, by graphs of linear maps. In a formed space start with
one dual and a Witt decomposition $A\oplus W\oplus A'_0$. Every other
dual is a graph $(D u,C u,u)$ on $A'_0$. Here $C$ is arbitrary and
the equation on $D$ prescribes its symmetric or alternating part,
or its Hermitian part, according to the form. More explicitly write
the two cross-pairings in the chosen bases as $I$ and $\epsilon I$,
with $\epsilon=-1$ for the alternating form and $1$ otherwise.
Writing $*$ for transpose or conjugate transpose and $Q_W$ for the
Gram matrix on $W$, the equation is
$$
                  D^*+\epsilon D=-C^*Q_W C .
$$
It has the solution $D=-\epsilon C^*Q_W C/2$ and a homogeneous
additive kernel. Thus the number of choices is odd. Invariance
follows by parity. Use the perpendicular complement of $A+A'$
as the middle summand for the chosen pair.

Let $U_+,U_-$ be the images of the block upper and lower unitriangular
subgroups in the corresponding natural special or derived group. They
are $B$-invariant $p$-groups. The block diagonal subgroup normalizes
both. Together the three groups generate $J$. For linear spaces
every elementary addition belongs to one of them. For a form take
the first hyperbolic pairs on $A,A'$ and further pairs and the
anisotropic part in the middle space. Give their first $A$ vectors
grade $1$, their partners grade $-1$, and all remaining vectors
grade zero. The elementary short operations on signed indices in
the cited generating sets have two entries of the same grade
difference. Long operations have one. In a unitary three-coordinate
operation $U_i$ or a quadratic operation $T_i$ with parameter in
the anisotropic part, the possible differences are the grade of
$i$ and twice that grade. Thus every generator is upper, lower or
block diagonal, as asserted. At least one unitriangular operation
is nontrivial, using a vector of $A$ and another hyperbolic pair
if necessary. Hence $\langle U_+,U_-\rangle$ is a nontrivial
normal subgroup of $J$. Apply simplicity and (1) to obtain (3).

For the ordinary exceptional rows use
[SingleHosts §4](../../HighRank/outer/SingleHosts.md) with only
inner operators. We detail why this passage permits $B$ of arbitrary
2-power order. Place a conjugate of $P$ inside the positive unipotent
group. In the fixed rational chamber minimize the squared norm of a
dominant vector $\lambda$ taking values at least one on the positive
support of that conjugate, allowing all inner conjugates in the
positive group. The active-equalities argument there supplies the
rational bound and existence. Every normalizing element $b n_w b'$
of the Bruhat decomposition preserves the resulting parabolic.
Indeed the support of $b'P(b')^{-1}$ still has values at least one
on $\lambda$ by triangular collection. Its $w$-transport is positive,
since $n_w$ carries the subgroup into $b^{-1}P b$ and the inversion
coordinates vanish by the cell decomposition. The transported support
also has values at least one on $\lambda$. Averaging $\lambda$ and
$w^{-1}\lambda$ gives an admissible vector on that intermediate
conjugate. Moving it by a rational Weyl representative to the dominant
chamber keeps every supported root positive by the same strict
pairings. Minimality forces $w\lambda=\lambda$ by strict convexity.
The zero-node descent of [ToralGeneration §4](../../HighRank/outer/ToralGeneration.md)
places each such representative in the Levi subgroup.

It follows that the group of operators preserves the fixed positive
unipotent group $U_+$ on roots of strictly positive pairing and
permutes the conjugates of the opposite $U_-$ under $U_+$. Their
number is odd, so one opposite is invariant under the whole
2-group. The two groups generate by ToralGeneration §4, since
the Levi normalizes them and together with them supplies all the
fixed cells. Conjugating the opposite by $U_+$ does not change
the generated group. The only former use of generation by three
fixed subgroups of a four is now replaced by (1). This proves (3)
in these rows as well.

If $L$ is a perfect central 2-cover of $J$, the $p$-elements of
(3) lift uniquely to $p$-elements and remain fixed by the respective
operators for any compatible action. Their lifts generate $L$ by
perfectness. This observation concerns central 2-kernels only.

## E4. Finite interpretation

The induction in E1 descends the order of the odd group. In E2
all choices are in the supplied coordinates and the actual covers,
and the relation has seven letters. The subspace choices in E3
are bounded by lists of vectors and matrices over the supplied
finite fields. For the exceptional calculation the real notation
for norms can be replaced by comparison of rational squares using
the bounds of [Radical §1](../../HighRank/outer/Radical.md) and
[SingleHosts §4](../../HighRank/outer/SingleHosts.md) on at most
eight coordinates and the fixed absolute root lists. A $p$-element
of an actual table can be found by testing orders bounded by that
table size. These are the finite operations of
[I.1](../../OddOrder/01-arithmetic.tex).
