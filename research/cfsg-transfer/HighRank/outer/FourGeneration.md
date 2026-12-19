# Perfect generation at one four-group and exact overlap

## 1. Generation by terminal derived groups

Write $J^{(\infty)}$ for the terminal derived group of $J$. Let $T$ be a finite perfect group, $U$ a normal odd subgroup, and $F$ a four-group acting on $T$, preserving $U$ and inducing the identity on $T/U$. Then
$$
               T=\left\langle C_T(f)^{(\infty)}
                                  :f\in F^\#\right\rangle .       \tag{1}
$$
The group $U$ need not be nilpotent and the action need not be faithful. The same conclusion holds for a larger group of operators whenever the indicated four acts trivially on the quotient.

Prove (1) by induction on $|U|$, with the case $U=1$ immediate. Write $T_f=C_T(f)^{(\infty)}$ and $D=\langle T_f:f\in F^\#\rangle$. The common subgroup $A=C_T(F)^{(\infty)}$ maps onto $T/U$ by fixed lifting through $U$ and perfectness of the quotient. In particular $A$ normally generates $T$, since the quotient by its normal closure is both perfect and solvable. We have $A\le T_f$ for each $f$.

Choose $M$ minimal among nontrivial normal subgroups of $T$ inside $U$ invariant under $F$. It is elementary abelian by odd solvability. All fixed groups in $T/M$ are covered by their counterparts in $T$, by parity on fixed fibers. Terminal derived groups map onto terminal derived groups under surjections. Hence induction gives $T=M D$. If $D<T$ then $M\cap D$ is proper in $M$ and is normalized by $D$, by $M$ since $M$ is abelian, and by $F$. Thus $M\cap D=1$. Now
$$
                 [T_f,C_M(f)]\le T_f\cap M=1,
$$
because $T_f$ is normal in $C_T(f)$. The three $C_M(f)$ generate $M$ by the sign decomposition on an elementary abelian group of odd characteristic. Hence $A$ centralizes $M$. Since $A$ normally generates $T$, we have $M\le Z(T)$. This makes $D$ normal in $T=M D$ with abelian quotient, impossible by perfectness of $T$. This proves (1).

The proof uses the elementary abelian hypothesis only on the single minimal normal subgroup. There is no need to assume that $U/\Phi(U)$ is abelian.

## 2. A stabilizer retains all the components

Let $Z$ be finite with $O(Z)=1$, and let $Z_1\le Z$ contain the product $V=O_2(Z)E(Z)$. Then
$$
                         O(Z_1)=1,\qquad E(Z_1)=E(Z)              \tag{2}
$$
with identical component lists. Indeed $V$ is normal in $Z_1$ and has no normal odd subgroup, since such an odd core is characteristic in $V$ and normal in $Z$. Thus $O(Z_1)$ commutes with $V$. But $C_Z(V)\le V$ by [Components §3.1](../../B5/Components.md). This proves the first assertion. By the component dichotomy each component of $Z_1$ lies in $V$ or centralizes $V$, and hence lies in $V$ in both cases. It is subnormal in $V$ by intersecting chains and hence in $Z$. Conversely each component of $Z$ is subnormal in $Z_1$ by intersecting chains again.

In particular let $K$ be a canonical lift of a component in a finite group $Y$, meaning the terminal derived group of the preimage of a component modulo the odd core. Then $N_Y(K)$ has the same odd core as $Y$ and exactly the same actual canonical lifts. Indeed it contains $O(Y)$ and projects to the stabilizer of the corresponding component, which contains $V$ of (2) for $Z=Y/O(Y)$. Here $O_2(Z)$ centralizes the components and the components normalize one another. The terminal derived construction takes place in the identical full preimage of each component in both groups. The assertion holds also for the simultaneous stabilizer of any set of these lifts.

## 3. A common indexing independent of maximality

Let $K$ be a subgroup of a finite group $G$, and put
$$
          N=N_G(K),\quad H=C_G(K),\quad W=O(N),\quad
          X=N/W,\qquad \rho:N\longrightarrow\operatorname{Aut}(K).
