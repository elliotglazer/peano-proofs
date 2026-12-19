# The affine alternatives with nonabelian orbit group

Use [§4.2b](04-primitive.md#2b-when-u-is-nonabelian), with $H$ minimal escaping, $U=U_H$ nonabelian, $P=O_2(H)$ and $H/P$ solvable. We prove that the degree-three case is impossible. For the other case we obtain a precise extension by the full isometry group in dimension four. Its elimination is in [the transfer argument](11-transfer.md).

The notation $A=YT$, $N=T\cap D$, $I=\langle U,U^c\rangle$, $W,X,E,W_1,X_1,E_1$ is that of [§2](02-pair.md). We will use $A$ even before showing that $A=M$. We know
$$
    \Phi(P)=Z,\qquad U\le Q\le P,\qquad
    E_1\text{ elementary},\qquad P=U E_1.
$$

## 1. Square and commutator formulas when $E=V$

Suppose $e=0$ and put $\mathcal K=W/V$. Identify $X/V$ with $\mathcal K$ by the displacement of $a\in U\setminus W$, so $a$ acts on $WX/V$ by $(w,x)\mapsto(w+x,x)$. As in [§6.1](06-four.md#1-squares-in-the-subgroup-of-order-64), $b\in U^c\setminus X$ acts by the opposite shear $(w,x)\mapsto(w,x+w)$. This uses only (9), (10), and the fact that $[U,U]=Z$, so applies here in every dimension. These conjugations act on $V$ by the same two shears in the basis $z,z'=z^c$.

Here is the complete square formula. On $W/V$ write $q_0(w)$ for the square in coefficients on $z$, and write $\beta$ for its polar form. On $X/V$ write $q_1(x)$ in coefficients on $z'$. Squaring on $WX/V$ has two additional bilinear terms $f(w,x),g(w,x)$ on these respective coordinates, since $[W,X]\le V$. Covariance under $a$ gives
$$
       g(w,x)=\beta(w,x)+q_0(x)+q_1(x)+f(x,x).
$$
Setting $w=0$ yields $g=\beta$. Likewise the opposite shear gives $f$ equal to the polar form of $q_1$. Thus $f(x,x)=0$ and $q_1=q_0$, proving
$$
               (w,x)^2=
       \big(q_0(w)+\beta(w,x),\ q_0(x)+\beta(w,x)\big).    \tag{40}
$$
The notation on the left means the square of any lift.

Put $R=WX E_1$. The quotient $R/V$ is the direct sum of the indicated two copies of $\mathcal K$ and $E_1/V$. Indeed $[E_1,W]\le Z$, $[E_1,X]\le Z'=\langle z'\rangle$ by (2). If $w x\in E_1$ with $w\in W,x\in X$, then $x\in W_1\cap X=V$ and $w\in W\cap X_1=V$. For $l\in E_1/V$ the commutator pairing with $W/V$ gives a functional $\ell_l$ with values in the coefficients on $z$. The pairing with $X/V$ has the same functional in coefficients on $z'$. Indeed $a$ fixes $l$ modulo $V$ and sends $(0,x)$ to $(x,x)$, while $a$ adds the $z'$ coefficient to the $z$ coefficient in $V$. Thus the square of $(w,x,l)$ in $R/V$ is
$$
 \big(q_0(w)+\beta(w,x)+\ell_l(w),\
      q_0(x)+\beta(w,x)+\ell_l(x)\big).                  \tag{41}
$$
The map $l\mapsto\ell_l$ is injective by (15). The group $N$ normalizes $W,X,E_1$ by construction. Its actions on $W/V$ and $X/V$ coincide since $[N,a]\le W$ and $W$ acts trivially on $WX/V$. These actions preserve $q_0$ since $N$ centralizes $V$. All assertions about the third coordinate in (41) use this equivariant pairing.

## 2. Degree three

Here $H/P=S_3$, $s=1$, $\dim U/Z=3$, $e=0$ by [§4](04-primitive.md). The three vectors of the orbit form a basis and are singular. Their pairwise polar products are all one by transitivity on pairs and noncommutativity. Their sum is the polar radical, with square one in binary notation, and belongs to $W/Z$. Thus $\mathcal K$ is a one-space with $q_0(1)=1$. Also $T=PX$ since $XP/P$ has order two. If $e_1=0$, $N=WX$ is abelian by (40), contradicting [the abelian-index-two exclusion](../T30/AbelianIndex.md). Hence $e_1=1$, $|P|=32$, $|T|=64$ and $N=R$. The quadratic space $P/Z$ is split nondegenerate of dimension four. Indeed $E_1/Z$ is totally singular of dimension two, and its pairing against $U/Z$ is nonsingular on the left by (15) and $[U,V]=Z$.

We have $Q=P$. Otherwise $Q=U$ and $C/Q$ acts faithfully on $Q/Z=U/Z$ by (5). The isometry group there embeds into the symplectic group of the plane modulo the radical, because the radical has order two and nonzero square so no nontrivial shear along it preserves squares. This group has order six, whereas $|T/Q|=4$.

Now $E_1$ is normalized by $M$. In fact $W_1=Q\cap D$ and $X_1=W_1^c$ are normalized by $D$; $I$ normalizes $E_1$ by (15), and $M=ID$. The normalizer in $G$ of $E_1$ equals $M$ by maximality. The group $C/Q$ is faithful on $Q/Z$ by characteristic two and $\Phi(Q)=Z$: the kernel upstairs acts by central displacements and its kernel on $Q$ lies in $Q$. Thus $C/Q$ embeds in the split isometry group of order at most $72$, as in [§4.2b](04-primitive.md#2b-when-u-is-nonabelian). Its 2-part is two. Moreover $(C\cap M)/Q$ fixes the singular vector $u$ and so is a 2-group: the stabilizer of a point on the three-by-three grid embeds in a group of order eight. Hence $C\cap M=T$. If $|C/Q|=18$, the Sylow three of order nine has a nontrivial stabilizer on the six totally singular planes of the grid. In particular some nonidentity member fixes $E_1/Z$, impossible since $N_C(E_1)\le M$. Therefore $|C/Q|=6$ and $C=H$.

Set $T_*=UX$. This has index two in $T$ by the order of $U$ and $X\cap U=V$. Every involution in $T_*$ is fused to $z$. Indeed those in $WX$ lie in $V$ by (40), and those outside $WX$ lie in $U$ by the first shear, exactly as in [§6.1](06-four.md#1-squares-in-the-subgroup-of-order-64). In $U/Z$ the only nonzero singular vectors are the three basis vectors, permuted by $H$. The two lifts of each are conjugate by commutators in $U$, so the assertion follows by $z^c\in V\setminus Z$.

Choose $t\in E_1\setminus V$. This is an involution outside $T_*$. Its centralizer in $T$ has order sixteen and derived group $Z$. In fact no $y\in P\setminus U$ is fixed modulo $Z$ by the generator of $XP/P$: on $E_1\setminus V$ it gives a nonzero displacement into $V/Z$ by (41), whereas on $U/Z$ its displacements form the line generated by the displacement of $a$, outside $V/Z$ by the shear since $[W,X]=1$. Thus centralizers of these $y$ inside $T$ lie in $P$. Every $C$-conjugate of $t$ is in $P\setminus U$, so $C_T(t)$ is Sylow at two in $C_C(t)$. Its order and commutator follow from the nonsingular form on $P/Z$, whose hyperplane perpendicular to $tZ$ has polar rank two. Since the nontrivial derived group of $C_T(t)$ is $Z$, its full normalizer in $G$ lies in $C$. The 2-group normalizer condition now gives that $C_T(t)$ is Sylow in $C_G(t)$. This excludes fusion to $z$, contradicting transfer to $T/T_*$ as in [§6.2](06-four.md#2-no-symmetric-extension).

## 3. Degree nine

Now $H/P=J\rtimes W_0$ with $J$ an elementary nine, $W_0=T/P$ acting irreducibly on $J$. By [§4.2b](04-primitive.md#2b-when-u-is-nonabelian), $F=U/Z$ is the sum of the four-dimensional moving space and at most a fixed line. The moving space is an orthogonal sum of two anisotropic planes $F_1,F_2$ permuted transitively by $W_0$. Its pairings are nondegenerate, by the transitivity on nonzero occurring weights proved there. On each plane a distinct cyclic coordinate of $J$ induces a 3-cycle. In particular the moving action of $J$ is the full group of the two independent rotations. The projection of $u$ has both components nonzero by spanning. If a trivial line occurs, it is the polar radical and totally singular, since the two nonzero plane components already give total square zero. The action of $W_0$ is faithful on the moving space, since the additional summand is fixed. In its action on the plane factors and their two distinguished nonzero vectors it embeds into the signed permutations on two letters.

There is no $W_0$-invariant totally singular plane containing the projection of $u$ in the moving space. Such a plane is the graph of a linear isometry $F_1\to F_2$ since the individual planes are anisotropic. If it is preserved, the induced action on $J$ preserves a line, namely the order-three group of the two rotations compatible with this graph. This contradicts irreducibility on $J$. Yet $E/Z$ is $W_0$-invariant and projects injectively to the moving space, since no nonzero member is in the polar radical by (11) and $[V,U]=Z$. Hence $e=0$. Now $s\le2$ implies $s=2$, $\dim F=4$, and $U$ is extraspecial of order 32. Its form is split: a graph as above is a totally singular plane. We may thus use (40)–(41), with $\mathcal K$ a split plane. For example any isometry of the anisotropic planes taking the first component of $u$ to the second gives a singular plane through $u$, and its image gives a singular line in $\mathcal K=u^\perp/\langle u\rangle$.

Since $XP/P$ is an elementary four in $W_0$ and is itself reducible in the odd two-dimensional representation by simultaneous diagonalization, $W_0$ is the full dihedral eight. Thus
$$
      H/P=\mathrm O_4^+(2)=(S_3\times S_3)\rtimes C_2 .
                                                               \tag{42}
$$
The action on $\mathcal K$ is onto its isometry group of order two. Indeed the two singular lines in $\mathcal K$ are the two graph planes through $u$ modulo $u$, and cannot both be invariant. The kernel on $W_0$ is exactly $XP/P$, since it contains this four by $[W,X]\le V$. The image from $N$ is also onto since $T=UN$.

## 4. The centralizer of the moving group and the size of $Q$

In (41) identify $E_1/V$ with a subspace $\mathcal L\le\mathcal K$ by $\ell_l(w)=\beta(l,w)$. Then
$$
      \mathcal L=0,\quad\langle h\rangle,\quad\text{or }\mathcal K ,
                                                               \tag{43}
$$
where $h$ is the unique nonsingular vector of the split plane. This follows from invariance under the interchange of the two singular lines. Put $J_z=C_P(U)$. The nondegenerate pairing on $U/Z$ represents each central displacement functional on $U$ from $P$, hence $P=UJ_z$ with $U\cap J_z=Z$. The map $J_z/Z\to\mathcal L$ is an isomorphism. Modulo $V$, the elements of $J_z$ in the coordinates of (41) are exactly $(l,0,l)$. Indeed they centralize $V$ and thus lie in $W_1$, and the coordinates displayed are precisely the solutions of commuting with $W$. Either lift adjustment needed to centralize $a$ is available in $V$. The square on $J_z/Z$ is $q_0(l)$ by (41), so $J_z$ is respectively of order two, cyclic of order four, or dihedral of order eight.

We claim
$$
                       Q=P,\qquad C=H,\qquad B=T .        \tag{44}
$$
To verify this, note that $Q/U\le P/U\simeq\mathcal L$ is $T$-invariant. Thus it too has one of the shapes in (43). The group $C/Q$ acts faithfully by isometries of $Q/Z$, by the central displacement argument of §2 since $\Phi(Q)=Z$. It contains $H/Q$, whose quotient by $P/Q$ is the group of order 72 in (42).

If $Q=U$, the bound 72 for its four-space proves the claim immediately. If $|Q/U|=2$, then $Q/Z$ is the orthogonal sum of the four-space and a nonsingular radical line by (43). Its isometry group embeds into $\mathrm{Sp}_4(2)\simeq S_6$. Indeed the induced action modulo the radical is faithful as in §2. The symplectic group has order $15\cdot8\cdot3\cdot2=720$ by counting symplectic bases. Permute six letters on the even-weight space modulo the constants with polar form the dot product. This is a faithful action since the classes of pair vectors are distinct. In $H/Q$ the order-nine group from (42) lifts to a normal elementary nine. For $|P/Q|=2$ the preimage is the direct product of the central kernel and a Sylow three, so this Sylow is characteristic there. Every elementary nine in $S_6$ is the product of the two rotations of disjoint triples by Sylow conjugacy. Its normalizer has order 72, so $P=Q$ follows.

If $|Q/U|=4$, then $Q=P$ already, and $P/Z$ is a split six-space by its orthogonal decomposition into $U/Z$ and $J_z/Z$. Its isometry group is $S_8$. To verify this, the six-space of even binary vectors on eight letters modulo constants has square form half the weight modulo two. Its polar form is the dot product and is nondegenerate on the quotient. The affine functions on the eight points of $\mathbf F_2^3$ modulo constants give a totally singular three-space. A nondegenerate binary space with a singular subspace of half its dimension is split, by choosing a basis of this subspace and adjusting its dual vectors by elements of the subspace to kill all their squares and pairings. The permutations are faithful by the pair vectors again. The order is at most $35\cdot16\cdot72=40320$ by choosing a nonzero singular vector, a singular dual and a split complementary four-space basis. The 35 count is the 70 four-subsets paired by complementation, and the 16 count follows by pairing each vector in the affine polar hyperplane with its translate by the first singular vector. This proves the isometry assertion.

It remains to exclude an enlargement of $H/Q$ inside $S_6$ or $S_8$ with the same 2-part eight. Each elementary nine in the larger symmetric group is again on two triples by its orbit sizes. The action of $H/Q$ on the union of the triples is faithful by self-centralization of the normal nine in (42), so is the full group of order 72 preserving the partition on those six letters. Suppose $C/Q$ enlarges this subgroup. If every conjugate of either triple meets a triple only by equality or disjointness, the pair of triples is preserved as there are at most eight letters. The normalizer has order 72 or 144, permitting no such enlargement.

Otherwise the conjugate triples give a larger connected component on their letters by intersection. The 3-cycles on the triples of each connected component generate its alternating group. Indeed adjoining a triple meeting an old set in two letters supplies all mixed triples on adding one new letter, by conjugation by the old alternating group and inversion, also for an old set of size three. If it meets in just one letter, conjugate it first to replace that letter by a different old letter. The two resulting triples sharing the new pair generate the alternating group on their four letters by the preceding rule, so both new letters can be added by the two-letter overlap rule. If the original two triples remain in distinct components then both components have size at least four by their interchange in $H/Q$. This gives two commuting alternating groups on four letters, with combined 2-part sixteen. If they lie in one component, its size is at least six. Size eight already gives an excessive 2-part. In sizes six and seven, $H/Q$ induces an odd permutation there by its full action on the original six letters. The action therefore contains the full symmetric group on that component, also with excessive 2-part. This proves $C=H$. Finally $B=T$ since the normal nine is regular on the nine singular points, by (16) or the two independent rotations. This proves (44).

All uses of isometry groups and permutation groups in this note concern explicitly described binary spaces of dimension at most six. Bases, triple intersections, odd-order orbits and subgroup actions are finite operations in the sense of [§1.6](01-four.md#6-arithmetic-and-provenance). The remaining transfer exclusion for (42) is [given separately](11-transfer.md).
