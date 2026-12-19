# Displacement bounds in the passive case

Keep the hypotheses of [Passive](Passive.md). For $D$ an elementary subgroup of $A=M/C_G(V)$ at two, put $r(D)=\log_2|D|$ and $d_V(D)=\dim V-\dim C_V(D)$. Then
$$
 d_V(D)\ge 2r(D)-1,\qquad
 [V,D,D]=1\ \Longrightarrow\ d_V(D)\ge 2r(D).
                                                               \tag{D1}
$$
Here $A$ is solvable, has trivial 2-core and contains no transvection. The second inequality uses additionally the unique maximal local over $C$ and the fact that $M$ is a different one. These conditions matter for the elementary group of even sign changes in three independent binary planes. In fact the inequality $d_V(D)\ge 2r(D)$ holds without the quadratic hypothesis except for the explicit four-dimensional action of §4.

## 1. The sign basis

Use the construction of [(441)](../../HighRank/quasithin/Empty-action.md). In the action of $D$ on the Frattini quotients of the Sylow subgroups of the Fitting group $F(A)$, first select a maximal independent set of signs in characteristics other than three. Complete to a basis of $D^\vee$ using characteristic three. There are at most two additional signs. Indeed $R=O_3(A)$ is the image of a Sylow 3-subgroup $R_0$ of its preimage in $M$. Its normalizer in $M$ maps onto $A$ by Sylow conjugacy. The conjugation action of $A$ on $R$ is a quotient of a subgroup of $\operatorname{Aut}(R_0)$, since any normalizer element centralizing $R_0$ centralizes its image. Now $R_0$ has elementary rank at most two. By [(449)](../../HighRank/quasithin/Empty-planes.md), the 2-subgroups of $\operatorname{Aut}(R_0)$ have at most two generators, by the cyclic index-two subgroup in a Sylow 2-subgroup of $\mathrm{GL}_2(3)$. This also bounds elementary 2-sections by Sylow lifting. The case $R=1$ needs no bound.

Use the dual basis $a_i$ of $D$, with corresponding nonidentity odd prime-power elements $x_i\in F(A)$ inverted by $a_i$ and centralized by all other basis elements, as in (441). When adjoining $a_i$ to a subset of the other basis elements, the codimension increases by at least one, and by at least two if the prime is not three. Indeed the preceding fixed space in $[V,x_i]$ is nonzero, $x_i$ acts fixed-point-freely on it, and $a_i$ inverts that action. On any such space $W$, the rank of $a_i-1$ is at least $\dim W/2$. The fixed spaces of $a_i$ and its conjugate by $x_i$ meet trivially, since their product acts as $x_i^{\pm2}$. If the prime is at least five, a binary space of dimension at most two cannot support this action. Adjoin first the at most two basis elements selected at three. The first of them costs at least two by absence of transvections. This proves the first inequality and reduces the second to the case of two of these basis elements $a,b$ with
$$
          d_V(a)=d_V(b)=2,\qquad d_V(\langle a,b\rangle)=3 .
                                                               \tag{D2}
$$

## 2. Small rotations

We give an elementary fact about a finite 3-group $R$ of binary matrices. All its elements of displacement rank two commute with one another. To see this, extend scalars to a finite field containing the roots of unity of order $|R|$. One may use degree $\varphi(|R|)$ for $|R|>1$. Decompose by averaging into irreducibles. Each nontrivial irreducible occurring has a different Frobenius twist also occurring. Indeed in the image of $R$ on the irreducible, a central element of order three acts by one primitive cube root on the whole space, by its eigenspaces. The other primitive root acts on the twisted module. Applying coefficient squaring to vectors in the original binary basis realizes this twisted module in the same ambient scalar extension. Thus a rank-two element in the original representation acts with rank at most one on each irreducible.

For completeness each irreducible has a basis permuted up to scalars by $R$. Work in its faithful image. If abelian it has a common eigenvector. Otherwise take a noncentral element central modulo the center and generate an abelian normal subgroup with the center. Its simultaneous eigenspaces are permuted transitively by irreducibility, with at least two since the subgroup is not scalar. Each is irreducible for its proper stabilizer, since translating a proper nonzero submodule and summing would contradict irreducibility. Apply induction to the stabilizer and translate a basis. In such a basis a 3-element with nonidentity permutation moves at least three positions cyclically, giving displacement rank at least two on that orbit. Thus elements having rank at most one on each irreducible are simultaneously diagonal in the chosen bases. This proves commutation over the original field.

Each nonidentity rank-two 3-element acts with order three on its moving plane and trivially on its fixed complement. For two commuting ones, if the second acts nontrivially on the first moving plane, that exhausts its moving dimension and the cyclic groups coincide. Otherwise each fixes the other's plane. Therefore the rank-two elements in $O_3(A)$ give a normal product $R_*$ of independent order-three rotations in planes permuted by $A$. The decomposition into these planes and the common fixed summand is direct by the commuting averages. There are at most three planes by [B6 Lemma 2](../../B6/B6.md) applied to a Sylow lift of this elementary 3-section.

## 3. Quadratic actions

Assume (D2) with $[V,\langle a,b\rangle,\langle a,b\rangle]=1$. Write $x,y$ for the odd elements above for $a,b$. On $W=[V,x]$, $b$ centralizes $x$ and fixes $[W,a]$ pointwise. The $x$-translates of $[W,a]$ span $W$, since their span contains the displacements of $a$ and of its conjugate by $x$, hence the displacements of $x^2$. Thus $b$ fixes $W$. By (D2), $a$ has rank at most one on $W$ since $W\le C_V(b)$. Consequently $\dim W=2$ by the inversion estimate and the nontrivial odd action. Likewise $[V,y]$ is a plane fixed by $a$. These are distinct planes in §2.

