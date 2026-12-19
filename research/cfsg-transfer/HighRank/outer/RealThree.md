# Real elements of order three on the exceptional and half indices

Use the eleven rows of [FixedCells](FixedCells.md), with the matrices of [RootMatrices](RootMatrices.md) on the [v2 carriers](IntegralSaturation.md). Let $H$ be the indicated fixed group and $S=H'/Z(H')$ the certified nonabelian simple table. A real element here is one conjugate to its inverse **in $S$**. The following test uses the actual derived quotient at the Tits index as well.

**Result.** Except on the Suzuki row, $S$ contains a real element of order three. On the Suzuki row $3\nmid |S|$.

It suffices to exhibit $g,k\in H'$ with $|g|=3$ and $kgk^{-1}=g^{-1}$. Indeed $g$ cannot be central in $H'$ and its image has order three. This disposes of the central quotient without a calculation of its order.

## 1. Ordinary and graph-twisted rows

In the seven rows $G_2,F_4,E_6,E_7,E_8,{}^2E_6,{}^3D_4$, the simple nodes of each orbit $D$ are pairwise nonadjacent. Their signed rank-one groups are commuting copies or images of $\operatorname{SL}_2$ by [RootMatrices §§2–3](RootMatrices.md). Applying the successive $q$-powers to the same determinant-one matrix in these positions gives a homomorphism
$$
     \psi_D:\operatorname{SL}_2(\mathbf F_{q^{|D|}})\longrightarrow H .
$$
Indeed the signed simple-letter formula gives exactly these powers and the elementary unipotents generate the matrix group. The homomorphism is injective on either upper or lower unipotents by triangular collection. The whole image is in $H'$ by [FixedCells §4](FixedCells.md#4-passing-to-the-derived-group-with-two-small-rows-reserved), except that at $ {}^3D_4(2)$ we take the orbit of three outside nodes. There the square-scalar action at eight and conjugacy with its opposite give the same containment by [FixedCells §6](FixedCells.md#6-the-tits-and-triality-rows-at-two).

Suppose $p\ne3$ and use such a $D$. In the source over $K=\mathbf F_{q^{|D|}}$ put
$$
     A=\begin{pmatrix}0&-1\\1&-1\end{pmatrix},\qquad
     B=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
