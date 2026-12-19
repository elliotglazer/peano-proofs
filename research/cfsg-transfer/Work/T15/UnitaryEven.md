# T15.U. A rank-one projected centralizer for even unitary dimension

**Theorem U.** Let $G$ be nonabelian simple with $K_C(G)$ and $t$ an involution. In $X=H/O(H)$, $H=C_G(t)$, there is no normal component with simple quotient $S=\operatorname{PSU}_{2r}(q)$, $q=2^f$, $r\ge28$, and centralizer of 2-rank one. The comparison on proper sections is exactly [Sections §6](Sections.md) with parameter $q^2$ and degree $r$.

By [Hermitian §5](Hermitian.md) the component is simple and by [Roots](Roots.md) its centralizer is $\langle\bar t\rangle$. Use $k,l,A,d,R,R_*$ as in [Hermitian](Hermitian.md) and [HermitianLines](HermitianLines.md).

## 1. A commuting displacement

At $t$ lift $\langle\bar t\rangle\times A$ to an elementary group $E=\langle t\rangle\oplus A$ of $H$. These are the maximum elementary groups through $t$, of rank $d+1$, and form one $H$-orbit by Hermitian §2 and the odd lifting argument of [Rectangle §3](Rectangle.md). We show that $E$ contains a conjugate of $t$ distinct from $t$.

Take a distinct commuting conjugate $b$ by [III.1](../../RankTwo/01-isolation.tex). An inner action on $S$ puts $\bar b$ in $\langle\bar t\rangle\times S$ and then the maximum rectangles suffice. For an outer action the coefficient field change is conjugation on $l$. In a fixed basis it is entrywise conjugation with a nonsingular symmetric form over $k$ by [Roots §4](Roots.md). In the alternating case take a hyperbolic basis. In the nonalternating case split off a plane on the distinguished singular vector as in Hermitian §2, leaving a nondegenerate alternating space. Thus there are at least $r-1$ hyperbolic pairs over $k$. On the first half of those pairs take $g=1+cE_{12}$ over $l$ with $c+\bar c=1$, and extend by $(g^*)^{-1}$ on the other half and identity elsewhere. Denote its projective image by $s$. The displacement $\bar b^{-1}\bar b^s$ is the same operation with coefficient one. It is a nontrivial involution in the perfect subgroup over $k$ given by the special group on the first half, with inverse transpose on the other half, in $C_S(\bar b)$.

As in [Outer §2](Outer.md), lift this involution to $v$ in the terminal derived group of the fixed group of $b$ on the preimage of $S$ in $H$. The projection is onto the required residual by fixed odd fibers. Then $bv$ is conjugate to $b$ by odd lifting in $H$. Also the residual projects into $S_b$ at $b$ since $X_b/S_b$ is soluble, by the unitary automorphism description and centralizer order two. Transporting $b$ to $t$ supplies a commuting conjugate in $\langle\bar t\rangle\times S$ upon projection, proving the claim.

## 2. Shears on the full Hermitian space

Put $\mathcal N=\operatorname{Aut}_G(E)$ and $\mathcal D=t^G\cap E$. The maximum equality case gives $\mathcal D=t^{\mathcal N}$ as in [Rectangle §3](Rectangle.md). Its sum is zero since the stabilizer at $t$ contains $R_*$ on $A$, with no fixed vectors there, and the orbit moves $t$. We need a rank-one displacement in $t+A$. For $1\le j\le r$ the Hermitian matrices of rank $j$ form a single orbit under congruence by $\operatorname{GL}_r(l)$, by Hermitian diagonalization. For $j<r$ the special group is transitive also, by a determinant correction on the radical. The number of rank-$j$ matrices is the number of choices of the radical times
$$
                     |\operatorname{GL}_j(l)|/|\operatorname{U}_j(q)|.
