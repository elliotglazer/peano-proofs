# All passive actions and an escaping subgroup

Use [Theorem G](Greatest.md) in its residual case. Write $V=V_M$, $P=C_T(V)$, $D=C_G(V)$, $A=M/D$, and $S=T/P$. In particular there is a unique maximal local $M_c$ over $C$, there is a distinct $M$ maximal for $\le_T$, $V\le E$ and $A$ has no transvection. We call $H$ local here if $T\le H$ and $O_2(H)>1$.

## 1. No exception over the centralizer

Set $M_0=N_M(P)$. By (G2) and the Sylow factorization,
$$
                 M_0\le N_G(B),\qquad M=M_0 D.
$$
Consequently $M$ is the only maximal local containing $M_0$, by maximality for $\le_T$. Thus $N_G(Y)\le M$ for every nontrivial 2-group $Y$ normalized by $M_0$. In particular this holds for every nontrivial characteristic subgroup of $B$, including $J$.

We use the following consequence of [(457)–(458)](../../HighRank/quasithin/Empty-centralizer.md) and [(459)](../../HighRank/quasithin/Empty-baumann.md). There is no solvable local $H$ with a unique maximal subgroup over $T$ and with
$$
            H\nleq M,\qquad [Z,H]\ne 1 .                         \tag{P1}
$$
Indeed $Q=O_2(H)$ cannot contain $J$, since then $J=J(Q)$ and $H\le N_G(J)\le M$. No nontrivial characteristic subgroup of $B$ is normal in $H$. Thus the hypotheses of the production argument in §2 of Empty-centralizer hold. Use the unique maximal subgroup over $T$ for its core calculation. The local has characteristic two and the odd elementary rank bounds by inclusion in $N_G(Q)$. The resulting one or two $A_4$ groups generate $H$ together with $T$. By (459) there is a nontrivial 2-group normalized by $H$ and $N_G(B)$, contradicting uniqueness over $M_0$. This use of (459) requires the elementary 3-rank bound for **all** full 2-locals.

In fact $M_c$ is passive as well. Otherwise apply (441)–(442) as in Theorem G §3 to $M_c$ on $V_{M_c}$. Select a $T$-orbit of the moving two-spaces on which $J$ contains an individual sign in its image. Let $R$ be the product of the order-three rotation groups on these spaces, trivial on the complementary spaces. The image $S_c$ of $T$ normalizes $R$ and acts irreducibly on it, by independent signs and transitivity. Choose $H$ minimal over $T$ inducing $R S_c$ inside $N_{M_c}(P_{M_c})$. The latter is solvable by (439). Here $P_{M_c}>1$ is normal in $H$. Every proper subgroup over $T$ induces just $S_c$ by irreducibility and minimality. Hence the preimage of $S_c$ is the unique maximal subgroup over $T$. The sum of the sign-fixed vectors in the orbit lies in $Z$. Rotating individual coordinates shows that its $H$-orbit spans the sum of the selected two-spaces. Thus $[Z,H]\ne1$ and $[V_H,J]\ne1$. This excludes $H\le M$, since $V\le E$. We have contradicted (P1).

It follows that **every** maximal local is passive, $M$ is greatest by (G2), and
$$
                 V_N\le V,\qquad N=(M\cap N)D_N
                 \quad(N\in\mathcal M).
                 \tag{P2}
$$
In particular every local is contained in $\langle M,C\rangle$. If using the generation theorem [Escape](../Generation/Escape.md), this gives $G=\langle M,C\rangle$. No generation assertion is needed in the next reduction.

## 2. Properties of a minimal escape

Take $H$ minimal over $T$ among local subgroups outside $M$. One exists since $C\nleq M$. All proper subgroups over $T$ in $H$ are local, since they contain $O_2(H)$, and thus belong to $M$. Put
$$
        H_1=H\cap M,\quad H_0=\bigcap_{h\in H}H_1^h,\quad
        Q=O_2(H),\quad F=\Omega_1 Z(Q).
$$
Here $H_1$ is the unique maximal subgroup over $T$, $J\nleq Q$ as in §1 and $H_0\cap T=Q$ by the Frattini argument. Indeed $H=H_0 N_H(H_0\cap T)$, so the normalizer, containing $T$, must be all of $H$. Hence $H_0/Q$ is odd and solvable.

If $[Z,H]\ne1$, the kernel on $V_H$ is contained in $H_0$ since otherwise it generates $H$ together with $T$ and centralizes $Z$ as does $T$. The soluble image (439) would give solvability of $H$, contradicting (P1). Therefore $H\le C$.

In fact
$$
    H=C_H(F)T,\qquad [V,Q]\ne1 .                                 \tag{P3}
$$
Suppose $C_H(F)\le H_0$. Then the action on $F$ has trivial 2-core. Indeed the preimage $Y$ of such a core has $Y T$ a subgroup with $Y\le C_H(F)T\le H_1$, so $Y\le H_0$ and $Y\cap T\le Q$. Thus (439) gives a solvable image. If nontrivial, it has a nontrivial normal odd subgroup $R$. Its moving space $[F,R]$ is nonzero, $T$-invariant, and has zero intersection with the fixed space of $R$ by odd averaging. This is impossible since $C_F(T)=Z$ is fixed by $H$. The trivial image would give $C_H(F)=H$, also impossible. Thus $C_H(F)T=H$. If $[V,Q]=1$ then $V\le F$ by characteristic two and $V\triangleleft T$ gives $H\le N_G(V)=M$, a contradiction.

In particular $X=V\cap Q$ is nontrivial, as it contains $[V,Q]$. If $[V,Q]\le Z$ then $V\le Q$. Indeed the kernel in $H$ on $Q/Z$ acts on $Q$ by displacements in the central group $Z$ which it fixes pointwise. Its automorphism image is a 2-group and its kernel lies in $Q$, proving the claim by normality.

If $V\le Q$ then
$$
              U=\langle V^H\rangle\le Q
              \quad\text{is elementary abelian}.                  \tag{P4}
$$
Indeed $V,V^h$ normalize each other since both are normal in $Q$. If they fail to commute, the rank of $V^h/C_{V^h}(V)$ is strictly smaller than the codimension of $C_V(V^h)$ in $V$ by (441)–(442) and the absence of transvections. The opposite strict inequality holds by conjugation. This excludes every noncommuting pair.

