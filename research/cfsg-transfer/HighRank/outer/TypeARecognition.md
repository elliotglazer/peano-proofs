# The normalizer of the assembled special group

## 1. A test at an arbitrary involution

Continue [TypeACharts](TypeACharts.md) and [TypeAAssembly](TypeAAssembly.md). We have a perfect group $J$ with odd center, projective quotient $A_m^\epsilon(q)$ on $\widehat V$, $m=n+a$, and
$$
        N=N_G(J)\ \ge H_t,\qquad |C_G(J)|\text{ odd}.
$$
A sign in $J$ here always means the unique involution lifting a support-four sign on $\widehat V$. At every such $r$ we have
$$
                 H_r\le N,\qquad L_r\triangleleft H_r,         \tag{1}
$$
where $L_r$ is the perfect lift inside $J$ of the special group on the complement of the sign. Moreover $N/J$ is solvable, by the odd centralizer, Part I and the semilinear and dual descriptions of the outer group. An element centralizing $J/Z(J)$ in this action centralizes $J$ by perfectness.

We prove
$$
                 H_y\le N\qquad(y\in N,\ |y|=2).              \tag{2}
$$
The assertion must include involutions acting on the projective space by a field change or a duality. We will use only the centralizers of small signs inside their fixed groups.

Fix $y$ in (2). Its action on $J/Z(J)$ is nontrivial by the odd centralizer. Use [TypeAFactors §3](TypeAFactors.md) to take a natural fixed block of largest dimension $d$, always at least $m/2$. Take $B$ in $J$ to be the terminal derived preimage of the corresponding special group, meaning the symplectic or derived orthogonal group in those types. Then $B$ is quasisimple and is a component of $C_J(y)$. Indeed displacement of $y$ on the perfect lift is central and hence trivial. The displayed fixed special group is subnormal in the full projective fixed group by its block description, allowing an interchange. Restrict the chain to the image of $C_J(y)$, take preimages and terminal derived subgroups. We use $B$ for the actual group, and $W$ for its natural block of dimension $d$.

Select small signs in $B$ as follows. In the table $k$ denotes support on $W$.
 
| Action of $y$ on $J/Z(J)$ | Chosen block | $k$ |
|---|---|---|
| Linear or unitary split with nondegenerate blocks in the unitary case | Larger special block, either if equal | $4$ |
| Nonsplit linear or unitary acting on totally singular duals | Linear over $q^2$ in dimension $m/2$ | $2$ |
| Linear field or graph-field | Linear or unitary over $\sqrt q$ in dimension $m$ | $4$ |
| Linear graph, or conjugation on unitary matrix entries | Symplectic or derived orthogonal in dimension $m$ | $4$ |

The linear field and graph-field entries require $q$ square. All table parameters are odd, including a possible descended parameter $3$. Use coordinate $k$-sets in linear and unitary groups, with orthonormal coordinates for a Hermitian space. For the last row use two hyperbolic pairs, taking all four coordinates. These changes of sign belong to the indicated special groups. In the derived orthogonal case one may act on the two positive coordinates by $\operatorname{SL}_2$ and on the partners by the inverse transpose. This subgroup lies in the derived group, for example by adjoining an unused positive coordinate and its partner and using the perfect special three-dimensional group there.

Each such element acts by a sign of support four in the ambient projective group. For the quadratic linear space this is restriction of scalars, and for duals one includes the dual summand. These double the dimension. All other representations in the table preserve the dimension of the support. The ordinary and descended forms on the chosen blocks are nondegenerate where required, as in [NaturalSections §4](../lifting/NaturalSections.md). The lift in $J$ lies in $B$ by (4) of TypeAAssembly and its surjection onto the indicated group. Hence all these elements are signs in $J$ centralized by $y$.

Choose three disjoint halves of the specified support, using three hyperbolic pairs in the last row. The three unions of two halves give the nonidentity elements of a four, also when lifted since the kernel in $J$ is odd. This four acts on the odd group $O_y$. By the four-group generation lemma of [I.2](../../OddOrder/02-solvable.tex) and (1),
$$
                 O_y=\langle C_{O_y}(r):r
                         \text{ in the four},\ r\ne1\rangle\le N. \tag{3}
$$
This use of the odd kernel precedes all subsequent conjugacy adjustments.

## 2. Transporting the complementary blocks

For a selected sign $r$ let $B_r$ be the terminal derived lift in $B$ of the special group on the residual $(d-k)$-space of $W$. Let bars denote the map $\pi_y:H_y\to X_y$. We claim
$$
                \bar B_r\text{ is a component of }
                       C_{X_y}(\bar r)
                \quad\text{and}\quad \bar B_r\le E(X_y).       \tag{4}
