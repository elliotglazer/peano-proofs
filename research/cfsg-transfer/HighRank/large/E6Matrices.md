# The two parabolics in the v2 matrices of type \(E_6\)

This note compares the width-ten charts of [Transitions](Transitions.md) with the fixed matrices of tags \((6,0,2,1)\) and \((11,0,2,1)\). We use the [v2 arrays](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex#L4198-L4244) of dimensions 27 and 54. Write \(\widetilde G\) for the full fixed matrix group before passing to the derived central quotient. No simplicity of its central quotient is assumed.

We use three inputs of the matrix branch.

* [RootMatrices §§1–5](../outer/RootMatrices.md) constructs the root letters and proves triangular collection, Weyl action, disjointness and exhaustion of the cells over fields.
* [IntegralSaturation §§2–4](../outer/IntegralSaturation.md) shows that every carrier point satisfying the reduced integral equations belongs to the generated matrix group over a bounded extension.
* [FixedCells §§1–2](../outer/FixedCells.md) gives uniqueness of the rational cell coordinates and the fixed root permutations. Only the statements preceding any use of simplicity of the derived central quotient are required.

**Theorem.** In the respective signs there are marked subgroups
\[
          \widetilde Q,\ \widetilde Q^-,\ \widetilde L\ \le\widetilde G
\]
with the following properties. There is a subgroup \(Z_0\le\widetilde L\) central in \(\widetilde G\), and compatible homomorphisms
\[
 \begin{aligned}
   \phi_+:\widetilde Q\rtimes\widetilde L&\longrightarrow Q\rtimes L,\\
   \phi_-:\widetilde Q^-\rtimes\widetilde L&\longrightarrow Q_d\rtimes L ,
 \end{aligned}                                                          \tag{1}
\]
both onto with kernel \(Z_0\). Here \(L=F^*(\Gamma_x)\) is identified with its copy in \(S=C_G(x,d)\) by [RootPairs](RootPairs.md). They agree on \(\widetilde L\), take the end roots \(\widetilde x,\widetilde d\) to \(x,d\), and match the sections \(\widetilde y_p,\widetilde z_p\) of §4 with \(y_p,z_p\). The conjugation by \(\widetilde z_q\) on the positive parabolic elements centralizing \(\widetilde y_q\) agrees under \(\phi_+\) with conjugation by \(z_q\). The reverse assertion holds under \(\phi_-\) with the signs interchanged.

## 1. Absolute roots

Use orthonormal letters \(\epsilon_i\), \(1\le i\le6\), in the sum-zero hyperplane convention, and a perpendicular vector \(\theta\) of square length two. For a triple \(I\subset\{1,\ldots,6\}\) put
\[
                \lambda_I=\sum_{i\in I}\epsilon_i-\tfrac12\sum_i\epsilon_i,
             \qquad \beta_I^\pm=\lambda_I\pm\tfrac12\theta .
\]
The roots are
\[
                \pm\theta,\quad \epsilon_i-\epsilon_j\ (i\ne j),
                       \quad\beta_I^\pm .                               \tag{2}
\]
The chain of simple roots \(r_i=\epsilon_i-\epsilon_{i+1}\) has node labels \(0,2,3,4,5\) in v2, and the remaining simple root \(\delta=\beta_{456}^+\) has label \(1\). An index string denotes the subset with those indices. Their pairings give exactly the required diagram. Reflections in the chain permute the six indices, giving all \(\beta_I^+\) from \(\delta\), and \(s_\delta\beta_{123}^+=\theta\). Negation gives the other roots. Conversely the list is closed under these reflections. For \(s_\delta\) the pairing with \(\beta_I^+\) is \(|I\cap456|-1\). At intersection two subtraction gives a chain root, and intersection one gives no change. On the chain roots with one index in each part, reflection sends them to a signed triple root. Also \(s_\delta\theta=\beta_{123}^+\). This checks (2).

Use degree \((\alpha,\theta)\) for a root \(\alpha\). The chain roots have degree zero, the triple roots degrees \(\pm1\) and the first pair degrees \(\pm2\). This degree is also the simple coefficient of \(\delta\). Thus the positive roots are those of positive degree and the \(\epsilon_i-\epsilon_j\) with \(i<j\).

In the doubled case write \(\bar i=7-i\) on indices. The graph permutation \(\sigma\) fixes \(\theta\) and sends
\[
       \epsilon_i-\epsilon_j\longmapsto\epsilon_{\bar j}-\epsilon_{\bar i},
             \qquad \beta_I^\pm\longmapsto\beta_{\overline{I^c}}^\pm .
\]
This is checked on the six simple roots. In the split case use the identity permutation. Two different members of a single orbit are orthogonal. For triple roots in a two-orbit, \(I\) has a full pair of indices, a singleton and an empty pair, so the two triples share exactly one index. For degree zero the two ordered pairs have disjoint supports.

### 1.1. Letters

Write \(X_\alpha(c)\) for the root letter of RootMatrices over a field of characteristic two. In these two arrays it is \(1+cE_\alpha\), with an arrow at a weight \(w\) precisely when \((w,\alpha)=-1\), moving to \(w+\alpha\) with coefficient one. This follows by Weyl transport from the simple arrows, since all signs agree in characteristic two. In the doubled table operations preserve each summand. The representatives \(n_\alpha=X_\alpha(1)X_{-\alpha}(1)X_\alpha(1)\) act by the weight permutations, with no signs.

For distinct nonopposite roots the commutator is
\[
 [X_\alpha(c),X_\gamma(d)] =
 \begin{cases}
    X_{\alpha+\gamma}(cd)&(\alpha,\gamma)=-1,\\
    1&(\alpha,\gamma)\ge0 .
 \end{cases}                                                            \tag{3}
\]
For pairing zero the two arrows commute by the two independent weight tests, and for pairing one neither two-step path occurs. For pairing minus one the two paths together give exactly the arrows at \(\alpha+\gamma\). In fact the starting pairings must be \((-1,0)\) or \((0,-1)\), with one possible path in each case. Three alternating arrows have shift of square length six, impossible since every weight has square length \(4/3\). This also follows by testing the final pairing directly. Expansion now gives (3).

## 2. Fixed words

For an orbit \(D\) on roots take the fixed additive group
\[
   X_D=\{X_\alpha(c):c\in\mathbf F_2\}
    \quad\text{or}\quad
   X_D=\{X_\alpha(c)X_{\sigma\alpha}(c^2):c\in\mathbf F_4\}
\]
in the cases of one or two roots. The factors commute by (3). In a triangular list closed under \(\sigma\), collect each orbit consecutively. The fixed products are exactly those in these coordinates whenever the triangular factorization is unique. This applies to all positive roots and the inversion lists in fixed Weyl cells. Write \(U_0,T_0,B_0=U_0 T_0\) for the positive fixed unipotent group, fixed torus and fixed triangular group. The torus is generated by the simple torus letters on the paired nodes with successive parameters \(c,c^2\) for \(c\in\mathbf F_4^\times\). A fixed single node has only the trivial parameter. All paired nodes are on the chain, and their torus elements are products of opposite signed orbit letters by the two-by-two formula in RootMatrices §3.

By the cited fixed cell calculation,
\[
              \widetilde G=\bigcup_{w\in W^\sigma} B_0 n_w B_0           \tag{4}
\]
with disjoint cells. The group \(W^\sigma\) is generated by the products of the commuting reflections of each simple orbit, and these products have the corresponding fixed representatives, the products of the \(n_\alpha\). They act by permutation on weights, so their representatives form a group mapping isomorphically to \(W^\sigma\), by spanning of the weights. In particular the fixed root groups of both signs generate \(\widetilde G\). This conclusion concerns all carrier points, using saturation. No equality between an integral ideal reduced modulo two and an ideal freshly computed in characteristic two is assumed.

Define \(\widetilde Q,\widetilde Q^-,\widetilde L\) to be the subgroups generated by fixed orbit letters of strictly positive, strictly negative and zero degree, respectively. Set \(\widetilde x=X_\theta(1),\ \widetilde d=X_{-\theta}(1)\). By (3), each of \(\widetilde Q,\widetilde Q^-\) is normalized by \(\widetilde L\). For example move a degree-zero letter past a degree-one letter. The correction has degree one if present, and all further corrections have positive degree. One may first use absolute letters and then collect in the fixed orbit order. The intersections with \(\widetilde L\) are trivial since degree-zero letters preserve the weight grading by \((w,\theta)\), while positive-degree products are strictly raising off the identity and negative ones lowering. The representative \(\widetilde n=n_\theta\) centralizes \(\widetilde L\) by (3) and interchanges \(\widetilde Q,\widetilde Q^-\), taking \(\beta_I^+\) to \(\beta_I^-\).

## 3. The actual action on the two cores

The group \(\widetilde Q\) has order \(2^{21}\) by triangular collection. Commutators between its absolute degree-one groups are trivial except for complementary triples, where (3) gives the central degree-two letter. Modulo \(\langle\widetilde x\rangle\), identify the parameters with vectors
\[
                             \sum_I c_I e_I
\]
of \(\bigwedge^3 N\), where \(e_I\) is the exterior product on those coordinates of the natural six-space \(N\). The coefficients are binary in the split case. In the other case \(c_{\overline{I^c}}=c_I^2\). Use the ordering \(a_i=e_i,\ b_i=e_{\bar i}\), \(1\le i\le3\), of [TenLayer §2](TenLayer.md). The two pure end coordinates are binary, and on each of the mixed matrices the rule is precisely Hermitian symmetry. Thus we have exactly the binary subspace of that note. The commutator form is exterior multiplication read at the volume, by the complementary-index rule. It is nonsingular over the binary field by the trace pairing of TenLayer. In particular \(\widetilde Q\) is extraspecial, as its squares are central, its center has order two and a complementary pair of fixed coordinate triples already gives \(\widetilde x\) as commutator.

On this quotient a degree-zero letter for \(\epsilon_i-\epsilon_j\) acts in absolute coordinates by the exterior cube of \(1+c e_{ij}\) in matrix-unit notation. Indeed it replaces \(j\) by \(i\) in triples containing \(j\) and missing \(i\), by (3). Thus the image of \(\widetilde L\) is precisely \(L\) of TenLayer. In the split case all elementary matrices occur. In the twisted case each paired product acts by a unitary matrix for the anti-diagonal Hermitian pairing, since entry conjugation and inverse adjoint transport its factors into one another. For the fixed roots with \(j=\bar i\) the parameter is binary. In particular all upper and lower Hermitian shears occur, using the individual diagonal entries and paired off-diagonal entries independently. They generate the special unitary group by TenLayer §3, and every indicated root product has determinant one.

The kernel \(Z_0\) of this action of \(\widetilde L\) is central in \(\widetilde G\). To check this take a word on the chain, allowing the full split chain over the coefficient field, and use its ordinary triangular reduction within the chain. This reduction uses only the chain letters, their torus and permutations by RootMatrices §5, since the roots with degree zero form the chain subsystem. Its action on the extended exterior cube is the cube of the corresponding product of elementary matrices, ordinary diagonal corrections and permutation matrices on \(N\), by the calculation above and the two-by-two torus formulas. A trivial action forces that product on \(N\) to be scalar by the annihilator argument of TenLayer §3. The permutation in its triangular cell is then trivial by triangular intersection, so the element is a positive chain product times a torus element. The positive product is trivial because the matrix on \(N\) is scalar. Explicitly, the elementary parameters on the first superdiagonal are read directly and, after they are removed, so are those on the next one, proving the assertion in a collected order.

The remaining torus element has every degree-one root character one by its trivial action on the exterior cube. Their differences include all chain roots, and two complementary ones sum to \(\theta\). Thus it centralizes every root letter, proving the claim by (4). This argument also checks that no lift in the kernel acts on \(\widetilde Q\) by a nontrivial central addition.

## 4. Sections in the model

For \(p=e_{123}\) set \(\widetilde y_p=X_{\beta_{123}^+}(1)\), and transport by \(\widetilde L\) to the class-vector orbit \(\mathcal O\) of TenLayer. This is well defined. In the split case the stabilizer of the coordinate three-space is generated by upper block shears and the elementary changes within the two blocks. In the twisted case it is generated by upper Hermitian shears and \(\operatorname{diag}(g,(g^*)^{-1})\) with \(g\in\mathrm{SL}_3(4)\) as in TenLayer §3. The latter are generated by paired elementary changes within the blocks. The corresponding degree-zero letters all commute with the chosen lift by (3), and the action kernel is central. In particular for every coordinate triple \(I\) giving a fixed class vector the lift is \(X_{\beta_I^+}(1)\). Use coordinate permutations in the split case, and in the twisted case interchanges within the pairs \(i,\bar i\), realized by the fixed chain-root representatives. The fixed triples there take one index from each pair.

Write \(\widetilde z_p=\widetilde y_p^{\widetilde n}\). We obtain the analogues of (1) of Transitions by (3), first at coordinate triples and then by \(\widetilde L\). For perpendicular \(p,q\in\mathcal O\), we also have
\[
           [\widetilde y_p,\widetilde z_q]\in\widetilde L,
       \quad\text{acting as }s_{pq}\text{ of Transitions (2)}.           \tag{5}
\]
To check this, take \(q=e_{123}\) and take \(p=e_I\) with the same intersection dimension with \(123\) as the original three-spaces. Indeed after taking \(q\) to the coordinate space, use its stabilizer. In plus type move the intersection and the projected subspace in the opposite block independently, then remove the graph by an upper shear. In minus type the projection is the annihilator of the intersection, and the remaining graph is removed by an upper Hermitian shear as in TenLayer §3. These operations are in the indicated simple group. The resulting triple can therefore be chosen fixed by \(\sigma\).

The two triples meet in at least one index, since their product is zero by perpendicularity. If they meet in two or three, the two root letters commute by (3), giving actual commutation, and \(p\in X_q\). If they meet in one, say \(i\), and the one omitted index of their union is \(j\), their commutator is \(X_{\epsilon_i-\epsilon_j}(1)\). On the exterior cube this is the upper shear with the single entry in row \(i\) and column of \(j\) in the second block. In minus type \(j=\bar i\). This is exactly the parameter of \(p\) acting by evaluation on \(X_q/\langle q\rangle\), by the mixed product coordinates in TenLayer §2. This proves (5) and also the actual commutation needed in Transitions §3.

## 5. The comparison

Apply [Transitions §3](Transitions.md) with the second table just constructed. Its isomorphism, taken in the direction from the matrices, gives the unique isomorphism \(\widetilde Q\to Q\) matching all the displayed lifts. By equivariance this extends with the \(\widetilde L\)-action to \(\phi_+\) of (1). Use \(\widetilde n,n\) to obtain \(\phi_-\), agreeing on \(\widetilde L\) since both interchanges centralize that subgroup or its image.

For \(q\in\mathcal O\), the centralizer of \(\widetilde y_q\) in the positive parabolic is
\[
         C_{\widetilde Q}(\widetilde y_q)\rtimes(\widetilde L)_q .
\]
Indeed \(\widetilde Q\) fixes the residue and the stabilizer in the Levi subgroup fixes the actual lift. The first factor is generated by \(\widetilde x\) and the \(\widetilde y_p\) with \(p\perp q\), by the spanning argument of Transitions §3. On them the conjugation by \(\widetilde z_q\) matches conjugation by \(z_q\) under \(\phi_+\), by the analogue of (1) there and by (5). The second factor centralizes \(\widetilde z_q\) and its image centralizes \(z_q\). This proves the transition assertion of the theorem in both directions.

## 6. Source status and tests

The case of the 54-row uses the direct sum with the second weight orbit in v2. Signs collapse in characteristic two but the permutation of the two summands still supplies the graph operation. In the fixed triangular factorization a two-orbit carries both parameters \(c,c^2\). Restricting each parameter separately to \(\mathbf F_2\) would miss the mixed Hermitian entries. The kernel proof uses absolute chain reduction and the action on the scalar extension. It does not require a separate presentation for a central cover of the unitary group.

This step compares two actual parabolics. It still needs the passage to the full group, supplied by the Weyl and triangular comparison. The SHA-256 values of its principal inputs are as follows.

| Input | SHA-256 |
|---|---|
| Transitions.md | 6541BC0C6C1EFEC2442F247E5E457AE8EA366642D74FCDE3F597659966A641A9 |
| ../outer/RootMatrices.md | 4F5268F324E12A02DF15EA31E16E3B484B4F4F865D2684F58626C2597B009B25 |
| ../outer/IntegralSaturation.md | 29425CEA500588C7096BC4277D4D07915D3EF9D2FF77015D223C9B0A0C30B617 |
| ../outer/FixedCells.md | F50C649BEA3354E777E5351FF74B1832357EF52818C17E2FA557DF7335C88ED7 |