$$
The latter quotient has 2-part $q^{j(j-1)/2}$ by the basis counts of [Sections §3](Sections.md). At full rank the special orbits all have the same size and their count divides the odd index of the special group, so each still has even size. The number of rank-one matrices is $(q^{2r}-1)/(q+1)$, odd. The sum in the $t$ coordinate therefore forces $t+X_0\in\mathcal D$ for every rank-one $X_0$.

At $w=t+X_0$ reconsider $E$ with its hyperplane $A_w$ of the same kind. Each stabilizing transvection of [HermitianLines §3](HermitianLines.md) acts in the special group on $A_w$. Indeed its expression in commutators of elements fixing both points kills the field projection at $w$, and the linear quotient by the special image has odd order. Its difference on $E$ has image in $A_w$. These images span $A$ by HermitianLines §3, forcing $A=A_w$. Their difference ranks stay minimum since the fixed complement can be taken at either point. The last two paragraphs of HermitianLines §3 now identify the special actions on $A$. Taking the same special operation at the two points, moving $X_0$, and dividing the lifts gives a nonzero shear on $E$. By irreducibility in Hermitian §1 the conjugates give all shears $t\mapsto t+X$ fixing $A$ pointwise.

The stabilizer at $t$ acts on $A$ inside the semilinear group of [Hermitian §2](Hermitian.md). There is no binary rank-one difference there by (50). Thus a second hyperplane with its full shears is impossible by [Rectangle §4](Rectangle.md). In particular
$$
       \mathcal N=A\rtimes W_0,\qquad \mathcal D=t+A,\quad
                       R_*\lhd W_0 .
$$
Here $W_0$ is the stabilizer action at $t$, extending $R_*$ by odd diagonal actions and a cyclic field projection. The centralizer of $A$ in $\operatorname{Aut}(S)$ is $A$. Indeed it preserves the common image space, so its action on $A$ is the indicated congruence with field changes. Fixing all the rank-one directions forces the field change trivial and the first diagonal block scalar, by the lines $l(e_i+c e_j)$. Fixing $vv^*$ forces scalar norm one, hence the same scalar on the second block, projectively trivial. The remaining unipotent block is just $A$. Thus $C_G(E)=E\times I$ with $I=O(C_G(E))\le O(H)$ as in [Rectangle §3](Rectangle.md).

## 3. The lift and the Sylow group

Take the lift $Q$ of the shears containing $E$ as in [Rectangle §5](Rectangle.md). It has central $A$, $Q/A$ elementary and $Q/E$ identified with $A$ by commutation with $t$. Its stabilizer in $N_G(E)\cap H$ still induces $W_0$, and acts through that group on $Q/A$. By [Hermitian §4](Hermitian.md) the fixed line $E/A$ has a unique special-invariant complement, therefore $W_0$-invariant. Write $V$ for its preimage. The commutator on $V/A$ is zero by Hermitian §3, and the square map is a scalar $\lambda\in k$ times the identification $V/A\to A$ via $t-1$.

There is an actual lifted action of $R_*$ on $V$. Indeed restrict to representatives in $H$ projecting to the preimage in $S$ of the special action, adjusting by $I$ to normalize $Q$. The kernel on $E$ lies in $A\times I$ and centralizes $Q$ when normalizing it, by the odd kernel as in [Outer §4](Outer.md). If $\lambda\ne0$, $V$ is free over $\mathbf Z/4$ of rank $d$. Restrict to the binary $\operatorname{GL}_4(2)$ block on four positions of the special group. In the reduction $V/A$ the entries in the first four rows of column five and the conjugate row entries form a direct summand of Hermitian matrices, with complement all other independent entries. Taking one binary coefficient gives a natural four-space direct summand. The top block of a lift therefore contradicts the determinant argument in [Normalizer §6](Normalizer.md). This proves
$$
       Q=V\rtimes\langle t\rangle,\qquad
       V\ \text{elementary of rank }2d,\qquad C_V(t)=[V,t]=A .
$$