$$
We check the incidence before using any conclusion on the layer of $X_y$.

On the complementary $(m-4)$-space of the ambient sign $r$, the action induced by $y$ is obtained by deleting the selected summand in the table. In a split case the other eigenspace remains, even if this exchanges the size ordering of the eigenspaces. For a quadratic space over the larger field one deletes two coordinates over that field, and for duals one deletes the paired coordinates as well. In the descended cases remove the chosen nonsingular summand from the descended form or the chosen summand in the fixed basis. Thus the residual special group on $W$ is a natural special block of the fixed group of $y$ on $L_r/Z(L_r)$. Its perfect lift in $L_r$ is $B_r$. Indeed both groups are the terminal derived lifts of the same special subgroup in $J/Z(J)$, with small scalar adjustments killed by perfectness. To see this in matrices, that subgroup is represented inside the ordinary special group on the complement of $r$ with identity on the removed four-space. Passing to the projective quotient on the complement can add only scalars there, which are central in the preimage of the special block by central displacement.

It follows that $B_r$ is a component of $C_{L_r}(y)$, as in §1. By (1) this latter group is normal in $H_r\cap H_y$. The intersection maps onto $C_{X_y}(\bar r)$ with odd kernel by Sylow lifting. Hence $\bar B_r$ is a component there, and remains so after dividing by the odd core. Conversely it is the terminal derived preimage of that component since it centralizes the odd core. Apply NaturalSections §3 in $X_y$ at $\bar r$ to obtain (4), with support on one orbit of components. The numerical input is $d-k\ge m/2-4\ge\ell$.

In fact
$$
                       \bar B\le Y                             \tag{5}
$$
for one component $Y$ of $X_y$. To see this, first the normal closure of $\bar B_r$ in $\bar B$ equals $\bar B$ since $\bar B$ is quasisimple and $\bar B_r$ is nonabelian. Thus $\bar B\le E(X_y)$ by (4). In particular $\bar r$ preserves all the individual components, so its supporting orbit for $\bar B_r$ is a singleton $Y$. As $Y$ is normal in $E(X_y)$ the same normal closure now gives (5). For every other allowed sign $s$ the supporting component of $\bar B_s$ must be the same $Y$, since distinct components commute and their intersection is central. This argument does not assume initially that $B$ is a component of $H_y$.

## 3. Identifying the supporting component

Write $Y_0=Y/Z(Y)$. By NaturalSections §§1–3, $Y_0$ has an odd classical natural space. For each selected $s$, the group $\bar B_s$ is a natural special block for the action of $\bar s$ on $Y_0$, up to the specified central lifts. Its natural dimension, type and field parameter are those of the original residual space of $W$.

Take disjoint selected signs $r,s$ in a common basis. Then $r\in B_s$ by the odd kernel in $J$, and similarly $s\in B_r$. It follows that $\bar r$ acts on $Y_0$ as an ordinary split sign on $k$ or $2k$ dimensions, preserving a nondegenerate summand if appropriate. We give the details about actual signs.

Inside the ordinary residual space for $B_s$ express $r$ as the product of one or two quaternion commutators, one per coordinate pair for the linear and unitary types. For the two hyperbolic pairs act by the two-dimensional special group with inverse transpose on the partners. This again gives the four-coordinate sign by one such commutator. A quaternion subgroup with commutator $-I$ exists over every odd parameter, including three, by [TypeAFusion §2](TypeAFusion.md). Lift the arguments to $B_s$. Their commutator product projects to $r$ on $J/Z(J)$, so its 2-part is $r$ in $J$ by the odd center. In the other direction project these arguments to $Y_0$. The perfect group $\bar B_s$ has the same simple quotient as $B_s$. The two maps on the projective residual special group therefore differ by a natural semilinear identification, allowing a dual in linear type. On its ordinary operations in $Y_0$ the only ambiguity is a scalar of the residual special block, which centralizes that block. Thus the commutator product acts as exactly the sign of the transported subspace in the natural representation of that block. This is an involution, so taking the 2-part does not change it. By NaturalSections §4 it has support $k$ in the undoubled cases and $2k$ in a quadratic or paired representation. In either case it is nontrivial on $Y_0$ and has large fixed complement.

Apply the same conclusion to $\bar s$ using $B_r$. Both involutions now act by split signs with ordinary complementary summands, including nondegenerate ones in formed spaces. Hence **neither** residual block in $Y_0$ is doubled. Indeed the fixed group of each has only the two ordinary eigenspace blocks by the split rows of TypeAFactors §3. Its large special block of dimension $d-k$ must be on the large complementary space, since the other has dimension at most $2k\le8$. Repeating the preceding support comparison in these ordinary blocks shows that both signs have support exactly $k$ on $Y_0$. Thus $Y_0$ has dimension
$$
                           (d-k)+k=d
