# A plane normalized by a Sylow subgroup suffices

Use the strong elementary quotient hypotheses of [TorusStrict](TorusStrict.md), with $Q=O_2(H)$, $V=\Omega_1 Z(Q)$, $A=\Omega_1 Z(U)$ and $Z=\Omega_1 Z(T)$. In particular $A=C_V(U)$ and $Z=C_A(T)$ by characteristic two. Suppose
$$
                C_A(P)\ne0,\qquad [A,P]\ne1.
$$
Choose a nonzero $z\in C_A(P)\cap Z$ by the fixed-vector argument.

**Theorem.** There is no plane $L\le A$ normalized by $P,T$ such that $P$ permutes its three nonzero members transitively and $T$ induces a transposition. Consequently with $N=C_P(A)$ we have
$$
                             r_3(N)\ge2 .                            \tag{1}
$$
There is no class, solvability or fixed-commutator hypothesis on $U$ or $K=O_{3'}(H)$.

## 1. The reversed transvection

Suppose we have such a plane. Every nonidentity member of $\langle L,z\rangle$ has centralizer contained in $H$, since the kernel on $L$ in $P$ has index three and so meets a triple in a plane. Also $z\notin L$. Conjugation on $L$ gives $P\rtimes\Sigma\to S_3$, since $U$ centralizes $A$, and this is a quotient of $H$ via $H/K$. The action of $T$ on $L$ is through the sign on that quotient. In particular its transposition condition is unchanged when conjugating an element of $T$ in $H$ back into $T$.

By [Lifts, §1](Lifts.md) take $y=z^g\in T$ inducing a transposition on $L$. Arrange
$$
                        C_T(y)\in\operatorname{Syl}_2(C_H(y)).
$$
Indeed one can conjugate a Sylow of this centralizer containing $y$ into $T$ using $H$ and the sign is unchanged. Let $l$ be the nonzero fixed vector of $y$ on $L$. It is fixed by all of $T$ since $T$ induces just the order-two group on $L$. We have
$$
                      l\in C_G(y)\le H^g .
$$
As $T^g$ is Sylow in $C_{H^g}(y)$ we may adjust $g$ on the left by an element of $C_H(z)$ so as to put $l\in T^g$. This preserves $y$ and $H^g$. Choose $1\ne c\in L^g$ fixed by $l$. Such a member exists since $T^g$ normalizes $L^g$. It commutes with $y$, is distinct from $y$ and belongs to $H$ by control of $l$.

Conjugate $c$ into $C_T(y)$ by $C_H(y)\le H^g$. Both $c$ and $yc$ still have centralizers contained in $H^g$, by the initial control of $\langle L,z\rangle$. At least one of them acts trivially on $L$, since $T$ induces just the transposition group. Thus $L\le H^g$.

Now $y\in V^g$ gives $\langle l\rangle=[L,y]\le V^g$. Therefore
$$
                   V^g\le C_G(l)\cap C_G(y)\le C_H(y).
$$
The group $V^g$ is normal in $H^g$, hence a normal 2-subgroup of $C_H(y)$, so it is contained in $C_T(y)$. In particular it normalizes $L$. Conversely $L$ normalizes $V^g$ and $L\cap V^g=\langle l\rangle$ since $y$ moves $L$. Thus any member of $L$ moving $y$ acts as a transvection on $V^g$. The reverse-transvection test of [TransferLine, §1](TransferLine.md) gives a contradiction. That test uses $z$ fixed by $P,T$, the $3'$-kernel, and conjugation into a Sylow in $H$. It uses no assumption on $[V,U]$. This proves the first assertion.

## 2. Active transvections on any invariant subspace

Let $A_0\le A$ be invariant under $P,T$ with image $P_0$ of $P$. No operator of $\Sigma$ on $A_0$ can be a transvection acting nontrivially by conjugation on $P_0$. Indeed the $P_0$-conjugates of such a transvection have their pairwise products in the odd group $P_0$. The three-vector computation of [KernelLine, §3](KernelLine.md), up to the construction of the plane, gives exactly three distinct displacement lines forming the nonzero members of a plane. The group $P$ acts transitively on them. The action of $T$ on $A_0$ centralizes the transvection and normalizes $P_0$, so preserves that plane and induces a transposition. This contradicts §1. We need no involution of $T$ over the operator.

In particular whenever a subgroup $S\le\Sigma$ acts faithfully on $P_0$ and $S\ne1$,
$$
                            d_{A_0}(S)>r_2(S).                       \tag{2}
$$
For the proof choose an invariant self-centralizing abelian normal subgroup of $P_0$, and take its order-three layer. The action of $S$ is faithful on that layer by [Elementary, §1](Elementary.md). On the constituent individual weights over the field of four elements the orbit lengths are $2^{h_i}$, the dimensions on each orbit are constant, and $\sum h_i\ge r_2(S)$ by faithfulness. Each nontrivial orbit costs at least $2^{h_i}-1$ in fixed codimension as a fixed vector is determined there by one component. Equality with $r_2(S)$ would require just independent pairs, each of multiplicity one, and pointwise fixation on all fixed weight spaces. Thus an element switching exactly one pair acts as an active transvection, which we just excluded. This also proves (2) for groups that need not be realized by commuting involutions of $T$.

## 3. Consequence for the kernel on $A$

Suppose $r_3(N)\le1$. Write $\bar P=P/N$ and $I=C_\Sigma(\bar P)$. The image $[P,I]$ lies in $N$, so $I$ has rank at most one by the independent sign axes in an invariant self-centralizing abelian normal subgroup, as in [CentralActive, §3](CentralActive.md). Set
$$
             U_*=\pi^{-1}(I)\cap T,\qquad
             A_*=C_A(I)=\Omega_1Z(U_*).
$$
As $I$ commutes with the image $\bar P$, this subspace is invariant under $P,T$ and $P$ has the same kernel on it as on $A$. Indeed a nontrivial moving space for $C_P(A_*)$ in $A$ would be $I$-stable and have a nonzero $I$-fixed vector, impossible by the coprime direct sum. In particular $\dim A_*\ge2$ and $C_{A_*}(P)\ne0$ since it contains $z$.

We have $r_3(N_H(U_*))\ge2$. If $I=1$ this follows from $P\le N_H(U)$. Otherwise $[P,I]$ is nontrivial cyclic and inverted by $I$ since it is an odd rank-one group generated by its commutators with $I$. Thus $P=[P,I]\rtimes C_P(I)$ by coprime action, and projecting a triple shows that $C_P(I)$ has rank at least two. It normalizes $U_*$ since it centralizes the chosen lift of the generator of $I$ in $T_1$ and normalizes $U$.

Apply the relative proof of [TorusStrict, §§3–4](TorusStrict.md) with $A_*$ in place of $A$, as specified also in [TransferLine, §4](TransferLine.md). Its hypotheses here are precisely the normalizer rank just checked, $z\in A_*$, the nontrivial action of $P$ on $A_*$, and the $P,T$-invariance of $A_*$. To emphasize the torus step, the required conjugator is chosen in $N_K(U)$ centralizing $\Sigma$ modulo $U$. Thus it normalizes $T$ and $U_*$ and preserves $A_*$. The transported $P$ acts on $A_*$, even if it does not normalize $U_*$. The common-kernel argument on a Sylow subgroup of the primitive prime in the torus then uses just that action. Consequently there is a nonzero subgroup of $\Sigma/I$ with displacement on $A_*$ no greater than its rank. Take a complement to $I$ in its preimage. It acts faithfully on $\bar P$, contradicting (2) with $A_0=A_*$. This proves (1).

### Checks

The two Sylow adjustments in §1 use different subgroups. The first changes the representative of $y$ in $T$ by an $H$-conjugation and keeps its sign. The second keeps $y$ and $H^g$ fixed while arranging $l\in T^g$. The later conjugation of $c$ only requires both of its controlled centralizers to lie in $H^g$, so no preservation of $L^g$ during that conjugation is needed. In particular the transvection plane need not be normal in $H$.

## 4. The controlled case is impossible

In fact the two standing conditions $C_A(P)\ne0$ and $[A,P]\ne1$ cannot hold together. By (1) every nonidentity member of $A$ has centralizer contained in $H$. Also $\dim Z\ge2$, since the $T$-invariant nonzero summand $[A,P]$ has a nonzero $T$-fixed vector and this is independent of $z$.

Take a nontrivial simultaneous sign $\alpha$ on the top of $P/C_P(A)$. Such a sign exists by [Lifts](Lifts.md) since this top is a nonzero quotient of $P/\Phi(P)$. Take $y=z^g\in T$ with negative sign at $\alpha$ and with $C_T(y)$ a Sylow 2-subgroup of $C_H(y)$, by the same conjugation as in §1. There is a vector
$$
          v\in A,\qquad v^y\ne v,\qquad
            v\text{ fixed by the preimage of }\ker\alpha\text{ in }T .
                                                                    \tag{3}
$$
Indeed lift a negative eigenvector of the top in the image group $P/C_P(A)$, first fixed by $\ker\alpha$, then taking a difference under the operator of $y$. This gives a nonidentity element inverted by $y$ and centralized by $\ker\alpha$. On $A$ over a finite splitting field choose a nontrivial weight of its cyclic group, and in that weight space a nonzero vector fixed by $\ker\alpha$. Its opposite weight space is distinct, and $y$ interchanges them. The strict inequality between the two fixed spaces of $\ker\alpha$ and $\Sigma$ descends to the binary field by rank, giving (3).

Pick $1\ne l\in C_A(y)$, for instance $z$. Thus $l\in H^g$, and adjust $T^g$ as in §1 to contain $l$. Take $c\in Z^g$ independent of $y$. It belongs to $H$ by control of $l$, and commutes with $y$. Conjugate $c$ into $C_T(y)$ by $C_H(y)\le H^g$ as before. The two elements $c,yc$ both still have centralizers contained in $H^g$. One has positive sign at $\alpha$, so fixes $v$ by (3). We conclude $v\in H^g$.

The nonzero commutator $[v,y]$ lies in $A\cap V^g$. Hence $V^g\le H$ by control at that commutator. Again $V^g$ is normal in $C_H(y)$ and contained in $C_T(y)$. By (3) the involution $v$ centralizes a subgroup of index at most two in $V^g$, yet moves $y$. This is the forbidden reverse transvection at $z^g$, a contradiction.

Together with [Seven](Seven.md) the conclusion is that in the strong elementary case one must have
$$
                            C_A(P)=0 .
$$
Indeed when $P$ fixes all of $A$, it fixes $Z$ and the strict and natural branches in the hypotheses of Seven have been excluded.
