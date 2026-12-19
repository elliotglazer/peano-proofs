# Excluding strict displacement in the presence of a visible elementary action

Use [the project hypotheses](PROJECT.md), [N](Normalizer.md), [M1 and M2](Module.md). Let $Q=O_2(H)$ and $Q\le U_*\triangleleft T$. Set

$$
  \sigma:T\longrightarrow S=T/U_*,\qquad A=\Omega_1 Z(U_*).
$$

We assume that $P\le H$ is elementary of rank $r\ge4$ at the prioritized prime $p\ge5$, normalizes $A$, and that the actions on $A$ extend to $P\rtimes S$ for an action of $S$ on $P$ faithful on $P/C_P(A)$. In addition assume one of the following.

1. A subgroup of $H$ elementary of rank at least three at $p$ normalizes $U_*$.
2. A $p$-plane $F_0\le H$ normalizes $U_*$ and for every line $B\le F_0$ we have $r_p(\langle B,C_H(A)\rangle)\ge2$.

**Theorem S.** These hypotheses are impossible. In particular when $U_*=T\cap O_{p'}(H)$ only the indicated action of $P\rtimes S$ is needed. There is no assumption that $S$ is abelian or that every involution lifts.

The argument extends [Twice §§2–4](../../HighRank/three/Twice.md) by using the four-weight crossing test and the transport across the kernel. We distinguish the strict inequality that controls the largest subgroups of $T$ from possible equality on a subgroup of the escaping 2-core.

## 1. The orbit product

By [W1](Weights.md), $d_A(B)\ge 2r_2(B)$ on every elementary $B\le S$. This implies $J(T)=J(U_*)$. Indeed if a largest elementary subgroup $L\le T$ is outside $U_*$, then $(L\cap U_*)A$ is elementary, and the rank gain over $L\cap U_*$ is at least $d_A(\sigma L)>r_2(\sigma L)$, impossible. Since $N_H(U_*)$ contains a plane, containment gives $N_G(J(T))\le H$.

Take the escape $X$ from N with core $R=O_2(X)$, point stabilizer $M=X\cap H$ and $C=\operatorname{core}_X(M)$. Choose a largest elementary $L\le T$ outside $R$, possible since otherwise $J(T)=J(R)$ is normal in $X$. Thus $A\le L\le U_*$ by adjoining central involutions of $U_*$. We have $A\le R$ by [C](Crossing.md).

The group

$$
                             V=\langle A^X\rangle
$$

is elementary and contained in $R\cap U_*$. For $x\in X$ put $b=r_2(\sigma A^x)$ and $c=r_2(\sigma_x A)$ where $\sigma_x$ is the transported quotient. Since $A\cap U_*^x$ centralizes $A^x$, we have $2b\le d_A(\sigma A^x)\le c$. Reversing the labels gives $2c\le b$, so both vanish. It follows that all the translates commute pairwise by conjugation.

## 2. Comparing the two ranks

Put $B_0=L\cap R$ and

$$
 j=r_2(L/B_0)>0,\qquad k=r_2(B_0/C_{B_0}(V)).
$$

Then

$$
                   2k\le d_V(B_0)\le d_V(L)\le j+k.
\tag{1}
$$

For the first inequality start with $B_0$ and pass successively to the kernels on $A^x$, which these subgroups normalize since $B_0\le R$. At each step the rank drop equals the rank of the image under $\sigma_x$ by faithfulness on $A^x$. The gain in fixed dimension on $V$ is at least the gain on that $A^x$, hence at least twice the rank drop by W1. At the end the kernel centralizes $V$. The last inequality follows by comparing $L$ with $C_L(V)V$, elementary in $T$. Indeed $L\cap V\le C_V(L)$ and $C_L(V)\ge C_{B_0}(V)$.

If $k=j$, then $C_V(B_0)=C_V(L)$. Putting any one $A^x$ first in the successive-kernel calculation shows that

$$
             d_{A^x}(B_0)=2r_2(\sigma_x B_0)
                              \qquad(x\in X).
$$

Thus $L$ centralizes a vector of $A^x$ centralized by a plane of $P^x$ by W1, including the zero-image case. Containment gives $L\le H^x$ for every $x\in X$. This implies $L\le T\cap C=R$, impossible. Therefore $k<j$.

## 3. The sole nontrivial factor

By M1 each nontrivial simple factor of $V$ costs at least $j$ in $d_V(L)$. There is at most one by (1) and $k<j$. There is at least one since otherwise the action is triangular with all diagonal entries one. Then $O=O^2(X)$ centralizes $V$ and hence $A$, which is normalized by a plane, giving $O\le H$ and $X=OT\le H$.

Let $V_2/V_1$ be this factor in a composition series. Then

$$
 [V,O]\le V_2,\qquad [V_2,R]\le V_1,\qquad [V_1,O]=0.
$$

Indeed odd-order elements centralize the two sections with all factors trivial and $R$ acts trivially on every simple module. Since $A$ is $T$-invariant and generates $V$ by translation,

$$
                     V=A+V_2,\qquad [V,R\cap U_*]\le V_1 .
$$

In particular $[R,L]\le R\cap U_*$ acts trivially modulo $V_1$. By conjugating, the same is true of $[R,\langle L^X\rangle]$. We have $\langle L^X\rangle T=X$ by the core and uniqueness over $T$, so $O\le\langle L^X\rangle$. Thus $O$ and $R$ commute on $V/V_1$, and $[V,O,R]\le V_1$ gives $[V,R,O]\le V_1$. As $O$ fixes $V_1$ pointwise, each odd-order generator of $O$ acts on $[V,R]$ by an operator with square-zero difference. Its square is the identity, whence

$$
                           [V,R,O]=0 .
$$

If $\sigma(R)\ne1$, choose an involution $b$ in this image. The nonzero controlled subspace in $[A,b]$ of W2 now lies in $[V,R]$, giving $O\le H$ as before. Hence $R\le U_*$. In this case $A\le\Omega_1 Z(R)$ because $A\le R$. Apply [T](Transport.md) with $T_0=U_*$ under the first hypothesis, or [the plane refinement](../T22/TransportPlane.md) under the second. In the latter case the proof there requires only the plane and rank conditions stated here, independently of which kernel lies in $U_*$. Both give $[A,O]=1$, the same contradiction. This proves S. $\square$

## 4. When the prime is three

The following narrower transfer to $p=3$ is direct. Keep the action, normalizer condition and $r\ge5$. Assume that for every realized elementary $B\le S$ (image of an elementary subgroup of $T$),

$$
              d_A(B)\ge2r_2(B)
$$

and in equality $C_A(B)$ contains a controlled subspace. For example the last condition holds if each such equality has a weight orbit of length at most two. W2 and W3 apply at three, and C uses no lower bound on the Frobenius degree when $r\ge5$. Thus §§1–3 give a contradiction. This proves only this conditional assertion at three. Inverting a single weight pair over $\mathbf F_4$ can cost one binary dimension, so the initial strict bound is not automatic there.
