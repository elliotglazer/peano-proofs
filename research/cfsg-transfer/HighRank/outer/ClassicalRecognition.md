# From signs to recognition in all odd classical families

## 1. The normalizer

This concludes the theorem in [ClassicalCharts §1](ClassicalCharts.md), after [ClassicalPairs](ClassicalPairs.md) and [ClassicalAssembly](ClassicalAssembly.md). We have a perfect group $J$ with odd center and simple quotient $S(\widehat V)$, $\widehat V=V\oplus D$ of dimension $m=n+c$ with $1\le c\le16$. The involution $t$ acts by the sign on $D$ and
$$
 N=N_G(J)\ge H_t,\qquad |C_G(J)|\text{ odd},\qquad N/J\text{ solvable}.
$$
The last assertion uses Part I and solvability of the outer group in the indicated large dimensions, since an automorphism of $J$ trivial on its simple quotient is trivial by perfectness. At every sign $r$ of $J$, meaning the unique involution over the sign on any hyperbolic or ordinary sixteen-space,
$$
             H_r\le N,\qquad L_r\triangleleft H_r,             \tag{1}
$$
where $L_r$ is the perfect subgroup in $J$ on the complementary space. Every conjugation carrying one sign of $J$ to another belongs to $N$ by ClassicalAssembly (7).

We prove that
$$
                      H_y\le N\quad(y\in N,\ |y|=2).           \tag{2}
$$
Here $y$ may involve a field or graph change. The argument extends [TypeARecognition](TypeARecognition.md). We give the full support checks, including the possible two fixed orthogonal factors of equal dimension and different orders.

## 2. A natural block and its small signs

Fix $y$ as in (2). It induces a nontrivial involution on $J/Z(J)$ by oddness of the centralizer. Take a natural fixed block $W$ of largest dimension $d\ge m/2$ from [TypeAFactors §3](TypeAFactors.md). In a split decomposition into equal dimensions take one of the two blocks, choosing the one with larger simple order when the orders differ. Write $B$ for the terminal derived lift in $J$ of the special group on $W$. It is a component of $C_J(y)$. Indeed the preimage has central kernel over that perfect image and $y$ acts on the lift by central displacement, hence trivially. The special image is subnormal in the fixed group by the block description, even when there is an interchange. Intersect the chain with the image of $C_J(y)$ and take preimages, using normality of the terminal derived subgroup in its preimage.

Let $e$ denote the dimension factor of the natural representation of this special group in $\widehat V$. Take
$$
                               k=16/e.
$$
For clarity, these are all the possibilities.

* For a split ordinary eigenspace block, $e=1$. This includes nondegenerate eigenspaces in all formed cases.
* For totally singular paired spaces in a formed group, take the linear group on one space acting with its inverse adjoint on the partner. Then $e=2$.
* For a quadratic extension in a nonsplit linear action or an ordinary quadratic scalar action on a symplectic or orthogonal space, $e=2$. This includes the Hermitian block of the skew-adjoint row. It also covers the linear block over the unitary matrix field in the paired unitary case by the preceding rule.
* For a field descent or a polarity, including a graph-field change and conjugation in the unitary case, $e=1$.

No other automorphisms occur in these dimensions. The block parameter is at least $\sqrt q$. Let $r$ range over the small signs in $B$ on ordinary or hyperbolic $k$-blocks in $W$. Use ordinary even coordinate signs for a linear block and changes on all coordinates of the corresponding hyperbolic pairs for any form. These matrices belong to the special group. For a quadratic form this follows for example by acting on two positive members and their partners at a time by the $\operatorname{SL}_2$ construction of ClassicalCharts §2. The small signs are signs of $J$. Their ambient summands have dimension sixteen, and are hyperbolic for an ambient form. In paired duals take the corresponding paired summands. Under restriction of scalars a totally isotropic half-space remains one of half the new dimension. Under scalar extension or a descended form take the same hyperbolic decomposition. This uses exactly the representations of [NaturalSections §4](../lifting/NaturalSections.md). The indicated involutions lift to $B$ since its kernel to the subgroup in $J/Z(J)$ is odd. Their uniqueness through the odd center of $J$ is important here.

