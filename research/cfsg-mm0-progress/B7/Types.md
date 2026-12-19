# Simplicity and characteristic two type in the classical cases

Let $K$ be one of the projective matrix groups of [Classical.md, §1](Classical.md), with $e=3$ as in [LocalRanks.md](LocalRanks.md). Then $K$ is nonabelian simple and
$$
  C_H(O_2(H))\le O_2(H) \qquad
  (H=N_K(R),\quad 1<R\le K\text{ a 2-group}).
$$
We prove both assertions directly. This checks that characteristic two type in the B7 hypothesis has the correct scope on these models, including the binary groups. This result makes no assertion about classification of all proper sections of the models.

## 1. Inheritance inside a normalizer

Say that a finite group $B$ is of characteristic two if $C_B(Q)\le Q$ for $Q=O_2(B)$. If $B$ is of characteristic two and $R\le B$ is a 2-group, then $H=N_B(R)$ is of characteristic two.

Indeed let $x\in C_H(O_2(H))$ have odd order. It centralizes $R$ and $N_Q(R)$, both normal 2-subgroups of $H$. Set $U=RQ$ and take the tower $R_0=R$, $R_{i+1}=N_U(R_i)$ up to $U$. Each step below $U$ increases order by the normalizer condition. Each term is $x$-invariant, and $x$ centralizes $R_1=R N_Q(R)$. For $i\ge1$, if $x$ centralizes $R_i$, then conjugation on $R_i$ by $y\in R_{i+1}$ agrees with conjugation by $y^x$. Hence
$$
                  y^{-1} y^x\in C_U(R_i)\le N_U(R_{i-1})=R_i .
$$
Iterating $y\mapsto y^x$ multiplies on the right by the same 2-element each time. Its odd power is one, so $y^x=y$. Thus $x$ centralizes $U$ and belongs to $Q$, forcing $x=1$. By Cauchy's theorem $C_H(O_2(H))$ is a 2-group, and since it is normal it lies in $O_2(H)$.

## 2. Finding an invariant singular space

Let $\widetilde K$ denote the matrix group before projectivization. Lift $R$ to its unique 2-group in $\widetilde K$ as in [LocalRanks.md, §1](LocalRanks.md). The inverse image of $H$ normalizes the lift. Write $F$ for the fixed space of the lift in the natural module $V$. In the linear case take $W=F$. In the alternating and hermitian cases take $W=F\cap F^\perp$. These give a nonzero proper invariant subspace, totally isotropic in the last two cases, by the orbit-counting argument there.

In the orthogonal cases let $\beta$ be the polar form and $Q$ the norm form. Again $D=F\cap F^\perp$ is nonzero. On $D$ the function $Q^{1/2}$ is a linear form, since $\beta$ vanishes there and squaring is a field automorphism. If its kernel is nonzero, take that kernel for $W$. We prove that the alternative $D=\langle v\rangle$ with $Q(v)=1$ is impossible.

Take a complement to $D$ in $F$, nondegenerate for $\beta$. Its perpendicular space $Y$ carries a faithful action of the lift, fixing just $\langle v\rangle$. If $(Y\cap v^\perp)/\langle v\rangle$ is nonzero, the lift fixes a nonzero class there by orbit counting. A representative $y$ changes by $cv$ under each element, and $Q(y+cv)=Q(y)+c^2$ forces $c=0$. This is another fixed vector, a contradiction. Thus $\dim Y=2$. An isometry of $Y$ fixing $v$ takes a vector $u$ pairing to one with $v$ to $u+cv$, where $c^2+c=0$. The only possible nontrivial action is the symmetry $s_v:x\mapsto x+\beta(v,x)v$ on $V$.

For clarity, no symmetry in a unit vector belongs to $O'$. For $g\in O$ we have $\operatorname{im}(g^{-1}-1)=\operatorname{Fix}(g)^\perp$. If $v$ lies outside that image, a solution of $s_v x=g^{-1}x$ satisfies $\beta(v,x)=0$, so the fixed space of $g s_v$ has codimension one in $\operatorname{Fix}(g)$. If $v=(g^{-1}-1)a$, then
$$
                \beta(v,a)=Q(v)=1,\qquad s_v a=g^{-1}a .
