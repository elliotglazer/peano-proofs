# T15.I. An internal involution produces reciprocal generation

## 1. Result

Use the singleton hypotheses of [T08 Theorem G §1](../T08/05-Reciprocal.md), including matching and (C1). Thus $G$ is nonabelian simple, $\Delta$ conjugation invariant, and at each $b\in\Delta$ we have a normal component $M_b$ in $X_b=C_G(b)/U_b$, $U_b=O(C_G(b))$. We write $H_b=C_G(b)$ and retain the canonical lift $K_b$, projected centralizer $Q_b$ and its preimage $R_b$. The components are simple of the fixed type
$$
                 S=\operatorname{PSL}_n(q),\qquad q=2^f,
                 \qquad n\ge7\ \text{or}\ (n\ge4,\ q\ge4).
$$
Say an **internal involution** occurs if some $a\in\Delta\cap H_b$ projects into $M_b$. This is equivalent to $a\in\Delta\cap K_b$, since the preimage of $M_b$ has odd index over $K_b$. Necessarily $a\ne b$, and $a,b$ form a crossing.

**Theorem I.** If an internal involution occurs, then there is a crossing $a,b'$ satisfying [T08 (G1) and (G2)](../T08/05-Reciprocal.md) with elementary groups of ranks three and two. In particular the oddness hypothesis in that theorem is automatic. No standardness or restriction on the odd kernels is needed.

## 2. Two projections of a perfect subgroup

Fix an internal occurrence $a\in K_b$. Set
$$
       J=H_a\cap H_b,\quad D=C_{K_b}(a)^{(\infty)},\quad
       L=C_{R_a}(b),\quad P=C_{M_b}(\bar a).
$$
Here bars in $M_b$ use the projection $\pi_b:H_b\to X_b$, and $\infty$ denotes terminal derived group. We have $\pi_b(D)=P^{(\infty)}$ by fixing a point on each odd fiber under $a$. All the groups $D,L$ are normal in $J$. A perfect subgroup of $H_i$ maps into $M_i\times Q_i$ for $i=a,b$, since $\operatorname{Out}(S)$ is solvable by [Linear §1](../../HighRank/balance/Linear.md).

Suppose the projection of $\pi_a(D)$ onto $Q_a$ is nontrivial. It is perfect and lies in $C_{Q_a}(\pi_a(b))$, since $b$ preserves the two factors. The latter group is precisely $\pi_a(L)$ by the odd fibers. Thus $L^{(\infty)}$ is nontrivial.

In this situation
$$
                  B=\pi_b(L^{(\infty)})\le M_b
               \quad\text{is nontrivial, perfect and normal in }P.     \tag{25}
$$
Indeed $R_a\cap R_b$ is odd by the matching rule at a crossing. Its image in $Q_b$ is normal there since $C_{R_b}(a)$ maps onto $Q_b$, using $\bar a\in M_b$. That image is trivial since $O(Q_b)=1$ by normality in $X_b$. Now $[L,C_{R_b}(a)]\le R_a\cap R_b$, so $\pi_b(L)$ centralizes $Q_b$. The second projection of $\pi_b(L^{(\infty)})\le M_b\times Q_b$ is therefore abelian and trivial by perfectness. The whole image is nontrivial by odd-order solvability. Normality in $P$ follows from the surjection of $C_{K_b}(a)$. This proves (25). Also $L^{(\infty)}\le K_b$ by the odd index over $K_b$ and perfectness.

We use (25) also whenever $L^{(\infty)}\ne1$ is known directly. In the opposite direction, if $\bar a\in P^{(\infty)}$ then $a\in D$, since $D\lhd C_{K_b}(a)$ and the full preimage there of $P^{(\infty)}$ has odd index over $D$. Now $\pi_a(a)$ belongs to $Q_a$ and is nonidentity, so (25) applies.

## 3. Commutators on the image-kernel flag

