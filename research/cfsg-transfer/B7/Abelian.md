# The exceptional odd-prime clause requires a nonabelian 2-core

**Theorem.** In [ClauseB.md](ClauseB.md), assume the uniqueness condition at $p$ and the B7 hypotheses. Then $Q=O_2(M)$ cannot be abelian.

We first give a criterion for strong 2-embedding which uses just finite actions. The elementary group used in its rank conditions is the subgroup of involutions and the identity in an abelian 2-group of arbitrary exponent.

## 1. A criterion from ranks of linear maps

Let $G$ have characteristic two type and $M<G$ have a nonidentity abelian normal 2-subgroup $Q$ with $N_G(Q)=M$. Choose $S\in\mathrm{Syl}_2(M)$ and put
$$
       T=S/Q,\qquad b=\log_2|T|,\qquad A=\Omega_1(Q).
$$
Assume $T$ has elementary 2-rank at most two, $\dim_{\mathbf F_2}A>4$, and the following inequalities in its induced action on $A$.
$$
\begin{aligned}
 \operatorname{rank}(\eta-1)&>b+3 && (|\eta|=2,\ \eta\in T),\\
 \operatorname{rank}((\eta-1)(\gamma-1))&>2
     && (|\eta|=2,\ \gamma\in T-\{1,\eta\}).
\end{aligned}                                                     \tag{1}
$$
The maps are composed on the left. Then $M$ is strongly 2-embedded, meaning every $M\cap M^g$ for $g\notin M$ has odd order.

**First step.** If $Q^g\le S$, then $Q^g=Q$. Otherwise choose $y\in Q^g$ whose image $\eta$ in $T$ has order two. The subgroup $A\cap Q^g$ has codimension at most $b$ in $A$, since $[S:Q^g]=2^b$. It centralizes $y$, contradicting (1). Hence $N_G(S)\le M$ and $S$ is Sylow in $G$ by the normalizer condition. Also any 2-subgroup containing $Q$ lies in $M$. Indeed place it in $S^g$ and use the same argument after conjugating back. Conjugacy within $M$ shows that $Q^g\le M$ likewise implies $g\in M$.

**Second step.** We prove $H\le M$ for every subgroup $H$ of characteristic two containing $Q$. Set $R=O_2(H)$ and $E=Q\cap R$. Then $QR$ is a 2-group and lies in $M$ by the first step. We may put it in $S$ by conjugation in $M$. We have
$$
     [Q,R]\le E,\qquad C_H(R)\le R,\qquad R/E\le S/Q
$$
where the last inclusion uses the natural embedding. Here $E$ is abelian, normal in $R$, and centralized by $Q$.

Suppose first that $E\triangleleft H$. Every conjugate $Q^h$ for $h\in H$ acts trivially on $E$ and $R/E$. Such actions on $R$ commute. In fact for any two such automorphisms $\alpha,\beta$ and any $r\in R$, write $\alpha(r)=r e_\alpha$, $\beta(r)=r e_\beta$ with $e_\alpha,e_\beta\in E$. In either order the result is $r e_\alpha e_\beta$ since the automorphisms fix $E$ pointwise and $E$ is abelian. Thus all these conjugates commute modulo $C_H(R)\le R$. Their images generate an abelian 2-group modulo $R$, normal in $H/R$. Therefore $Q\le R$. Now $Q=E\triangleleft H$, as required.

Otherwise take $F=E^h\ne E$ with $h\in H$. This is also an abelian normal subgroup of $R$ and $R/F$ is isomorphic to $R/E$. Choose $y\in F$ projecting to an involution $\eta$ in $R/E$. Since $y$ centralizes $A\cap E\cap F$ and the image of $A\cap E$ modulo $F$ has rank at most two, $y-1$ on $A\cap E$ has rank at most two. For $x\in R$ with image $\gamma$ we have $(\gamma-1)A\le A\cap E$. Thus the second inequality of (1) forces
$$
                          |R:E|=|R:F|=2 .                            \tag{2}