$$
Now $\operatorname{Fix}(g s_v)$ is $\operatorname{Fix}(g)+\langle a\rangle$, by subtracting a multiple of $a$ from each solution. In both cases the rank parity of $g-1$ changes upon right multiplication by $s_v$. The generation by unit symmetries in [Classical.md, §5](Classical.md) proves that this parity is a homomorphism to the group of order two. It kills the derived group, excluding the symmetry in question. Thus $W$ exists in every case.

## 3. Characteristic two of the stabilizer

Let $\widetilde B$ stabilize $W$ in $\widetilde K$ and let $B$ be its projective image. In the polar cases form the flag
$$
             0\le W\le W^\perp\le V .
$$
In the linear case omit $W^\perp$. Let $\widetilde U$ be the kernel of the action of $\widetilde B$ on all successive quotients of the flag. It is a normal 2-group by upper unitriangular block form. For its image $U$ it suffices to show $C_B(U)\le U$. In fact every lift $g\in\widetilde B$ of an element of this centralizer centralizes $\widetilde U$, since $\widetilde U$ is normal and maps injectively into $B$.

In the linear case the shears $V/W\to W$ are arbitrary. Centralization requires the transformations induced by $g$ on these two spaces to intertwine every such map. Thus both are the same scalar. To see this fact in general for two nonzero spaces, use the rank-one maps in fixed bases. Their images and kernels force both matrices to be diagonal and their intertwining equations equate every target and source entry. The common scalar here has determinant one on $V$ and disappears upon projectivization.

In the symplectic and unitary cases let $B_0$ be the pairing, linear in its second entry. For every $v\in W$ the shear $x\mapsto x+B_0(v,x)v$ lies in $\widetilde U$. Its image after subtracting the identity is $\langle v\rangle$ for $v\ne0$. Centralization therefore forces $g|_W=\lambda I$ and $\bar\lambda\lambda=1$, where the bar is trivial in the symplectic case. Duality gives the same scalar on $V/W^\perp$.

Choose a hyperbolic basis $e_i,f_i$ through a basis $e_i$ of $W$ and denote the remaining perpendicular space by $X$. For $a\in X$ use the transformation
$$
 f_i\longmapsto f_i+a+c e_i,\qquad
 x\longmapsto x+B_0(a,x)e_i\quad(x\in X)
$$
fixing $W$ and the other $f_j$. Take $c$ arbitrary in the symplectic case and $c+\bar c=B_0(a,a)$ in the hermitian case, solvable by the trace map. Substitution gives preservation of the pairing and the matrix lies in $\widetilde U$. On $W^\perp$ the difference from the identity gives the rank-one map $W^\perp/W\to W$ indicated above for $a\ne0$. These maps span the full space of maps. If $X\ne0$, the intertwining argument forces the same scalar on $X$ as well. It now preserves the form and has determinant one on $V$, so its image is trivial. In both cases $g$ lies in the product of the scalar kernel with $\widetilde U$.

In the orthogonal cases $B_0=\beta$. Take $c=Q(a)$ to get the translations of [Recognition.md, §2](Recognition.md), in $O'$. If $X\ne0$ their rank-one maps again force equal scalars on $W$ and $X$, and preservation of the nondegenerate polar form of $X$ forces that scalar to be one. The last quotient is dual to $W$. If $X=0$ the dimension of $W$ is four. For each plane in $W$ with basis $a,b$ the isometry
$$
                x\longmapsto x+\beta(a,x)b+\beta(b,x)a
$$
belongs to $\widetilde U$ by the same reference. Its difference has image the given plane. Thus $g$ fixes every plane of $W$, and by intersections every line. Its scalar on $W$ has square one by substituting in the same formula after conjugation. This again gives the identity on $W$ and its dual. Consequently $C_B(U)\le U$ in every case.

Since $U\le O_2(B)$ this proves $B$ is of characteristic two. The construction gives $H=N_K(R)\le B$, in particular $R\le B$ and $H=N_B(R)$. Applying §1 gives the claimed characteristic two type.

## 4. A criterion for simplicity

The projective point actions are faithful and primitive by [Recognition.md, §3](Recognition.md). Suppose $K$ is perfect and its point stabilizer contains a solvable normal subgroup $D$ whose conjugates generate $K$. A nontrivial normal subgroup $N$ is transitive since its orbits form an invariant partition, so $K=N P_1$. Hence all conjugates of $D$ have the same image in $K/N$. This makes $K/N$ solvable, and perfection makes it trivial. Since these groups are nontrivial, this proves nonabelian simplicity.

