# 22.7. Removing the kernel on the odd action

Let $p\ge5$ and use [PROJECT](PROJECT.md), $K=O_{p'}(H)$, $D=H/K$, $T\in\operatorname{Syl}_2(H)$, $U=T\cap K$, $A=\Omega_1 Z(U)$ and $S=T/U$. Assume the primitive inputs of [22.6](Active.md).

**Corollary 22.7.** Suppose $S$ in $D$ normalizes and acts faithfully on a $p$-subgroup of elementary rank three. Lift this subgroup to $P\le N_H(U)$ with $T=UT_1$ and $T_1$ normalizing $P$, after Sylow conjugacy as in [22.2 §2](TwiceAny.md). In particular $UPT_1/U=P\rtimes S$ since the kernel is $p'$ and $N_K(U)/U$ is odd. Put
$$
             P_0=C_P(A),\qquad I=C_S(P/P_0),\qquad P_1=C_P(I).
$$
Then
$$
                  r_p(P_0)\ge2,\qquad r_p(P_1)\le1 .                \tag{1}
$$
Consequently $P/P_0$ is cyclic, $I\ne1$, and $S/I$ is cyclic. These assertions include $P_0=P$ with trivial quotient. They do not assert that $P_0$ is normal in $H$.

## Proof

Let $U_*$ be the preimage of $I$ in $T$, $S_*=T/U_*$ and $A_*=\Omega_1 Z(U_*)$. Then
$$
            A_*=C_A(I),\qquad C_P(A_*)=P_0,\qquad
                    P_1\le N_H(U_*).                              \tag{2}
$$

Indeed $O_2(H)\le U$, and every member of $A_*$ centralizes $O_2(H)$ and therefore lies in it. This gives the first assertion. On $A$ the operator groups from $I$ and $P$ commute. Hence $P$ preserves $A_*$. For each element of $P$ acting nontrivially, its nonzero moving part on $A$ is $I$-invariant and contains a nonzero fixed vector of the $2$-group $I$. This vector is still moved by the element of $P$ by the coprime decomposition. This proves the second assertion without requiring $P$ abelian. The third follows directly in $UPT_1/U=P\rtimes S$, since $P_1$ commutes with the image of $U_*$. Every coset of $P_0$ in $P$ has odd order as a set and is $I$-invariant, so it has an $I$-fixed member. Thus $P=P_0 P_1$.

Suppose first $r_p(P_0)\le1$. If $I=1$ then [22.6](Active.md) applies directly with $U_*=U$, rank-three normalizer $P$ and faithful action on $P/P_0$, a contradiction. Otherwise $P_0$ is nontrivial cyclic. The action of $I$ on $P_0$ is faithful. Indeed an involution in its kernel fixes both $P_0$ and $P/P_0$ and hence $P$ by fixed lifting in odd cosets. A nonidentity $2$-automorphism of a cyclic odd $p$-group fixes no nonidentity element, since the kernel of reduction modulo $p$ in its unit group is a $p$-group. Therefore
$$
                       P=P_0\rtimes P_1,\qquad r_p(P_1)=2.
$$
The rank lower bound follows by projecting an elementary triple, and the upper bound by adjoining the central line $\Omega_1 P_0$ to any elementary subgroup of $P_1$. This line is central by normality in the $p$-group.

The group $S_*$ acts on $P_1$ since $S$ normalizes $P_1$ and $I$ fixes it. Extend this action by fixing $P_0$ pointwise. This is an action on the given semidirect product $P$, because the conjugation map $P_1\to\operatorname{Aut}(P_0)$ is $S$-invariant, the target being abelian. It agrees on $P/P_0$ with the given action there. Hence the actions on $A_*$ of $P$ and $S_*$ extend to the required $P\rtimes S_*$ by (2), with faithfulness on $P/C_P(A_*)$. A plane in $P_1$ normalizes $U_*$ and its lines can be enlarged by the centralizing line $\Omega_1P_0$ in the second normalizer condition of 22.6. The resulting contradiction proves $r_p(P_0)\ge2$.

Now suppose $r_p(P_1)\ge2$. Here $P_0$ need not be cyclic. The group $P_1$ normalizes $U_*$, and $S_*$ acts on $P_1$ through $S$. Moreover $P_1/C_{P_1}(A_*)\simeq P/P_0$ by (2), with faithful $S_*$-action. If $r_p(P_1)=3$, use 22.6 directly with $P_1$. We explain the rank-two case separately.

For every elementary $B\le S_*$, (2) of [22.6 §1](Active.md) still gives $d_{A_*}(B)\ge2r_2(B)$ using $P_1$ in place of $P$. Its proof used just faithfulness on $P_1/C_{P_1}(A_*)$. **Every** nonzero subspace of $A_*$ is now controlled since $P_0$ centralizes $A_*$. The two other facts needed in [22.6 §§2,6](Active.md) follow at once. Namely nonidentity involutions in $S_*$ act nontrivially and have controlled displacements, and any common fixed space for a $2$-group on $A_*$ is nonzero and controlled. A plane of $P_1$ normalizes $U_*$, with the extra condition in 22.3 supplied by $P_0$. Apply 22.6 §2 up to the exclusion of $r_p(P_0)\ge2$ under $A_*\not\le R$. Thus $A_*\le R$. Then §6 applies unchanged. This contradiction proves (1).

The cyclicity of $P_1$ follows as at the end of [22.6](Active.md), and $P/P_0$ is its image. The $2$-part of the units of a cyclic odd $p$-group is cyclic by reduction modulo $p$. Finally $I=1$ would give $P_1=P$, excluded. This proves the corollary.

## Scope

The hypothesis holds, for example, when $r_p(O_p(D))=3$ and $C_D(O_p(D))$ has odd order, using the normal $p$-core. The corollary does not automatically supply such a normalized subgroup in the presence of components. For the surviving case it supplies exactly the centralizing plane required by [22.4](Inactive.md), even when $P$ acts trivially on $A$. The constructions in this note use one additional normalizer, quotient and kernel search on the given groups. Each is a bounded enumeration of subgroup masks of length at most the original table order, with action identities checked on the corresponding pairs or triples of entries.
