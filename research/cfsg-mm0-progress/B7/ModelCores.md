# The core in the recognized matrix groups

Let $K$ be a group in [Classical.md](Classical.md). For **every** prime with $\rho_p(K)=3$ in [LocalRanks.md](LocalRanks.md), the generated core $A(P)$ is $K$. We prove this using one elementary abelian group $E$ of rank at least three at a time. Put
$$
             D(E)=\langle C_K(U):U\le E,\ |U|=p^2\rangle .
$$
Each plane extends inside $E$ and all triples there are in the same component, so $D(E)\le A(P)$ for a Sylow $P$ through $E$ by [Graph.md](Graph.md). Thus generation suffices. This proof also shows the triple graph is connected. Indeed by the Sylow argument all components are conjugate. We treat the separate exceptional matrix row $F_4(2)$ at the end by its rank.

## 1. Linear and symplectic rows

For $\mathrm{SL}_4(q)$ take the determinant-one diagonal $p$-torsion, of rank three for $p\mid q-1$. Each elementary row addition is centralized by the kernel of the corresponding diagonal ratio, of dimension at least two. These additions generate. For $\mathrm{Sp}_6(q)$ take the diagonal $p$-torsion on the three hyperbolic pairs. The same ratio argument gives the contragredient copy of $\mathrm{SL}_3(q)$ on the two halves. Each pair's $\mathrm{SL}_2(q)$ is centralized by the kernel of its coordinate character. These together generate by the transvection proof of [Classical.md, §4](Classical.md).

For the two binary linear models in dimensions six and seven take $E$ acting by independent multiplication by $\mathbf F_4^\times$ on three copies of $\mathbf F_4$ over $\mathbf F_2$. It fixes the remaining coordinate if present. Operations on one block and shears between a block and the remaining coordinate are centralized by the two unused rotations. For shears from one block to another write the binary linear map as
$$
                            x\longmapsto a x+b x^2 .
$$
All such maps occur, by counting and the polynomial root bound for injectivity in $(a,b)$. For the first term take the plane on which the target rotation equals the source rotation. For the second term take the plane on which the target rotation is the square of the source rotation. The two shears multiply by addition. Thus every elementary binary row operation lies in $D(E)$.

For $\mathrm{Sp}_8(2)$ take the four independent order-three rotations on orthogonal alternating planes. The group $D(E)$ contains the full symplectic group on any two planes by using the two unused rotations. Thus it is transitive on nonzero vectors. Combine two nonzero components at a time into one plane, then move the last one as desired, using [Classical.md, §4](Classical.md) on each four-space. Since $D(E)$ contains a transvection it contains every transvection by conjugation, and they generate.

## 2. Unitary rows

Use orthonormal coordinates. In dimension $m$ take the determinant-one diagonal group with entries in the cyclic subgroup of order $p^a$, the full $p$-part of $q+1$. Let $E$ be the elements killed by $p$ in its **projective image**. In dimension five this has rank four for every listed prime. Without a $p$-part of the scalar kernel this is immediate. For $p=5$, $a\ge2$ by LocalRanks.md. Eliminate the last coordinate, then divide each free coordinate except the first by the first. This moves the scalar kernel into the first cyclic factor and that factor still has order at least five after quotient. In dimension six at $q=2$ the rank is four by removing one determinant and one scalar dimension from six.

For any three positions the two ratios to the first of those positions are well-defined on $E$ and together have kernel of rank at least two. Hence $D(E)$ contains the projective image of the special unitary subgroup on those three coordinates. These subgroups generate.

Here are details of the last assertion, including $q=2$. The special unitary group in any two or three coordinates is transitive on vectors of a given nonzero norm, by completing orthogonal bases and correcting the determinant by a norm-one scalar on a perpendicular coordinate. In reducing a vector of norm one with more than one nonzero coordinate, take two coordinates with unequal nonzero norms if possible. Their total norm is nonzero. Otherwise the nonzero norms all agree and there must be at least three such coordinates by the total norm. Choose three. The sum of the chosen norms is again nonzero and can be represented on one coordinate. This reduces support by a special unitary operation. With one position left, a two-coordinate operation places the unit vector as desired. Reduce consecutive columns of a special unitary matrix in the orthogonal complements already obtained. The last scalar is forced by determinant. All two-coordinate operations are contained in three-coordinate groups of the original space. This proves generation.

## 3. The minus orthogonal row

For a hyperbolic pair $e,f$ with complement $X$ let $R_e$ be the group of translations $n_a$ of [LocalRanks.md, §3](LocalRanks.md), $a\in X$. Use $R_f$ with the pair reversed. These groups are contained in $K=O'$ and depend only on the respective singular lines by [Recognition.md, §2](Recognition.md).

First, $\langle R_e,R_f\rangle=K$. Indeed $R_e$ acts transitively on singular points not perpendicular to $e$, since these have representatives $f+a+Q(a)e$. The analogous statement holds for $f$. A point of the form $\langle e+f+a\rangle$ with $Q(a)=1$ joins the two orbits. A singular point in $X$ is moved to a point not perpendicular to $f$ by taking a translation along $e$ with parameter pairing nontrivially with its representative. Thus the group is transitive on singular points. It contains $R_b$ for every singular line $\langle b\rangle$ by conjugation.

