# A fixed subspace and independent signs in the single-plane case

Keep the hypotheses of [V](Visible.md) with $\Sigma$ acting faithfully on $P$ of rank $r\ge4$, at $p\ge5$, and the resulting [I](Cubic.md). Suppose the single-plane case of [22.12](../T22/Opposite.md) occurs, allowing any field degree $f$, and use all its notation. In particular
$$
 E=\langle(\Omega_1 Z(T))^X\rangle\le U,\quad
 X/C=\mathrm{SL}_2(2^f)\rtimes\Gamma,\quad
 C_T(E)=R,\quad P_0=C_P(A).
$$
Here $E$ is the natural binary space, $\Gamma$ is a 2-group of field automorphisms, and $P/P_0$ is cyclic.

**Proposition O.** $[E,E^a]=1$ for every $a\in P$.

Suppose otherwise. Apply 22.12 §§1–4 with the following explicit change. The bound at (1) there becomes
$$
                            f\mid d,\qquad 1\le d\le r .
$$
Indeed the elementary group $D_j$ at a different point embeds into $R/R_i\le T_i/U_i$ and acts faithfully on $P$, so [F §1](Four.md) gives $d\le r$ by simultaneous signs on a maximal invariant elementary subgroup. The argument excluding the field operation in $U_i/R_i$ uses only $d>0$. The natural-module calculations and the central commutator argument in 22.12 §4 therefore give
$$
           U'=\Delta\le A,\qquad V=U/Z(U)\ \text{ elementary},\qquad
                         \dim V\le2d+3f .
\tag{1}
$$
Here $U=U_i$ and $\Delta=\Delta_i$. The upper bound uses the dimension of the space of equivariant maps on the $d/f$ natural planes as there and does not require $d\le3$.

On $V$ conjugation by $T$ factors through $S=T/U$, giving an action compatible with that of $P$. In this action write $D_j$ for its copy in $S$. It fixes the entire space
$$
                         L=E Z(U)/Z(U)
$$
pointwise, since $D_j$ is induced by elements of $R$ centralizing $E$. This space has dimension $f$ because $C_E(U)=\Delta$. Each nonzero vector in $L$ has trivial stabilizer in $P_0$. Indeed $P_0$ fixes $Z(U)$ pointwise by the power layers from $A$. A stabilizing element thus fixes a representative in $E$ since any difference in $Z(U)$ is fixed and the element has odd order. But each element of $E\setminus\Delta$ lies in a different line $\Delta_h$, $h\ne i$, controlled by $H_h$ since $\Delta_h\le A_h$. Its centralizer meets $H_i$ in order prime to $p$ by strong embedding.

Choose a $D_j$-invariant normal elementary subgroup $F$ of $P$ of largest order by F. The signs of $D_j$ on $F$ span its dual. The invariant $F_0=F\cap P_0$ has codimension at most one by cyclicity, so there are at least $d-1$ independent signs on $F_0$. Choose $d-1$ of them. For each chosen sign select a corresponding nonzero axis vector in $F_0$.

Split the action of $F_0$ on $V$ over a finite field. For a chosen axis let $V_\alpha$ be the sum of weight spaces with nonzero restriction to the axis. It is $D_j$-invariant, as is the complementary sum. Therefore the projection of $L$ to $V_\alpha$ lands in its $D_j$-fixed space and is injective by the trivial stabilizers. The assertion after scalar extension follows since the projection is defined over the binary field, equivalently it is one minus the average on the axis. Thus $\dim C_{V_\alpha}(D_j)\ge f$ for each chosen sign.

On a $D_j$-orbit of weights meeting exactly $a$ of these axes nontrivially, the orbit size is at least $2^a$, by independent signs and oddness. The fixed vectors in its sum are determined by their component on one member of the orbit. Hence that orbit contributes at most $a/2^a$ times its dimension to the sum of these fixed dimensions over the chosen axes. Since $2a\le2^a$ for $a\ge0$, we obtain
$$
             (d-1)f\le\tfrac12\dim V\le d+\tfrac32 f ,
                 \qquad (2d-5)f\le2d .
\tag{2}
$$
For $d\ge4$ this implies $f\le2$. In the remaining case $1\le f\le d\le3$.

Now $P$ fixes $\Delta$ pointwise just as in 22.12 §5. At $f=3$ the only possible nontrivial prime is seven, excluded by the common torus of two point stabilizers. Consequently $P$ fixes $A$ by taking $T_1$-fixed vectors in $[A,P]$, then all of $Z(U)$ by the power layers. Its action on $V$ is faithful, since $C_G(U)\le U$ and an automorphism fixing both $Z(U)$ and $V$ pointwise acts by central differences. Commutation on $V$ is a nondegenerate alternating pairing with values in $\Delta$, preserved by $P$. For an elementary rank-$r$ subgroup of $P$, its weights therefore include opposites and span the dual. Each independent weight brings at least $2m\ge4$ dimensions under doubling and negation as in 22.12. Thus
$$
                              4r\le2d+3f .
$$
For $d\le3$ the right side is at most fifteen. For $d\ge4$ it is at most $2r+6<4r$. Both contradictions prove O. $\square$

The new bound (2) is a sum of dimensions over at most $\dim V$ weight spaces. The field, invariant elementary subgroups and central power layers obey the same finite bounds as F, [Signs](Signs.md) and 22.12. In particular the action on $V$ is used only after the proof of class two in (1), and the group of signs $D_j$ is an elementary subgroup of the Sylow image, with no abelianness assumption on that image itself.

