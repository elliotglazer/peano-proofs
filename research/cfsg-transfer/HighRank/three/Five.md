# Elimination of the order-five alternative

Use the hypotheses of [Cyclic](Cyclic.md) and put
$$
                 K=O_{3'}(H),\quad D=H/K,\quad R_3=O_3(D).
$$

**Theorem.** In the solvable case with abelian Sylow 2-subgroup $\Sigma$ of $D$, we have $D=R_3\rtimes\Sigma$. In particular, if $\Sigma$ is a four-group then only the first conclusion of [Four](Four.md) remains.

In the proof we eliminate the order-five cases of Four and [Abelian](Abelian.md) simultaneously. The elementary group of rank three and cyclic cases were treated in [Elementary](Elementary.md) and Cyclic. We first give a useful argument for moving centres.

## 1. A centralizer test on the moving centre

Let $\Sigma$ be abelian of rank two. Let $P$ be a normal 3-subgroup of $D$ of elementary rank at least two, and use the lifts and notation $U,T,T_1,Y,A,Z$ of [Bridge, §1](Bridge.md). Put $S=\Omega_1\Sigma$. As there, $C_G(U)\le U$ and $Z=C_A(\Sigma)$, without assuming that $P$ centralizes $A$. The action on $A$ factors through $Y/U=P\rtimes\Sigma$.

Suppose on this module
$$
                d_A(b)\ge4\qquad(b\in S^\#),                        \tag{1}
$$
and there are nonidentity elements
$$
                  e_0\in Z,\qquad e_1\in [A,T]
$$
each centralized by a plane in $P$. The planes need not be the same. Then the hypotheses are contradictory.

Indeed $C_G(e_i)\le H$ by local containment, and (1) implies that every largest elementary subgroup of $T$ lies in $U$. Otherwise comparison with its intersection with $U$ times $A$ contradicts the displacement of at least four versus image rank at most two. Thus $J_T=J_U$, whence $N_G(J_T)\le H$ since $P$ normalizes $U$. We have $N_G(T)\le H$. Apply [Primitive, §4](Primitive.md) and write $X$ for the minimal escaping subgroup, $R=O_2(X)$, $M=X\cap H$ and $V=\Omega_1 Z(R)$. Then $Z\le V$ by characteristic two, and $C_X(V)\le M$ by $e_0$. The kernel on $V$ is therefore contained in the core of $M$. Take a largest elementary subgroup $B$ of $T$ outside $R$, which exists since otherwise $J_T=J_R$ is normal in $X$. Comparison with $(B\cap R)V$ and the offender argument of [Squares, §2](Squares.md) give
$$
   X/R=\operatorname{SL}_2(2^n),\quad n\text{ odd},\qquad
       T=RB=RU,\qquad [Z_*,X_*]\le V,
$$
where $Z_*=\Omega_1 Z(J_R)$ and $X_*=\langle B^X\rangle$. Here $RU=T$ follows from $B\le U$, without a condition on squares in $\Sigma$. The comparison gives equality, so every largest elementary subgroup of $R$ is largest in $T$ and is contained in $U$.

We have $A\le R$. To verify this let $A_0=A\cap R$. On $R/\Phi(R)$ the image of $A$ centralizes the image of $R\cap U$, of codimension at most two. This module is faithful on $X/R$ by $C_X(R)\le R$, the Frattini test and $O_2(X/R)=1$. If $n\ge3$, each nonidentity translation costs at least $n$ by [LinearProduction, §1](../../B6/LinearProduction.md), so $A=A_0$. If $n=1$, $|A:A_0|\le2$. For any $x\in X$, a member of $A_0^x$ centralizes $A_0\cap U^x$, of index at most four in $A_0$ since $A_0\le R\le T^x$. Hence its displacement on $A$ is at most three, so $A_0^x\le U$ by (1). Thus $A$ centralizes the image of the normal subgroup $\langle A_0^X\rangle$ on $R/\Phi(R)$ and centralizes the quotient by that image since $[A,R]\le A_0$. The kernel on these two factors is a normal 2-subgroup in the faithful action, hence trivial, proving $A\le R$ also in this case.

Now $A\le Z_*$ since it centralizes all largest elementary subgroups of $R$ and lies in each by maximality. Therefore $X_*$ normalizes $[A,R]=[A,T]$. Indeed $A^x\le AV$ for $x\in X_*$, and $V$ centralizes $R$. As $B\le U$ centralizes $[A,T]$, so does its normal closure $X_*$, since all the conjugates needed are by $X$ and the subgroup $[A,T]$ is normalized by $X=X_*T$. The latter equality holds because the translations generate $X/R$ under conjugation and $R\le T$. Thus $X_*\le C_X(e_1)\le M$, impossible since the normal subgroup $X_*$ contains $B\not\le R=T\cap\operatorname{core}_X M$. This proves the test.

## 2. The action with an irreducible five

Suppose $D$ is one of the remaining exceptional groups of Four, §4 or Abelian, §2. Then
$$
 \begin{gathered}
       R_3=P C,\quad P=3_+^{1+4},\quad C=Z(R_3)\text{ cyclic},
              \quad P\cap C=Z(P)=\langle z\rangle,\quad |z|=3,\\
       D/R_3=C_5\rtimes\Sigma,\qquad
                     \Sigma=C_2^2\ \text{or}\ C_4\times C_2 .
 \end{gathered}
$$
Here $P$ is normal in $D$, since it consists of the elements of $R_3$ killed by cubing. On $F=P/Z(P)$ the element $c$ of order five in the quotient acts irreducibly. Write $S=\{1,\tau,b,b\tau\}$ with $\tau$ acting by $-I$ on $F$. Then $\tau$ fixes $z$ and $b,b\tau$ invert $z$. Each of the latter two conjugates $c$ to $c^{-1}$ on $F$, and has two-dimensional fixed and negative spaces. All these data are as established in the indicated sections. Put
$$
                              W=C_P(b).
$$
This is an elementary plane, since fixed points lift from $F$ by coprime action and the central kernel has no fixed point. It is normalized by $\Sigma$, and $\tau$ acts on it by inversion.

Use the lifted $P$ from Bridge. Every element of $D$ is represented in $N_H(U)\cap N_H(P)$ by the same Frattini argument, so the set of weights on $F$ in a module such as $A$ on which $z$ is trivial is invariant under $c$ as well as under $\Sigma$. This observation uses only a representative of $c$ and the conjugation on the lifted $P$. We do not need a complement of order five in $N_H(U)$.

## 3. Displacement on faithful modules

We verify all three tests of Bridge for $P\rtimes\Sigma$. On a faithful binary $P$-module $V$ carrying this action extend scalars to $\mathbf F_4$ and let $V_+,V_-$ be the two nonprincipal eigenspaces for $z$. They are nonzero and of equal dimension by faithfulness and squaring. On each, all nine weights of $W$ occur with the same positive multiplicity. Indeed $W$ maps to an isotropic plane in the nondegenerate alternating space $F$, so the conjugations by $P$ induce all shifts by central powers, acting transitively on the weights.

The involutions $b,b\tau$ interchange the two central eigenspaces, giving displacement at least nine. They invert $z$ so the displacement of $[[V,b]^z,b]$ in the notation of (1) of Bridge is at least nine as well, by the inverse-pair calculation of [Inversion, §1](Inversion.md), and likewise for $b\tau$. On each of the two eigenspaces $\tau$ exchanges four pairs of nonzero weights of $W$, costing at least eight dimensions in total. Taking any $y\in W^\#$ inverted by $\tau$ gives $\dim[[V,\tau]^y,\tau]\ge6$, since six of the nine weights on each central space are nontrivial on $y$. Finally $C_{V_++V_-}(S)$ projects injectively into $C_{V_+}(\tau)$ of dimension at most five times the common multiplicity. Thus $d_V(S)\ge18-5=13$. The scalar extension preserves all these binary ranks.

Let $L\le C_V(\Sigma)$ have dimension $n$ and consist of vectors with trivial $P$-stabilizer except at zero. Projection along $C_V(z)$ onto $[V,z]$ is injective on $L$. The $b$-fixed space in $[V,z]$ identifies over $\mathbf F_4$ with $V_+$ by projection, equivariantly for $\tau$. As $\tau$ costs at least four dimensions there, we get $d_V(b)\ge n+4$ and the same for $b\tau$. For $\tau$ use the projection onto $[V,y]$, $y\in W^\#$, along $C_V(y)$. It too is injective on $L$. The $\tau$-fixed space in $[V,y]$ identifies with a nonprincipal $y$-eigenspace by projection, equivariantly for $b$ since $b$ centralizes $y$. On that eigenspace $b$ exchanges the contributions from $V_+,V_-$, each of dimension at least three by the weight count for $W$. This gives $d_V(\tau)\ge n+3$. Indeed the dimension of each indicated single eigenspace is the displacement of the interchanging involution on the two eigenspaces together. These inequalities prove the required free-vector test even without parity of $n$.

By [Bridge](Bridge.md) it follows that $P$ moves $A$.

## 4. Vectors centralized by a plane

If $z$ moves $A$ then $P$ acts faithfully, as any nontrivial normal subgroup of an extraspecial group meets its centre nontrivially. Thus (1) holds. The binary subspace $C_A(W)$ is nonzero by the nine weights in §3, is $\Sigma$-invariant, and is moved by $b$ by interchange of the two nonprincipal $z$-weights on it. Hence it contains a nonzero $\Sigma$-fixed vector and a nonzero member of $[A,T]$. Both are centralized by the plane $W$, contradicting §1.

Suppose $z$ fixes $A$. Then there is a nonzero weight $\lambda$ in $F^*$ on scalar extension to $\mathbf F_4$, writing the weights additively. Its ten translates under $c,\tau$ are distinct by irreducibility of $c$ and oddness of its order. Thus $\tau$ costs at least five dimensions. For $b$ or $b\tau$, this set of ten is either moved to a disjoint orbit or preserved. In the latter case each of the two five-orbits is preserved or the two are interchanged, and on a preserved orbit the action $i\mapsto j-i$ on exponents has only one fixed point. Therefore at most two of the ten weights are fixed, so each involution costs at least four. This proves (1) also in this case.

We may choose $\lambda$ among the translates so that its $\Sigma$-orbit spans at most two dimensions in $F^*$. When $\Sigma=S$ this follows from $\tau=-I$ and the two sign projections for $b$. In the other case take an element $a$ of order four with $a^2=\tau$ centralizing $c$ on $F^*$, as in Abelian, §2. It supplies the field of nine elements on the four-space by $a^2=-I$. Both $b$ and $c$ are linear on this two-space over $\mathbf F_9$. The ten lines form two orbits of length five under $c$ by irreducibility over $\mathbf F_3$. The two eigenlines of $b$ are distinct. Indeed $b$ has $\mathbf F_3$-eigenspaces of dimension two for both signs. As $b$ inverts $c$ and has fixed lines, both five-orbits are preserved, each containing exactly one of its fixed lines. Move the weight by a power of $c$ into one of these lines. The line is preserved by both $a,b$, which generate $\Sigma$, proving the assertion.

Let $N$ be the preimage in $P$ of the common kernel in $F$ of this $\Sigma$-orbit of weights. It is $\Sigma$-stable and contains a plane, for the kernel has dimension at least two and any nonzero lift together with $z$ suffices. The binary space $C_A(N)$ is nonzero and is moved by $\tau$, since on scalar extension it contains the two opposite nonzero weights $\lambda,-\lambda$. As before it gives both a nonzero $\Sigma$-fixed vector and a nonzero vector in $[A,T]$, centralized by that plane. This is the last contradiction to §1.

## 5. Scope and checks

The elimination is independent of the order of the cyclic central factor $C$ and does not require a linear quotient of $P$ invariant under the full complement. In the calculation with $\mathbf F_9$, the field gives two dimensions over which to count lines, while the plane centralizing the final vectors is obtained over $\mathbf F_3$. The two roles of $\mathbf F_4$ are just the splitting of weights of order three and the computation of ranks by scalar extension. The group $D$ is a quotient, and the transfer of the weights in §2 uses the normalizer of the lifted $P$, not a splitting of $H$ over $K$.

Combining with the preceding notes, in the solvable abelian case $\Sigma$ is elementary of rank two or three, or is $C_{2^a}\times C_2$ with $a\ge2$, and $R_3$ is Sylow. When $\Sigma$ is a four-group, Four supplies solvability as well. For larger abelian Sylow groups we have used solvability or equivalently the oddness of $C_D(R_3)$.
