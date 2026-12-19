# Elimination of weak closure at width four

**Theorem.** In the setting of [Width](Width.md), with $G$ nonabelian simple and $w=4$, one has
$$
                          z^G\cap Q\ne\{z\}.
$$
Thus the width-four weakly closed recognition case in the [pinned split](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Yardstones/M3aba7dc4b8a8/Definitions.lean) does not occur under these hypotheses. We prove this by eliminating the residual rows of [WeakClosure](WeakClosure.md). The argument concerns weak closure in the extraspecial group. The separate result about the generated core at 3 is in [Fusion](Fusion.md).

## 1. A constraint on the intersection

Suppose to the contrary $z^G\cap Q=\{z\}$. Put $\mathcal X=z^G$. For $x\in\mathcal X$ write $M_x=C_G(x)$, $Q_x=O_2(M_x)$, $V_x=Q_x/\langle x\rangle$, $\Gamma_x=M_x/Q_x$ and $\pi_x:M_x\to\Gamma_x$. The conjugates of the fixed data at $z$ supply the corresponding quadratic and linear actions. In particular
$$
                            \mathcal X\cap Q_x=\{x\}.                       \tag{1}
$$
Call two different vertices adjacent when they commute. By WeakClosure §1 at least one adjacent pair $x,y$ has $xy\notin\mathcal X$. For **any** such pair put
$$
 C=C_G(x,y),\quad A_x=Q_x\cap C,\quad A_y=Q_y\cap C,\quad K=Q_x\cap Q_y,
 \qquad \tau=\pi_x(y),\quad W=(\tau-1)V_x,\quad F=W^\perp .
$$
The following data are from WeakClosure §1, with $r=\dim_{\mathbf F_2} W$ and $r'$ the reversed rank.