$$
and the same type and parameter as $B/Z(B)$. For orthogonal type the comparison includes the form type. The small space of $\bar r$ in the residual block of $\bar s$ is again a sum of two hyperbolic pairs by the semilinear isometry up to similitude. Its complement has the type of the original residual block at $r$. Replacing the two hyperbolic pairs gives exactly the original Witt index. This also covers the two possible even-dimensional signs.

The image of $\bar B$ in $Y_0$ is nontrivial and has order at least $|B/Z(B)|$ by perfectness and quasisimplicity. Equality of the simple orders forces surjectivity. Since $Y$ is perfect, (5) now gives
$$
                              \bar B=Y.                       \tag{6}
$$

## 4. Conjugating in the full centralizer

Let $g\in H_y$. Then $\bar B^{\bar g}$ is equal to $Y$ or is a component commuting with it. In the first case $B^g\le B O_y\le N$ by (3). In the second, $\bar B^{\bar g}$ centralizes $\bar r$ for any of our selected signs in $B$. Each element of $B^g$ can be multiplied by an element of $O_y$ to centralize $r$, by conjugacy of involution lifts in $H_y$. Equations (1) and (3) again put $B^g$ in $N$. In either case
$$
                             B^g\le J
$$
by perfectness and solvability of $N/J$. Hence $B^g\le C_J(y)$.

If $\bar B^{\bar g}=Y$, we have
$$
              B^g\le B\,(O_y\cap C_J(y)).
$$
The second factor is an odd normal subgroup of $C_J(y)$ and centralizes its component $B$. Its solvability implies $B^g\le B$ by taking terminal derived groups, so equality holds. If $\bar B^{\bar g}\ne Y$, the groups $B,B^g$ commute. Indeed in the intersection $C_J(y)\cap C_{J^g}(y)$ they are both components by intersecting the respective subnormal chains, since each belongs to the intersection. For $B^g$ this was just shown. To put $B$ in the intersection apply the same argument to $g^{-1}$ and conjugate. They are distinct by their images, proving commutation.

The fixed group table in §1 now identifies the possibilities for $B^g$. If it commutes with $B$ its perfect projective image must be supported on a second block. In detail, it lies in the product of the special groups since the quotient is solvable. On the $B$-block the projection to the projective special group is trivial by commutation. Any scalar there is absorbed by taking commutators, since the group is perfect. A second block exists only in the split case, where its dimension $d'$ is at most $d$. If $d'<d$, the order of its ordinary special group is less than the order of the simple quotient of $B$, by
$$
                 q^{(d-1)^2}<q^{d^2-1}/(2d)
$$
and [TypeAFactors (3)](TypeAFactors.md), also bounding dimensions one and two directly. Thus $d'=d$. The projection to its projective simple group is then onto by order, and perfectness gives equality with the actual terminal derived lift of the second special group. We have shown that $B^g$ equals $B$ or the opposite equal block.

In either case $r^g$ is again a sign in $J$. To check the assertion when centers are present apply the quaternion commutator test of §3 to the projective simple identification of $B$ with $B^g$. The perfect lifts have the same natural operations up to their block scalars and the commutators have the prescribed signs. The second-block case is ordinary and has support four. In the first case use the same row of the table at both ends, so support $k$ again becomes support four. Taking the 2-part through the odd kernel in $J$ gives the actual involution. By [TypeAAssembly (7)](TypeAAssembly.md), $g\in N$. This establishes (2).

## 5. Conclusion

If $N<G$, the connected component of $t$ in the commuting involution graph is contained in $N$ by (2). The graph must be disconnected since the conjugates of $t$ generate $G$. By [II.12](../../Embedding/12-recognition.tex) the stabilizer of this graph component is strongly embedded and solvable. It contains $H_t$, which has the nonabelian simple section $S_t$. This is impossible. Therefore $N=G$, and the nontrivial normal perfect subgroup $J$ equals $G$ by simplicity. Formula (3) of TypeAAssembly proves (2) of TypeACharts including the action of $t$.

This last argument is local to fixed groups of individual involutions in $N$, one four and two disjoint signs at a time. All simple labels used in transport have dimension at least $m/2-4$. The only extra matrices are in the fixed-group representations of TypeAFactors and NaturalSections. Kernel and subnormality assertions are finite-table tests on the given sections. There is no induction on the recognition statement, and no extra input classifying maximal subgroups of the proposed larger special group.
