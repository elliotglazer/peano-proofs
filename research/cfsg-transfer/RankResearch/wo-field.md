# Eliminating the field quotient using only the other odd primes

Use [the wreathed two-cover setup](ws-cover.md). We assume the odd-order theorem, the [odd twist exclusion](wc-twist.md) and the hypotheses of [the odd Sylow calculation](wo-cross.md). Its conclusion is that
$$
 \pi_i(C_{H_i}(P))\ge L_i
 \qquad\big(P\in\operatorname{Syl}_r(O_i),\quad r\ne p\big)
\tag{1}
$$
when $q=p^f>9$. We prove $\Gamma=1$. Only the primes $r\ne p$ occur in (1). There is no hypothesis on the action of the local component on the $p$-core. The argument applies to $k>1$, so $q>9$ as required. For $k=1$ factoring $q-\delta$ already eliminates the field quotient by [the small torus calculation](wo-small.md).

## 1. Centralization modulo one normal subgroup

Put $P_i=O_p(O_i)$ and let $D_i$ be the perfect residual of $H_i$, the last term of its derived series. Its image is exactly $L_i$, since $L_i$ is perfect and the quotient above it solvable. Then
$$
                            [D_i,O_i]\le P_i .
\tag{2}
$$
To prove this, take a chief series for the $H_i$-action inside $O_i$. Its factors are elementary abelian since $O_i$ is solvable. For a factor of prime exponent $r\ne p$, any Sylow $r$-subgroup of $O_i$ intersects its upper term in a subgroup surjecting onto the factor. This follows from normality and Sylow orders at both terms. Thus the corresponding centralizer in (1) acts trivially on the factor. The action of $D_i$ therefore has image contained in the image of $O_i$, which is solvable. The perfect image of $D_i$ is trivial.

Work modulo $P_i$ and write bars for this paragraph. The Fitting group $F$ of $\bar O_i$ has order prime to $p$, since $O_p(\bar O_i)=1$ by taking preimages. We may take the chief series through both $P_i$ and the preimage of $F$. The preceding conclusion shows that $D_i$ acts trivially on every successive factor inside $F$, hence centralizes $F$ by perfection. In detail the automorphisms preserving a series of a solvable group and acting trivially on its factors form a solvable group. Induct by restricting to the penultimate term. In the kernel, the differences $a^{-1}a^\alpha$ lie in that term and compose by pointwise multiplication up to reversal, giving an embedding into a product of solvable groups. Now $[\bar D_i,\bar O_i]$ lies in $C_{\bar O_i}(F)=Z(F)$ by self-centralization of the Fitting subgroup. This group is fixed pointwise by $\bar D_i$. For fixed $u\in\bar O_i$ the map $d\mapsto u^{-1}u^d$ on $\bar D_i$ is therefore a homomorphism into an abelian group. It is trivial by perfection. This proves (2).