Let $j$ be the rank of $\bar a-1$ in the unique unipotent representative. Use the blocks $j,m,j$, $m=n-2j$, in [Roots §6](Roots.md), so the upper right block of the difference is $I_j$. The group $P$ is the upper block radical $U$ with diagonal actions $(g,h,g)$ of determinant $\det(g)^2\det(h)=1$, modulo scalars. The middle block is omitted for $m=0$. Write $T_0$ for the top-right subgroup in $U$.

First, **every nontrivial perfect normal subgroup of $P$ contains a rank-one involution**. Its image in at least one of the projective diagonal actions is nontrivial since otherwise it lies in a solvable group. If $m>0$, pick a member with this property. Its conjugation acts nontrivially on the adjacent top-middle block modulo $T_0$, since $A\mapsto g A h^{-1}$ is trivial on all $A$ only for equal scalars. Commuting with a pure such adjacent block gives a member of the normal subgroup in $U$ with nonzero top-middle block and zero middle-right block. Commuting again with a suitable rank-one middle-right block gives a nonzero rank-one element in $T_0$. If $m=0$, the perfect image is the whole projective special group. Indeed it lies there by the determinant and is normal there, and the special group is simple modulo scalars. Here $\det(g)^2=1$ implies $\det(g)=1$, and $j\ge3$ or $j=2,q\ge4$. Take an element inducing conjugation by $1+E_{is}$ on $T_0$, $i\ne s$. The commutator with the block $E_{ss}$ gives $E_{is}$ as required.

Second, for $m>0$ one has $U\le P^{(\infty)}$. At least one of $j,m$ gives a perfect special group of dimension at least three or of dimension two over $q\ge4$, by the ranges in §1. Such a group on the corresponding diagonal blocks lies in $P^{(\infty)}$. Commuting it with each adjacent root group spans that full adjacent block modulo $T_0$ by elementary row or column additions. Commuting the resulting two families gives every matrix unit of $T_0$ with arbitrary coefficient. The same proof applies to a subgroup as in (25) when $j=1$. Indeed its projection contains the full projective special group on the middle block by simplicity there, and the remaining outer blocks are scalars. More explicitly the commutators with the middle special group project to determinant-one operations with trivial first block and give the entire middle special group: their projective image is full, and the special group is perfect. Thus the adjacent-block argument applies to that normal subgroup too.

For $m=0$ the group $P^{(\infty)}$ contains the trace-zero part of $T_0$. The commutator with $E_{ss}$ just used supplies all off-diagonal entries with arbitrary scalar multiples. Conjugating $E_{si}$ by $1+E_{is}$ and subtracting it gives $E_{ii}+E_{ss}+E_{is}$. Vary the coefficient of $E_{si}$ and subtract the available last term to obtain every trace-zero diagonal. In particular $\bar a\in P^{(\infty)}$ unless $m=0$ and $j$ is odd.

The elementary special group facts here use [Linear §1](../../HighRank/balance/Linear.md). For perfection one can use the commutator on three distinct indices and, in dimension two, the diagonal $\operatorname{diag}(c,c^{-1})$ with $c^2\ne1$. Upper and lower directions generate by elimination.

## 4. The full-rank trace obstruction

We claim some internal occurrence has rank one. Suppose none does. Then (25) is impossible at **every** internal occurrence by §3, since any rank-one involution there lifts to an involution in $L^{(\infty)}\le R_a\cap K_b$ by the odd kernel, and all involutions of $R_a$ are in $\Delta$. Therefore at each such occurrence
$$
        n=2j,\quad j\text{ odd},\qquad
                       \pi_a(D)\le M_a .                     \tag{26}
$$
This uses the two implications of §2, including the projection onto $Q_a$. It follows that $D\le K_a$ by perfectness and odd index.

