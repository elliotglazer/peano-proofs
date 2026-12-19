# Keeping the Sylow tower in the fixed-point proof

**CF-P · 18 December 2026 UTC.** This argument follows the actual intermediate objects in [the source](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/AlgebraicGroups/FrobeniusFixedPrimeOrder.lean#L224-L260) more closely than the [finite-flag proof](../lie/fixed-prime.md). It explains why neither the subgroup-closure step nor the subsequent use of arbitrary descending closed subsets is an obstruction in this example.

## P1. The entire union is a closed group

Work over $k=\overline{\mathbf F}_p$. Suppose $X_0\le X_1\le\cdots$ are finite subgroups of $\mathrm{GL}_m(k)$ exhausting $H$. At each stage take $P_i$ Sylow at $p$ in $X_i$, with $P_i\le P_{i+1}$. Let $P$ denote the increasing union. Use a primitive recursive presentation of the lists in arithmetic. The [actual tower](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/AlgebraicGroups/FrobeniusFixedPrimeOrder.lean#L241-L279) takes the points fixed by $F^{(i+1)!}$, where $F$ raises entries to a power $q$ of $p$. It exhausts a Frobenius-stable closed group since every matrix has finite orbit. One can choose Sylow subgroups by the least mask satisfying the finite extension condition, by the subset-and-coset proof of [§11](sections/11-lang.tex).

Use $L_i=\operatorname{span}_k\{a-1:a\in P_i\}$. Rank is decidable, the spaces increase, and $\dim L_i\le m^2$. Choose $s$ of highest attained rank by existential induction. There is a full flag $B$ on which $P_s$ acts trivially on the successive quotients. Indeed the finite $p$-group acts over a common finite field, where the number of nonzero vectors is prime to $p$. Take a fixed nonzero vector and repeat on the quotient. The defining condition is that each $a-1$ take $B_j$ into $B_{j-1}$, linear in $a-1$. It now holds for every $a\in P$.

Write $N_B$ for this unitriangular group. For **every** $i$, even below $s$,
$$
                X_i\cap N_B=P_i .
$$
The left side is finite and of $p$-power order, being unitriangular over some finite field of definition of the flag and these finitely many matrices. It contains $P_i$, so equality follows from the order alone. Consequently $P=H\cap N_B$. If $H$ is closed, $P$ is already closed. No equations of an arbitrary recursively enumerable subgroup have been computed. The key is maximality in each finite layer.

## P2. The conjugator sets become a coset

Suppose $F$ preserves each $X_i$. It permutes that finite group by injectivity. The $U$ taken as a closed envelope [in the source](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/AlgebraicGroups/FrobeniusFixedPrimeOrder.lean#L334-L356) can be $P$ itself, with $H$ closed. The [decreasing sets](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/AlgebraicGroups/FrobeniusFixedPrimeOrder.lean#L393-L431) are
$$
              T_i=\{g\in H:g^{-1}F(P_i)g\subseteq P\}.
$$
For fixed $g\in H$ these are linear tests on the differences $F(a)-1$ relative to $B$, since membership in $H$ is automatic. Frobenius preserves dependence with powered coefficients. Thus every time $L_i=L_{i+1}$ we have $T_i=T_{i+1}$. In particular $T_i=T_s$ for $i\ge s$. All $L_i$ lie in the flag-lowering space, of dimension $m(m-1)/2$. This bounds the number of strict drops in any supplied finite list, without giving a time for the last one.

Choose $x\in X_s$ with $F(P_s)=xP_sx^{-1}$ by finite Sylow conjugacy. Then $x\in T_s$. For any $g\in T_s$ and $j$ with $g\in X_j$, for each $i\ge\max(j,s)$ we have
$$
             g^{-1}F(P_i)g\subseteq X_i\cap P=P_i .
$$
Equality follows by cardinality. Taking the union proves $g^{-1}F(P)g=P$. Conversely that equality implies membership in every $T_i$. Hence
$$
                    T_s=xN_H(P).
$$
The coset description at the end is a conclusion. It is not a hypothesis on the early sets. This is stronger than the inclusion needed [before Lang's equation](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/AlgebraicGroups/FrobeniusFixedPrimeOrder.lean#L441-L462).

## P3. What is needed to apply it

The tuple of flags and the index $s$ are existential choices. The step through the first missing rank may require an arbitrarily late witness for other input sequences. There is no assumption of an effective convergence test. For the particular presentation one can bypass the tower entirely as in [§11](sections/11-lang.tex). The [truncated-lifting lemma](sections/12-tangent.tex) actually gives more. For $H=Z^\circ$ with $Z$ closed and Frobenius-stable, the existence of one nonidentity element of $p$-power order in $H$ rules out a torus. It therefore suffices for the existence of a rational element of order $p$. An infinite $p$-subgroup as in the source supplies such an element. In the reverse direction a torus has no nonidentity point of $p$-power order because $X^{p^a}-1=(X-1)^{p^a}$. This is a statement about the connected group. For the constant group generated by $\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)$ in characteristic $p$, a nontrivial $p$-element exists in the ambient group, yet the identity component is trivial.