$$
Then $A$ has order three and $BAB^{-1}=A^{-1}$. The algebra $K[A]$ is $K\times K$ or a quadratic field, since $T^2+T+1$ is separable. Its unit determinants fill $K^\times$ by the product formula or surjectivity of the finite-field norm. To identify that norm, use the basis given by the first vector and its image under $A$, which realizes multiplication on the algebra. Choose $C\in K[A]^\times$ of determinant $-1$. The matrix $BC$ is in $\operatorname{SL}_2(K)$ and inverts $A$. The image of $A$ is nontrivial since $A$ is a signed pair exchange times an upper unipotent, giving the nonidentity step cell for $D$ in [FixedCells §2](FixedCells.md#2-the-relative-steps). Thus $g=\psi_D(A)$ and $k=\psi_D(BC)$ work. The argument includes $K=\mathbf F_2$.

At $p=3$ take an upper simple letter of parameter one on a fixed node $i$. A neighbouring node $j$ having odd entry $C_{ij}$ gives the torus element $h_j(-1)$ which reverses the parameter, and belongs to $H'$ by the same rank-one words. Every untwisted diagram admits such an edge, including the triple edge in $G_2$. For $ {}^2E_6$ take the adjacent fixed nodes 1 and 3 in the numbering of RootMatrices. For $ {}^3D_4$ take the central node as $i$ and the product of $h_j(-1)$ on the three outside nodes as inverter. It acts by $(-1)^{-3}=-1$ and belongs to $H'$ by the orbit formula. The nonidentity additive letter has order three in every case, also over the prime field.

## 2. Half $F_4$, including the Tits index

Work in the four orthonormal coordinates of RootMatrices §1. Put
$$
     a=e_2-e_3,\qquad d=(e_1-e_2-e_3-e_4)/2,
     \qquad x=x_a(1)x_d(1),\qquad z=x_{-a}(1)x_{-d}(1).
$$
These are the fixed letters on the outside orbit. They are involutions, exchanged by the product of the two rank-one pair exchanges. By the commuting rank-one identities $g=xz$ has order three. In fact the ordinary upper and lower transvections of parameter one multiply to the matrix $A$ of §1 in characteristic two, and the product cannot be identity since $x$ and $z$ are nonidentity opposite triangular unipotents. Since $x$ and $z$ are conjugate involutions in $H$, $g\in H'$. The element $x$ inverts $g$ but we must still put an inverter in $H'$.

Let $n\in H$ represent the square of the product of the outside and inside relative steps in that order. Such a representative exists by FixedCells §2, including at $q=2$. By the formula for $(AC)^2$ of FixedCells §6 its action on the four coordinates is
$$
                    (v_1,v_2,v_3,v_4)\mapsto(-v_3,-v_4,v_1,v_2).
$$
Thus $x'=nxn^{-1}$ lies in the product of root groups with roots
$$
               a'=e_1+e_4,\qquad d'=(e_1+e_2+e_3-e_4)/2.
$$
Both are orthogonal to $a,d$. Any two of these cross directions, allowing either sign on $a,d$, commute except for the possible short-short commutator. Indeed no positive combination using both is a root by the squared lengths, except possibly the sum of two short directions. For two such directions the sum is long. The commutator lies in this single long root group. To see the latter assertion directly, work first with the rational derivatives of RootMatrices §3. Their bracket has the degree of the sum, its two further brackets vanish by the lengths, and exponentiating gives a commutator in that one direction. The coefficient is integral since the primitive matrix of this degree divides the integral bracket in its one-dimensional rational root space. The polynomial equality reduces to characteristic two. This reasoning applies also to the negative choices and needs no value of the short-string constant.

Each of $[x,x']$ and $[z,x']$ therefore lies in one long root group. But each commutator is fixed by the half endomorphism, which sends that group to a short root group by [FixedCells §1](FixedCells.md#1-the-root-permutation-and-torus). Distinct root groups intersect trivially by triangular uniqueness and the opposite triangular forms. Hence $x'$ centralizes $x,z$. Now
$$
                              k=xx'\in H'
$$
is a product of two conjugate involutions and inverts $xz$. This resolves all the parameters simultaneously without assuming equality of the full fixed and derived groups at two.

## 3. Half $G_2$ and Suzuki

For the odd half row $q=3^{2a+1}$, $a\ge1$, the torus involution $t=h_s(-1)h_l(-1)$ belongs to $H'$ by [OddRee §1](OddRee.md#1-the-fixed-torus-involution). That proof uses conjugacy in the fixed group by the v2 torus and Lang results and even order of a nonabelian simple quotient by Part I. The last fixed layer of [FixedCells §3](FixedCells.md#3-the-relative-root-groups) is a subgroup of $U_0\le H'$ with roots $2s+l,3s+2l$. It is additive of order $q$ and its first coordinate determines it. Both simple characters of $t$ are $-1$, so it acts by $-1$ in both coordinates. A nonidentity element of this layer and $t$ give $g,k$.

On the Suzuki row, $q=2^{2a+1}$, $a\ge1$. The two cells and the torus in FixedCells give $|H|=(q^2+1)q^2(q-1)$. Since $q\equiv-1\pmod3$, this order and hence $|S|$ are prime to three.

All additional words have bounded length in the given matrix and rank-one groups. The largest parameter field in §1 is of order $q^3$, and the quadratic algebra there can be enumerated as pairs over that field. The four-coordinate and bracket calculations are in one fixed root list. The existing bounds in the cited notes cover the fixed representatives and the odd half involution. No table of real classes or simplicity theorem for a named family is used.