For distinct perpendicular unit vectors $v,w$ put $b=v+w$, a nonzero singular vector. The product of symmetries $s_v s_w$ acts by
$$
 x\longmapsto x+\beta(b,x)v+\beta(v,x)b+\beta(b,x)b .
$$
This is in $R_b$. In fact $v$ is perpendicular to $b$ and replacing it by $v+cb$ changes neither the map nor its norm, so it may be taken in the perpendicular complement of a hyperbolic pair through $b$. If two unit vectors are nonorthogonal use an intermediate unit vector in their common perpendicular space, which is nondegenerate of dimension six. Such a vector exists by polarization and scaling. Hence all products of two symmetries occur, which suffices since symmetries generate $O$ by [Classical.md, §5](Classical.md).

For $p\mid q+1$ take a decomposition into one hyperbolic pair and three norm planes, with independent order-$p$ rotations on those planes as $E$. Each translation along $e$ or $f$ with parameter in a single plane is centralized by the two other rotations. The parameters add, giving $R_e,R_f\le D(E)$.

For $p\mid q-1$ take three hyperbolic pairs and a norm plane. Let $E$ act diagonally with independent $p$-torsion on the pairs and trivially on the norm plane. Use $e,f$ in the first pair. Translations with parameters in the norm plane are centralized by the kernel of the first character. For an eigenvector $a$ among the other four hyperbolic basis vectors, conjugation by a torus element scaling $e,a$ by $\lambda,\mu$ takes $n_a$ to $n_{\lambda\mu a}$ in the convention $g n_a g^{-1}$. This follows by substitution on $e,f,X$. Hence a plane centralizes each corresponding parameter group, and the calculation with $f$ uses $\lambda^{-1}$ instead. Again both translation groups occur.

## 4. The plus orthogonal row

For $\mathrm P\Omega_8^+(2)$ use four pairwise perpendicular norm planes over $\mathbf F_2$. Take the four independent rotations for $E$. Each unit vector is supported on one or three planes, since every nonzero entry in a norm plane has norm one. Every product of symmetries in two unit vectors of support one is in $D(E)$ by the two unused rotations and membership in $O'$.

A triple of planes identifies with the ordinary hermitian three-space over $\mathbf F_4$ with its norm regarded as the binary quadratic form. Its unitary group preserves that form and centralizes the simultaneous rotation on all three planes and the unused fourth rotation. For any unit vector $v$, the isometry multiplying $v$ by a primitive cube root and fixing its hermitian complement has order three and is in $O'$ since the orthogonal group is generated by involutions. If $v$ has three nonzero coordinates, apply this isometry with axis $v$ to a coordinate unit vector $b$. In the unitary formula
$$
                      b\longmapsto b+(\omega-1)B(v,b)v
$$
the coefficient on the original coordinate is multiplied by $\omega$ and the other two become nonzero. Thus the image has full support three. Independent diagonal rotations can adjust each of those entries to any prescribed nonzero entries. These elements lie in $D(E)$ and fix the fourth plane. Conjugating a pair product for support-one vectors now gives $s_v s_w$ for any support-three $v$ and a unit vector $w$ in the unused plane. All pairs follow by multiplication through support-one vectors, proving generation.

## 5. The exceptional matrix row

The prime-three outcome also contains the indexed group $F_4(2)$. In the manuscript this is row 9, rank field 0, $p=2,f=1$, with the integral 52-dimensional charts of [§23](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex). Let $Y$ be its fixed matrix group before taking the derived central quotient. We exhibit an elementary abelian subgroup of rank four at 3 in $Y'/Z(Y')$. This rules out a local core at 3 when $e=3$ by $P\le A(P)$.

Number the signed simple letters at parameter 1 by $x_{2i},x_{2i+1}$ for signs $+,-$ at node $i$, $0\le i<4$. They are in $Y$ since they are chart points over $\mathbf F_2$. Put $w_i=x_{2i}x_{2i+1}x_{2i}$ and $r=x_0x_1$. Form the four conjugates of $r$ by applying successive conjugations by $w_i$ in the following left-to-right digit strings:
$$
                     (),\qquad 121,\qquad 1213,\qquad 12132 .
$$
The finite verification in [f4.mjs](f4.mjs) gives four commuting elements of order three. They belong to $Y'$ because the square of $r$ is a commutator of involutions, and squaring is invertible on its cyclic group. The 81 products using exponents $0,1,2$ are distinct. Every one except the identity fails to commute with $(x_2 x_0)^2$, itself a commutator in $Y'$. This proves independence after the required central quotient.

For replay form the 48 roots by the four reflections in §23. Build the eight integral matrices $N$ using the two zero-weight transition rules and the lengths of root strings. The program checks $N^3=0$ and evenness of every entry of $N^2$ before reducing $1+N+N^2/2$ modulo 2. All subsequent products use binary columns. The conjugation search reproduces the four strings. One may use just the displayed strings for verification.

All group motions above involve finite vector and matrix lists in dimensions at most eight, apart from the fixed 52-dimensional computation. These give primitive recursive verifications with the bounded indices of Classical.md. This proves exclusion on the recognized matrix models themselves. It does not force recognition from the B7 hypotheses.
