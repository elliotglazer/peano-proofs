# Independent rotations in arbitrary width

**Theorem.** Suppose the B8 group has an extraspecial $\mathrm{GF}(2)$ witness $M,B$ of width $w\ge5$ as in [Width](Width.md) and
$$
                              e_3=w .
$$
Write $Q=O_2(M)$, $Z(Q)=\langle z\rangle$, $V=Q/\langle z\rangle$ and $\Gamma=M/Q$. Then $M=C_G(z)$, and the weak core at 3 contains $M$ and lies in **no** 2-local. The local action admits the following orthogonal direct sum decomposition. Write the dimensions in units of binary planes.

| Block size $k$ | Independent subgroup on that block contained in $\Gamma$ | Upper bound on its stabilizer's action |
|---|---|---|
| 1 | $C_3$ | $S_3$ |
| $k\ge3$ | $U_k(2)$ | $\Gamma U_k(2)$ |
| $k\ge3$ | $\Omega_{2k}^{(-1)^k}(2)$ | $O_{2k}^{(-1)^k}(2)$ |

The independent subgroups act trivially off their own blocks. The group $\Gamma$ permutes blocks of the same size and row. The form on each block is the orthogonal sum of $k$ anisotropic binary planes. This result uses no classification theorem for linear groups.

## 1. Plane rotations and the coordinates

By Width §1, $M=C_G(z)$ and $V$ has nonsingular binary quadratic form $q$ from squares, with alternating polar form $(\ ,\ )$ from commutation. The faithful action of $B$ is at equality in the character bound there. Thus $V$ splits into $w$ binary coordinate planes $E_i$ with independent rotations. The planes are perpendicular by the independent rotations and hence nonsingular. Each is anisotropic since all three nonzero vectors have the same norm. Let $T$ be this product of rotation groups in $\Gamma$.

For any norm-one vector $a$ write $s_a:b\mapsto b+(b,a)a$ for the orthogonal symmetry. On an anisotropic plane the two rotations are $s_a s_b$ and its inverse for any two distinct nonzero vectors $a,b$ of that plane. Let $\mathcal D$ be the set of anisotropic planes whose rotations, extended by identity on the perpendicular, belong to $\Gamma$. This set contains the $E_i$, and is invariant under $\Gamma$.

Consider a parameterization of a plane $D\in\mathcal D$ by an injective binary linear map $u:\mathbf F_2^2\to V$. Its coordinate maps $u_i$ are zero, rank one or isometries of anisotropic planes. The number of isometries is odd by the polar form. Its support consists of the nonzero maps. We show that any support of size above one is connected by triples of coordinates on which the generated group contains $U_3(2)$ or $\Omega_6^-(2)$.

## 2. A rank-one coordinate gives orthogonal triples

Let $u_i$ have rank one, with image spanned by $p\in E_i$. Choose $a\in E_i$ distinct from $0,p$. Under the orthogonal projection to $D$ the vector $p$ projects to zero, and $a$ projects to the nonzero vector in $u(\ker u_i)$, by pairing with the two basis vectors in $D$. Thus the two rotations of $D$ fix $p$ and send $a$ to $a+u(b)$ for the two possible $b$ with $u_i(b)=p$. Indeed on a binary anisotropic plane the differences between one nonzero vector and its two rotated images are the other two nonzero vectors. Put $v=u(b)+p$. It is singular, has support outside $i$, and the rotated $E_i$ is
$$
                            \langle p,a+v\rangle .
$$
For each other support position $j$ of $D$, at least one of the two choices gives $v_j\ne0$, since the two input vectors $b$ span.

