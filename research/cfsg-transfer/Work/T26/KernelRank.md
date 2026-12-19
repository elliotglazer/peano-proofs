# A rank-three normalized subgroup suffices

Use the [project hypotheses](PROJECT.md) at $p\ge5$. Put $K=O_{p'}(H)$, $D=H/K$, $N=O_p(D)$ and $\Sigma\in\operatorname{Syl}_2(D)$. Thus $O_{p'}(D)=1$ and $r_p(D)=r_p(H)\ge4$ by the prime-to-$p$ kernel.

**Theorem K.** Under the local and catalogue inputs of [Verification](Verification.md), no $p$-subgroup of $D$ of elementary rank at least three is normalized by $\Sigma$ with faithful action by $\Sigma$. Consequently
$$
                      |C_D(N)|\text{ is even},\qquad E(D)\ne1 ,
\tag{1}
$$
where $E(D)$ denotes the layer of $D$.

## 1. The extra rank-three implication

For rank at least four this is [P4](Plain.md). We verify the domain of the joint T22 and T26 argument at rank three. The new hypothesis is only on the particular normalized subgroup $P$ and its lift. No requirement that it be Sylow is imposed.

1. Use [22.7](../T22/Kernel.md) with [22.6](../T22/Active.md) to obtain the cyclic image and a plane in $C_P(A)$. The action and sectional bounds of [22.1](../T22/Sectional.md) and [22.5](../T22/FourGenerators.md) are on the given $P$, its indicated invariant subgroups or quotients and the operators on them. The only escape rank hypotheses in the proof of 22.6 are those of [N](Normalizer.md) and [M1–M2](Module.md). They hold here by $e_3(G)\le3$ and strong embedding and containment for $H$. The use of rank three to bound $r_p(C_P(I))$ in the proof of 22.7 is inside $P$.
2. Apply [22.4](../T22/Inactive.md) and [I](Cubic.md) to obtain $E\le U$. In strict displacement the rank-three proof [22.8](../T22/OneMore.md) gives the elementary quadratic subgroup, [22.9](../T22/Rotations.md) handles the odd and affine cases, and [Q](Quadratic.md), [Q continuation](QuadraticRows.md) and [22.11](../T22/Ratios.md) give $UR/R$ abelian in the remaining primitive cases. This contradicts [22.10](../T22/Layers.md). The ranks used here are those of $P$ and the ternary bound on the escaping $X$.
3. In equality, [C2 §§1–5](Coordinates.md) applies with [22.12](../T22/Opposite.md) in place of [O](Opposite.md) for the single coordinate. The several-coordinate proof there uses $p>n$ for $n\le4$. No lower bound of four on the odd elementary rank is needed. In [D2](DoubleDrop.md) §2 take 22.8 itself at rank three after the initial strictness check on $D_0$, and use the original plane in $C_P(A)$ in §1. The rank bound on $C_P(I)$ in D2 §5 is then at most one as before. At $n>1$, $P_*$ is cyclic by the escaping pure coordinate. If $I$ fixes $P_*$ then it fixes $P$ and $C_P(I)=P$. Otherwise the fixed subgroup maps isomorphically onto $P/P_*$ and has rank at least two by projection of a triple. Both are impossible.
4. Thus only the single natural plane remains. Use [22.13](../T22/Radical.md) and [H3](FieldThree.md) to put $E$ in the two-core of $H$ and exclude a field operator in $UR/R$. Finally [22.14](../T22/Return.md) excludes the remaining case. Its projection bound $c\le3$ uses the action of $S$ on $P$ of rank three. At the last small equality the bound on the order of $P$ in 22.12 §5 came from its faithful action on the displayed module and its **own** rank, which is exactly three.

All centralizer arguments here use the containment hypothesis for a plane in $H$ and the prime-to-$p$ intersections of distinct conjugates of $H$. No maximality of rank three for $H$ or its $p$-core is used.

## 2. Low rank of a normal odd core

We give the elementary rank argument for the case $C_D(N)\le N$. It is useful independently of the strong-embedding hypothesis. Suppose $r_p(N)\le2$. We will show that the $p$-part of $|D/N|$ is at most $p$. The case $N=1$ would give $D=1$, so suppose $N\ne1$.

Choose an abelian subgroup $F$ of $N$ normal in $D$, maximal by inclusion with those properties. Write $A=\Omega_1 F$ and $C=C_N(F)$. If all elements of order $p$ in $C$ lie in $A$ then $C_D(A)$ is a $p$-group. Indeed any element $x$ of prime order different from $p$ in that kernel fixes $C$ pointwise by the successive central power injections of [F §1](Four.md). For clarity, each layer injects equivariantly into the preceding elementary layer. On lifting from one layer to the next each fixed coset of an already fixed subgroup has size a power of $p$, hence contains an $x$-fixed representative. Since $x$ fixes $F$, it acts trivially on $N/C$ by comparing conjugations on $F$. The same fixed-coset argument gives pointwise fixation of $N$, impossible by $C_D(N)\le N$. This proves the kernel assertion by Cauchy's theorem.