$$
Use bars for images in $X$. For each $2$-subgroup $P\le H$, put $H_P=C_G(P)$ and $U_P=O(H_P)$. Call $P$ good here if $K$ is a canonical lift in $H_P$. We need no assumption on maximal order, or on how goodness was obtained. The construction applies in particular to all involutions when $K$ is universal as in [Universal](../lifting/Universal.md).

Take the components $L$ of $X$ outside $\bar H$ and write $T_L$ for their canonical lifts in $N$. Then for every good $P$ there is a bijection
$$
   L\longmapsto L(P)=C_{T_L}(P)^{(\infty)}
       \quad\text{onto the canonical lifts in }H_P
                                  \text{ acting nontrivially on }K. \tag{3}
$$
The image of $L(P)$ in $X$ is $L$, with kernel $O(L(P))$. If $K$ is a canonical lift here, it occurs on the right itself since it is perfect nontrivial. The other members are precisely the lifts on different components not commuting with $K$.

To prove this, $C_N(P)=N_{H_P}(K)$ has the same odd core and canonical lifts as $H_P$ by (2). Each of these lifts is perfect, and it acts trivially on $K$ if and only if its image in $X$ lies in $\bar H$. Indeed $HW$ acts by a solvable group, whereas the image of a perfect group is perfect. Now apply [SylowKernel §2](SylowKernel.md) in its form for arbitrary $P\le H$, retaining just the lifts with image outside $\bar H$. This gives (3).

For each $L$ and good $P$ we have the further exact statements
$$
 \begin{split}
     &[T_L,H]\le O(H),\qquad T_L=L(P)(T_L\cap O(H)),\\
     &\rho(L(P))=\rho(T_L),\qquad [K,L(P)]=[K,T_L].
 \end{split}                                                     \tag{4}
$$
For the first inclusion use $[L,\bar H]=1$, normality of $H$ and $W\cap H=O(H)$. It implies that $H$ normalizes $T_L$ and acts trivially on $T_L/(T_L\cap O(H))$. To justify normalization, $H$ normalizes $L$ in the quotient and therefore normalizes its characteristic terminal derived lift. The inclusion now has image in $T_L\cap O(H)$. Fixed lifting through this odd subgroup and perfectness give the second assertion. The last line follows immediately since $O(H)$ centralizes $K$.

Distinct $L$ have distinct action images $\rho(T_L)$. Each image is nontrivial perfect, and two different lifts have odd commutator, so cannot give the same image. Also the images $L(P)/(L(P)\cap O(H))$ are identical within $N/O(H)$ for each fixed $L$ by (4). If $S\le H$ is Sylow at two and good, there are no further canonical lifts in $H_S$ by [SylowKernel (1)](SylowKernel.md) and (2).

## 4. Recovery at a single four-group

Suppose a four-group $F\le H$ has each involution good. By (4) it acts trivially on $T_L/(T_L\cap O(H))$ for each $L$. Applying (1) gives
$$
              T_L=\langle L(\langle f\rangle):f\in F^\#\rangle .
                                                                    \tag{5}
$$
This strengthens generation by all the involution-indexed lifts in [Overlap §5](../lifting/Overlap.md). It also works with the three good involutions alone, and with components of unequal orders. For any $P\le H$ on which goodness is unknown, the group $C_{T_L}(P)^{(\infty)}$ still gives the canonical lift in $C_N(P)$ specified by (3). One cannot infer without an additional argument that it is canonical in $C_G(P)$.

When every involution of $H$ is good, so is every nontrivial $2$-subgroup $P\le H$. Indeed take an involution $u\in P$. Then $K\le H_P\le H_{\langle u\rangle}$, so $K$ remains subnormal by intersecting chains, and $O(K)$ is contained in $U_P$ by subnormality. This makes $K$ a canonical lift there with the same component quotient. Consequently the same assertions can be used at all $2$-subgroups in [Universal](../lifting/Universal.md) in its universal case.

The proof of (3)–(5) has no reliance on a rank bound for the components themselves. A four-group is used only for (5). The required arithmetic consists of limits of derived series of length at most the input group order, induction through successively smaller odd kernels, and the finite comparisons in LocalTransfer and SylowKernel.
