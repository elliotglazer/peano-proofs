# Orthogonal simple sections

**Theorem O.** Let $S$ be any indexed orthogonal simple group of type $B_r$ in odd characteristic with $r\ge3$, or of type $D_r,{}^2D_r$ with $r\ge4$. For every $S\le X\le\operatorname{Aut}(S)$ and every four-group $V\le X$,
$$
           \Delta_X(V)=\bigcap_{f\in V^\#} O(C_X(f))=1.
$$
The remaining $B$ rows are covered in [Symplectic, §5](Symplectic.md#5-matching-the-indexed-classical-models). We use the notation and [geometry theorem](OrthogonalGeometry.md) for $M,Q,B,E,S$ over $k=\mathbf F_q$. In particular $B$ is nondegenerate, the Witt index $m$ is at least three and $n=\dim M\ge7$.

Conjugate the data in $\operatorname{Aut}(S)$ so that $V$ acts by projective semilinear similitudes. Let $y\in\Delta_X(V)$. It has odd order and commutes with $V$. Except for a possible three-cycle on the families of a split eight-space, $y$ is also a semilinear similitude. We do not assume this before dealing with the three-cycle.

## 1. Centralizer tests

Write $J_f=O(C_S(f))$. We have
$$
 [C_S(f),y]\le J_f,\qquad
 [D,y]\le O(D)\ \text{ if }D\le C_X(f)\ \text{is normalized by }y .
                                                                  \tag{1}
$$
Indeed $S$ is normal in $X$, and each commutator group lies in the intersection with $O(C_X(f))$. A normal 2-subgroup of $C_S(f)$ is centralized by $y$ even if we have no independent description of its transform. It lies in $O_2(C_S(f))$, normal in $C_X(f)$ and therefore centralized by the normal odd subgroup. Also, if $D\le C_S(f)$ is normalized by $J_f$ and $O(D)=1$, then $J_f$ centralizes $D$. In that case the map $d\mapsto d^{-1}d^y$ from $D$ into $J_f$ is a homomorphism by (1). This test allows $y$ to move $D$ a priori.

We give details about the small subgroups used throughout.

* On a nondegenerate orthogonal space $A$ in odd characteristic of dimension at least three, $O(O(A)')=1$. Indeed $O(\operatorname{SO}(A))=1$ by [the reflection argument in Linear, §3](Linear.md#3-the-full-four-in-dimension-at-least-three), and the odd core of the normal subgroup $O(A)'$ is characteristic there. Every such $A$ contains a hyperbolic pair, using diagonalization and the two sets of squares in the ternary argument. The group $O(A)'$ contains (2) of [OrthogonalGeometry](OrthogonalGeometry.md#1-basic-operations-and-sylow-centres) for every singular $e$ and every perpendicular parameter $z$. Indeed scaling $e$ and a partner by $-1$ while fixing their perpendicular space inverts these operations on that space, so they are commutators by odd characteristic and additivity. We shall use the notation $t_e(z)$ of that formula.
* On spaces of the dimensions in the theorem over a subfield, including even characteristic, the corresponding derived isometry group $D$ also has $O(D)=1$. For clarity, in even characteristic and even dimension $n\ge8$ the index is at least $n/2-1\ge3$. To see the dimension bound, a nondegenerate even-characteristic form splits into nonsingular binary planes by the polar form. Any such plane represents all scalars by scaling one vector, so two planes together contain a nonzero singular vector. Split off a hyperbolic pair and continue. An anisotropic binary plane is a scaled norm plane. Normalize a first vector to norm one and a partner to have pairing one, giving $x^2+xy+c y^2$ with $T^2+T+c$ irreducible in the anisotropic case. In odd characteristic the ternary argument gives the analogous bound. Thus the elementary operations and perfectness for the subfield spaces follow from [the quadratic-space calculation](../../B5/Orthogonal.md#1-the-elementary-calculation-on-a-quadratic-space).
  
  Here is a direct odd-core check for even characteristic. The full isometry group is primitive on singular points, since the stabilizer of a point has just two further orbits, according to perpendicularity, by extension of pairs. Neither relation with equality is transitive. A hyperbolic pair has a common perpendicular singular point, and two perpendicular independent singular points have a common nonperpendicular point by adding two dual vectors. An odd normal subgroup fixing every point is trivial by the scalar test of [OrthogonalGeometry, §1](OrthogonalGeometry.md#1-basic-operations-and-sylow-centres). Otherwise it acts transitively. Then all the abelian point groups $R_e$ have the same image modulo it, by transitivity and the transformation rule for $t_e$. Since the groups generate the perfect derived group, that group would be contained in the odd subgroup, contradicting its nontrivial 2-elements $t_e(z)$. This proves the assertion for the full isometry group, hence for its derived group.

* We use these assertions also after taking a projective image, since the scalar kernel has order at most two. For a central kernel of order two the inverse image of an odd normal subgroup has a unique odd complement to the kernel by the coprime complement theorem and centrality. This complement is normal upstairs.
* In odd characteristic a semilinear similitude of $A$ of dimension at least three which centralizes the projective image of $O(A)'$ is scalar. For any singular $e$ choose a nonsingular $z$ perpendicular to the pair of $e$ and a partner. The square of $t_e(z)-1$ has image $k e$, since it acts by $v\mapsto -2Q(z)B(e,v)e$. A projective equality on such unipotents is actual equality by the eigenvalue one condition. Thus the transformation fixes all singular points. It also fixes the field parameters, by comparing the linear term
$$
                (t_e(z)-1)-\tfrac12(t_e(z)-1)^2
                     = z B(e,-)-e B(z,-)
$$
at $z$ and at its arbitrary scalar multiples. A linear similitude fixing all singular points is scalar already in dimension three. Relative to a pair $e,f$ it is diagonal on the two lines and preserves their perpendicular complement. Evaluating on $[e+z-Q(z)f]$ first makes the complement scalar with the scalar on $e$, then gives the same scalar on $f$ by a nonsingular choice of $z$.
* For a space of index at least three in either characteristic, one can instead use the groups $U_P$ on all singular planes. A semilinear projectivity centralizing the derived isometry group fixes their image planes, hence all points by intersections, and testing arbitrary scalar parameters in one $U_P$ fixes the field. This remains valid for a form defined over a subfield $k_0$ after extension to $k$, with the conclusion that the field part fixes $k_0$ and the linear part in the given subfield basis is scalar. Indeed a linear map over the larger field fixing the smaller field's singular lines has common scalar on their spanning vectors by perpendicular pairs and sums, and those vectors still span over the larger field.

## 2. A field involution

Suppose some $f\in V^\#$ has a nontrivial field projection. Let $k_0$ be the fixed subfield. A semilinear representative squares to a scalar in $k_0^\times$. After scaling by a norm preimage it squares to one and there is a basis of fixed vectors. As in [Linear, §2](Linear.md#2-three-tests-at-individual-involutions), $v+Fv$ and $a v+a^\sigma Fv$ span $v$ for the representative $F$, the field change $\sigma$ and $a^\sigma\ne a$. In this basis the coefficients of $Q$ are proportional to their $\sigma$-transforms with one common multiplier. This follows for the diagonal and mixed coefficients alike by applying the similitude identity to basis vectors and pairs of them. Rescaling $Q$ gives a nondegenerate form $Q_0$ over $k_0$.

The projective image $D$ of the derived isometry group of $Q_0$ lies in $C_S(f)$ by extension of its commutators. It is normal in $C_S(f)$, since a projectivity commuting with the field change has a matrix over $k_0$ after scaling one entry to one, and induces a similitude there. By §1, $O(D)=1$ and $C_S(D)=1$. Thus $J_f=1$ and $y$ centralizes $D$ by (1).

At split dimension eight this excludes a three-cycle on the families. The subfield form has rank at least three, and in it we can take the planes $\langle e_1,e_2\rangle,\langle e_1,f_2\rangle$ for two hyperbolic pairs. Each supplies nontrivial fixed elements in the corresponding $U_P$. Since different such groups have no common nonidentity element, these planes are fixed by $y$. They meet and are not perpendicular, excluding a three-cycle by [OrthogonalGeometry, §3](OrthogonalGeometry.md#3-the-three-families-in-a-split-eight-space). Now $y$ is semilinear in every case. Its centralization of $D$ gives a scalar linear part and a field change trivial on $k_0$ by §1, forcing $y=1$ by odd order.

Henceforth all of $V$ acts linearly.

## 3. Characteristic two

Fix a nonidentity $f\in V$. There is a representative $F=1+N$ with $N^2=0$ and $N\ne0$. This is an isometry since its multiplier has square one. Relative to $B$, $N$ is self-adjoint, as $F=F^{-1}$ and $F$ is an isometry. Put
$$
       R=\operatorname{im}N,\quad R^\perp=\ker N,\quad
       A=\{v\in R:Q(v)=0\}.
$$
Thus $R\subseteq R^\perp$ for $B$, and $A$ has codimension at most one in $R$ since $\sqrt{Q}$ is linear there. We first treat $A\ne0$.

For each $0\ne e\in A$ and $z\in R^\perp$, $t_e(z)$ centralizes $F$ since both parameters are fixed. The subgroup generated by all these transformations is a 2-group. It acts trivially on all successive factors of
$$
                       0<A<A^\perp<M
$$
with any repeated term omitted. It is normal in $C_S(f)$ since projective commutation with the unipotent $F$ is actual commutation on matrices, and $R,A$ are then invariant. Hence $y$ centralizes every such operation by (1).

**Excluding triality.** At split dimension eight, if $\dim A\ge3$, all planes of a singular three-space in $A$ give fixed $U_P$ and hence fixed planes. This precludes a three-cycle by the second test of [OrthogonalGeometry, §3](OrthogonalGeometry.md#3-the-three-families-in-a-split-eight-space). If $\dim A=1$ or $2$, then $R^\perp/A$ contains a hyperbolic pair. Indeed $A^\perp/A$ is split of dimension $8-2\dim A\ge4$, and $R^\perp/A$ is either this whole space or the perpendicular to a nonsingular vector in it. In the latter case write the vector as the sum of a hyperbolic pair with one coefficient scaled. To do this pick a singular vector not perpendicular to it, scale the pairing to one, and subtract the appropriate multiple of the singular vector to make the remainder singular. The pair's complement has a hyperbolic pair. Lifting two such singular vectors of nonzero pairing and adjoining the same nonzero $e\in A$ gives two fixed planes meeting and not perpendicular. This also excludes a three-cycle.

We may now take $y$ semilinear, and normalize its representative $Y$ to be a semilinear isometry by taking a square root of its multiplier. It preserves $R,A$ and $R^\perp$, by commutation with $f$. Suppose first that $W_0=R^\perp/A$ is nonzero. For $e\in A$ and $z\in R^\perp$, the action of $t_e(z)-1$ from $M/A^\perp$ to $A^\perp/A$ is the rank-at-most-one map
$$
                        v\longmapsto B(e,v)(z+A).
$$
Fixing each $t_e(z)$ gives
$$
           (Y e)\otimes (Yz+A)=e\otimes (z+A)
                      \qquad\text{in }A\otimes_k W_0,
$$
using the pairing for the dual of $M/A^\perp$. Varying the scalar of one nonzero parameter gives trivial field change. Equality for all nonzero choices forces common scalar $a$ on $A$ and $a^{-1}$ on $W_0$. The latter space contains a nonsingular vector for its induced quadratic form. When $A=R$ this follows by nondegeneracy. Otherwise $R/A$ itself is a nonsingular line. Thus $a^2=1$ and $a=1$.

The remaining factors of the flag are fixed as well. The action on $M/A^\perp$ is dual to that on $A$, and $A^\perp/R^\perp$ pairs perfectly with $R/A$ when the latter is present. Hence $Y$ is unipotent and $y=1$ by odd order.

If $W_0=0$, then $R=A=R^\perp$ is maximal singular of dimension $n/2\ge4$. The fixed $U_P$ for all its planes force $Y$ to preserve every line there by intersections. Testing parameters in one group gives identity field action. Thus $Y$ acts by a scalar $a$ on $A$. On the operators $zB(e,-)-eB(z,-)$ for independent $e,z\in A$, conjugation multiplies by $a^2$. Their centralization gives $a=1$, and the remaining factor is dual. This again leaves a unipotent action.

**The remaining symmetry.** If $A=0$, then $R=k z$ with $Q(z)\ne0$. The isometry formula forces
$$
                       Fv=v+Q(z)^{-1} B(z,v) z .
$$
In a split eight-space it interchanges the two maximal singular families, since for each maximal singular $D$ we have $D=D^\perp$, $z\notin D$, and $D\cap F D=D\cap z^\perp$ has dimension three. Consequently a three-cycle cannot commute with it. We may again take $y$ semilinear.

The group $C_S(f)$ fixes $z$ since it preserves the line of $z$ and is isometric in characteristic two. Its action on $z^\perp/kz$ maps onto the symplectic group of this quotient. Indeed for each nonzero vector of the quotient its coset contains a unique singular representative $e$ by bijectivity of squaring. The elements $t_e(a z)$ lie in $C_S(f)$ and induce all transvections in that direction, with parameter $a^2 Q(z)$. These generate by [Symplectic, §2](Symplectic.md#2-two-odd-core-tests). The kernel has order at most two. Its members fix $z^\perp$ pointwise since on a given coset only one vector has any specified norm. A partner of $z$ with pairing one can then change only by adding $c z$ and the norm equation gives $c+c^2 Q(z)=0$. The quotient has dimension $n-2\ge6$, so its symplectic group has trivial odd core by [Symplectic (1)](Symplectic.md#2-two-odd-core-tests). We conclude $J_f=1$, and $y$ centralizes $C_S(f)$.

On the symplectic quotient a semilinear representative of $y$ now centralizes all transvections. This forces the field change to be trivial and the action scalar by the parameters and directions. Normalize to an isometry. The scalar is then one in characteristic two. The preceding bound two applies also to the kernel in the full isometry group fixing $z$, so $y=1$. This completes every case in characteristic two.

## 4. Odd characteristic and triality

In odd characteristic choose $f\in V^\#$ with a representative $F$ having square $dI$ and multiplier $\mu$. Its adjoint for $B$ is $\epsilon F$ with $\epsilon=\mu/d=\pm1$. Call the case $\epsilon=1$ self-adjoint, and $\epsilon=-1$ skew-adjoint. We first dispose of a possible three-cycle by $y$ when $M$ is a split eight-space. Two simple tests suffice.

* If $f$ fixes a member in one family and none in another, a three-cycle commuting with $f$ is impossible. The same applies to fixed objects of any subgroup centralized by $y$.
* Two fixed planes meeting in a point without being perpendicular suffice by [OrthogonalGeometry, §3](OrthogonalGeometry.md#3-the-three-families-in-a-split-eight-space). For a subgroup containing the elementary root groups in an orthogonal summand of index at least two, it suffices that $y$ centralize those groups. Use the two planes of §2 in that summand.

**Nonsplit square.** Suppose $d$ is nonsquare. There are no $f$-fixed points since a fixed line would be an eigenline over $k$. Over $K=k[\alpha]$ with $\alpha^2=d$ acting by $F$ introduce the form
$$
                 h(v,w)=B(v,Fw)+\alpha B(v,w).                  \tag{3}
$$
It is nondegenerate, since its second coefficient is $B$. It is $K$-bilinear symmetric in the self-adjoint case. In the skew-adjoint case it is skew-Hermitian, linear in its second variable for $\bar\alpha=-\alpha$, so $\alpha h$ is Hermitian. These assertions follow by inserting $F$ in either slot.

There is a singular plane over $K$ for the corresponding form in either case. For a Hermitian four-space use an orthonormal basis and norm surjectivity on two disjoint coordinate pairs. For a symmetric four-space diagonalize $h$ with entries $a_i+b_i\alpha$. The matrix of $B$ on the underlying $k$-plane of one such coordinate has entries
$$
                   \begin{pmatrix} b_i&a_i\\a_i&d b_i\end{pmatrix}.
$$
Its determinant is $-N_{K/k}(a_i+b_i\alpha)$. The split eight-space has square determinant, so the norm of the product of the four diagonal entries is square. Hence the product is square in $K$ by cyclicity. A nondegenerate four-form of square determinant is split, since after splitting off a hyperbolic pair the remaining binary determinant is minus a square, making that plane hyperbolic. This proves the assertion.

The $K$-plane just obtained is a singular four-space over $k$ by (3), fixed by $f$. This is incompatible with having no fixed point under a three-cycle commuting with $f$.

**Split square, self-adjoint.** Write $M=M_+\perp M_-$ for the nonzero eigenspaces. If either dimension is odd the two families of maximal singular four-spaces are interchanged by $f$. To see this, after scaling $F$ negates exactly one eigenspace. It is the product of the reflections on an orthogonal basis of that space. Each reflection in a nonsingular vector $z$ sends a maximal singular $D$ to one meeting it in dimension three, since $z\notin D=D^\perp$. This gives a transposition, impossible if a commuting three-cycle exists. We need consider only dimensions $2+6$ and $4+4$.

For each block $A$ of dimension at least three let $D_A$ be the image of $O(A)'$ acting trivially on the other block. It lies in $C_S(f)$ by extending commutators and has odd core one. Every element of $J_f$ preserves both blocks since the possible permutation has order at most two. Hence it normalizes $D_A$ and centralizes it by §1. Its representative must be scalar on $A$ by §1, using the embedded unipotents. In dimension $4+4$ this leaves only scalar signs and gives $J_f=1$. If either block is split, $y$ centralizes its root groups by (1) and the second test applies. If neither is split there are fixed points in dimension four but no fixed maximal singular four-space. Indeed an invariant subspace splits over the two eigenspaces using their two projections, and each block then supplies at most one singular dimension.

In dimension $2+6$ an element of $J_f$ can be scaled to identity on the six-space. It is then an isometry on the two-space. The isometry group of a nondegenerate plane has order $2(q-1)$ or $2(q+1)$, hence order prime to $p$. For a split plane this follows from the two singular lines with reciprocal scalings. For an anisotropic plane identify it up to scalar with the quadratic norm using a diagonalization, and use norm-one multipliers followed possibly by conjugation. An isometry fixing one preserves trace and norm and thus fixes any chosen element outside the base field up to conjugation. This also proves the latter description. By the homomorphism test in §1, $y$ centralizes every $p$-element of $D_A$ on the six-space. The index there is at least two by the ternary argument, so its root groups supply the second test.

**Split square, skew-adjoint.** The two eigenspaces are totally singular dual four-spaces. They are preserved by the image $D$ of $\operatorname{SL}_4(k)$ acting naturally on one and contragrediently on the other. This group lies in $S$ by perfectness and is normal in $C_S(f)$ since even the block interchange normalizes it. Its odd core is trivial by [Linear (1)](Linear.md#1-the-automorphisms-used-here) and the central scalars of order dividing four. Hence $J_f$ centralizes $D$. As before $J_f$ preserves the two blocks. Centralizing the elementary unipotents of $D$ forces a scalar on each block, so $J_f$ is abelian. The homomorphism test from the perfect $D$ therefore gives $[D,y]=1$. But $D$ fixes maximal singular four-spaces and no point. Indeed a fixed line would have a nonzero projection affording an invariant line in the natural or dual four-space, impossible by the elementary generators.

This excludes a three-cycle in all cases, so $y$ now acts by a semilinear similitude.

## 5. Odd characteristic, the individual linear tests

We return to all the dimensions of Theorem O. For each $f\in V^\#$ and $F$ as in §4 we prove that if $y\ne1$ the following are the only possibilities.

1. $F$ is self-adjoint and $d$ is square. One eigenspace is a nondegenerate plane, the other has dimension $n-2$. The element $y$ is a nonidentity odd rotation on that plane and identity on its complement, after a scalar choice.
2. $F$ is skew-adjoint. The element $y$ is a nonscalar unit of $k[F]$ projectively. Every eigenspace of a linear representative over $k$ has dimension at most $n/2$.

**When $d$ is square**, $y$ preserves the two blocks individually by odd order. In the self-adjoint case these are orthogonal nondegenerate summands. On every summand of dimension at least three use the image of $O(A)'$ as in §4. It is normalized by $y$ since the latter acts by a semilinear similitude on each summand. By (1) and §1 the elementary unipotents force trivial field change and a scalar on $A$. There is at least one such summand. For two such summands the scalar squares must agree by the multiplier, leaving only a projective involution or identity. If a remaining block is a line, its scalar satisfies the same test. If it is a plane, normalize to identity on the larger block. The remaining matrix is an isometry of odd order of that plane, hence a rotation by the description in §4. A nonidentity such rotation has no fixed nonzero vector. This is immediate both for the nontrivial reciprocal pair of scalars and for a nontrivial norm-one multiplier. This gives (1) of the list.

In the skew-adjoint case the blocks are totally singular dual spaces of dimension $r=n/2\ge4$. The image of $\operatorname{SL}_r(k)$ acting by the dual pair is contained in $C_S(f)$ by perfectness and normalized by $y$. By (1) and [Linear (1)](Linear.md#1-the-automorphisms-used-here) elementary matrices are fixed up to central scalars. Unipotent eigenvalues remove those scalars. Testing the matrix units and all their parameters on the first block kills the field action and gives a scalar there. Its action on the dual block is also scalar by the multiplier. This puts $y$ in the algebra $k[F]$ projectively, and distinct scalars have eigenspaces of dimension exactly $n/2$.

**When $d$ is nonsquare**, return to the form (3), now on dimension $r=n/2\ge4$ over $K$. If a representative $Y$ has multiplier $c$ and $Y F Y^{-1}=bF$, it acts semilinearly over $K$ with induced field action $\rho$ taking $\alpha$ to $b\alpha$. A direct substitution in (3) gives
$$
                     h(Yv,Yw)=(c/b)\rho(h(v,w)).
$$
In the self-adjoint case, the derived group of the orthogonal group of $h$ embeds before projection in $E$ by extending its isometries to $k$ and using the coefficient of $\alpha$ in (3). In the skew-adjoint case use the special unitary group of $\alpha h$. Its isometries likewise preserve $B$ and this group is perfect by [Generators, §5](../../B5/Generators.md#5-unitary-groups), so it lies in $E$. Each corresponding image is in $C_S(f)$ and is normalized by $y$.

For the orthogonal group, (1) and §1 applied over $K$ force $Y$ to be a $K$-scalar. For the unitary group, the odd-core calculation in [Unitary, §4](Unitary.md#4-a-linear-member-of-the-four) puts the odd core of the group before projection among scalars. This remains true after projection modulo $k$-scalar isometries, by the central kernel argument of §1. Thus the unitary transvections are preserved up to $K$-scalars, and exactly by their unipotent eigenvalues. Their trace-zero parameter ratios give all base-field scalars, so $\rho$ fixes $k$ pointwise. It has odd order since some odd power of $Y$ is $k$-scalar. Hence $\rho$ is trivial. The isotropic lines in pairs of orthonormal coordinates then force $Y$ to be a $K$-scalar as well.

For the self-adjoint case a $K$-scalar preserving $h$ up to the multiplier $c$ has square in $k$, since then $b=1$ and $h$ is bilinear. Projectively this leaves at most order two. For the skew-adjoint case a non-base-field scalar has no eigenline over $k$. This completes the list.

## 6. The intersection

Suppose $y\ne1$. If any member of $V^\#$ gives case 1 of §5, a representative of $y$ has an eigenspace of dimension $n-2>n/2$. Therefore every member gives case 1. That eigenspace is unique and recovers the other eigenspace of the involution by orthogonal complementation. There is just one projective involution acting by opposite signs on these two summands, a contradiction.

Otherwise every member gives case 2. Take representatives $F,G$ of different involutions. Conjugation by $G$ takes $F$ to $F$ or $-F$, by the scalar square of $F$. The latter action inverts each projective unit of $k[F]$ by the norm identity, in the split and field cases alike. This contradicts centralization of a nontrivial odd $y$. Thus $F,G$ commute as matrices, so their product is self-adjoint since both are skew-adjoint. This contradicts case 2 for the third member and proves Theorem O.

## 7. Application and dependencies

The [geometry argument](OrthogonalGeometry.md) derives the only automorphism restrictions used here, directly from [the indexed models](../../B5/Orthogonal.md). The small-dimensional odd-core arguments used above are proved in [Linear](Linear.md), [Unitary](Unitary.md) and [Symplectic](Symplectic.md). The application is to [Cross (4)](../lifting/Cross.md#5-passing-to-an-active-simple-section). No active image can survive there, regardless of central 2-covers or the number of active components.

The finite arithmetic conventions and basic results are those of [Part I, Chapters 1](../../OddOrder/01-arithmetic.tex), [2](../../OddOrder/02-solvable.tex) and [3](../../OddOrder/03-characters.tex) at revision d569d99db39c943f120813d6bd173989c65785e9. In addition to the geometry lists we use matrices over subfields or a quadratic extension of $k$, scalar extensions of spaces of dimension at most $n$, and the tensor product in §3 of dimension at most $n^2$. For twisted descent the form over the fixed field is constructed by the given matrix calculation and may have either type. In dimension eight the count uses actual subspaces and the three connected components of a finite graph. No search over automorphism types outside the given table and its permutation group is needed.
