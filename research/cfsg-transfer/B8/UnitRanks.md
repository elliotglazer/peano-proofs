# Unitary action at arbitrary width, local restrictions

**Hypotheses.** Let $G$ be finite nonabelian simple of characteristic two type. Assume $M=C_G(x)$ for an involution $x$, that $Q=O_2(M)$ is extraspecial of order $2^{1+2w}$ with center $\langle x\rangle$, and that $x$ is central in a Sylow 2-subgroup. The last condition follows as in [Width §1](Width.md). For this result assume $w\ge5$ and the following **action** on $V=Q/\langle x\rangle$ with norm given by squares.

* $V$ is the underlying binary space of a nonsingular Hermitian $w$-space over $\mathbf F_4$, with $q(a)=h(a,a)$. We take $h$ linear in the first variable and denote conjugation in the field by a bar.
* On this space
$$
                  SU_w(2)\ \le\ \Gamma=M/Q\ \le\ \Gamma U_w(2).
$$

This action is an extra hypothesis. An abstract quotient isomorphism alone would need a separate representation argument. A maximal $\mathrm{GF}(2)$ witness as in Width supplies the group hypotheses whenever its extraspecial core and action have these parameters. No assumption $e_3=w$ is used.

**Proposition.** For the class $\mathcal X=x^G$ one has $\mathcal X\cap Q=\{x\}$. Every two distinct commuting members have product outside $\mathcal X$, and each acts as a unitary transvection on the other's space. At such a pair $x,y$,
$$
                  |Q_x\cap Q_y|=4,\qquad
                  C_G(x,y)/C_{Q_x}(y)\simeq \Gamma_{x,W},
$$
where $Q_x=Q$, $\Gamma_x=\Gamma$, and $W$ is the transvection line of $y$ on $V_x=V$. Subscripts on the other points denote conjugate data. The proof leads to the full recognition in [UnitGraph](UnitGraph.md).

## 1. An extraspecial subgroup obstruction

There is no extraspecial group $E$ of order $2^{2w-1}$ in $\Gamma U_w(2)$. Write $E_0$ for its linear part and $a$ for its central involution, in $E_0$ since $a$ is a commutator. The commutator form of $E$ on $E/\langle a\rangle$ has binary rank $2w-2$. On $E_0$ the rank is $2w-2$ or $2w-4$ according as the index is one or two.