$$

Put $L=E\cap F$. Then $R=EF$, $L\le Z(R)$, and $R/L$ is an elementary abelian plane. Write $2^d$ for the order of the image of $Q$ on $R$ by conjugation. The kernel is $C_Q(R)\le E$, so $[Q:E]\le2^d$. Also
$$
                           d\ge\operatorname{rank}(\eta-1)>b+3.
$$
Indeed elements of $A$ inducing the same action on $R$ have the same commutator with $y$. This is a count of the image of $\eta-1$ on $A$.

The image of $Q$ on $R/L$ has order at most two since it fixes $E/L$ pointwise. Thus the subgroup of $Q$ fixing $R/L$ acts on $R$ with image of order at least $2^{d-1}$. These automorphisms fix $E$ pointwise and change a representative of the other coset by multiplication by an element of $L$. In particular they fix $L$ and commute. The same calculation for $Q^h$ uses $F$ in place of $E$ and gives the same bound by conjugacy. The two images commute with one another as well, by the calculation above with $L$ in place of $E$. They intersect trivially since fixing $E$ and $F$ pointwise fixes $R$. Thus the action of $H$ on $R$ contains a 2-group of order at least $2^{2d-2}$. The inner automorphism group of $R$ has order at most four since $L\le Z(R)$. As $C_H(R)\le R$, the inverse image of the displayed 2-group modulo inner automorphisms gives
$$
               2^{2d-4}\le |H/R|_2
                 \le |S|/|R|
                 = 2^{b-1}[Q:E]
                 \le 2^{b-1+d}.
$$
This forces $d\le b+3$, impossible. This finishes the second step, including when $Q$ or $R$ has exponent greater than two.

**Third step.** For $1\ne x\in Q$ of order two, $C_G(x)$ is a 2-local containing $Q$ and hence lies in $M$ by the second step. For $g\notin M$, this implies $Q\cap Q^g=1$ since an involution in the intersection would put $Q^g\le M$. In fact
$$
                              Q\cap M^g=1 .                            \tag{3}
$$
Otherwise take an involution $x$ there. The binary space $C_{A^g}(x)$ has dimension at least half that of $A$, since the square of the difference with the identity is zero. It lies in $M$ by $C_G(x)\le M$. Since $Q\cap Q^g=1$ it injects into $M/Q$, whose elementary 2-rank is at most two, a contradiction.

Every 2-subgroup meeting $Q$ nontrivially now lies in $M$, by placement inside a conjugate of $S$ and (3). If $u$ is any involution of $M\cap M^g$, put $R_1=O_2(C_G(u))$. The product $C_A(u)R_1$ is a 2-group meeting $Q$ nontrivially by fixed-point counting. Therefore $R_1\le M$ and symmetrically $R_1\le M^g$. Consequently
$$
 [C_A(u),R_1]\le Q\cap R_1=1 .
$$
But $C_G(u)$ is of characteristic two, forcing $1<C_A(u)\le R_1$, contrary to (3). This proves the criterion.

## 2. The ranks in clause B

Assume now that $p\ge5$ and $M$ is as in ClauseB.md with $Q$ abelian. The notation $T$ here refers to $S/Q$ as in §1, **not** the cyclic Sylow factor denoted by $T$ in that file. Use $J=P\cap V$ for that factor, $|J|=p^a$, and $U=P\cap L$ for the additive group of $\mathbf F_{p^2}$. We have $N_G(Q)=M$ because $M$ is a maximal 2-local and $Q$ is a nontrivial normal 2-subgroup.

The complement $B=N_M(P_0)$ acts on $U$ as a subgroup of
$$
          \Gamma L_1(p^2)
            =\{x\mapsto c x,\ x\mapsto c x^p:\ 0\ne c\in\mathbf F_{p^2}\}.
$$
Indeed it normalizes the square scalars induced by $N_L(U)$, as in ClauseB.md, §1. The kernel is $UV$ by §2 there, of odd order. Thus $T$ embeds in this semilinear group since $M/Q\cong B$. It has a cyclic subgroup of index at most two, hence elementary rank at most two, and $2^b\le2(p^2-1)$.

