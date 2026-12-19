# Centralizers of inner involutions in the even exceptional rows

Use [FixedCells](FixedCells.md) with $p=2$. Write $M$ for the permutation group induced by $H$ on $\Omega=H/B_0$, whose points are called chambers. Thus $S\triangleleft M$ is the induced group of $H'$. By §§4 and 6 there, $M=S$ except possibly for triality at two and the Tits row, and in these two cases $M/S$ is abelian of order at most two and eight respectively. The kernel on $H$ lies in $T_0$ by looking at opposite chambers. We continue to write $U_0,B_0,T_0$ for their images. The root groups embed and every conjugation calculation on them is unchanged.

We prove the following statements.

1. If $1\ne P\le M$ is a 2-subgroup with $P=O_2(N_M(P))$, then $C_M(P)\le P$.
2. An odd-order automorphism of $M$ centralizing a Sylow 2-subgroup pointwise is identity.
3. If $M=S$ and $S\le J\le\operatorname{Aut}(S)$, then $O_{2'}(C_J(t))=1$ for every involution $t\in S$. We give the version with $M>S$ in §5 as well.

In particular we need a statement about the *odd core* of the whole centralizer, not merely a list of its components. We give the optimal-weight and centralizer calculations explicitly.

## 1. Locating a 2-subgroup in a triangular group

Use the root space with the rational positive form of [RootMatrices §1](RootMatrices.md). In an ordinary row let $\gamma$ be the diagram permutation on that space. In a half row use the linear operation of [FixedCells §1](FixedCells.md) divided by $\sqrt2$. It permutes the **unit** root directions, is an isometry and preserves the positive chamber. The fixed reflection group commutes with it. Use the ordered field $\mathbb Q(\sqrt2)$ here, so signs are exact, by squaring after separating terms of opposite signs.

Conjugate a nontrivial 2-subgroup $P$ into $U_0$. For an element of $U_0$ take its split positive coordinates in a fixed collection order, and take as support of $P$ the union of the roots with nonzero coefficient for any of its elements. Choose a vector $v$ subject to
$$
 \gamma v=v,\qquad (a_i,v)\ge0\ \text{for all }i,\qquad
 (\beta,v)\ge1\ \text{for every }\beta\text{ in the support of }P.      \tag{1}
$$
Strictly positive invariant vectors exist by taking equal positive pairings with the unit simple directions and solving the independent equations. Scaling gives feasibility. Among all conjugates of $P$ contained in $U_0$ and all feasible vectors, take one of least squared norm. Continue to denote the chosen subgroup by $P$.

This is a finite calculation. For each subset of the inequalities made equalities, combine them with the fixed-subspace equations and take the least-norm solution of the resulting consistent linear system by orthogonal projection, retaining feasible solutions. At least one realizes the minimum. Indeed from any feasible point project to the affine space of its active equalities. Unless already at the projection, travel to the projection or the first new equality along the segment, whichever comes first. The squared norm decreases strictly, by orthogonality, and each interruption strictly increases the rank of the active equations. This proves the claim over the ordered field itself.

Let $U(v,1)$ denote the split subgroup on positive roots of pairing at least one with $v$. It is normal in $B$ by triangular collection. To see the normality directly, set the parameters of the high roots equal to zero in a collected product. A term involving any discarded parameter has degree a sum containing its root, hence has pairing at least one and cannot contribute to a retained coordinate. Thus membership in (1) is invariant under conjugation by $B_0$ for this fixed $v$. We do not require that $U(v,1)$ by itself be stable under the half endomorphism.

Take $g=b n_w b'$ normalizing $P$ in $M$, with $b,b'\in B_0$. An element of $ {}^{b'}P$ has positive support of pairing at least one with $v$. After transport by $n_w$ it still has this property since the result lies in $ {}^{b^{-1}}P$. These tests on the split groups are valid even though $g$ is given in a central quotient. The lift of $U_0$ is injective, and a 2-element above a given element of $U_0$ is unique when the kernel is central of odd order. Here the kernel of the chamber action in $H$ lies in $T_0$ and is normal in $H$. It centralizes $U_0$ by the commutator intersection in $B_0$ and similarly every conjugate. Alternatively, a 2-element projecting into $U_0$ lies in $U_0$ by the odd quotient of the preimage. Thus the same conjugation equality holds on the lifted 2-subgroup.

In detail, by (3) of [RootMatrices](RootMatrices.md), using $w^{-1}$, the only possible support consists of roots $\beta$ with $w\beta$ positive. Collect the image in the transported order on those roots. Its factors are precisely the conjugated factors, up to parameter signs. Membership in $U(v,1)$ is independent of collection order by the same degree argument. Consequently on this support both $(\beta,v)$ and $(\beta,w^{-1}v)$ are at least one.

Put $v'=(v+w^{-1}v)/2$. Its pairings on the support of $ {}^{b'}P$ are at least one and it is fixed by $\gamma$. It can be brought to the closed positive chamber by some $k\in W^\sigma$. Indeed maximize the pairing of $kv'$ with a strictly dominant invariant vector. A negative simple pairing would be negative on the entire corresponding node orbit $D$. Reflection by its longest element $r_D$ then adds a nonzero nonnegative combination of those simples, contradicting maximality. For the last assertion apply a reduced word for the subsystem longest element. The roots used to test the original pairings at each step are positive in that subsystem by the crossing rule.

All supporting roots go to positive roots under $k$ since their new pairings are still positive. The transported group lies in $U_0$ and satisfies (1) for $kv'$. The identity
$$
      \|v'\|^2=\|v\|^2-\tfrac14\|v-w^{-1}v\|^2
$$
forces $wv=v$ by minimality. This proves the normalizer assertion simultaneously for all $g$ without any uniqueness assumption about minimizing chambers.

## 2. The radical

Let $J_0$ be the simple nodes with $(a_i,v)=0$. It is a proper union of node orbits. Write $P_{J_0}$ for the subgroup generated by $B_0$ and $n_{r_D}$ for $D\subseteq J_0$, and $Q$ for the fixed positive subgroup supported outside the span of $J_0$. The latter is equivalently the group on roots with strictly positive pairing. It is normal in $P_{J_0}$ by degrees and the reflections fixing $v$.

A fixed Weyl element $w$ stabilizing $v$ lies in the subgroup generated by the $r_D$ with $D\subseteq J_0$. For a right descent its negative images force the initial simple pairings to be zero, and the decreasing induction of [FixedCells §2](FixedCells.md) continues. Hence
$$
          P\le Q,\qquad N_M(P)\le P_{J_0}.
$$
If $P=O_2(N_M(P))$, then $N_Q(P)=Q\cap N_M(P)$ is normal in $N_M(P)$ and hence equals $P$. Normalizer growth in the 2-group $Q$ implies $P=Q$. In particular $N_M(P)=P_{J_0}$. This is the only parabolic normalizer theorem needed here.

## 3. Self-centralization of $Q$

Let $K=C_M(Q)$. It is normal in $P_{J_0}$. We first show $K\le B_0$. Otherwise the subgroup $B_0K$ contains some $n_{r_D}$ with $D\subseteq J_0$. To justify this extraction, write a nonidentity cell index in the subgroup by relative steps with additive absolute lengths. The subgroup contains the representative after removing the two $B_0$ factors. Its conjugate of $U_0$ contains the whole negative group of the first step since the first inversion subsystem is reversed by the inverse Weyl element. By [FixedCells §2](FixedCells.md), a nonidentity element of that negative group supplies the required first-step double coset. The index lies in the reflection subgroup on $J_0$ by the normalizer calculation of §1. The identity cell alone could not give $K\not\le B_0$.

If $n_{r_D}\in B_0K$, its conjugation on $Q$ coincides with that of an element of $B_0$. We contradict this by projecting positive root coordinates to the subsystem obtained by **deleting** $D$. Its kernel is normal in $B$ because a term with a positive coefficient on a deleted node cannot contribute to a retained parameter.

For an ordinary row choose a shortest path in the absolute diagram from a node outside $J_0$ to a node of $D$. Let $\beta$ be the sum along that path excluding the last node. It is a root. Indeed at each addition the existing sum has strictly negative pairing with the next coroot, so the next root is present by the root string calculation. All translates of $\beta$ by the diagram permutation avoid $D$ and meet the outside of $J_0$. Each has a strictly negative pairing at some node in $D$ and nonpositive pairings at the others. Its image under $r_D$ is still positive but has acquired a node of $D$. In the ordinary rows these orbits of roots consist of pairwise orthogonal roots with commuting groups. This can be seen without a folding theorem by taking an additive relative word for $w_*$ and its inversion blocks. Each block is the image of an ordinary orbit of mutually commuting simple groups under a preceding fixed Weyl word, and the blocks cover all positive roots. Thus there is a fixed product on the orbit of $\beta$ with every parameter nonzero, by conjugating its simple block. It belongs to $Q$ and survives the deletion projection, whereas its conjugate by $n_{r_D}$ does not survive.

For half rows with nonempty $J_0$ only half $F_4$ of relative rank two occurs. Take a nonidentity element of the other simple block. Every positive root of that block has at least one negative pairing on $D$ and none positive there, by the two neighboring edges $01,23$. Again $r_D$ carries the entire support to roots meeting $D$. This gives the same contradiction. If $J_0$ is empty the normalizer is already $B_0$. This proves $K\le B_0$ in all cases.

Take $k\in K$ and lift its triangular form as $ut$ with $u\in U_0,t\in T_0$. In ordinary rows take any positive root $\beta$ outside the span of $J_0$. The fixed product on its orbit used above has all coordinates of the same height and a nonzero one at $\beta$. Conjugation by $u$ affects no coordinate at this initial height, so centralization forces $\beta(t)=1$. This gives every simple character outside $J_0$. For a simple inside $J_0$ use the sum along a shortest path to it from outside and the sum just before adding the final node. Both are roots outside the span of $J_0$, giving the remaining simple character by division.

In half rows the first coordinates of every outside simple block give triviality of its simple characters, including the two correlated first coordinates on a double edge. If $J_0$ is empty this finishes the check. Otherwise in half $F_4$ also use conjugation by $n_{r_D}$ for the inside orbit $D$. The element $ {}^{n_{r_D}}k$ is still in $K\le B_0$ and has torus factor $ {}^{n_{r_D}}t$. Indeed the conjugated 2-part is then triangular and must be in $U_0$. Thus the outside simple characters transported by $r_D$ are trivial on $t$ too. If $D=\{0,3\}$, the two central simples acquire $a_0,a_3$ respectively, proving the claim. If $D=\{1,2\}$ then
$$
          r_D a_0=a_0+2a_1+2a_2 .
$$
Hence $a_1(t)a_2(t)=1$ in characteristic two. The fixed torus gives $a_1(t)=a_2(t)^{2\theta}$ by transport of a short root letter. Since $\gcd(2\theta+1,q-1)=1$ by $(2\theta)^2=2q$, these characters are both trivial.

Thus the torus factor commutes with every signed root group and with the torus itself. It is central on the split group and acts trivially on the chambers. In $M$ we have $K\le U_0$, so $K$ is a normal 2-subgroup of $N_M(P)$. Hence $K\le P$ as claimed.

## 4. Centralizing a Sylow group or a radical subgroup

An automorphism of $M$ normalizing $U_0$ preserves $B_0=N_M(U_0)$ and acts faithfully on $\Omega$ together with $M$, as in [OrbitFlags §2](OrbitFlags.md). Suppose it centralizes $U_0$ pointwise. The stabilizer in $U_0$ of a partner in the relative step $D$ is the kernel $K_D$ of projection to $X_D$ by (4) of [FixedCells](FixedCells.md). It is normal in $U_0$ and contains $X_E$ for all other steps $E$. In a nonidentity cell beginning with $E$ every stabilizer is contained in $K_E$, since this holds at the representative and $K_E$ is normal in $U_0$. Thus equality with $K_D$ requires the first step to be $D$ and the cell to be of length one, by strict growth of the cell sizes along an additive word. The automorphism therefore preserves each step orbit individually. It preserves all the translated relations and their products, hence all $U_0$-orbits. The centralizer of a transitive 2-group on one orbit is a 2-group by the fixed-point argument of [OrbitFlags §2](OrbitFlags.md). The restriction to the product of these permutation groups is faithful. This proves assertion 2.

It follows that an odd-order automorphism $r$ of $M$ centralizing a nontrivial 2-radical subgroup $P$ pointwise is trivial. For $n\in N_M(P)$ the displacement $n^{-1}n^r$ centralizes $P$ and hence lies in $P$ by §3. It is fixed by $r$. Iterating $r$ gives that its order divides the odd order of $r$, so it is identity. Thus $r$ fixes all of $N_M(P)$, which contains a Sylow 2-subgroup by §2. Apply assertion 2.

## 5. Odd cores

The transitive simple group $S$ has point stabilizer fixing just one chamber by [FixedCells §§4,6](FixedCells.md). Hence its centralizer in the chamber permutation group is trivial, and $M$ embeds in $\operatorname{Aut}(S)$. Suppose that $S\le J\le\operatorname{Aut}(S)$, that $J$ normalizes $M$ there, and that every odd-order element of $J$ acts trivially on $M/S$. We claim
$$
          O_{2'}(C_J(t))=1
          \qquad(t\text{ an involution in }M\cap J).          \tag{2}
$$
The two extra assumptions are automatic for $M=S$. For the other two even rows they are proved in [Polygon](Polygon.md).

Start at $P_0=\langle t\rangle$ and iterate $P_{i+1}=O_2(N_M(P_i))$. This is ascending and stops at a nontrivial radical subgroup $P$. Every term is invariant under $C_J(t)$. Let $R=O_{2'}(C_J(t))$. The subgroup $C_P(t)\cap S$ is normal in $C_J(t)$ and is a 2-group, so $R$ centralizes it. By the assumption on $M/S$, an element $r\in R$ acts trivially also on the quotient of $C_P(t)$ by this intersection. The same fixed-displacement argument as in §4 shows it centralizes $C_P(t)$.

For clarity, the last fixed-point step on $P$ needs no coprime lifting for the involution $t$. Put $D=C_P(r)$, which contains $C_P(t)$ and is $t$-invariant. If $D<P$, the nontrivial 2-group $N_P(D)/D$ has a nonidentity point fixed by $t$, by counting its orbits. Write $x^t=xd$ for such a representative $x$ and $d\in D$. Then $x^r x^{-1}$ is fixed by $t$, since $r,t$ commute and $r$ fixes $d$. Hence $x^r x^{-1}\in C_P(t)\le D$. Iterating $r$ again gives $x^r=x$, a contradiction. Thus $r$ centralizes $P$, and §4 makes its action on $M$ trivial. An automorphism of a centerless simple group centralizing all its inner automorphisms is identity, proving (2).

## 6. Bounds

The ordered-field minimization in §1 concerns at most eight dimensions, at most 120 positive roots and at most $|M|$ conjugations. Enumeration of all active subsets and ordinary linear systems, with one additional coordinate per scalar for $\sqrt2$, supplies all the choices. A positive comparison can be reduced to the signs of two rationals and their squared difference with factor two. Projection to an affine solution space uses an independent list of equations or a basis of its translation space and a nonsingular Gram matrix. Matrix elimination and the fixed scalar bounds give primitive recursive code bounds as in I, Chapter 3. The normalizer iteration has at most $|M|$ strict increases. These are bounded searches on the existing catalogue tables and rational arrays. In particular no existence of a real-valued optimum, classification of buildings or general parabolic theorem is being used as an untransferred input.