Choose an upper unitriangular basis for $E_0$ over $\mathbf F_4$ by fixed vectors and successive quotients. A nonzero fixed vector exists by orbit parity. In $a-I$ take a nonzero entry of smallest gap $j-i$ above the diagonal. On the subquotient with positions $i$ through $j$, of dimension $d=j-i+1$, the matrix of $a$ is $I+cE_{1d}$ with $c\ne0$. For $b\in E_0$ let $u_b,v_b$ be its first row and last column in the internal positions of this subquotient. Comparing the top right entries of $bb'$ and $b'b$ gives
$$
                   u_b v_{b'}+u_{b'}v_b=c\,[b,b']_a ,
$$
where the bracket on the right is the exponent of $a$. Thus the binary rank of the commutator form is at most $2(d-2)$. Indeed choose lifts of a binary basis, view their commutator matrix over $\mathbf F_4$ where its rank is unchanged, and use the displayed factorization. No homomorphism property of the row and column assignments is required.

Only the index-two case with $d=w$ can remain, and the vectors $(u_b,v_b)$ then span the full $2w-4$ dimensional space over $\mathbf F_4$. For $b\in Z(E_0)$ they vanish by the formula and nonsingularity of the row-column pairing. Comparing the first internal row of $bb'$ and $b'b$ for all $b'$ now gives $u_{b'}B=u_{b'}$, where $B$ is the internal square block of $b$. Hence $B=I$. Thus $Z(E_0)$ consists of shears $I+tE_{1w}$. There are at most two unitary ones. In fact the image line of $a-I$ is isotropic, its perpendicular is the fixed hyperplane by self-adjointness, and the last basis vector pairs nontrivially with the first. Preservation of its norm imposes a nonzero binary trace equation on $t$. This contradicts $|Z(E_0)|=4$ from the one-dimensional radical on the commutator hyperplane.

## 2. Weak closure in the extraspecial core

Suppose $y\in\mathcal X\cap Q_x-\{x\}$. Set $C=C_G(x,y)$, $A_x=C_{Q_x}(y)$, $K=Q_x\cap Q_y$, $v=y\langle x\rangle$. As in [Nonclosed §1](Nonclosed.md), $A_x$ maps onto $v^\perp$ for the binary polar form, has center $\langle x,y\rangle$, and $C$ maps onto the full stabilizer $\Gamma_{x,v}$ since $Q_x$ interchanges the two lifts. If $x\notin Q_y$, then $[K,A_x]\le K\cap\langle x\rangle=1$, forcing $K=\langle y\rangle$. The image of $A_x$ on $V_y$ is extraspecial of order $2^{2w-1}$ by nonsingularity of the binary form on $v^\perp/\langle v\rangle$. This is impossible by §1.

Now $x\in Q_y$. By the two different centers, $K$ is elementary abelian. Write $k=\log_2|K|$. Its image $X=K/\langle x\rangle$ is totally singular, contains $v$ and is $\Gamma_{x,v}$-invariant. Thus $k\le w+1$. As in Nonclosed §2,
$$
                  D=C_{Q_y}(x)/K\ \le\ \Gamma_{x,v}
$$
is a normal elementary abelian group of order $2^{2w-k}$.

Let $W=\mathbf F_4 v$ and $F=W^{\perp_h}$. Split off a hyperbolic pair $v,f$ and denote its orthogonal complement by $L$. Here and below the dual of a totally isotropic space can be made totally isotropic by adding vectors in the first space, since $B+\bar B^{\mathsf T}$ runs over all Hermitian matrices. Nonsingular Hermitian spaces admit orthonormal bases by splitting off norm-one vectors. A form vanishing on every diagonal would be zero by testing all multiples in a sum.

The kernel $R$ on $W$ and $F/W$ in the vector stabilizer is the group
$$
 f\mapsto f+b+c v,\qquad u\mapsto u+h(u,b)v\ (u\in L),\qquad
 v\mapsto v,\qquad c+\bar c=h(b,b),\quad b\in L .
$$
These maps have determinant one. The image on $L\simeq F/W$ contains $SU_{w-2}(2)$, binary irreducible. Indeed the diagonal torus of determinant one in dimension $m\ge3$ has distinct nontrivial coordinate characters even up to inversion, so an invariant binary subspace splits into coordinate planes. Permutations are transitive. The splitting follows by diagonalizing over $\mathbf F_4$ and pairing conjugate characters, or by summing the group elements with the inverse character. A normal 2-subgroup of the image must fix the whole space by parity and irreducibility. A semilinear operation with nontrivial field part cannot act trivially there. Thus $D\le R$.

The commutator form on the $b$ parameters is the nonsingular binary trace form of $L$, leaving elementary subgroups of rank at most $1+(w-2)=w-1$. Consequently $k=w+1$. But $F$ has binary codimension one in the binary perpendicular of $v$, so $X\cap F$ has dimension at least $w-1$ and its image on $F/W$ has dimension at least $w-3>0$. Its dimension is at most $w<2w-4$. This contradicts irreducibility and proves weak closure.

## 3. Intersections at a pair with product outside the class

Some two distinct commuting members of $\mathcal X$ exist by the [isolated-involution result of B3](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/ZStar.md). For any such pair $x,y$, the action $\tau$ of $y$ on $V_x$ is nonidentity by §2. A linear involution has even positive binary moved dimension. A semilinear one with nontrivial field part has binary moved dimension $w$. In fact $v+\tau v,\omega v+\bar\omega\tau v$ are fixed and span $v$ over the field for $\omega\notin\mathbf F_2$, and a binary independent fixed set stays independent over the field by conjugating a relation. Write $N=\tau-I$, $W=NV_x$, $F=\ker N=W^\perp$ for the binary polar form, and $r=\dim_{\mathbf F_2}W$. Since $W\le F$, the norm on $W$ is linear. Take a nonzero singular $u\in W$ and choose $a\in Q_x$ with $y^{-1}y^a$ over $u$. Then $y,y^a$ commute and their product is outside $\mathcal X$ by §2.

Consider now **any** such pair $x,y$ with $xy\notin\mathcal X$. As in [Fusion §1](Fusion.md), the sign on $F$ must vanish, as otherwise $y$ and $xy$ are conjugate. Hence $W$ is totally singular and
$$
 C=C_G(x,y),\quad A_x=C_{Q_x}(y),\quad K=Q_x\cap Q_y,\quad
 |A_x|=2^{1+2w-r},\qquad C/A_x=P=C_{\Gamma_x}(\tau).
$$
Surjectivity follows from the two possible $Q_x$-classes in that argument, since the class of $xy$ cannot occur. Write $r'$ for the reversed rank, and
$$
               D=\pi_x(A_y)\triangleleft P,\qquad
               |D|=2^{1+2w-r'}/|K|,\qquad \tau\in D ,
$$
where $\pi_x:M_x\to\Gamma_x$ is the quotient map. The group $K$ is elementary and intersects neither center. It is central in both $A_x,A_y$, since commutators must lie in those centers. It embeds into $W$ and into the reversed space $W'$.

In fact $|K|\le4$ by [Unitary §1](Unitary.md), whose argument works in every dimension. To recall it, $y^{-1}y^a$ depends only on $u=N(a\langle x\rangle)$ since $A_x$ is the full inverse image of $F$. On the image of $K$ its discrepancy from the lift in $K$ is a power of $x$. Its exponent is a binary quadratic form with polar pairing $d(Nb,Nb')=(Nb,b')$, by multiplying conjugates. It equals one at every nonzero $u$ by weak closure in $Q_y$. This requires dimension at most two.

If $\tau$ has nontrivial field part, its fixed binary form is nonsingular alternating, since $W=F$ and $q|_W=0$. The linear centralizer in the full unitary group is exactly the symplectic group of that form by scalar extension. It has determinant one, as its determinant is a nonzero binary scalar. Its 2-core is trivial by irreducibility and parity, with irreducibility following from transitivity on nonzero vectors by symplectic bases. The field part adds just the commuting $\tau$. Therefore $|O_2(P)|\le2$, contradicting $|D|\ge2^{w-1}$. The same exclusion holds in reverse.

## 4. Linear centralizers and the opposite 2-core

For a linear $\tau$, write $s=r/2$ and $l=w-2s$. The self-adjoint map $N$ has totally isotropic image $W$ for $h$. On $W$ the form $d_4(Na,Nb)=h(Na,b)$ is nonsingular Hermitian. Choose an orthonormal basis for $d_4$, a totally isotropic dual, and an orthonormal basis for the complement. In the resulting blocks $W,L,W^\vee$ the Gram matrix is antidiagonal in the outer blocks with identity in the middle. The only nonzero block of $N$ is identity from the last to the first. The group $P$ preserves this flag. The kernel of its actions on $W$ and $F/W$ is
$$
 R=\left\{\begin{pmatrix}I&A&B\\0&I&A^*\\0&0&I\end{pmatrix}:
                  B+B^*=AA^*\right\},\qquad A\in\mathbf F_4^{s\times l},
$$
where star is conjugate transpose. This follows directly by preservation of the form. All such matrices have determinant one and commute with $N$. Its subgroup $Z$ at $A=0$ is central of order $2^{s^2}$. The commutator at $A,A'$ has top right block $AA'^*+A'A^*$.

The action of $P$ on the two factors contains every pair $U\in U_s(2), H\in U_l(2)$ with $(\det U)^2\det H=1$ via the block diagonal $U,H,U$. On the first factor these are all linear possibilities if $l>0$, and at least $SU_s(2)$ if $l=0$. On a nonzero second factor they induce its whole unitary group. The image of $P$ has trivial normal 2-core by irreducibility on each nonzero factor and fixed vectors. For full unitary groups use independent diagonal rotations and permutations. When $l=0$ one has $s\ge3$ and §2 applies. Thus $O_2(P)=R$. In particular $D\le R$.

If $s=1$, then $r=2$. Since $K$ embeds in the reversed moved space and is invariant there under the full reversed centralizer, either $K=1$ or its image is the whole reversed space. But $|R|=2^{1+2(w-2)}$, and in the case $K=1$ the inequality $|D|\le|R|$ by itself would only give $r'\ge4$. We therefore first rule out **all** cases with $s\ge2$, in either direction.

Suppose $s\ge2$. Irreducibility on $W$ and $|K|\le4$ force $K=1$, so $D\simeq A_y$. The center of $A_y$ is the inverse image of $W'$ and has rank $1+r'$. For every $b\in Z(A_y)$ and lift $c$ of a member of $R$ to $C$ we have $[b,c]\in\langle y\rangle$. Indeed the inverse image of $R$ is a normal 2-subgroup of $C$, hence its image lies in the reversed radical $R'$ and acts trivially on $W'$. Therefore $[\pi_x(b),R]\le\langle\tau\rangle$. An element of $R$ with this property lies in $Z$. For a nonzero column of $A$, choose the matching column of $A'$ supported in a row different from a chosen nonzero entry, with all other columns zero. The resulting off-diagonal commutator entry is nonzero. Consequently
$$
                       1+r'\le s^2 .                                      \tag{1}
$$

This argument also excludes $s'=1$ when $s\ge2$. In the reverse direction $A_x\simeq D'$ has center of rank $1+r\ge5$. In the radical at $s'=1$ the commutator form modulo its order-two center is nonsingular. For $D'$ of order $2^{1+2w-r}$, the codimension of its projection there is $r-4$, since it contains the central transvection. Its center therefore has rank at most $1+(r-4)$ by nondegeneracy, impossible. Here $r\ge4$ was already known. Thus $s'\ge2$, and (1) excludes $s=2$ and likewise $s'=2$.

Suppose $s\ge3$ and $l>0$. The action of $P$ on $R/Z$ is binary irreducible. To verify this, first use the determinant-one diagonal group on the $s$ rows alone. Its characters are nontrivial and distinct up to inversion as in §2, so invariant subspaces split into row subspaces, each closed under scalar multiplication. Row permutations identify the subspaces. All column unitary operations occur, compensating their determinant by a diagonal row operation which preserves those subspaces. Independent column rotations and permutations now give either zero or the whole matrix space. If $D$ projects onto the whole space, the commutator calculation gives a nonscalar top right block in $[D,D]$, impossible since $[A_y,A_y]\le\langle y\rangle$. Thus $D\le Z$. In particular $A_y$ is abelian, so $r'=w$ by the radical $W'$ of its fixed space. If $l=0$ we have $D\le Z$ directly with the same consequence. Reversing gives $r=r'=w=2s$.

## 5. Maximal moved space

Now $D$ is a binary subspace of dimension $2s+1$ of the Hermitian $s$-by-$s$ matrices, invariant under $SU_s(2)$ by conjugation. This follows from the action on $Z$ in §4. It cannot exist.

For $s\ge4$ the determinant-one diagonal torus acts on the off-diagonal positions by the characters $e_i-e_j$ on exponent lists of sum zero modulo three. Distinct unordered pairs give distinct nontrivial characters up to inversion. Indeed a coincidence would require the corresponding difference of two ordered characters to be constant on all positions. For $s\ge5$ a zero position rules this out unless the ordered pairs agree. For $s=4$ the only extra possibility has disjoint supports and gives two entries of each nonzero sign. Thus the off-diagonal positions split as distinct binary planes. The diagonal subspace has dimension only $s$, so $D$ must contain a whole off-diagonal plane and then all of them by permutations. This requires $s(s-1)>2s+1$ dimensions.

For $s=3$ take the perpendicular to $D$ under $(B,C)\mapsto\operatorname{tr}(BC)$, nonsingular over the binary field by the ordinary trace pairing on the off-diagonal positions and the binary dot product on the diagonal. This gives an invariant binary two-space. Write $\omega^2+\omega=1$. In $SU_3(2)$ the matrices
$$
 T=\operatorname{diag}(1,\omega,\omega^2),\quad
 P:e_i\mapsto e_{i+1},\quad
 F=(\omega^{ij})_{0\le i,j<3}
$$
use indices modulo three. The Fourier matrix is unitary and $F^2$ interchanges the last two positions, so its determinant is one. The group generated by $T,P$ modulo scalars is elementary abelian of order nine. Conjugation by $F$ interchanges the two generators up to inverting one of them, so has no invariant line over $\mathbf F_3$. The kernel of this order-nine group's action on the invariant two-space has order at least three by $|\mathrm{GL}_2(2)|=6$ and is invariant under $F$. Thus both $T,P$ centralize that space. A matrix commuting with $T$ is diagonal, and commuting also with $P$ makes it scalar. There is only one binary dimension of Hermitian scalars, a contradiction.

We have shown $r=r'=2$ for every pair considered in §3. The order formula there and $|R|=2^{2w-3}$ now force $|K|=4$ and $D=R$. In particular $K$ projects onto each transvection line. The quadratic discrepancy of §3 gives the same five points as [Unitary §2](Unitary.md),
$$
           \{x\}\cup y^{Q_x}=\{x,y\}\cup\{xyk:1\ne k\in K\}
                             =\{y\}\cup x^{Q_y}.                          \tag{2}
$$

## 6. Products in the class cannot occur

Suppose $x,y$ are distinct commuting members with $xy\in\mathcal X$. As at the beginning of §3 choose $a\in Q_x$ with $yy^a$ over a nonzero singular vector. Put $u=y^a$. Then $u,xu$ belong to $\mathcal X$, commute with $y$, and have products with $y$ outside the class by §2. Thus their projections at $y$ are transvections, distinct since $\pi_y(x)\ne1$. Distinct commuting unitary transvections have perpendicular lines by preservation of each other's image line. Their product $\pi_y(x)$ has image after subtraction of identity equal to the span of those two lines. Interchanging $x,y$ gives the same assertion at $x$. In particular $W$ at $x$ is a totally isotropic plane over $\mathbf F_4$.

For **every** such $u=y^a$ over a nonzero difference, the two transvection lines at $y$ therefore lie in the same fixed plane, the image of $\pi_y(x)-I$. The group of Hermitian shears at this plane has binary dimension four and contains them and $\pi_y(x)$. Sending $u_0=N(a\langle x\rangle)\in W$ to the image of $\pi_y(y^{-1}y^a)$ modulo $\langle\pi_y(x)\rangle$ in that shear group is binary linear. The lifts in $Q_x$ differ only by $x$ and lie in $M_y$, so multiplication of lifts gives addition modulo that same subgroup. At every nonzero $u_0$ the image is nonzero because a transvection cannot be the rank-two unitary action $\pi_y(x)$. This would inject a four-space into a three-space. The contradiction proves the proposition.

All choices in this argument use subgroups and subquotients of the given finite groups, diagonalizations over the four-element field, and rank calculations on explicitly bounded finite arrays. No classification of groups with an extraspecial involution centralizer is used.