At the chosen occurrence lift the full rectangular group $T_0$ to an elementary subgroup of $K_b$ containing $a$, using Sylow conjugacy in its preimage. Write $z(Z)$ for the element with upper block $Z$, so $a=z(I_j)$. Each $z(Z)$ of trace-zero parameter lies in $D$ by §3 and the odd-index argument in §2. For invertible $Z$ the element $z(Z)$ is conjugate to $a$ inside $H_b$. All involutions of the same rank are conjugate in $M_b$ by a Jordan basis with determinant correction by a square on a paired coordinate. Lift that conjugation and correct by the odd kernel.

Take two invertible trace-zero matrices $Z_1,Z_2$ with $I+Z_1$ invertible and $I+Z_2$ singular and nonzero. Use the companion of $X^j+X+1$ and a permutation matrix for a $j$-cycle. Here $j\ge3$, the polynomial has no zero or one as root, and the cycle fixes the vector of ones. Both $z(Z_i)$ belong to $\Delta\cap K_a$ and hence have full rank at $a$ by (26). They are conjugate in $H_a$. Consequently $a z(Z_1)$ and $a z(Z_2)$ are conjugate there. But $a z(Z_1)$ belongs to $\Delta$ by the full-rank conjugacy at $b$, whereas $a z(Z_2)$ would give an internal occurrence of smaller rank at $b$. This contradicts (26).

## 5. A large intersection on one side forces an internal intersection on the other

Choose now a rank-one internal occurrence $a\in K_b$. Then (25) holds and $U\le B$ by §3. Choose coordinates with $\bar a=1+E_{1n}$. The commuting directions
$$
                    E_{12},\qquad E_{3n},\qquad E_{1n}         \tag{27}
$$
with binary coefficients give a rank-three elementary group in $U$, writing each elementary matrix as identity plus the displayed direction. Lift it into $L^{(\infty)}\le R_a\cap K_b$ by the odd kernel. The lift $F$ contains $a$. Indeed $L^{(\infty)}\lhd J$ has image containing $\bar a$, so $a\in L^{(\infty)}$ by odd index in the preimage, and $a$ is central in $J$.