The new plane gives $s_{a+v}s_p\in\Gamma$. Multiplication by $s_p s_a$ gives $s_{a+v}s_a$. Conjugating by $T$ permits any nonzero $a\in E_i$ and any entries of $v$ with the given support. Choose two positions $j,k$ in that support, possible whenever it is nonempty since it is even. Let $v'$ differ exactly at these two positions without introducing zeros. Then $(v,v')=0$. The product
$$
                    (s_{a+v}s_a)(s_{a+v'}s_a)=s_{a+v}s_{a+v'}
$$
sends $E_i$ to $\langle a,c+v+v'\rangle$ for any $c\in E_i-\{0,a\}$, by the two pairings with $c$. Repeating the plane argument above gives every $s_{b+d}s_b$ with $b$ nonzero on coordinate $i$ alone and $d$ supported exactly on $j,k$.

In the six-space on $i,j,k$ we therefore have $s_c s_{c'}$ for any two norm-one vectors with nonzero $i$-coordinate. Indeed each such vector is on axis $i$ or has support three, and we may insert paired copies of the symmetries on axis $i$. For a norm-one vector $y$ on axis $j$ or $k$ alone choose a full-support vector $c$ pairing to one with $y$. Both $c$ and $c+y$ have full support. The available element $s_c s_{c_i}$ fixes $c$ and sends $c+y$ to $y$, identifying $c_i$ with its single-coordinate vector. Conjugating $s_{c+y}s_c$ gives $s_y s_c$. This proves that the group on the triple contains every even product of symmetries, hence $\Omega_6^-(2)$ by [Tori §4](Tori.md). It includes the ordinary swaps of coordinates, since each swap has binary difference rank two. Every position of the original support is connected to $i$ by such triples.

## 3. Full coordinate maps give unitary triples

Suppose all nonzero $u_i$ are invertible, so the support has odd size $d$. Choose orientations identifying these planes with $\mathbf F_4$ so that $D$ is the line through the all-ones vector $a$ on this support. A coordinate rotation is multiplication by $\omega$ with $\omega^2+\omega=1$. The plane rotation of $D$ taking $a$ to $\omega a$ is
$$
                   b\longmapsto b+\bar\omega h(b,a)a,
                \qquad h(b,a)=\sum_i b_i\bar a_i .
$$
Indeed the binary norm is $h(b,b)$ and the binary perpendicular of the line equals its Hermitian perpendicular. Coordinate rotations yield the line through $b$ with entries $\omega$ on any selected three of the $d\ge3$ positions, one on the others of the support. Then $h(b,a)=\omega$, and the displayed rotation sends it to $b+a$, supported exactly on the selected three. Thus every triple in the support admits the diagonal unitary line and all its coordinate rotations.

On such a triple the plane rotations generate $U_3(2)$. For clarity, coordinate rotations permit all phases. If $R$ rotates the third axis by $\omega$ and $S$ rotates the all-ones line by $\omega$, applying $R,R,S,R,R,S$ in order swaps the first two axes. This is checked on a basis or by [tori.py](tori.py). Permuting the roles gives all swaps. The group is transitive on norm-one vectors. The all-ones line rotation sends an axis vector to a full-support vector, and phases give every such vector. The stabilizer of an axis vector in the full unitary group acts as $U_2(2)$, already present by permutations and phases since the only norm-one vectors of two coordinates have support one. This proves the assertion.

## 4. Coherent coordinates on each block

On the coordinate indices take the graph connecting indices in a common triple obtained in §§2–3. Equivalently, use the components generated by co-occurrence in supports of $\mathcal D$, by those sections. Every component has size one or at least three. Its coordinate sum is intrinsic up to permutation by $\Gamma$. Indeed on $\mathcal D$ itself join distinct nonperpendicular planes. Each plane is adjacent to or equal to every coordinate plane of its support by nondegeneracy of the latter, and disjoint supports are perpendicular. Thus the spans of the resulting components of planes are exactly the coordinate sums in question.

In a component of size $k\ge3$, each edge admits a transposition of the two coordinates via some isometry of the planes, acting trivially elsewhere. In §2 this follows from the orthogonal triple, in §3 from the unitary triple with the chosen local orientations. Choose a spanning tree and identify all coordinate planes with one fixed copy of $\mathbf F_4$ by its edge isometries, starting at any root. These tree transpositions are ordinary swaps in the resulting coordinates, so all coordinate permutations belong to the group. For example a transposition of the ends of a path is obtained by conjugating its last transposition by the preceding ones.

If any orthogonal triple occurs, conjugation gives all orthogonal triples. Their independent action generates $\Omega_{2k}^{(-1)^k}(2)$. To see this, all even products of symmetries on vectors of support one or three belong to the group. Join two such vectors through chosen single-coordinate vectors in their triples and use any triple containing the two single coordinates. The group generated by the individual short symmetries is transitive on **all** norm-one vectors. Indeed acting in an occupied triple by its orthogonal group can reduce the support by two, and supports are odd. Thus it contains every symmetry by conjugation, and its even products give $\Omega$ by the dimension-independent argument in Tori §4. In particular the required lower bound uses generators of support at most three.

Suppose no orthogonal triple has yet occurred. For any unitary triple from §3, its orientations relative to the tree coordinates involve independent field conjugations and phases. Remove the phases by $T$. If the three orientations are not all the same, the planes on its diagonal include, in a suitable order and after a common parameter conjugation, the one parameterized by $(\bar a,\bar a,a)$. The swap of an oppositely oriented pair in the triple group followed by its ordinary tree-coordinate swap acts by simultaneous field conjugation on that pair. Ordinary permutations hence give this on any pair, supplying the ordinary diagonal plane as well. Rotating $(\bar a,\bar a,a)$ at the ordinary diagonal plane gives
$$
                (\bar a+\bar\omega a,\ \bar a+\bar\omega a,\ \omega a).
$$
The first two coordinate maps have rank one. Section 2 now gives the orthogonal triple. Consequently in the absence of any orthogonal triple all available triples are coherently unitary. Every plane of $\mathcal D$ in the block is then a unitary line. For larger pure supports this follows by testing the orientations on every three positions as in §3. A mixed support has already been ruled out by §2.

The coherent unitary triples on all sets of three coordinates generate $U_k(2)$. They can reduce odd support to one by acting on three occupied positions. After aligning one unit vector the same argument applies on the remaining coordinates, down to dimension two where phases and permutations suffice. Conversely every block stabilizer permutes the set of unitary lines in $\mathcal D$ and hence normalizes the group generated by their rotations, namely $U_k(2)$. Its center consists exactly of global scalars by independent rotations and coordinate permutations. Normalizing the order-three center gives a linear or semilinear transformation over $\mathbf F_4$, preserving the Hermitian form up to the field part by trace polarization. This gives the claimed upper bound. In an orthogonal block every anisotropic plane has its rotations in $\Omega$. This distinguishes the blocks of the two rows even for equal $k$, since a plane of the type in §2 exists on any three coordinates and is not a unitary line. More explicitly the unitary planes form a proper subset of all anisotropic planes on a block with these coordinates, so the two cardinalities differ. This proves the table.

## 5. The weak core contains the local subgroup

Choose $P\in\operatorname{Syl}_3(G)$ containing a Sylow 3-subgroup of $M$ through $B$. Put $H=A(P)$ in the notation of [B7](../B7/Graph.md). Then $Q\le H$ by generation by hyperplane centralizers. A member of $\Gamma$ centralizing a rank-two subgroup of $T$ has all its lifts in $H$. Indeed the two lifts of that rank-two subgroup, the one in $B$ and its conjugate by a given lift of the member, are Sylow in the same inverse image and conjugate by $Q$. After adjusting by $Q$ the given lift normalizes the subgroup in $B$, a qualifying subgroup for $H$. Thus the preimage of every independent factor in the table belongs to $H$, since its generators supported on at most three positions centralize $w-3\ge2$ coordinate rotations.

Moreover $\Gamma$ is generated by those factors together with $N_\Gamma(T)$. Given any member permuting the blocks, on each target block one may compose by an element of the independent factor so that the map from its source block takes coordinate planes to coordinate planes. For a unitary map this follows by the linear and semilinear description, and for the orthogonal group by the index-two result of Tori §4, since the other coset is represented by a single-coordinate symmetry. These descriptions apply to maps between equal blocks by identifying their chosen coordinates. The result normalizes $T$. Its lifts can be adjusted by $Q$ to normalize $B$ by the same Sylow argument. Hence $M\le H$.

If $H$ lies in a 2-local, maximality of $M$ gives $H=M$. By the component description of B7 every elementary abelian triple in $M$ belongs to the component of the triples of $P$. Indeed Sylow conjugacy in $M$ first carries it into $P$ and $M$ stabilizes that component. Thus for $g\notin M$ the intersection $M\cap M^g$ has 3-rank at most two, as a common triple would put $g\in H$. In particular
$$
             r_3(C_M(t))\le2\qquad(t\in z^G-\{z\}) .                       \tag{1}
$$
Here no assertion about extending arbitrary planes to triples in $M$ is needed.

## 6. Contradiction by fusion

Take $t\in z^G\cap M-\{z\}$, and use $\tau=tQ$, $W=(\tau-I)V$, and the sign $\lambda$ of [Fusion §1](Fusion.md). Suppose $\lambda=0$. Then $W$ is totally singular. We claim
$$
                 r_3(C_\Gamma(\tau))\ge \lceil w/2\rceil .
$$
For each exchanged pair of blocks of size $k$, one gets $k$ independent rotations by the diagonal copy of a coordinate torus, transported between the two blocks by $\tau$. On a fixed singleton the action must be trivial since the moved space is totally singular. For a fixed larger block we use the calculations of Fusion §2.

* On an orthogonal block of size $k$, let $r$ be the binary moved dimension. The form $d(Na,Nb)=(Na,b)$ for $N=\tau-I$ is nonsingular alternating, so $r$ is even. The action on a totally singular dual pair supplies $r/2$ symplectic rotations centralizing $\tau$. The complement has binary dimension $2(k-r)$ and sign $(-1)^k=(-1)^{k-r}$, so it is an orthogonal sum of $k-r$ anisotropic planes by the cancellation argument of Tori §4. Their rotations centralize $\tau$ too. All these odd-order elements belong to $\Omega$.
* In a unitary block with linear action let $s$ be the unitary moved dimension. Using the induced Hermitian form on that moved space and a totally isotropic dual gives $s$ independent simultaneous scalar rotations on the resulting hyperbolic pairs. The complement contributes $k-2s$ more. For a nontrivial field part the fixed space is a nonsingular alternating binary form by total singularity, giving $k/2$ independent symplectic rotations extended linearly. All these elements lie in the independent unitary factor.

Thus each orbit of blocks contributes at least half its size in coordinate planes, proving the claim. The index-at-most-two assertion of Fusion §1 and lifting an odd group through a 2-kernel now contradict (1) since $\lceil w/2\rceil\ge3$. We conclude $\lambda\ne0$. Hence $t$ and $tz$ are conjugate by an element of $Q$. By conjugating, products of distinct commuting conjugates of $z$ are again conjugate to $z$.

There can be no second conjugate in $Q$. A noncentral involution in $Q$ maps to a nonzero singular vector, of even support. At support two the other $w-2\ge3$ independent rotations centralize its lift by parity on its two lifts, contradicting (1). At larger support rotate just two occupied coordinates. The product of the two conjugates has singular image of support two and hence is an involution. The commuting product condition gives the same contradiction.

For any $t$ from the start of this section, every nonzero vector of $W$ therefore has norm one. A nonzero singular vector would give a noncentral involution $t^{-1}t^a\in Q$ for some $a\in Q$, and the product condition would put it in $z^G$. Since $\tau\ne1$ and the norm on $W$ is linear, $W$ is a nonsingular line in the sense of having a unique nonzero vector of norm one. The three-point argument of [Fusion §4](Fusion.md) now applies verbatim with fixed-space kernel dimension $2w-2>w$. Its inputs are the commuting product condition, weak closure in $Q$, and the rank-one conclusion for both directions of the pair. It forces an abelian subgroup of $Q$ projecting to dimension $2w-2$, impossible. Thus $z$ commutes with no other conjugate, contradicting [B3](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/ZStar.md) in a nonabelian simple group. This proves the weak-core exclusion.

The coordinate manipulations use arrays bounded by the input space, paths in a graph of at most $w$ indices, and generation by finite lists of plane rotations. The proofs in §§2–4 need no enumeration in varying dimension. The [checks](saturated_checks.py) independently test the triple identities, trimming of mixed supports, and pure diagonal construction in small dimensions.