In the linear groups take the shears into a fixed line as $D$. Their conjugates contain all elementary row additions, and these are commutators via a third index. In the symplectic groups take the transvections in the fixed direction and the identity. These also generate by conjugation. For $q>2$ a pair scaling by $\lambda\ne0,1$ multiplies the parameter by $\lambda^2$, making each transvection a commutator. For $q=2$ all nonidentity transvections are conjugate. In a totally isotropic three-space their product over the seven nonzero vectors is the identity, since
$$
                 \sum_{v\in\mathbf F_2^3} vv^t=0
$$
by counting entries. The common abelianization image therefore has order dividing both two and seven, as required.

In the orthogonal cases use $D=R_e$ from [ModelCores.md, §3](ModelCores.md). Its generation argument by products of symmetries works for both signs. In particular the complement of a nondegenerate plane has a unit vector by polarization and scaling. For perfection, $R_e$ is additive on the complement of a hyperbolic pair. There are at least two remaining hyperbolic pairs. Elementary changes in their linear half, with contragredient action on the other half, are in $O'$ via the full copy of $\mathrm{SL}_m$ on all $m\ge3$ pairs. Taking differences of a basis vector and its transform gives every multiple of each remaining hyperbolic basis vector. On a residual norm plane a nonidentity norm-one rotation lies in $O'$ by its odd order and generation of $O$ by involutions. Its difference from the identity is invertible on the plane. Thus the parameter differences span additively, so all of $R_e$ is in the derived group of $O'$.

## 5. The unitary case of the criterion

Take the image of the full unitriangular flag kernel for $W=\langle e\rangle$ as $D$. In the notation of §3 write its elements as $n_e(a,c)$ for $a\in X$, $c+\bar c=B_0(a,a)$. The formula there describes all elements by reading off the image of $f$ and pairing with the images of $x\in X$. The parameter $a$ adds under multiplication and its kernel $a=0$ is central. The commutator parameters in this kernel are
$$
                 B_0(a,b)+B_0(b,a).
$$
They cover the whole trace-zero field $\mathbf F_q$ by nondegeneracy and surjectivity of trace. In particular $D$ is solvable. For an orthonormal basis of $X$ and any one coordinate of $a$, scale $e,f$ by $\lambda,\bar\lambda^{-1}$ with $\lambda\ne0,1$. Compensate the determinant by scaling one **other** coordinate of $X$ by $\bar\lambda/\lambda$. There is room since $\dim X\ge3$. Conjugation multiplies a parameter supported on the chosen coordinate by $\bar\lambda$, as is seen from the image of $f$. Its difference from the identity covers that coordinate. This gives every $D$ in the derived group, using the commutator calculation for the kernel.

To see generation consider any nondegenerate unitary three-space with a hyperbolic pair $e,f$ and a unit vector $h$ perpendicular to them. Its two translation groups with parameters in $\langle h\rangle$ are contained in the corresponding full radicals of the ambient space. We claim these two groups generate the special unitary group on the three-space even for $q=2$.

First they contain the swap of $e,f$ fixing $h$ by the three successive central shears in directions $e,f,e$ with parameter one. The group at $e$ is transitive on singular lines other than $\langle e\rangle$. Such a line has a representative $f+ah+ce$ with $c+\bar c=a\bar a$, obtained by the displayed translation. Hence the two groups act transitively. For every nonzero $c$ in the quadratic extension choose $a$ of norm $c+\bar c$, allowing zero. A translation at $f$ sends $e$ to $e+ah+cf$. A translation at $e$ then sends this vector to $cf$ by applying the preceding formula in reverse after dividing by $c$. The swap gives $ce$. Thus all choices of scalar on the stabilized line occur. In its stabilizer the scalar on the dual quotient is forced and then the determinant fixes the one-dimensional middle quotient as well. The remaining kernel is the group at $e$, proving the claim.

All singular lines of the ambient group are conjugate. Hence the conjugates of $D$ contain the images of the special unitary groups on all triples of orthonormal coordinates. These generate the whole projective group by [ModelCores.md, §2](ModelCores.md). This completes the criterion and the proof.

All choices here use finite lists of vectors, spaces, matrices and subgroup elements. Each normalizer tower has length at most the group order. The arguments fit the same primitive recursive bounds as in [Classical.md](Classical.md) and [Recognition.md](Recognition.md).