Write $\beta$ for the action of $b$ on $M_a$ and $D'=C_{K_a}(b)^{(\infty)}$. We claim
$$
                 D'\le R_b,\qquad
                 \pi_a(D')=C_{M_a}(\beta)^{(\infty)}.           \tag{28}
$$
The second equality follows from the odd fibers. For the first, $[D',L]\le K_a\cap R_a\cap J\le U_a\cap J$ as $M_a$ is simple. The image of $U_a\cap J$ under the action at $b$ is an odd normal subgroup of the image of $J$. It centralizes $P$ since the latter is normal there and has trivial odd core by [Crossing (17)](Crossing.md). Its image is thus trivial by that same double centralizer. It follows that the action of $D'$ at $b$ centralizes $B$ and hence $U$. But the centralizer of $U$ in the full automorphism group is $T_0$, by the proof of (17), so the perfect image is trivial. This proves (28).

## 6. Two independent directions in the opposite fixed group

For every involution $\beta$ of $\operatorname{Aut}(S)$ in the indicated ranges, $C_S(\beta)^{(\infty)}$ contains two commuting transvections $1+v\phi,1+w\psi$ with independent $v,w$ and independent $\phi,\psi$. The pair can be simultaneously written $1+E_{12},1+E_{34}$ after a basis choice, since the two functionals vanish on the two vectors.

* For inner unipotents use §3. In rank one use the first two directions of (27). In rank at least two use two disjoint off-diagonal positions in the top-right block, including the trace-zero case with no middle.
* For a nontrivial field change without duality use the fixed basis for (18). The subfield special group is perfect and gives the two ordinary directions.
* A duality with nontrivial field change fixes the projective special unitary group of a nonsingular Hermitian form over the fixed subfield, by [Linear §3](../../HighRank/balance/Linear.md). Use a maximal totally isotropic space of dimension $l=\lfloor n/2\rfloor\ge2$ with a dual space, obtained by successive hyperbolic splittings. The positive special linear group in degree $l$ over the matrix field of order $q\ge4$, with inverse adjoint on the dual, is perfect. It acts on the Hermitian upper blocks by congruence. Commuting $1+cE_{ij}$ with $zE_{ij}+\bar z E_{ji}$ there gives $(c\bar z+\bar c z)E_{ii}$. The trace is onto the fixed field. Thus the two independent diagonal transvections lie in the perfect residual.
* A duality with trivial field change fixes the isometries of a nonsingular symmetric bilinear form $b_0$. They have determinant one since the determinant squares to one. If alternating, use the symplectic group. In the nonalternating case put $b_0(c,v)=\sqrt{b_0(v,v)}=\ell(v)$ as in [Crossing §5](Crossing.md). For $c$ nonsingular take the symplectic group on $c^\perp$ fixing $c$. For $c$ singular take the stabilizer of $c$ in the symplectic group for $b_0+\ell\otimes\ell$. It preserves $b_0$ since pairing with $c$ is still $\ell$. For $q\ge4$, a transvection on any nonzero direction in a symplectic plane belongs to its perfect special linear group. Choose two independent perpendicular directions in the full symplectic cases. In the stabilizer case use $e$ and $e+c$ for $e\in c^\perp\setminus kc$, each lying on a symplectic plane in $c^\perp$ by choosing a partner there. This includes degree four. For $q=2$ we have $n\ge7$, so even after removing a pair through $c$ the available full symplectic group has at least three pairs. It is perfect by [Quadratic §11](Quadratic.md), giving both directions there.

These exhaust the actions since the diagonal quotient is odd and the pure linear involution has the unique rescaling to unipotent form.

## 7. The two generating fours and transport

Take the four of §6 in the right side of (28). Lift it to a four $E\le C_{D'}(F)$ by odd fibers and Sylow conjugacy. Indeed $F$ lies in $J$, normalizes $D'$ and fixes the image in $M_a$ pointwise since $F\le R_a$. The action of this 2-group on every odd fiber has a fixed member. Thus $E\le K_a\cap R_b$ and $[F,E]=1$.

In either linear model the centralizers of the two independent transvections generate $S$. In the coordinates $E_{12},E_{34}$ every elementary direction with arbitrary parameter commutes with at least one except possibly $E_{41},E_{23}$. Obtain those by the commutator pairs $(E_{42},E_{21})$ and $(E_{21},E_{13})$ respectively. Elimination gives generation. Apply this also to the first two directions of (27), permuting the coordinates.

Take any $b'\in E^\#$. It is matched with $b$, and $E\le R_{b'}$ by (C1). Since $F\le K_b$ centralizes $b'$, (C1) gives $F\le K_{b'}$ with the same projected action under the common identification. The pair $a,b'$ is a crossing since $R_a\cap R_b$ is odd. We have obtained
$$
           a\in F\le R_a\cap K_{b'},\quad
           b'\in E\le R_{b'}\cap K_a,\quad [F,E]=1.
$$
The two generation assertions just proved transport on the indicated quotient groups. This proves Theorem I. Its conclusion is the hypothesis of [T08 Theorem G](../T08/05-Reciprocal.md), without claiming the separate elimination of that theorem's output here.

## 8. Uniformity

The proof takes canonical lifts and derived groups inside subgroups of the input of size $N$, with at most $N$ successive derived steps. Projection onto the two commuting direct factors is a search over pairs from the finite quotient, and fixed-fiber choices and Sylow lifts are choices in these tables. With the tag-2 row zero, rank $n-1$, prime two and exponent $f$, the matrix comparisons have $q,n\le N$ by the embedded rectangle. The polynomial and cyclic shifts in §4 have length at most $N+1$. Companion matrices, hyperbolic bases and generators use arrays of at most $(4N+4)^4$ entries over fields of size at most $N^2$. These are bounded searches and inductions in [Part I](../../OddOrder/01-arithmetic.tex). The proof uses the exact projected matching conclusions and the marked quotient isomorphisms of T08, never an isomorphism between arbitrary preimages through odd kernels.

