# Eliminating a noncyclic visible image

Use the [project hypotheses](PROJECT.md) at $p\ge5$, and [N](Normalizer.md) with its internal inputs. Put

$$
 K=O_{p'}(H),\quad D=H/K,\quad U\in\operatorname{Syl}_2(K),\quad
 A=\Omega_1 Z(U),\quad \Sigma\in\operatorname{Syl}_2(D).
$$

Let $P_D$ be **any** $p$-subgroup of $D$ normalized by $\Sigma$. Take a lift $P\le N_H(U)$ mapping isomorphically to $P_D$. The following result uses [Theorem P](Arbitrary.md) and the same internal module calculations.

**Theorem V.** If $r_p(P)\ge4$, then $P/C_P(A)$ is cyclic, possibly trivial. The same conclusion holds, without the rank-four hypothesis on $P$ itself, if $r_p(C_P(A))\ge2$.

In particular the theorem applies to $O_p(D)$, whether or not $D$ has components. It does not assume that a Sylow $p$-subgroup of $D$ is normal. Both the choice of a larger kernel and the use of a plane when its normalizer has only rank two build on [T22, 22.3](../T22/TransportPlane.md).

## Proof

The map $N_H(U)\to D$ is onto by Sylow conjugacy in $K$, and has $p'$-kernel. Thus the lift exists by taking a Sylow $p$-subgroup in the preimage of $P_D$. Another use of Sylow conjugacy within that preimage lets us choose a 2-subgroup $T_1\le N_H(U)\cap N_H(P)$ mapping onto $\Sigma$. The kernel $T_1\cap K$ lies in $U$, since $U$ is normal Sylow at two in $N_K(U)$. It centralizes $P$ because $P$ injects into $D$. Consequently

$$
                  T=UT_1\in\operatorname{Syl}_2(H),
                 \qquad UPT_1/U=P\rtimes\Sigma .
$$

On $A$ this gives compatible actions of $P$ and $\Sigma$, since $U$ acts trivially. Write $K_0=C_P(A)$ and $\bar P=P/K_0$. Suppose $\bar P$ is noncyclic. Put

$$
   \Sigma_0=C_\Sigma(\bar P),\quad U_*=\text{preimage of }\Sigma_0
      \text{ in }T,\quad S=\Sigma/\Sigma_0,\quad A_*=\Omega_1 Z(U_*).
$$

We have $A_*=C_A(\Sigma_0)$ since $C_H(U)\le U$ by N. In particular $P$ normalizes $A_*$, and its kernel on $A_*$ is still $K_0$. In fact any element of $P$ moving $A$ has a nonzero displacement space invariant under $\Sigma_0$, with no nonzero vector fixed by that element. A $\Sigma_0$-fixed vector on this space detects its action on $A_*$. Thus the $S$-action is compatible on $A_*$ with the faithful action of $\bar P$ and faithful on $\bar P$.

The group $F=C_P(\Sigma_0)$ maps onto $\bar P$ by fixed points of a 2-group on odd cosets. As $\bar P$ is noncyclic, $F$ contains a plane. It normalizes $U_*$ by the displayed semidirect product, and admits the action of $S$ by conjugation on the $P$-factor.

If $r_p(K_0)\ge2$, the proof of P in its first case applies directly to $A_*$, with the plane normalizer alternative. Indeed a plane of $F$ normalizes $U_*$ and a plane of $K_0$ centralizes $A_*$. For the cost test take the group $\bar P$ with its indicated action of $S$. The proof of P §1 in that case only requires a plane centralizing all of $A_*$ and the faithful action on $\bar P$ for the inequalities on $A_*$ and its dual. No action of $S$ on a larger group of lifts is needed. This gives a contradiction.

Otherwise $K_0$ is cyclic or trivial and $r_p(P)\ge4$. If $\Sigma_0$ centralizes $K_0$, it centralizes $P$ by lifting fixed cosets and then using pointwise fixation of $K_0$. Thus $F=P$ and P applies with the rank-three normalizer alternative.

In the remaining case $\Sigma_0$ acts nontrivially on cyclic $K_0$. Its fixed subgroup there is trivial. Indeed an automorphism acting trivially on the order-$p$ subgroup lies in a $p$-group by successive power layers. Thus $F$ maps isomorphically onto $\bar P$ and has rank at least three, since a rank-four elementary subgroup loses at most one dimension modulo $K_0$. Put $C_0=\Omega_1 K_0$. It is central in $P$, since the automorphism group of an order-$p$ group has order $p-1$. The direct product $F\times C_0\le P$ has rank at least four and acts on $A_*$ through $F$. Give it the action of $S$ already defined on $F$ and the trivial action on $C_0$. This abstract action suffices for P, since it is compatible on $A_*$ and faithful on the quotient by the kernel there. Again $F$ supplies the rank-three normalizer. This contradiction proves V. $\square$

## Consequences

For every choice with $r_p(P)\ge4$ we have $r_p(C_P(A))\ge3$, by restricting the cyclic quotient to a rank-four elementary subgroup. All subgroups of $A$ therefore have normalizer in $H$ when nontrivial. In particular $N_G(T)\le H$ since $\Omega_1 Z(T)\le A$. If $\Sigma$ acts faithfully on $P_D$, [T22, 22.4](../T22/Inactive.md) and [I](Cubic.md) now put the escaping module $E=\langle(\Omega_1 Z(T))^X\rangle$ inside $U$. This last sentence uses the additional faithfulness on $P_D$. The cyclic-image conclusion itself does not.

All lifts here are selected by order and projection inside finite preimages. The auxiliary abstract action on $F\times C_0$ uses the quotient map of the given $\Sigma$-action on $F$ and the identity on one cyclic group. It does not alter the ambient action of any element on $A_*$.
