# Displacement spaces normalized by a plane

Assume the strong elementary hypotheses of [OtherShear](OtherShear.md), and put
$$
 N=C_P(A),\quad I=C_\Sigma(P/N),\quad S=\Sigma/I,\quad
 U_*=\pi^{-1}(I)\cap T,\quad A_*=C_A(I)=\Omega_1 Z(U_*).
$$
Here $r_3(N)\le1$, $C_A(P)=0$ and $r_2(I)\le1$. The last bound follows since $[P,I]\le N$ contains independent simultaneous axes for $I$ on the order-three layer of an invariant self-centralizing abelian normal subgroup as in [LocalPlane, §3](LocalPlane.md). The same section gives $r_3(N_H(U_*))\ge2$, using $P$ if $I=1$, and $C_P(I)$ otherwise. Also $A_*$ is $P$-invariant with $C_P(A_*)=N$. In particular $\dim A_*\ge4$ by the binary general linear order formula in dimensions at most three.

**Theorem.** We have
$$
 N_G(T)\le H,\qquad C_G(Z)\not\le H,\qquad
 C_G([A_*,s])\le H\quad(1\ne s\in S).                                \tag{1}
$$
In particular there is no nonzero subgroup of $Z$ normalized by a plane of $P$. The same is true of any subgroup of $A_*$ centralized by a minimal escaping subgroup through $T$.

## 1. A local normalizer calculation

Take any $\Sigma$-invariant elementary triple $B$ of $P$, and work on $A_*$ over the field of four elements. Group opposite weights into their binary summands. Let $t\in\Sigma$ move an individual weight $\lambda$ and $D$ be its binary pair space. Then
$$
          1\ne [D,t]\le [A_*,t],\qquad
          \ker_B(\lambda-\lambda^t)\le N_H([D,t]).                  \tag{2}
$$
Indeed on this kernel the operators from $B$ commute with transport from the individual weight space at $\lambda$ to its image at $\lambda^t$. They do the same on the opposite weight. Thus the binary difference space is invariant. The action is nontrivial since the individual weights are different. In particular the normalizing group in (2) contains a plane at three. For a weight taken to its opposite, both component spaces give a controlled displacement in the usual pointwise sense. When the two binary pairs differ the normalizer is the important assertion.

For $1\ne s\in S$ we can always obtain a displacement with a normalizing plane, as follows. Take the invariant self-centralizing abelian normal subgroup of $P$ and a $\Sigma$-invariant triple $B$ containing its order-three layer by [Code, §1](Code.md). If a lift $t$ moves an individual weight of $B$ on $A_*$ use (2). Otherwise the displacement of $t$ lies in the direct sum of the individual binary pair spaces and the $B$-fixed part, and at least one of the restrictions is nonzero by strict displacement. That restriction gives a subspace of $[A_*,t]$ fixed by a plane of $B$. Thus $C_G([A_*,s])\le H$ by local containment in both cases.

The identical proof applies to any nonidentity operator in $\Sigma$ on any nonzero $P,T$-invariant subspace of $A$ on which the operator acts nontrivially. Faithfulness of the whole action of the signs on $B$ is unnecessary.

## 2. Centralization of $Z$ must escape

By strict displacement [OtherShear, (1)](OtherShear.md), the largest elementary subgroups of $T$ all lie in $U_*$, on comparing any exception $L$ with $(L\cap U_*)A_*$. Their join $J(T)=J(U_*)$ has normalizer contained in $H$ by the plane in $N_H(U_*)$. Hence $N_G(T)\le H$. By [Primitive, §4](Primitive.md) the group $T$ is Sylow in $G$ and there is a minimal escaping $X$ through $T$ in an escaping 2-local.

Suppose $C_G(Z)\le H$. Use the relative version of [CentralStrict, §§1–3](CentralStrict.md) as specified in [TorusStrict, §3](TorusStrict.md). For clarity the use of a $P$-fixed element $z$ there was solely to put $C_G(Z)$ inside $H$ up to the comparison (5) of CentralStrict. Here this containment is the supposition. The largest elementary argument gives $R=O_2(X)$, $X/R=\operatorname{SL}_2(2^n)$ with $n$ odd, $M=X\cap H=N_X(T)$ and $T=RU_*$. The subgroup $U_*$ is normalized by $M$ because it is defined by the abelian projection on $T$. Thus the transports of $U_*,A_*,Z$ are well defined across the $2^n+1$ labels. The displacement comparisons there are all through $S$ and only use strictness on $A_*$, giving (5) of CentralStrict.

In particular, writing $L_j$ for a transported largest elementary group projecting onto translations at label $j$, we obtain
$$
                    [A_{*i},R]\le C_G(L_j)\quad(j\ne i).
$$
Indeed by (6) there $R\cap U_{*j}$ centralizes the sum of all transported centers. Thus the actions of $R$ and $L_j$ commute on that sum. The displacement of $L_j$ lies in the central module $\langle Z^X\rangle$ by (5) there and this module is fixed by $R$, proving the displayed relation. The proof works also at three labels, or that case can be excluded beforehand by the codimension-one argument there.

Since $R$ projects onto $S$ at label $i$ and $S\ne1$, §1 gives $L_j\le H_i$. This contradicts translation at $j$ moving the point $i$. Hence $C_G(Z)\not\le H$, proving (1). In particular an $X$ as above may now be chosen inside $C_G(Z)$.

### Scope

A displacement vector supported on two different ternary weight pairs can have only a line in its pointwise stabilizer in the triple. The normalizer in (2) supplies the second dimension because the two weights agree on a plane. This is why the earlier condition on pointwise stabilizers of vectors in the center is no longer needed.