* $r,r'\in\{2,4\}$. The space $W$ is totally singular, $F$ is the fixed space of $\tau$, and $A_x$ is its full inverse image of order $2^{9-r}$.
* $\pi_x(C)=P=C_{\Gamma_x}(\tau)$, and $\pi_x(A_y)$ is a normal 2-subgroup of $P$ of order $2^{9-r'}/|K|$.
* $K\le Z(A_x)\cap Z(A_y)$ is elementary, injecting into $W$ and the reversed moved space.

In fact
$$
                                  |K|\le4.                                \tag{2}
$$
Write $X$ for its image in $W$. For $w=(\tau-1)(a\langle x\rangle)$, $a\in Q_x$, the element $c(w)=y^{-1}y^a$ is well-defined since $A_x=C_{Q_x}(y)$ is the kernel on this parameter. It has image $w$. As in WeakClosure §4 it satisfies $c(u+v)=c(u)c(v)x^{d(u,v)}$, with $d((\tau-1)b,(\tau-1)b')=((\tau-1)b,b')$. For $w\in X$ write $c(w)=k(w)x^{f(w)}$ with $k(w)$ the unique lift in $K$. Thus $f$ is a quadratic refinement of $d|_X$. It must equal one on every nonzero $w\in X$, since otherwise $y^a=y k(w)$ is a second conjugate in $Q_y$. A quadratic function vanishing at zero and one everywhere else cannot exist in binary dimension at least three. For independent $u,v,w$ it would give $d(u,v)=d(u,w)=d(u,v+w)=1$, violating additivity. This proves (2).

## 2. Only the unitary row can remain

The common-plane rows and whole family have already been excluded in WeakClosure. In the singleton row a pair of §1 induces a double transposition by the fixed-axis obstruction there. The base rotation group $T_0$ is normal in the monomial group and $C_{T_0}(\tau)$ is a normal odd group of $P$, one independent diagonal rotation per exchanged pair. Hence $O_2(P)$ centralizes it. In the monomial group an element centralizing both rotations preserves each of the two pairs setwise, and the kernel of the action on the individual planes centralizing the rotations has odd order. Indeed on each plane an element in that kernel is a rotation. Thus $|O_2(P)|\le4$. This contradicts $|\pi_x(A_y)|\ge2^5/4=8$.

The remaining possibility in [Tori §4](Tori.md) is
$$
                         U_4(2)\le\Gamma_x\le\Gamma U_4(2).
$$
Use the Hermitian form $h$ on $\mathbf F_4^4$, linear in its first variable, with binary norm $h(v,v)$. Set $\epsilon=[\Gamma_x:U_4(2)]\in\{1,2\}$. We record the following centralizer calculations, including the actions, for later use.

If $\tau$ is semilinear, its fixed space is a binary form of the four-space, meaning a binary space whose basis is a basis over $\mathbf F_4$ as well, by Fusion §2. Since $W$ is totally singular this fixed space has nonsingular alternating form over $\mathbf F_2$. The linear centralizer is exactly its binary symplectic group by extension of scalars. The semilinear centralizer adds the commuting involution $\tau$. The symplectic group has trivial 2-core since a normal 2-subgroup has nonzero fixed space by parity and this space is invariant under the transitive group on nonzero vectors. Hence $|O_2(P)|=2$, impossible.

If $\tau$ is linear then $N=\tau-1$ is self-adjoint for $h$. It has totally isotropic $\mathbf F_4$-image $W$ and on $W$ there is a nonsingular Hermitian form $d_4(Nv,Nw)=h(Nv,w)$ as in Fusion §2. When $r=4$ the two-dimensional $W$ over $\mathbf F_4$ is its own perpendicular. The action of $P$ on $W$ contains the full $U_2(2)$ of $d_4$ by the dual basis extension, since $N$ is determined by $W,d_4$. This action is binary irreducible by independent rotations of the two orthogonal unitary lines and their interchange. By (2) the image of $K$ must therefore be zero. The kernel of the action on $W$ consists of the linear shears from a dual two-space into $W$ with a Hermitian two-by-two matrix of coefficients, of order $2^4$. This follows by writing the Gram matrix in hyperbolic blocks and imposing preservation of $h$. The image has trivial 2-core. In dimension two there are just two nonisotropic unitary lines, so the linear group is $C_3^2\rtimes C_2$ interchanging them. The optional field automorphism inverts both rotations. The normal $C_3^2$ is its own centralizer in either image, leaving no normal 2-subgroup. Hence $|O_2(P)|\le16$, contrary to $|\pi_x(A_y)|\ge32$.

Thus $r=r'=2$ in every pair of §1. The involution $\tau$ is the unique unitary transvection with given isotropic line $W=\mathbf F_4 w$,
$$
                              v\mapsto v+h(v,w)w .
$$
Indeed self-adjointness forces the nonzero scalar coefficient to be binary, and scaling $w$ does not change the formula. Its centralizer is the stabilizer of that line. There are 45 isotropic lines since the 135 nonzero singular binary vectors have three nonzero scalar multiples per line. The unitary group of order $40\cdot 24\cdot3^4=77760$ by Tori §4 is transitive on them by hyperbolic basis extension. Hence $|P|=1728\epsilon$. Its action on $W$ and $F/W$ has image
$$
                  C_3\times U_2(2),\quad\text{extended by field conjugation
                  when }\epsilon=2.
$$
Use a dual line and an orthonormal basis of the two-dimensional complement to realize these maps. The image has order $54\epsilon$ and trivial 2-core since its three independent rotations are normal as a group and self-centralizing. The kernel $R$ has order 32 and is the 2-core of $P$. Restriction of $g-1$ to $F$ induces an additive map
$$
                      R\longrightarrow \operatorname{Hom}_{\mathbf F_4}(F/W,W) .
$$
Its kernel fixes $F$ pointwise and hence adds a multiple of $w$ to a dual vector. The norm condition permits exactly two choices, $1,\tau$. Thus the map is onto by size. Applying (2) and the size of $\pi_x(A_y)$ gives
$$
         |K|=4,\qquad \pi_x(A_y)=R,\qquad K\simeq W.                      \tag{3}
$$
The last isomorphism is the natural projection. In particular the calculation of §1 gives the following identical five-element sets, using the equality $f(w)=1$ for $w\ne0$ in both directions.
$$
 \{x\}\cup y^{Q_x}=\{x,y\}\cup\{xyk:1\ne k\in K\}=\{y\}\cup x^{Q_y}.     \tag{4}
$$

## 3. Every adjacent pair has product outside the class

Suppose $x,y$ are adjacent with $xy\in\mathcal X$. The action of $y$ on $V_x$ is nontrivial by (1). Its moved space has binary dimension at least two, since a linear map has even binary rank and a semilinear involution has binary moved dimension four by the fixed basis argument of Fusion §2. As for any involution, the moved space is totally isotropic for the polar form. Thus the norm on it is linear and has a nonzero zero $w$. Choose $a\in Q_x$ so $y^{-1}y^a$ maps to $w$, and put $s=y^a$. Then $y s$ and $y x s$ are noncentral involutions in $Q_x$, so $s$ and $xs$ commute with $y$ and both pairs with $y$ have product outside the class. Here $xs=(xy)^a$ is in the class by supposition.

By §2, $\pi_y(s)$ and $\pi_y(xs)$ are distinct commuting unitary transvections. They differ since $\pi_y(x)\ne1$. Their two isotropic lines are perpendicular, since commuting with a transvection preserves its image line after subtraction of the identity and an involution acts trivially on a preserved one-space over $\mathbf F_4$. The product is linear with totally singular moved space of dimension two over $\mathbf F_4$, by the sum of the two independent rank-one maps. This product is $\pi_y(x)$. Reversing the pair proves the same conclusion for $\pi_x(y)$. In particular its moved space $W$ is now known to be totally singular of binary dimension four.

All elements of $y^{Q_x}$ commute with one another. The product of any two lies in $Q_x$ over $W$, hence has square one. Whenever $y y^a$ has nonzero image in $W$, $\pi_y(y^a)$ is a unitary transvection by §2. When the image is zero, $y^a$ is $y$ or $xy$. The latter projects to $\pi_y(x)$, already a product of two commuting transvections. Those two transvections from the previous paragraph come from $s,xs$ and commute with the whole set, since $x$ does. All the transvection directions are therefore mutually perpendicular. They span a totally isotropic space of dimension at most two over $\mathbf F_4$. Extend it to a totally isotropic plane, possible by choosing a singular line in the nonsingular two-dimensional quotient if necessary. The transvections lie in the elementary group $D$ of Hermitian two-by-two shears at this plane, of binary dimension four. Hence $D$ contains both $\pi_y(x)$ and $\pi_y(y^{Q_x})$.

There is now a binary linear map
$$
                   W\longrightarrow D/\langle\pi_y(x)\rangle
$$
sending $w$ to the image modulo $\pi_y(x)$ of $\pi_y(y^{-1}y^a)$ for any choice of $a$ over $w$. Indeed these elements before projection in $Q_x$ lie over $w$ and commute with $y$, and any two lifts differ by $x$. Multiplication of lifts gives addition modulo that same kernel. A nonzero $w$ maps to a transvection modulo the subgroup spanned by a rank-four binary action. It is therefore nonzero in this quotient. This would inject a four-space into a three-space, which is impossible.

It follows that all adjacent pairs satisfy §§1–2. In particular (3) and (4) now hold at every edge.

## 4. Neighborhoods and distance two

Write $\mathcal N(x)$ for the set of neighbors of $x$. Each of the 45 isotropic lines in $V_x$ occurs as the direction of some $\pi_x(y)$ by transitivity. Over it there are precisely the four elements $y^{Q_x}$. Indeed the zero functional of Fusion §1 implies any other lift in the class differs from $y$ by an element over $W$, hence is in $y^{Q_x}$ or $x y^{Q_x}$. The second possibility was excluded in §3. In particular $|\mathcal N(x)|=180$, and $M_x$ acts transitively there.

Two different neighbors of $x$ commute exactly when their lines are equal or perpendicular. Necessity follows from the transvection formula. For sufficiency let $y,u$ be the neighbors. Each action fixes the other's moved space pointwise, so $y^u$ projects to the same transvection as $y$. Thus $[y,u]$ belongs to $Q_x$ and its image lies in both moved spaces by the fiber description. If the lines differ the image is zero, and $y^u=xy$ is impossible, proving commutation. In one fiber the product lies over a totally singular space and again has square one.

There are 12 distinct lines perpendicular to a given isotropic line besides itself. In its three-dimensional perpendicular, quotienting by that line gives a nonsingular Hermitian plane with three isotropic lines, each lifting to four other lines. The remaining 32 are nonperpendicular. The stabilizer of the given line is transitive on each of these sets. For a perpendicular pair extend bases in the totally isotropic plane by dual vectors as in Fusion §2. For a nonperpendicular pair scale to pairing one and extend by an orthonormal basis on the complement. Hence an adjacent pair has $3+12\cdot4=51$ common neighbors. The unitary action on 45 lines is primitive. Indeed a subgroup containing a point stabilizer has orbit of that point of length a sum of subdegrees including 1, and this length divides 45 by the index formula. Neither $1+12$ nor $1+32$ divides 45.

If $x,y$ are at distance two with common neighbor $u$, then $xy$ has order three. In $\Gamma_u$ the product has order three, as seen on the hyperbolic pair scaled to pairing one where the two transvections have binary elementary matrices. Its kernel in $M_u$ is a 2-group, so the order upstairs is $3\cdot2^a$. If $a>0$ the central involution $c$ of $\langle x,y\rangle$ belongs to $Q_u$. The reflections $xc,yc$ are conjugate to $x$ or $y$ in the dihedral group by the elementary formula for conjugation by $xy$. They are neighbors of $u$ in the same respective fibers. Thus $c$ maps into both distinct moved lines and $c=u$, contradicting §3.

For the same triple define $J=C_G(x,y,u)$. We compute
$$
                  |J|=2^5\cdot54\epsilon=1728\epsilon,\qquad
                  J\cap Q_x=1.                                            \tag{5}
$$
In $\Gamma_u$ the stabilizer of the ordered nonperpendicular lines acts by one common scalar on their hyperbolic plane and as $U_2(2)$ on the complement, optionally extended by field conjugation. Its order is $54\epsilon$ and it has trivial 2-core by the same three-rotation argument as in §2. Every element lifts to $J$, since $Q_u$ is transitive on the $4\cdot4$ choices of the two lifts. Its stabilizer projects in $V_u$ to the common perpendicular of the two lines, so has order $2^5$ and index 16. This proves the order. The normal 2-group $J\cap Q_x$ must map trivially into the indicated stabilizer in $\Gamma_u$. Hence it lies in $Q_u\cap Q_x$, which projects injectively to the direction of $x$ by (3). Centralizing $y$ forces its image into the perpendicular of a nonperpendicular line. This proves (5).

In $\Gamma_x$ the image of $J$ is therefore the full stabilizer of the line of $u$, by its order and containment. Choose another common neighbor $v$ of $x,y$ adjacent to $u$ by taking a line perpendicular to both directions in $V_u$, which exists in their nonsingular two-dimensional complement. The two neighbors $u,v$ have different lines in $V_x$, since otherwise (4) places $v$ in the fiber of $x$ in $V_u$, contrary to its choice. Thus $\pi_x(C_G(x,y))$ contains the stabilizers of two different lines and is all of $\Gamma_x$ by primitivity and the absence of other fixed points for a line stabilizer.

The kernel $Q_x\cap C_G(x,y)$ lies in $Q_y$ as well since $x,y$ are conjugate inside $\langle x,y\rangle$ and every element of the kernel centralizes that group. Its image on $V_x$ is totally singular since squares in $Q_x\cap Q_y$ are trivial. It is invariant under all of $\Gamma_x$, irreducible by Tori §4. Hence the image is zero, and the kernel is trivial since $x$ does not commute with $y$. Consequently
$$
                        C_G(x,y)\simeq \Gamma_x.                          \tag{6}
$$

The group $M_x$ is transitive on vertices at distance two from $x$. First move the common neighbor $u$ by transitivity on $\mathcal N(x)$. Then $C_G(x,u)$ is transitive on the fibers at $u$ over nonperpendicular lines by (2) of WeakClosure, and on the choices within a fiber by the transitivity on pairs of lifts used in (5). Thus (6) gives 512 vertices at distance two and $Q_x$ acts regularly on them. Counting two-step paths to those vertices gives exactly
$$
                      180\cdot(32\cdot4)/512=45
$$
common neighbors for each such pair. In $\mathcal N(x)$ they have one representative of each of the 45 directions, by the full projected centralizer in (6). The symmetric assertion holds at $y$. Any neighbor of $y$ shares a fiber with a common neighbor or equals that common neighbor, so is at distance at most two from $x$. Thus each component has diameter two and size $1+180+512=693$.

## 5. There is only one component

Let $\Delta$ be a component and $H$ its stabilizer. Every element of $\mathcal X\cap H$ lies in $\Delta$, since it fixes a vertex there by parity of 693 and therefore commutes with a member. Suppose $H$ is proper and $g\notin H$. If $H\cap H^g$ has even order, let $R$ be Sylow at 2 in that intersection. It fixes vertices $x\in\Delta$ and $y\in\Delta^g$ by parity. Put $D=O_2(N_G(R))\ge R$. Since $x$ normalizes $D$, the group $D\langle x\rangle$ is a 2-group. Embed it in a Sylow 2-subgroup of $G$. That Sylow subgroup has a central involution from $\mathcal X$ by Width §1 and conjugacy. Thus $x$ and all $x^d$ for $d\in D$ are in the same component, since they commute with this central involution. Hence $D\le H$. Similarly $D\le H^g$, so $D=R$. Characteristic two type now gives $C_G(R)\le R$, forcing $x\in R\le H^g$ contrary to disjointness of the components.

Thus $H$ would be strongly embedded. For two involutions $a,b\in H$ take $b^g$ in the other conjugate. Their product has odd order, since otherwise the central involution of their dihedral group centralizes both and would lie in $H\cap H^g$. Here the centralizer of any involution in a strongly embedded subgroup lies in that subgroup by the intersection condition. Odd product order makes the two reflections conjugate, so every involution in $H$ is conjugate to $x$. But the product of an adjacent pair in $\Delta$ is an involution in $H$ outside $\mathcal X$ by §3. This contradiction proves connectedness. No earlier strong-embedding classification is needed.

## 6. The determinant test agrees at the ends of every edge

Define $D_x\triangleleft M_x$ as the inverse image of $SU_4(2)$, the determinant-one subgroup of the linear unitary group. It is proper since $\Gamma_x$ contains independent scalar rotations of the four axes. The definition transports under conjugation. Indeed we may choose it at one point and transport, since $SU_4(2)$ is normal even in the semilinear extension. At each $x$ the scalar convention on the entire four-space may be conjugated without changing the subgroup.

For adjacent $x,y$ we claim
$$
                        D_x\cap C_G(x,y)=D_y\cap C_G(x,y).                 \tag{7}
$$
Use (3) to give $K$ the structure of a one-dimensional $\mathbf F_4$-space via its image $W$ at $x$. The structure from $y$ can be made identical by conjugating the scalar convention there, since the binary automorphism group of a plane has a unique subgroup of order three and two choices of generator. The action of $c\in C_G(x,y)$ on $K$ therefore detects field conjugation in either model. A semilinear operation with nontrivial field part on a nonzero line cannot be linear. Thus either $c$ has nontrivial field part in both, or it is linear in both.

In the linear case write $\rho$ for the scalar on $K$, and $H_x,H_y$ for the two linear actions on $L_x=A_x/Z(A_x)$ and $L_y=A_y/Z(A_y)$, respectively. Here $Z(A_x)=K\times\langle x\rangle$ since the radical of the polar form on $F$ is $W$, and similarly at $y$. These two quotients are the respective unitary spaces $F/W$ of dimension two over $\mathbf F_4$. The commutator induces a perfect $\mathbf F_4$-bilinear pairing
$$
                         L_x\times L_y\longrightarrow K .
$$
Indeed $[A_x,A_y]\le K$ by normality, and both indicated centers commute with the other group. At $x$ the pairing is evaluation of the map from $R$ in §2, since the image of a commutator in $V_x$ is the difference of the vector and its transform, read in $W$. Via $\pi_x$ the kernel on $A_y$ of the evaluation-map assignment is precisely $K\times\langle y\rangle$, and the image is all $\operatorname{Hom}_{\mathbf F_4}(F/W,W)$ by (3). This proves nondegeneracy and linearity in the first variable. Reversing $x,y$ gives linearity in the second variable with the same scalar convention on $K$. The sign of the commutator is immaterial since $K$ is elementary of exponent two.

Equivariance now gives $\det H_x\det H_y=\rho^2$ by taking determinants of the pairing matrices. On $V_x$ the filtration $W\le F\le V_x$ has outer factors of dimension one acted on by $\rho$ and $\bar\rho^{-1}=\rho$. Thus $\det(\pi_x(c))=\rho^2\det H_x$, and likewise at $y$. Multiplying gives $\rho^6=1$. The two determinants are inverse and (7) follows.

## 7. A loop calculation in the noncommuting graph

Use the graph on $\mathcal X$ in which an edge joins a **noncommuting** pair. All such pairs have product order three by §§4–5. The edge from $x$ to $y$ has label $xyx=yxy\in\mathcal X$, an involution which conjugates $x$ to $y$. The reverse uses the same label. These are exactly the nonstationary steps of the conjugation action by generators in $\mathcal X$. In fact if $a\in\mathcal X$ does not commute with $x$, then $x^a$ is the third involution of their group of order six and the edge label from $x$ to $x^a$ is $a$. If $a$ commutes with $x$, then $a\in D_x$ since $a=x$ or $\pi_x(a)$ is a unitary transvection.

Each triangle of this graph has some $t\in\mathcal X$ commuting with all three vertices $x,y,u$. Indeed $y,u$ are at distance two from $x$ in the original graph, so $u=y^a$ for some $a\in Q_x$ by regularity in §4. Among the 45 common neighbors of $x,y$ pick $t$ whose direction in $V_x$ is perpendicular to $a\langle x\rangle$. Such an isotropic line exists. A singular nonzero vector itself spans one, and a nonsingular vector has a three-dimensional nonsingular perpendicular containing an isotropic vector by an orthonormal basis. The zero vector is unrestricted. Since $C_{Q_x}(t)$ is the full inverse image of that line's perpendicular, $t$ commutes with $a$, hence with $u$. Each triangle label belongs to $D_t$ since the vertices do, so their ordered product $c$ belongs to $D_t$. As the path closes at $x$, $c$ also belongs to $M_x$. By (7), $c\in D_x$.

Every set of at most four vertices has a common neighbor in the noncommuting graph. The excluded sets are the closed neighborhoods of size 181 in the commuting graph, with pairwise intersections of size at least 45 by §4. Their union has size at most $181+3(181-45)=589<693$. Hence every closed walk in the noncommuting graph has product in $D_x$ at its initial point $x$. To see this directly, removal of an edge followed by its reverse preserves the product. For length at least four replace the first three edges by a two-edge path through a common neighbor of their four successive vertices. The region between paths is a fan of three triangles. Its label product belongs to $D_x$ by the triangle assertion, cancellation on reversed internal edges and conjugating each triangle loop back along its path from $x$. Conjugation transports $D_v$ to $D_{v^g}$ for every path word $g$. Equivalently, inserting or removing a triangle changes a based loop product by multiplication by an element of $D_x$. This reduces the length and proves the assertion. Stationary steps can also be removed since their labels already lie in the corresponding $D_v$.

The subgroup generated by $\mathcal X$ is nontrivial and normal in $G$, hence all of $G$. A word in these involutions representing any member of $M_x$ is a closed walk with possible stationary steps. The preceding paragraph therefore gives $M_x\le D_x$, contradicting properness. This proves the theorem.

## 8. Scope

This proof uses finite groups and the fixed binary and unitary vector spaces, with the isolated-involution input supplied by [B3](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/ZStar.md). The neighborhood and action computations are orbit-stabilizer arguments. The loop induction is ordinary finite induction, or one can start with a shortest word for a group element of length at most $|G|-1$. The three-triangle replacements strictly decrease length. All tests on the group and conjugacy classes are bounded table operations. The fixed counts can be checked with [fusion_checks.py](fusion_checks.py). This is a paper elimination in the proposed $I\Sigma_1$ framework. Recognition when $z$ does have another conjugate in $Q$ remains separate.
