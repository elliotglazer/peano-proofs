# An involution action cannot be doubly transitive in rank at least two

**Theorem.** If the conjugation action of a finite group $B$ on its involutions is doubly transitive, then $B$ contains no four-group.

This is the Hering obstruction needed for the normal-complement argument. We include a finite proof. The reduction through the stabilizer of a three-dimensional subspace is based on the Wagner and Hering arguments in [Peterfalvi, Chapter IV §§1–2](https://www.numdam.org/item/AST_1986__142-143__141_0.pdf#page=49). For the residual group with quotient $\mathrm{GL}_3(2)$ we give a different argument using the Fano flag module, the successive central layers of a 2-group and a cyclic matrix over a finite residue ring. This avoids a classification of Suzuki 2-groups and a general modular representation theorem. All vector spaces in the proof, except where specified, are over $\mathbf F_2$.

## 1. Reduction to a linear action with small odd fixed spaces

Suppose there is a counterexample and take one of smallest order. A pair of distinct commuting involutions exists, so all involutions commute by double transitivity. They and the identity form a normal elementary abelian subgroup $V$ of dimension $n\ge2$. Write $V^\#=V\setminus\{0\}$ in additive notation.

For every plane $X\le V$, meaning a subspace of dimension two, $C_B(X)$ is a 2-group. Indeed take a Sylow subgroup $P$ there at an odd prime. The normalizer $N_B(P)$ acts doubly transitively on $C_V(P)^\#$. This follows by transporting ordered pairs and adjusting by Sylow conjugacy in the pointwise pair stabilizer, all those stabilizers having the same order. Also $N_V(P)=C_V(P)$ because commutators lie in $V\cap P=1$. Thus the involutions of $N_B(P)$ are precisely $C_V(P)^\#$. On passage to $N_B(P)/P$, every involution lifts to an involution by taking an odd power of a representative, and distinct involutions above remain distinct since they lie in $V$. The quotient still contains the four-group $X$ and acts doubly transitively on its involutions. Minimality forces $P=1$, as claimed.

In particular $C=C_B(V)$ is a 2-group and every nonidentity odd-order element of $B$ has fixed space of dimension at most one in $V$. If $n=2$ the quotient $B/C$ is $\mathrm{GL}_2(2)$ by double transitivity. A Sylow 3-subgroup $S$ of $B$ has order three and acts without fixed nonzero vectors. Since $CS$ is normal in $B$, conjugacy of Sylows gives $B=C N_B(S)$. Thus $N_B(S)$ has even order and an involution in it would be in $C_V(S)^\#$, a contradiction.

## 2. The induced group on a three-space

Let $n\ge3$. We prove that for each three-space $U\le V$ the group induced by $N_B(U)$ on $U$ is $\mathrm{GL}(U)$. For any group of linear transformations of a binary vector space, the number of orbits on nonzero vectors equals the number on hyperplanes. Indeed the fixed subspaces on the space and its dual have equal dimensions by taking transpose ranks, and the nonzero dual vectors correspond bijectively to hyperplanes. Averaging fixed-point counts gives the assertion.

Fix independent $a,b\in U$ and put $X=\langle a,b\rangle$. We write $B_a$ and $B_{a,b}$ for pointwise stabilizers of vectors. The group $B_a$ has two orbits on nonzero vectors, hence two on hyperplanes. These are the hyperplanes containing $a$ and those avoiding $a$. It is also transitive on planes through $a$ by double transitivity. The sets of planes through $a$ and hyperplanes avoiding $a$ have respective sizes $2^{n-1}-1$ and $2^{n-1}$. Two transitive actions of coprime degrees have a transitive product action, since each orbit length there is a multiple of each degree. Thus $B_a\cap N_B(X)$ is transitive on hyperplanes avoiding $a$.

With $b$ in place of $a$, this shows that $B_{a,b}$ is transitive on hyperplanes containing $a$ and avoiding $b$. Indeed any transporter in $B_b\cap N_B(X)$ between two such hyperplanes preserves their common intersection with $X$, namely $\langle a\rangle$. Apply the orbit identity to $B_{a,b}$ on $V/\langle a\rangle$ and $V/X$. In the first quotient the nonzero vectors correspond to planes through $a$, and in the second they correspond to three-spaces through $X$. On the hyperplane side the difference of the orbit counts is exactly one by the transitivity just proved. Removing the singleton $X$ on the first vector side therefore gives an equal number of orbits on the source and target of the surjection
$$
Y\longmapsto X+Y,\qquad a\in Y,\quad\dim Y=2,\quad Y\ne X.
$$
The map is equivariant, so each fiber is transitive under the stabilizer of its image. In particular for $c\in U\setminus X$ there is an element fixing $a,b$ and sending $\langle a,c\rangle$ to $\langle a,c+b\rangle$. On $U$ it adds either $b$ or $a+b$ to $c$. Varying $a$ over $X^\#$ gives at least two different nonzero additions from $X$, hence all three by multiplication. This holds for every plane in $U$. We have all elementary transvections on $U$ and they generate $\mathrm{GL}(U)$ by row operations.

In this induced group take the subgroup of order $21$ on the additive space of $\mathbf F_8$ generated by a scalar of order seven and the squaring automorphism. Its inverse image in $N_B(U)$ has a normal 2-kernel $C_B(U)$. Choose a Sylow subgroup $S$ of order seven. Its normalizer in that inverse image maps onto the group of order $21$, since the inverse image of the normal subgroup of order seven is normal and its Sylows are conjugate. Choose an element $d$ of order three in this normalizer. It acts by a nontrivial power automorphism on $S$ and has a one-dimensional fixed space on $U$.

The odd group $S\langle d\rangle$ preserves a complement $U_1$ to $U$ in $V$. To see this average any linear projection to $U$ over the group, using its odd order, and take the kernel. Then $C_{U_1}(d)=0$ by §1. The $S$-fixed space of $U_1$ has dimension at most one and is $d$-invariant, so it is zero too. If $U_1\ne0$, extend scalars to $\mathbf F_8$. A generator of $S$ is diagonalizable, since $X^7-1$ has distinct roots there, and has a nontrivial eigenvalue. The map $d$ cycles its eigenspace with two others since its conjugation exponent has order three modulo seven. A nonzero vector plus its two $d$-translates gives a nonzero fixed vector. Nullity does not change on field extension, which is a contradiction. Thus $V=U$, $n=3$ and $B/C=\mathrm{GL}_3(2)$.

## 3. Two elementary module facts for $J=\mathrm{GL}_3(2)$

We need the following statements for the natural module $V$.

1. Every simple binary $J$-module of dimension at most six has dimension one or three.
2. Every nonzero $J$-invariant subspace of $\mathrm{End}(V)$, with the conjugation action, contains a nonzero vector fixed by a given element of order seven.

### 3.1. The flag permutation module

A flag is a nonzero vector $v$ on a plane $T$ of $V$. There are $21$ flags. Their permutation module $F$ maps to the sum of the two seven-dimensional permutation modules on points and planes by sending $(v,T)$ to the sum of its two endpoints. The incidence graph is connected since any two points span a plane and every plane contains a point. The image is the even coordinate sum subspace, by adding edges along paths. Thus the kernel $R$ has dimension eight.

Let $D$ be the upper unitriangular group of order eight with respect to a basis $e_1,e_2,e_3$. It stabilizes the flag $f=(e_1,\langle e_1,e_2\rangle)$ and is its full stabilizer by the count $|J|=7\cdot6\cdot4=168$. A flag $(v,T)$ is opposite $f$ if $v\notin\langle e_1,e_2\rangle$ and $e_1\notin T$. The sum $w_f$ of the eight opposite flags belongs to $R$, since at each endpoint there are zero or two such flags.

We have $R^D=\langle w_f\rangle$. Here are details of the orbit calculation. For each of the three point orbits represented by $e_i$, the incident planes are partitioned by the stabilizer of $e_i$ into a singleton and a pair. This follows by writing the plane as the kernel of a nonzero row with its $i$-th coordinate zero and applying the upper unitriangular matrices fixing $e_i$. For $i=1,2$ the singleton is $\langle e_1,e_2\rangle$, and for $i=3$ it is $\langle e_1,e_3\rangle$. A $D$-fixed vector in the kernel vanishes on all singleton choices by the even incidence condition at each point. Dually it vanishes on the singleton point choice at each plane. To make the surviving choices explicit, write $i$ for the **last** nonzero coordinate of the column $v$ and $j$ for the **first** nonzero coordinate of the row defining $T$. Incidence forces $i\ne j$. The singleton plane choices above eliminate $(i,j)=(1,3),(2,3),(3,2)$, and reversing the basis in the dual calculation eliminates $(1,3),(1,2),(2,1)$. This leaves only $(3,1)$, precisely the opposite orbit. Transitivity on it follows also by the four choices for $v$ and the pair of planes for each.

The translates of $w_f$ span $R$. Take the opposite flag $f'=(e_3,\langle e_2,e_3\rangle)$ and its stabilizer $D'$. Project onto the eight coordinates opposite $f'$, on which $D'$ acts transitively. The projection of $w_f$ has odd weight three. Indeed a common opposite has point $e_1+e_3+c e_2$ and plane given by a row $(1,b,1)$, with $bc=0$. The projected $D'$-translates therefore span the entire eight-dimensional permutation module. Otherwise the nonzero orthogonal complement of their span would contain a nonzero $D'$-fixed vector by the orbit count for a 2-group on a binary space. This vector would be the all-ones vector, contradicting odd weight. The rank proves the claim. Now every nonzero submodule of $R$ has a nonzero $D$-fixed vector by the same orbit count, hence contains $w_f$ and is $R$. Thus $R$ is simple.

The point permutation module maps onto $V$ by sending each point to itself. The kernel consists of the constants and the evaluations of linear forms, a direct sum of dimensions one and three. Indeed all seven points sum to zero and so do the four points where any nonzero form takes value one. The plane module is described dually. The natural and dual modules are simple by transitivity on nonzero vectors.

Finally every simple module $M$ has a nonzero $D$-fixed vector. Sending the cosets of $D$ to its translates gives a surjection from the flag module onto $M$. If $\dim M\le6$, the image of the simple submodule $R$ must vanish. The quotient $F/R$ embeds in the sum of the point and plane modules. Intersecting with the filtrations just described gives successive factors either zero or simple of dimensions one and three, so a simple quotient has one of those dimensions. This proves the first fact.

### 3.2. The endomorphism module

In any nonzero invariant subspace take a nonzero $D$-fixed endomorphism. Commuting with the two elementary matrices $I+E_{12}$ and $I+E_{23}$ forces it to be $aI+bE_{13}$ by direct multiplication. If $b=0$ we already have a scalar. If $b=1$, add its conjugate with $E_{13}$ replaced by $E_{13}+E_{12}$ to obtain $E_{12}$. Conjugation then gives every off-diagonal elementary matrix and, by conjugating $E_{ij}$ with $I+E_{ji}$ and subtracting the off-diagonal part, every $E_{ii}+E_{jj}$. These span the trace-zero subspace. For a given element $g$ of order seven the matrix $g+\mathrm{tr}(g) I$ lies there and is nonzero and fixed by $g$. This proves the second fact.

## 4. Central layers force $C$ to be abelian

Remember $C=C_B(V)$ is a 2-group with exactly $V^\#$ as its involutions. Choose $s\in B$ of order seven. Its image in $J=B/C$ acts freely on $V^\#$, so $C_C(s)=1$ by taking powers. On every $s$-invariant quotient of $C$ by an invariant normal subgroup the same holds, since a fixed coset has 2-power size and therefore a fixed representative.

Start with $A=V$. We will enlarge a subgroup $A\triangleleft B$ central in $C$, isomorphic to $(\mathbf Z/2^m)^3$, with $A[2]=V$. Assume $A<C$ and write
$$
T=\Omega_1(Z(C/A)).
$$
Here $\Omega_1$ in an abelian 2-group denotes the subgroup killed by two. The space $T$ is nonzero, $J$ acts on it because $C$ acts trivially, and $s$ has no nonzero fixed vector on it. The rule
$$
q(xA)=x^2 A^2\in A/A^2
$$
is a $J$-equivariant quadratic map on $T$ with $q^{-1}(0)=\{0\}$. To verify this, $x^2\in A$ and $A$ is central in $C$, so the definition is independent of the lift. For two lifts the cross term in the square of their product is their commutator modulo $A^2$. The commutator belongs to $A$ and is multiplicative in each variable there, giving a bilinear cross term. If $x^2=y^2$ for $y\in A$, then $xy^{-1}$ has square one and belongs to $V\le A$. Thus $xA$ is zero.

In particular $\dim T\le6$. Otherwise let $q_i$ be the three coordinate polynomials of degree at most two in binary coordinates, obtained by expanding the quadratic map on a basis using the bilinear cross term. The parity of the number of zeros is
$$
\sum_{z\in T}\prod_{i=1}^3(1+q_i(z)).
$$
Every monomial misses a variable when $\dim T>6$, so the sum is zero, contradicting the unique zero. By §3.1 a minimal nonzero $J$-invariant subspace $M$ of $T$ has dimension three, since the one-dimensional case would have a nonzero $s$-fixed vector.

The module $A/A^2$ is naturally isomorphic to $V$ by taking the $2^{m-1}$ power. The restriction of $q$ to $M$ is a bijection because its nonzero image is $J$-invariant and $V^\#$ is transitive. For the argument below it is also a linear isomorphism. Indeed the action on $M$ must be faithful by this bijection, and hence induces all of $\mathrm{GL}(M)$ by order. For independent $x,y\in M$ their pointwise stabilizer fixes precisely the plane $\langle x,y\rangle$ in $M$, and it is also the pointwise stabilizer of $q(x),q(y)$ on the target. Its action there fixes precisely their span. The remaining nonzero point in the two planes must correspond, giving $q(x+y)=q(x)+q(y)$.

Let $\widetilde M$ be the preimage of $M$ in $C$. For $x\in\widetilde M$ and $c\in C$ we have $[x,c]\in A\le Z(C)$ and $[x,c]^2=[x^2,c]=1$. Thus
$$
C\longrightarrow\mathrm{Hom}(M,V),\qquad
c\longmapsto(xA\mapsto [x,c])
$$
is a well-defined homomorphism equivariant for conjugation by $B$. This follows directly from centrality of those commutators. Identify the target with $\mathrm{End}(V)$ using the linear isomorphism just proved. The image is a $J$-invariant subspace with no nonzero $s$-fixed vector, being a quotient of $C$. By §3.2 the image is zero. Hence $\widetilde M\le Z(C)$.

Choose three lifts in $\widetilde M$ of a basis of $M$. Their squares generate $A$ because they span modulo $A^2$, and iterating squaring on the remaining quotient of a finite abelian 2-group gives the claim. Thus the three lifts generate $\widetilde M$. Their orders divide $2^{m+1}$, while $|\widetilde M|=2^{3(m+1)}$. Since the lifts commute, $\widetilde M$ is isomorphic to $(\mathbf Z/2^{m+1})^3$. It is normal in $B$ by construction. This gives the desired strict enlargement. Iterating proves that $C$ itself is homocyclic abelian.

## 5. A cyclic matrix forces an involution outside $C$

Write $C$ additively as a free module of rank three over $R=\mathbf Z/2^m$. Conjugation on $C$ factors through $J$, and reduction modulo two gives the natural action on $C/2C\cong V$. Every representing matrix has determinant one over $R$. Indeed $J$ is perfect since the elementary generators $I+E_{ij}$ are commutators of $I+E_{ik},I+E_{kj}$ for distinct indices, and the determinant is abelian-valued.

Choose $a\in B$ whose image in $J$ is a single unipotent Jordan block of size three, hence has order four. Let $A$ be conjugation by $a$ on $C$. Then $A^4=1$. Choose $e$ such that $e,Ae,A^2e$ are a basis modulo two, possible by the Jordan block. They are a basis over $R$ by the odd determinant. In this basis write
$$
A^3e=\alpha e+\beta Ae+\gamma A^2e.
$$
The determinant is $\alpha$, so $\alpha=1$. Comparing coefficients in $e=A^4e=Ae+\beta A^2e+\gamma A^3e$ gives $\gamma=1$ and $\beta=-1$. Consequently
$$
A(x,y,z)=(z,x-z,y+z),\qquad
\ker(A-1)=R(e+A^2e)\subseteq (1+A^2)C.
$$
Now $a^4\in C$ is fixed by $A$, so choose $c\in C$ with $(1+A^2)c=-a^4$ in this additive notation. Then $(a^2 c)^2=1$ in $B$ and $a^2c\notin C$. This contradicts the fact that every involution is in $V\le C$ and finishes the proof.

## 6. Finite bounds

The minimal-counterexample step uses a subgroup followed by a quotient of smaller order, which can be tested over all subquotients of the original finite group. Double-transitivity and fixed-space conditions use finite permutation lists. The complement in §2 uses a sum of 21 maps and a single extension to the eight-element field. The flag module has exactly 21 coordinates. The binary space in the parity calculation has size at most $|C|$, and the enlargement chain has length bounded by $|C|$. Matrix identities in §5 are over a residue ring of size at most $|C|$. These give primitive recursive operations and bounded inductions under the trace convention of v2. [hering.mjs](hering.mjs) checks the finite Fano incidence, module and small-ring calculations independently. The proof for arbitrary residue exponent is the coefficient comparison above.