The action of $P=U\times J$ on $A=\Omega_1(Q)$ is faithful. A nonidentity odd-order automorphism of a finite abelian 2-group cannot fix its involutions pointwise. To see this, induct on the subgroups killed by $2^j$. If those killed by $2^{j-1}$ are fixed, an element killed by $2^j$ changes by an involution or the identity, since its square is fixed. Such a change is fixed itself and must be trivial by odd order. Now use $C_M(Q)\le Q$. Moreover $P_0$ acts without nonzero fixed vectors on $A$.

Split the action of $P$ in a finite field of characteristic two. Some occurring character $\chi$ has nontrivial restriction to $U$, and its restriction to $J$ is faithful since $P_0$ is the unique line there. Let $\Lambda$ be the orbit of $\chi|_U$ under the square scalars of $N_L(U)$. It has cardinality $N=(p^2-1)/2$. Every $\lambda\in\Lambda$ has weight space on $A$ for $U$ of dimension at least $d_0=\operatorname{ord}_{p^a}(2)$, counting after extension. Indeed Frobenius squaring gives $d_0$ distinct restrictions to $J$. Each has the full orbit $\Lambda$ of restrictions to $U$ since all scalars in $\mathbf F_p^\times$ are squares in the quadratic field, and $N_L(U)$ centralizes $J$. In particular $\dim A\ge N d_0>4$.

Consider first any involution $\eta\in T$. Every nonidentity element of the semilinear group fixes at most $p-1$ nonzero weights on the dual of $U$, by the bound on the dimension of the fixed space of a nonidentity two-dimensional linear transformation. A nonidentity multiplication by a field scalar fixes none. For $\lambda\in\Lambda$ moved by $\eta$, projection of $(\eta-1)A$ onto its $\lambda$-space has dimension at least $d_0$, simply by using inputs in that space. A basis of the image can be taken from images of single-weight vectors, each supported on at most two weights. Adding the dimensions of the projections gives
$$
       \operatorname{rank}(\eta-1)\ge (N-(p-1))d_0/2=(p-1)^2 d_0/4 .
$$
This exceeds $b+3$. Indeed $d_0\ge3$ since $p\ge5$, and $2(p^2-1)<2^{2p-1}$ for $p\ge5$ by induction, so $b+3\le2p+1<3(p-1)^2/4$ for $p\ge5$.

For $\gamma\in T-\{1,\eta\}$ the three maps $\eta,\gamma,\eta\gamma$ are all nonidentity, and at most two are not field scalars. Thus at least $N-2(p-1)$ members of $\Lambda$ are moved by all three. Projecting $(\eta-1)(\gamma-1)$ on an input of any such weight back onto that weight gives the input itself. Now each image of a single-weight vector has support at most four, giving
$$
  \operatorname{rank}((\eta-1)(\gamma-1))
     \ge (N-2(p-1))d_0/4=(p-1)(p-3)d_0/8>2 .
$$
Rank is unchanged by extension of scalars. This proves all hypotheses of the criterion.

## 3. The contradiction and bounds

The criterion gives strong 2-embedding of $M$. But $L\cong\mathrm{PSL}_2(p^2)$ contains an element $n$ interchanging zero and infinity on its projective line. It does not lie in $M$ since $L\cap M=N_L(U)$ is the point stabilizer. It normalizes the diagonal subgroup of order $(p^2-1)/2$ in $M$. This even-order subgroup lies in $M\cap M^n$, impossible.

All the character estimates use a field splitting the polynomial $X^{p^a}-1$, with $p^a\le|G|$, and elementary spaces of dimension at most $|G|$. In §1 the groups of automorphisms may be computed on finite tables and the inequalities of exponents may equivalently be compared as powers of two. This proves the paper reduction in $I\Sigma_1$. The case of nonabelian $Q$ remains open.