Write $k$ for the number of planes of $R_*$. If $k=2$, its fixed complement is nonzero since on the two planes the pair $a,b$ has common fixed codimension just two. If $k=3$, the image of $T$ has at least two orbits on the planes. In either case each separate rotation fixes some nonzero vector of $Z=C_V(T)$, using either the complement or the sum of fixed vectors on another orbit. More explicitly, choose one nonzero vector in each plane so that $T$ permutes the chosen vectors. Such a choice exists by starting on each orbit with a nonzero vector fixed by the 2-group stabilizing its plane. Since the rotations are independent and transitive on the three nonzero vectors of their planes, $A$ is the product of $R_*$ and the subgroup preserving this choice. The latter subgroup fixes the sum of the chosen vectors, a nonzero element of $Z$.

Every element of $M$ fixing a nonzero member of $Z$ lies in $M_c$, since the centralizer of that member is a full 2-local containing $C$. The preceding products therefore give $M\le M_c$, a contradiction. This proves (D1).

## 4. The only possible loss of one

Suppose $d_V(D)<2r(D)$, and take $a,b,x,y$ as in (D2), without assuming quadratic action. The 3-group $R=\langle x,y\rangle$ is normalized by $a,b$.

First $R$ is abelian. Otherwise in a splitting field as in §2 there is an isotypic component corresponding to a nonlinear irreducible. Its dimension is at least three, by the monomial proof in §2 since the orbit giving an irreducible has 3-power length. The two involutions cannot move such a component to another one, by their rank two. Both involutions act nontrivially on every nonlinear component, since the first inverts $x$, the second inverts $y$, and neither generator can have trivial image in a nonlinear irreducible for their generated group. Such a component and its distinct Frobenius twist already cost both involutions their full displacement ranks. Thus the two involutions act trivially on the sum of the remaining isotypic components, and their joint fixed codimension is even since the two costs on the paired components agree by Frobenius. This contradicts (D2). In using isotypic components, every irreducible submodule lies in the sum of the irreducible summands isomorphic to it, by projecting to the summands and using simplicity.

Consider the common eigenspaces of $x,y$. If no weight is nontrivial on both, their moving spaces are disjoint. The involution $b$ acts trivially on $[V,x]$, since its rank is at most one there after accounting for $[V,y]$, and any nonzero displacement space in $[V,x]$ would be $x$-invariant and have dimension at least two. Similarly $a$ acts trivially on $[V,y]$. By (D2) the ranks on the respective moving spaces sum to at most three. The ranks on each must be one, since if one is two this leaves no rank for that involution on the common fixed summand, where the other still has rank at least one. Thus both are rank-two rotations and §3 gives a contradiction, since the common fixed summand of these two rotations is nonzero.

If some weight is nontrivial on both, the independent inversions give four distinct weights. They exhaust the dimension moved by either generator by the inversion estimate, and each occurs once. Frobenius permutes them, so squaring either nonidentity eigenvalue in that weight gives its inverse. Both generators therefore have order three. The products $xy$ and $xy^{-1}$ give separate rank-two rotations, as seen on these four weights. As in §3 we must have precisely the two planes and no complement. The normal subgroup $R_*$ is the full product of the rotations in these planes, so $A$ embeds into the full wreath product of the two $\mathrm{GL}_2(2)$ actions. The Sylow group of $A$ contains a conjugate of $\langle a,b\rangle$ of order four. Its order cannot be eight by absence of transvections. Therefore
$$
   |V|=16,\qquad A=C_3^2\rtimes C_2^2,\qquad
   T/P\simeq C_2^2\ \text{acts regularly on a binary basis of }V .
                                                                  \tag{D3}
$$
Indeed choose coordinates matching the two planes by an involution interchanging them, which exists since the two sign changes separately are forbidden. The remaining involution preserving the two planes must be a simultaneous sign. Take the basis of each plane interchanged by its sign, with the second basis transported from the first. This gives the claimed regular permutation action, in particular $|Z|=2$.

## 5. Equality for a quadratic subgroup

For a nontrivial quadratic $D$ with $d_V(D)=2r(D)$ we have
$$
  \dim[V,D]=2r(D),\qquad
  D\text{ has a basis }a_i\text{ of rank-two involutions with }
  [V,D]=\bigoplus_i [V,a_i].                                    \tag{D4}
$$
First (D1) in the quadratic case applies to the dual space, giving $\dim[V,D]\ge 2r(D)$. In fact the sign argument is unchanged. If the dual has the exceptional two rotations in §3, their primal actions are the corresponding rotations and the same invariant plane decomposition and contradiction in the original space apply. The existence of a complementary summand and the permutation of the planes are unaffected by duality.

For $r(D)=1$ the claim is immediate. Otherwise $\dim V\ge 4r(D)\ge8$ by quadraticity. There cannot be a rank-two rotation in $O_3(A)$. Indeed all those rotations have at most three independent moving planes, and their normal product has nonzero fixed complement in this dimension. The last argument in §3 then applies even for just one such plane. Now for every basis element $a_i$ of §1, the inverted element $x_i$ has moving space of dimension at least four, since a nonidentity odd action of rank less than four inverted by an involution would have dimension two by the inversion estimate (the two opposite fixed spaces are disjoint and the rank of an involution is at most half the dimension). It would be a rank-two rotation in the 3-core. All other basis involutions centralize $[V,x_i]$ pointwise by the quadratic argument of §3, so $a_i$ costs at least two in any order. Starting with each chosen member proves it has rank exactly two by the equality hypothesis. The sum of their displacement images contains every displacement of $D$ and has dimension at most $2r(D)$. This proves (D4).