For $M=N_G(V)$, $C=C_G(V)$, $Y=M/C$ and $\tau=tC$, the centralizer and fusion arguments of [Normalizer §§7–8](Normalizer.md) give
$$
 C=V\times O(C),\quad M\cap t^G=t^M,\quad
 1\longrightarrow\langle\tau\rangle\longrightarrow C_Y(\tau)
                   \longrightarrow W_0\longrightarrow1 .     \tag{53}
$$
For the exclusion of $t^G$ from $V$ use the elementary rank bound $d+1$ alone. The fusion argument uses one orbit of the maximum groups and $\mathcal D=t+A$. The special image $R_*$ lifts isomorphically and normally as in §3, by taking the derived group of its preimage. The two actions on $A,V/A$ are identical via $t-1$.

The Sylow argument of [Normalizer §10](Normalizer.md) applies by (50), which is strict even without the quadraticity assumption. Thus any Sylow group of $M$ containing $Q$ is Sylow in $G$. By (53) transfer rules out a homomorphism of $Y$ to an abelian 2-group nonzero at $\tau$. Moreover $\tau O(Y)$ cannot be central in $Y/O(Y)$ by [Outer §5](Outer.md). In that argument use two noncommuting involutions in one 2-group of $S$, given by $1+E_{12},1+E_{23}$ on the positive block with inverse adjoint on the other block. Each involution lies in a maximum radical by Hermitian §2. Their products with $t$ after common lifting are therefore conjugate to $t$ and fail to commute.

## 4. The single fixed factor

Put $J=Y/O(Y)$ and $s=\tau O(Y)$. The centralizer $C_J(s)$ is covered by $C_Y(\tau)$ by odd lifting. Its unique nonabelian composition factor is $L=\operatorname{PSL}_r(q^2)$ by (53). Every soluble normal subgroup of $C_J(s)$ centralizes the lifted special image there by perfectness and central displacements. For a lift to $C_Y(\tau)$ the remaining commutator in the odd scalar center of the special image is again trivial by perfectness, as in [Tensor §1](Tensor.md). Its action on $A$ is scalar by Hermitian §3. Thus its 2-part is at most two, with only possible involution $s$. Nonzero $O_2(J)$ would force $s$ central in $J$ by normalizer growth as in Tensor §1, already excluded.

Now $E(J)$ is a self-centralizing product of simple groups. For each orbit of $s$ on its factors the fixed group is even. A soluble such fixed group is impossible by [Sections §5](Sections.md), since its soluble normal closure in $C_J(s)$ would have 2-part two with unique involution $s$. Thus there is exactly one orbit, giving the factor $L$. Its fixed 2-core is normal in $C_J(s)$ and has order at most two. An exchange gives a sign homomorphism of $J$ nonzero at $s$. In the single-position case the comparison of [Sections §§1–4,6](Sections.md) at parameter $q^2$ gives either identity or a field involution on $\operatorname{PSL}_r(q^4)$. The first is impossible by self-centralization of the layer. The second gives a homomorphism of $J$ to the cyclic field group, nonzero at $s$ even after taking the 2-primary projection. In either case inflation gives the previously excluded homomorphism of $Y$. This proves Theorem U.

## 5. Bounds

Here $Y$ is a section of $M<G$ by simplicity and the nontrivial elementary $V$, so every simple test in §4 uses $K_C(G)$ only on proper-subgroup sections. The tag-2 input is row one with parameter $q$, while the linear factor tested on proper sections uses row zero and parameter $q^2$. The auxiliary field of order $q^4$ is explicitly bounded in §4. The lifts and complements are on subgroups of the input table, with the matrix calculations of [Hermitian §6](Hermitian.md), the additive line calculations of [HermitianLines](HermitianLines.md), and the proper-section bounds of [Sections §7](Sections.md). Transfer has length at most the order of $G$. This is an exclusion and requires no new catalogue witness for the ambient table.