In this case $C_D(A)\le N$ and $D/C_D(A)$ embeds in $\operatorname{GL}(A)$, whose order has $p$-part at most $p$ since $\dim A\le2$. The desired bound follows, without an assumption that $N$ centralizes $A$.

Suppose instead there is an element of order $p$ in $C\setminus A$. Then $A$ has rank one, since the element commutes with $A$ and $r_p(N)\le2$. In the preimage in $C$ of $\Omega_1 Z(C/F)$ take the subgroup $D_0$ of elements killed by $p$. It is a subgroup since commutators there are central and the class-two power formula applies. More explicitly, two elements killed by $p$ have commutator killed by $p$, and their product is killed by $p$ by oddness. The image $D_0/A$ is nonzero. For this use the centralizer maximization in [22.1](../T22/Sectional.md): maximize $|C_C(xF)|$ among elements $x\in C\setminus F$ of order $p$. If this subgroup is proper an element of its normalizer outside it permutes the conjugate cosets inside its center modulo $F$. The conjugate lifts of order $p$ generate an exponent-$p$ subgroup by central commutators. A nonzero fixed vector in the image has a lift of order $p$ with larger coset centralizer, impossible.

The space $D_0/A$ is elementary, and the $N$-fixed space in it is nonzero and $D$-invariant. Choose a minimal nonzero $D$-invariant subspace there, with preimage $J\le D_0$. Then $J$ is not abelian by maximality of $F$, since otherwise $JF$ is a larger abelian normal subgroup. The alternating commutator form on $J/A$ with values in $A$ is therefore nonzero and has zero radical by minimality. Its dimension is two, since a nondegenerate alternating form of dimension at least four would have a totally isotropic plane, giving rank three in $J$. Thus $J$ has exponent $p$, order $p^3$ and $J'=A=Z(J)$.

The kernel of $D$ on $J/A$ is again a $p$-group. Indeed an element $x$ in that kernel of prime order different from $p$ centralizes $A$ by the commutator form, hence $J$ by fixed-coset lifting. Every element of order $p$ in $C_N(J)$ lies in $A$, since otherwise it enlarges an elementary plane of $J$. The power-layer argument therefore gives pointwise fixation of $C_N(J)$. Comparing conjugations on $J$ as above gives pointwise fixation of $N$, impossible. In this case too the kernel is normal in $D$ and contained in $N$, and the quotient by that kernel embeds in $\operatorname{GL}_2(p)$. This proves the claimed bound.

It follows in both cases that $r_p(D)\le r_p(N)+1\le3$, by taking the intersection and image of each elementary subgroup. This contradicts $r_p(D)\ge4$. Thus $C_D(N)\le N$ forces $r_p(N)\ge3$, which is impossible by §1 applied to $P=N$.

## 3. The centralizer and the layer

We include the reduction from $C_D(N)\not\le N$ to a component, to clarify which section of the original group is involved. Put $Z=Z(N)$, $C=C_D(N)$, so $C\cap N=Z$ and $Z\le Z(C)$. If $C>Z$, take a minimal nontrivial normal subgroup of $D/Z$ in $C/Z$, with preimage $L$. If it is elementary at $p$, then $L$ is a larger normal $p$-subgroup in the sense $L\le N$ and $L\not\le Z$, impossible. At any other prime the central extension is the direct product of $Z$ and its unique Sylow subgroup at that prime, giving a nontrivial normal $p'$-subgroup in $D$, impossible.

In the nonabelian case $L/Z$ is a product of nonabelian simple groups. For the preimage $L_1$ of any one factor its terminal derived group $J=L_1^{(\infty)}$ is perfect, maps onto that simple factor, and has kernel central as $Z\le Z(C)$. The center of $J$ is exactly this kernel by centerlessness of the factor. Thus $J$ is a component of $D$ since $J\triangleleft L_1\triangleleft L\triangleleft D$. Also $C$ is even by the odd-order theorem applied to the simple factor. This proves (1).

The minimal normal subgroup decomposition used here follows by taking the distinct conjugates of a minimal normal subgroup of $L/Z$. They commute pairwise, and in the nonabelian case their product is direct by centerlessness, so each is simple by its own minimal normality in the product. All groups remain in $D$ or its quotients. For a simple section downstairs one takes the preimages of the numerator and denominator in $H<G$ before using a catalogue witness. The central extension and the elementary rank bounds have not replaced a component in $D$ by a subgroup of $H$. Series, invariant subspaces and Sylow groups are selected by the finite subgroup and linear searches in [Verification](Verification.md). This proof uses the project's internal odd-order result, without any global classification hypothesis.

