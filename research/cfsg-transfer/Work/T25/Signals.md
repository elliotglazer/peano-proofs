# Recovering a weak core from line centralizers

We use [the triple graph](../../B7/Graph.md) with simple, unoriented edges. For an odd prime $p$ let $P$ be Sylow in the finite group $G$ with $r_p(P)\ge3$. Put $\Sigma$ equal to the component of all triples in $P$, $A=A(P)=\operatorname{Stab}_G(\Sigma)$ and $Q=O_2(A)$. The component may include triples outside $P$. A marked line or plane is one belonging to a triple in $\Sigma$. Two distinct marked lines are paired if they span a marked plane. Throughout, lines, planes, and triples are elementary abelian groups of orders $p,p^2,p^3$, respectively.

By [Graph §§3–5](../../B7/Graph.md), normalizers of marked planes lie in $A$. The assertion $W(p)$ that the weak core of every Sylow group is in a 2-local is equivalent to $Q\ne1$. We give a construction of all the groups $C_Q(L)$ by normal-subgroup tests inside proper centralizers and a compatibility calculation on the lines. The calculation is exact even when the first local groups fail to be compatible.

## S1. Completion for prime-power values

Let an elementary abelian group $E$ of rank at least three act on a finite group $X$, and let $r\ne p$ be prime. Assign to each line $L\le E$ an $E$-invariant $r$-subgroup $D_L\le C_X(L)$. Suppose for every pair of distinct lines
$$
                     C_{D_L}(J)\le D_J.                              \tag{1}
$$
Then $D=\langle D_L:L\le E\rangle$ is an $r$-group, $C_D(L)=D_L$, and it contains every $E$-invariant $r$-subgroup $S$ with $C_S(L)\le D_L$ for all lines. This assertion does not require $D_L\triangleleft C_X(L)$.

Call such $S$ admissible. Each $D_L$ is admissible by (1). Each admissible group lies in the join by generation by hyperplane centralizers, [Graph §2](../../B7/Graph.md). We prove uniqueness of a maximal admissible group by induction on $|X|$.

Suppose two distinct maximal groups $S,T$ have nontrivial intersection $R$, chosen of greatest possible order among such pairs. In $N_X(R)/R$ take
$$
                       D'_L=N_{D_L}(R)R/R.
$$
These satisfy (1). Indeed an element in $D'_L$ fixed by $J$ has an actual $J$-fixed lift in $N_{D_L}(R)$, since its fiber inside that group has size a power of $r$ and $J$ is a $p$-group. That lift lies in $D_J$ by (1). The images of $N_S(R)$ and $N_T(R)$ are admissible for this system, by the same lifting. The quotient has smaller order since $R>1$. By induction the two images lie in a common admissible $r$-group there. Its preimage $Y$ in $N_X(R)$ is admissible in $X$. For $y\in C_Y(L)$ the coset $yR$ has a representative in $N_{D_L}(R)$, automatically fixed by $L$. The discrepancy is in $C_R(L)\le D_L$. The normalizer condition in $S,T$ gives $N_S(R)>R$ and $N_T(R)>R$. Hence any maximal admissible group containing $Y$ intersects both in more than $R$, forcing it to equal both, impossible.

Thus distinct maximal groups intersect trivially. For every nontrivial $D_L$, some hyperplane $U$ of $E$ has $C_{D_L}(U)\ne1$ by coprime generation. Every line in $U$ therefore has a nontrivial assigned group meeting $D_L$. For two nontrivial assigned groups the corresponding hyperplanes meet in at least a line. Consequently the two groups lie in the same maximal admissible group. If there are no nontrivial assigned groups all admissible groups are trivial. This proves uniqueness and the assertion, including the centralizer equalities by admissibility.

A useful version starts with $E$-invariant $r$-subgroups $D_U\le C_X(U)$ for planes $U\le E$, when $r_p(E)\ge4$. Suppose
$$
 C_{D_U}(V)\le D_V\quad\text{whenever } U,V\text{ are planes sharing a line}.       \tag{2}
$$
For each line $L$ apply S1 to $E/L$ acting on $C_X(L)$, with the plane values through $L$. This gives an $E$-invariant $r$-group $D_L$ having $C_{D_L}(J)=D_{LJ}$ for $J\ne L$. Thus (1) holds and S1 applied once more gives $C_D(U)=D_U$ on every plane. This local two-step completion alone gives no invariance under elements moving $E$.

## S2. A line test with full propagation

For each marked line $L$ set
$$
 H_L=\left\langle C_G(U): U\text{ marked plane},\ L\le U\right\rangle.
$$
Then $H_L\le A\cap C_G(L)$. For $L\le E\in\Sigma$, $E\le H_L$. If $G$ is nonabelian simple, $C_G(L)<G$ since $Z(G)=1$. One can therefore use $K_C(G)$ on its nonabelian simple sections, although S1–S4 need no such input.

**Theorem.** Suppose an assignment $D_L$ to all marked lines is equivariant under $A$, with $D_L$ a 2-subgroup of $C_G(L)$ and $C_{D_L}(J)\le D_J$ for every ordered paired $L,J$. Then
$$
 D=\langle D_L:L\text{ marked}\rangle\le Q,\qquad C_D(L)=D_L.
$$
In particular the presence of any nonidentity value proves $W(p)$.

For each triple $E\in\Sigma$ the assignment restricted to its lines is $E$-invariant since $E\le A$ centralizes those lines. S1 gives a 2-group $D(E)$ with the required fixed groups. For every plane $U\le E$,
$$
                    D(E)=\langle D_L:L\le U\rangle                    \tag{3}