Take three disjoint ordinary or hyperbolic summands of dimension $k/2$ in $W$. Their pairwise unions give the three nonidentity elements of a four of signs in $B$, since the involutions multiply by symmetric difference in the ordinary representation and commute and multiply accordingly through the odd kernel. The four acts on $U_y=O_{2'}(H_y)$. Each of its three fixed groups belongs to $N$ by (1), whence by [I.2](../../OddOrder/02-solvable.tex)
$$
                                U_y\le N.                    \tag{3}
$$

## 3. The complementary special groups

Write bars for projection to $X_y$. For each sign $r$ chosen in §2 let $B_r\le B$ be the perfect lift over the special group on the residual $(d-k)$-space in $W$. We first show
$$
                    \bar B_r\le E(X_y),\qquad
                    \bar B\le Y
                \quad\text{for a component }Y\text{ of }X_y.  \tag{4}
$$

On the complementary $(m-16)$-space of $r$ in $\widehat V$, the action of $y$ is obtained by deleting the indicated summand of $W$ in the same representation. In a split case both eigenspaces remain if both were present. Their size ordering may change but we retain the residual block just specified. For a quadratic algebra restrict that action to the complementary space over the algebra. In a paired case delete both paired parts. For a field or form descent delete the chosen space in the fixed basis or from the descended form. Thus $B_r$ is precisely the perfect lift in $L_r$ of a natural special block in the fixed group of $y$ on $L_r/Z(L_r)$. Indeed in $J/Z(J)$ the residual special group acts trivially on the removed sixteen-space and belongs to the ordinary special group on the complement. It is perfect, so any scalar corrections on that complement disappear by taking the terminal derived subgroup. Consequently the lift in $L_r$ agrees with the lift in $B$ by centrality. The argument for $B$ in §2 shows that $B_r$ is a component of $C_{L_r}(y)$. By (1), $C_{L_r}(y)$ is normal in $H_r\cap H_y$.

Projection maps $H_r\cap H_y$ onto $C_{X_y}(\bar r)$ with odd kernel. Thus $\bar B_r$ is a component in that centralizer and remains so on dividing by its odd core. In reverse it is the terminal derived lift of the resulting component, since the odd core centralizes it. Apply NaturalSections §3, in the second range via [LongField §2](../lifting/LongField.md), to $\bar B_r$ in $C_{X_y}(\bar r)$. The source dimension is at least $m/2-16$ and the parameter at least $\sqrt q$, so the hypotheses in ClassicalCharts §1 suffice. It follows that $\bar B_r\le E(X_y)$, supported on a single orbit of components under $\bar r$.

The group $\bar B$ is quasisimple with the same simple quotient as $B$, since $U_y$ is odd and solvable. Its normal subgroup generated by $\bar B_r$ is all of $\bar B$ because $\bar B_r$ is nonabelian. Hence $\bar B\le E(X_y)$. In particular $\bar r$ itself is in that layer and preserves each component. The orbit just found is therefore a singleton $Y$, normal in the layer, and the same normal closure proves (4). Every other $\bar B_s$ in (4) uses the same component $Y$ since its nonabelian image cannot lie in the intersection of two distinct components. This proves (4) before any assertion that $\bar B$ itself is a component.

## 4. Two disjoint signs determine $Y$

Write $Y_0=Y/Z(Y)$. NaturalSections gives an odd classical natural space for $Y_0$. For each chosen $s$, the group $\bar B_s$ is the perfect lift of a natural special block of the fixed group of $\bar s$ on $Y_0$. The projective simple identification preserves dimension $d-k$, family, parameter and form type by the tests of ClassicalCharts §1.

Take $r,s$ on disjoint $k$-blocks of $W$. Then $r\in B_s$ and $s\in B_r$ by lifting through the odd kernel in $J$. In particular $\bar r$ acts on $Y_0$ by an ordinary sign on $k$ or $2k$ dimensions, nondegenerate and hyperbolic if appropriate. Here is the exact comparison. Express the matrix sign on the first summand in the special group on the complement of the second as a product of quaternion commutators on planes or on positive pairs and their partners. Take lifts of the arguments in $B_s$. Their commutator product has 2-part $r$ by the odd central kernel in $J$. In the other projection, the projective simple quotient of $\bar B_s$ is identified with that of $B_s$ by natural coordinates up to semilinearity or duality. Differences from the ordinary matrix arguments in the corresponding block of $Y_0$ are block scalars, central on this perfect subgroup. The commutator product in $Y_0$ is therefore the ordinary sign in the transported block, with its dimension either unchanged or doubled in the representation, as in §2. It is already an involution, so taking the 2-part preserves it. No central scalar on the supported block can be inserted by this comparison.

Apply the same conclusion in reverse to $\bar s$ through $B_r$. Both actions on $Y_0$ thus have ordinary split eigenblocks with nondegenerate summands in a formed space. In the fixed-group table the large block of each is consequently an ordinary complementary eigenspace. Indeed the small block has dimension at most $2k\le32$ and the required residual dimension is $d-k\ge64$. It follows that neither transport just used doubles the dimension, since the blocks in the fixed group of a nondegenerate split sign are ordinary. Each of $\bar r,\bar s$ has support exactly $k$ on $Y_0$. This proves that the natural dimension for $Y_0$ is
$$
                             (d-k)+k=d .
$$
The family and parameter are those of $W$ since the residual block is ordinary. In orthogonal type even the Witt index agrees. Indeed the small space of $\bar r$ in the residual block of $\bar s$ is again hyperbolic by the natural comparison. Its complement in $Y_0$ has the type of the original complement in $W$. Adding back the $k/2$ hyperbolic pairs recovers precisely the original type.

In particular $|Y_0|=|B/Z(B)|$. The nontrivial image of $\bar B$ in $Y_0$ must be onto by quasisimplicity and order. Since $Y$ is perfect, (4) now gives
$$
                              \bar B=Y.                      \tag{5}
$$

## 5. All conjugations in $H_y$

For $g\in H_y$, $\bar B^{\bar g}$ is $Y$ or a component commuting with $Y$. In the first case $B^g\le B U_y\le N$ by (3). In the second case $\bar B^{\bar g}$ centralizes $\bar r$ for a sign $r$ chosen in §2. Every element of $B^g$ can therefore be multiplied by an element of $U_y$ to centralize $r$, by Sylow conjugacy in the preimage of $\langle\bar r\rangle$. Equations (1) and (3) again give $B^g\le N$. Hence $B^g\le J$ by perfectness and solvability of $N/J$, so
$$
                                B^g\le C_J(y).
$$

The same assertion applied to $g^{-1}$ and conjugated puts $B$ in $C_{J^g}(y)$. Thus $B$ and $B^g$ are both components of $C_J(y)\cap C_{J^g}(y)$ by intersecting their subnormal chains with the intersection. They coincide or commute. In the commuting case $B^g$ must use a second natural block of $C_J(y)$. Indeed in the projective quotient of $J$ its perfect image belongs to the product of the special groups by the fixed-group table. Its projection to the simple quotient on the first block is trivial by commutation with $B$. Any remaining scalar there vanishes by commutation inside its perfect image. A second block occurs only in the ordinary split case.

Write $d'\le d$ for the second dimension. If $d'<d$, its ordinary special group has order strictly less than $|B/Z(B)|$. For dimensions at least eight use (4) of ClassicalCharts with the indicated exponents for the same family. The gaps in exponents are at least $d-1$ in the two formed symplectic and orthogonal comparisons and $2d-2$ in type A after allowing the scalar factor there. These dominate the constants and $2d$ at $d\ge80$. For dimensions below eight use the elementary matrix bound $q^{98}$ for the second group. This excludes $d'<d$. At $d'=d$ the second simple order is at most the first by choice in §2. If a second block occurs for $B^g$, projection onto that simple quotient is nontrivial since the kernel from the special block is central. Thus the simple orders coincide and the projection fills the whole group. The ordinary block and then its perfect lift are filled by perfectness. In particular no loss of type is possible in the orthogonal case, since the two even-dimensional signs have different simple orders by TypeAFactors §2. We conclude that $B^g$ is either $B$ or the indicated equal opposite block.

In both cases $r^g$ is a sign in $J$. To verify this through possible even centers of the fixed special groups, use the quaternion commutator calculation of §4 on the projective identification between $B$ and $B^g$. The small space is again ordinary or hyperbolic as appropriate, with support $k$ in the block. Its representation in the whole space has dimension factor $e$ as before, since the other-block case is ordinary. Taking the 2-part through the odd kernel of $J$ gives exactly the required sign. Thus $g\in N$ by ClassicalAssembly (7), proving (2).

## 6. Recognition and the dimension of $D$

If $N<G$, the connected component of the commuting involution graph through $t$ lies in $N$ by (2). The graph would be disconnected since $G$ is generated by the conjugates of $t$. By [II.12](../../Embedding/12-recognition.tex) its component stabilizer would be strongly embedded and solvable, though it contains the nonsolvable $H_t$. This contradiction gives $N=G$, whence $G=J$ by simplicity. We obtain (2) of ClassicalCharts by (4) of ClassicalAssembly, including the action of $t$.

Finally, if $\dim D\ge3$ in type A, the three even changes of sign on three basis vectors in $D$, orthonormal in the unitary case, form with identity a four centralizing $K$. If $\dim D\ge4$ in symplectic type use the two independent signs on two hyperbolic pairs. In orthogonal type of dimension at least three choose a nondegenerate three-space and an orthogonal basis on it of equal nonzero norms. Such a basis exists since a ternary form over an odd finite field is determined up to isometry by its determinant square class. Directly, it splits a hyperbolic pair by the ternary square count, leaving a line determined by that determinant class. The diagonal form with all three entries of the required square class has the same invariant. On these three lines the even sign changes have determinant one and trivial spinor sign. They again give a four. All these fours are faithful projectively because $V$ is fixed pointwise. They belong to $H_t$ and their images survive the odd kernel, contradicting (1) of ClassicalCharts. Consequently $1\le c\le2$, with $c=2$ for symplectic type by nondegeneracy.

The simple output is converted by [III.15](../../RankTwo/15-indices.tex). The last proof uses the given finite subgroup tables, their quotient actions and the matrix choices from ClassicalCharts, with at most three summands at once in the comparison of signs. The parameter tests are invoked only at the stated dimensions and in proper centralizers. The deduction of (2) here does not call the ambient recognition result on any smaller group.
