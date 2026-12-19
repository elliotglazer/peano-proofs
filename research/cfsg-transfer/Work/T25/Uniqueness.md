# A sufficient uniqueness test and two obstructions

On the [B8 domain](PROJECT.md) choose $p=3$ if $e_3\ge4$, otherwise any odd $p$ with $m=e_p\ge4$. Write $P\in\operatorname{Syl}_p(G)$, $A=A(P)$, and suppose $W(p)$.

## U1. Containing a strongly embedded subgroup

Assume $A$ is strongly $p$-embedded. This follows from [Lines](Lines.md) if all planes extend in $P$ and all lines there are constrained. Indeed $A<G$ by locality and simplicity.

Take any maximal 2-local $M$ containing $A$, put $Q=O_2(M)>1$ and $V=\Omega_1 Z(Q)$. Then $N_G(Q)=M$ by maximality. Also $r_p(M)=m=r_p(G)$ since $P\le M$. The subgroup $M$ is strongly $p$-embedded. Indeed any element of order $p$ in $M\cap M^g$ lies in some $P^a$ and $P^{bg}$ for $a,b\in M$, forcing $bg a^{-1}\in A$, hence $g\in M$.

Call a 2-local $X\nleq M$ meeting $M$ in a $p$-plane an escape. If one exists, choose one maximizing $|R|$, $R=O_2(X)$. Replace it by $N_G(R)$, which contains it and has the same 2-core by maximality of the order. Put
$$
      X=N_G(R),\quad B=M\cap X,\quad K=O_{p'}(X),\quad
      Y=X/K,\quad B_0=B/K,\quad L=O_{p'}(M).
$$
Take a plane $E\le B$. Use the plane case of [T21, Escape §§2–3](../T21/Escape.md), which has no upper rank hypothesis. The deductions needed here are as follows.

* $B$ is strongly $p$-embedded in $X$ by restriction, and contains a Sylow $p$-subgroup of $X$ by normalizer growth. Coprime generation on $K$ with $E$ gives $K\le B$, since the centralizers of lines in $E$ lie in $B$.
* $B_0$ is strongly $p$-embedded in $Y$ by quotienting out the common normal $p'$-subgroup $K$. Also $r_p(Y)=r_p(X)\ge2$ by lifting through $K$. Thus $Y$ is almost simple with socle $S$ of order divisible by $p$, and $B_0\cap S$ is strongly $p$-embedded in $S$, by [Intersections §2](../../B7/Intersections.md). Here $S$ is a section of the proper 2-local $X$ within $K_C(G)$.
* $|K:R|$ is odd. Otherwise take an $E$-invariant Sylow 2-subgroup $T$ of $K$ by counting its Sylows modulo $p$. Then $T>R$, so $N_G(T)\le M$ by maximality. But $X=K N_X(T)\le M$. Every nontrivial 2-subgroup of $Y$ invariant under $EK/K$ likewise has normalizer in $B_0$, by applying the same argument to its preimage as in T21.

## U2. Two tests on different sections

For any escape as above one of the following holds.

**(i)** $O_2(B_0)\ne1$. This holds if $Q\nleq R$. In that event $QR$ is a 2-group since $R\le M$, and $N_Q(R)>Q\cap R$ by the normalizer condition. The group $N_Q(R)$ is normal in $B$. If it were in $K$, normality there would give
$$
                      N_Q(R)\le O_2(K)\le O_2(X)=R,
$$
impossible. Its nontrivial image is the required normal 2-subgroup. It acts nontrivially on $S$, since the socle has trivial centralizer in $Y$.

**(ii)** $Q<R$ and the $E$-invariant subgroup
$$
                       W=C_V(R)=\Omega_1 Z(R)
$$
is nonzero, proper in $V$ and **not normal in $M$**. Indeed if $Q\le R$, equality would imply $X=M$. Every central involution of $R$ centralizes $Q$ inside $M$, so belongs to $Q$ by characteristic two and then to $V$. Conversely $C_V(R)\le Z(R)$ since $V\le Q\le R$. The group $X$ normalizes $W$. If $M$ normalized $W$, maximality of $M$ among 2-locals would force $N_G(W)=M$, contradicting escape.

Thus it suffices to check the following two conditions.

1. In each 2-local $X$ with $r_p(X)\ge2$, if $Y=X/O_{p'}(X)$ is almost simple, then no strongly $p$-embedded subgroup of $Y$ has nontrivial 2-core.
2. For each nontrivial 2-subgroup $R/Q$ of $M/Q$ normalized by the image of a plane $E\le M$, its fixed subgroup on $V$ is normal in $M$.

Under these tests $M$ has plane containment and hence all the hypotheses of [T26](../T26/PROJECT.md). Test 1 can be restricted to the maximal-order candidates of U1, with the odd-index and normalizer restrictions there. Test 2 is automatic if $Z(Q)$ is cyclic, or if $M/Q$ has odd order, or if every 2-subgroup of $M/Q$ normalized by a plane centralizes $V$. Neither test is asserted to hold on the full domain.

## U3. Sharpening the second obstruction

Assume $O_{p'}(B_0)$ has odd order. Then $O_2(B_0)=1$, so (ii) holds. By [T21, Escape §3](../T21/Escape.md),
$$
   R\cap L\in\operatorname{Syl}_2(L),\qquad
   BL/L=N_{M/L}(RL/L).
$$
Indeed the image of $B\cap L$ in $B_0$ is normal of order prime to $p$, so odd. Since $|K:R|$ is odd, $(B\cap L)/(R\cap L)$ is odd too. Any increase of $R$ to a larger 2-subgroup of $RL$ gives an increase in $N_{RL}(R)=R N_L(R)$, contradicting that parity since $N_L(R)=B\cap L$. Thus $R$ is Sylow in $RL$. This proves both statements, the second by the Frattini argument.

If $R\le L$, then $M=LB$ and $K\le L$, since the normal $p'$-group $K$ of $B$ has normal $p'$-image in $M/L$, necessarily trivial. In particular $B$ contains a Sylow $p$-subgroup of $M$ by lifting through $B\cap L$, so **$r_p(Y)=m$**. The quotient $M/L$ is isomorphic to $B_0/O_{p'}(B_0)$, and the action of $L$ on $V$ is nontrivial by (ii).

If $R\nleq L$ and $M/L$ is constrained, every elementary $p$-subgroup of $B$ admits a proper elementary extension in $M$. Otherwise [Constrained C3](Constrained.md), applied to $M$ itself, places the invariant $p'$-group $R$ in $L$. Thus $2\le r_p(Y)<m$ in this case.

## U4. Finite interpretation

The escape maximum is over at most $2^n$ subgroups of the original table. Each quotient and coprime lift uses the bounds of [Signals S5](Signals.md), [Constrained C6](Constrained.md) and [T21, Escape §6](../T21/Escape.md). The tests in U2 are bounded group and action tests on the table and its sections. No inference of the tests on an unbounded catalogue is made.