$$
by coprime generation for the plane acting on $D(E)$. Consequently adjacent triples have identical groups. Connectedness gives the same group on every triple, and equivariance under $A$ gives normality. Finally this group lies inside $A$, since it is normalized by a triple and generated by its hyperplane centralizers inside the marked plane centralizers. This proves the theorem. In particular for any such family $D_L$ is normal in $H_L$ and contained in $H_L$. For containment use a triple through $L$ and apply generation to $E/L$ acting on $D_L$.

Conversely the family $C_Q(L)$ satisfies these assumptions and generates $Q$. Indeed normality gives equivariance and the balance relation is equality after intersecting both values with the common centralizer. Equation (3) holds for $Q$ itself by coprime generation.

## S3. Computing the greatest compatible family

Initialize $R_L^0=O_2(H_L)$. From one stage to the next replace $R_L^i$ by the largest subgroup $S\le R_L^i$ normal in $H_L$ satisfying
$$
                  C_S(J)\le R_J^i\quad(J\text{ paired with }L).        \tag{4}
$$
This exists. For two candidates $S,T$ their product is a normal 2-subgroup, and $C_{ST}(J)=C_S(J)C_T(J)$ by counting fixed points in the set of decompositions $st$ of a fixed element. Its size is $|S\cap T|$ and $J\le H_L$ preserves both factors. Thus the product satisfies (4), and the trivial group is available.

The stages are equivariant because the definitions are intrinsic on the component. They decrease and stabilize after at most $|G|^2$ strict stages, since there are at most $|G|$ lines and each coordinate can lose fewer than $|G|$ elements. The family $C_Q(L)$ is initially included by S2, and remains so by (4). At stabilization S2 gives the reverse inclusion. In particular, writing $R_L^\infty$ for the stable term, we obtain
$$
 \boxed{\quad R_L^\infty=C_Q(L),\qquad
   Q=\langle R_L^\infty:L\le U\rangle\quad
        \text{for every marked plane }U.\quad}                        \tag{5}
$$

There is a shorter negative test when checking a candidate on a single line. For $a\in O_2(H_L)$ let $S_a=\langle a^{H_L}\rangle$. Then $a\in R_L^{i+1}$ if and only if $a\in R_L^i$ and every $b\in C_{S_a}(J)$ is in $R_J^i$ for every paired $J$. Indeed $S_a$ is the least normal subgroup containing $a$. An element missing from the stable family therefore has a chain
$$
 (L,a)=(L_0,a_0),(L_1,a_1),\ldots,(L_k,a_k)
$$
with consecutive lines paired, $a_{i+1}\in C_{\langle a_i^{H_{L_i}}\rangle}(L_{i+1})$, and $a_k\notin O_2(H_{L_k})$. Take decreasing stages of first deletion. Conversely such a chain certifies deletion, since any element of the stable family forces all its successors into that family. One may end as soon as an element leaves the initial 2-core. The length need never exceed $|G|^2$.

## S4. A restriction at characteristic two

Assume $C_H(O_2(H))\le O_2(H)$ at every full 2-local, and $W(p)$. For every plane $U$ marked as above and every triple $E$ through $U$ in $\Sigma$,
$$
 Q=\left\langle C_Q(L):L\le U\right\rangle,\qquad
 \bigcap_{\substack{L\le U\\ C_Q(L)\ne C_Q(U)}}L=1 .                \tag{6}
$$
Indeed $C_G(Q)\le Q$ by [Graph §5](../../B7/Graph.md). If at most one line contributes beyond $C_Q(U)$, generation places all of $Q$ in the centralizer of that line, impossible. In fact each contributing line $L$ has
$$
              [C_Q(L):C_Q(U)]\ge 2^{\operatorname{ord}_p(2)}.
$$
For $S=C_Q(L)$ the cyclic quotient $U/L$ acts nontrivially. The action is nontrivial on $S/\Phi(S)$, since fixed representatives of all cosets of $\Phi(S)$ would generate $S$ by the maximal-subgroup characterization. A nontrivial irreducible binary constituent has dimension $\operatorname{ord}_p(2)$ by squaring a primitive $p$-th root, or by the finite splitting and row reduction of [Centralizers §2](../../B7/Centralizers.md). The index bound follows by fixed coset lifting.

Thus failure already follows when on some plane at most one line has initial group $O_2(H_L)$ moved by that plane. At each pruning stage the same test works. This conclusion uses the actual $H_L$ rather than replacing it by a full line centralizer whose 2-core may be smaller.

## S5. Finite interpretation

All the uses of coprime generation apply the elementary argument in [Graph §2](../../B7/Graph.md) to prime-power groups. In S1 induction ranges over multiplication tables of size at most the original $n=|X|$, actions by arrays for the fixed $E$, and lists with one mask per line. Group laws, action, admissibility and uniqueness are bounded tests on at most $n^{n^2}$ tables, $n^{n|E|}$ action arrays and $2^{n|E|}$ assignments for $n\ge2$. The group of size one is immediate. Normalizers, maximal intersections and coset lifts use masks on the same table. The step from planes to lines in S1 is two applications of that same statement. For $X=G$ we have $|E|\le n$ and the graph uses at most $n^3$ vertices. All subgroup joins can be found by at most $n$ strict adjunctions. S3 uses at most $n^2+1$ stages with at most $n$ line coordinates and $2^n$ candidate masks per coordinate. The searches and induction formulas therefore admit the primitive recursive trace tests of [I, Chapter 1](../../OddOrder/01-arithmetic.tex). No general signalizer theorem, certificate search or soundness assumption is used.