In $H_i/P_i$ the perfect lift $D_iP_i/P_i$ centralizes $O_i/P_i$ and has odd central kernel over $L_i$. The transfer and alternating-pairing argument in [the local lift calculation](ws-layer.md#1-lift-of-the-determinant-one-subgroup) makes this kernel trivial since $q>9$. We therefore have an actual normal subgroup isomorphic to $\operatorname{SL}_2(q)$ at this stage.

## 2. A common quotient of the odd part of the four-group centralizer

Let
$$
 C=C_G(E)=K\rtimes B,\qquad K=O_{2'}(C),\quad
 A_i=C_{O_i}(E),\quad Q=O_p(K).
$$
The maps $\gamma_i:C\to\Gamma$ obtained from the field quotients of $H_i$ are onto already on $K$. By [the torus and field description](wo-cross.md#3-a-torus-criterion-for-the-other-family),
$$
        K/A_i\cong T_i\rtimes\Gamma,\qquad T_i\cong C_k .
$$
Every nontrivial cyclic subgroup of the field quotient, of odd order $u$ with $q=b^u$, has fixed group of order $(b-\delta)/m$ on $T_i$. Indeed the exponent for a suitable generator is $\delta b$ up to reversal, and $(q-\delta)/(b-\delta)$ is odd. In particular the field action is faithful when $\Gamma\ne1$.

We claim
$$
                    C_{P_i}(E)\le Q\le A_i\qquad(i\in E^\#).
\tag{3}
$$
The first group is $P_i\cap K$ and is normal in $K$. The image of $Q$ in $K/A_i$ centralizes $T_i$ by coprimeness and normality, since $p\nmid k$. By faithfulness of the field action it lies in $T_i$ itself, so is trivial. This proves (3) even if $p\mid|\Gamma|$.

Use bars henceforth on $K/Q$. For each $i$ we have a normal cyclic subgroup $U_i$ of this common quotient and an element $w_i\in N_G(E)$ inducing the transposition fixing $i$, with
$$
 \begin{gathered}
       U_i\cong T_i,\qquad
       \ker(\gamma_i|_{\bar K})=\bar A_i\times U_i,\qquad
       [\bar K,w_i]=U_i .
 \end{gathered}
\tag{4}
$$
The field map on this quotient is well defined by (3).

For details first work in $H_i/P_i$. The centralizer there of the image of $E$ is the image of $C$, since a lift can be corrected by an element of $P_i$ using Sylow conjugacy in $EP_i$. The kernel on $K$ is $C_{P_i}(E)$. In the lifted special group of §1 the centralizer of the image of $E$ is a cyclic torus of order $mk$. This follows from the diagonal torus in the plane quotient and equivariance of the isomorphism on the lifted group. Its odd part maps isomorphically to $T_i$, is normal in the image of $K$ and centralizes the image of $A_i$ by (2). That odd part lies in the image of $K$ since the quotient of the image of $C$ by the image of $K$ is a 2-group. Passing to $K/Q$ is permitted by (3), leaves the torus unchanged since $p\nmid k$, and gives $U_i$ and the direct product in (4).

In the same lifted special group take the determinant-one signed swap of the two lines, in an orthonormal basis in the unitary case. Its square is the image of $i$ and the conjugation action by a second involution of $E$ inverts it, by the injective lift and the matrix calculation. Hence it interchanges the other two involutions. Lift it to $H_i$ and correct by $P_i$ inside $EP_i$ so as to normalize $E$ itself. This gives $w_i$ with $w_i^2 i^{-1}\in C_{P_i}(E)$. It acts on $\bar K$ as an involutory automorphism, fixing $\bar A_i$ pointwise and inverting $U_i$. Every difference $\bar x^{-1}\bar x^{w_i}$ lies in the kernel in (4) by abelianity of the field quotient and is inverted by $w_i$. Its $\bar A_i$ component is therefore trivial by oddness. Conversely the differences on $U_i$ exhaust $U_i$. This proves (4).

## 3. The common action on field characters

If $c\in U_j$, then
$$
                 [U_i,c]\le U_i\cap U_j\le C_{U_i}(c)
$$
by normality and cyclicity in (4). Suppose the image of $U_j$ in the field factor at $i$ has order $u>1$. Choose $c$ mapping onto a generator with fixed field of size $b$, $q=b^u$. The action on $U_i$ is the action on $T_i$ by their equivariant identification in (4). Therefore $|C_{U_i}(c)|=(b-\delta)/m$. The commutator map on the cyclic group has image of order $k/|C_{U_i}(c)|$. The inclusion forces
$$
                      m(b^u-\delta)\le(b-\delta)^2 ,
$$
impossible for $u\ge3$, $m\ge4$, $b\ge3$. Hence $\gamma_i(U_j)=1$ for every $i,j$.

For any linear character $\lambda$ of the field quotient of $H_z$, inflate to $H_z$. Equations (3) and (4) give invariance of $\lambda|_K$ under every $w_i$. The restriction on $C$ is then invariant as well because $\lambda$ kills all 2-elements and $C=K B$. Conjugation by $C$ already preserves this restriction. The transpositions and $C$ generate $N_G(E)$, so the [odd twist exclusion](wc-twist.md) forces $\lambda=1$. The field quotient is cyclic and therefore trivial.

This proof must be read before the use of a full component condition in [confinement](wo-confinement.md). In particular the component in §1 is constructed in a quotient by $P_i$, and (3) supplies the common quotient on which the torus argument is valid. After the conclusion $\Gamma=1$, the [fixed-space calculation](wc-fixed.md) can be used without assuming that $P_i$ is centralized.
