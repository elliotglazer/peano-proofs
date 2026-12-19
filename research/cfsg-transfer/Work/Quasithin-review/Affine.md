# The elementary orbit with two odd coordinates

Use the [T19 hypotheses](../T19/PROJECT.md) and [local notation](../T19/01-four.md). Assume $U_C=\langle V^C\rangle$ abelian. Choose $H$ minimal among $T\le H\le C$ outside $M$, and write

$$
 P=O_2(H),\quad U=\langle V^H\rangle,\quad Z=\langle z\rangle,\quad
 F=U/Z,\quad u=vZ,\quad K=C_H(U),\quad W=T/P.
$$

As in T19, $V=\langle z,v\rangle$, $C=C_G(z)$, $N=T\cap C_G(V)$, and $c$ is the element of order three in (4). Conjugation acts on the right. Assume [T19/04 (16)](../T19/04-primitive.md) with regular subgroup $R$ of order $p^2$ for an odd prime $p$. Thus

$$
 H/P=R\rtimes W,\quad R\simeq C_p^2,\quad W\le\mathrm{GL}_2(p)
$$

and $W$ is an irreducible nontrivial two-group. The action on $F$ is faithful with the orbit of $u$ spanning $F$ and $W$ fixing $u$. Use $R$ for the subgroup of the quotient. Any lift used below will be specified separately.

**Adjacent pairs.** I prove that $[U,U^c]=1$. The proof includes the case in which the displacement group on each side is cyclic of order two acting by inversion on $R$. Sections 3–4 below give a square obstruction in that case. The shortest noncommuting pair in [T19/03](../T19/03-distance.md) must consequently have at least one intermediate $H$-vertex.

## 1. Some facts about the two coordinates

By (2) and (5) in T19/01, $U\le Q\le P$, $[P,U]\le Z$ and $K=C_P(U)$. The commutator gives an equivariant embedding

$$
 \lambda:P/K\hookrightarrow F^*,\qquad
 [a,x]=z^{\lambda(x)(aZ)}\quad(a\in U,\ x\in P).
 \tag{Q1}
$$

Here the dual is binary. The annihilator of the image is $C_U(P)/Z$. The subgroup $R$ centralizes this annihilator. Indeed $P$ acts trivially on $\Omega_1 Z(P)$, so its action factors through $H/P$. If the odd normal subgroup $R$ had a nonzero moving part on $\Omega_1 Z(P)$, that summand would be $T$-invariant by averaging. Its nonzero $T$-fixed point would belong to $\Omega_1 Z(T)=Z$, whereas $Z$ belongs to the fixed summand for $R$. Since $C_U(P)\le\Omega_1 Z(P)$ the assertion follows. In particular, if $C_F(R)=0$ then (Q1) is onto. In that case $P\cap N$ induces exactly the functionals vanishing at $u$.

By (4), $YT/N=S_3$ in its action on $V^\#$, with $N$ normal in $YT$ and $[T:N]=2$. For $i$ modulo three use

$$
 U_i=U^{c^i},\quad P_i=P^{c^i},\quad Z_i=Z^{c^i},\quad K_i=K^{c^i},\quad F_i=U_i/Z_i.
$$

The letter $U_0$ here means $U$, independently of the kernel notation of T19/03. Each $U_i$ lies in $N$, since $U$ is abelian and contains $V$. The three labels with their subgroups are permuted by $YT$ as the three points $Z_i$. This follows from $T$ preserving the initial label and its full stabilizer being $T$ by the action on $Z$. In particular $N$ normalizes all these subgroups. Since $[P,V]=Z$ we have $T=NP$. The image of $N$ on $F$ is therefore the whole of $W$.

## 2. The only possible adjacent action

Suppose $[U_0,U_1]\ne1$. This is a minimum-distance pair, so (12)–(13) of T19/03 apply. Transposition of the labels gives equal ranks

$$
 r=\dim U_1P/P=\dim U_0 P_1/P_1>0.
$$

Write $J=U_1P/P$. The normalization by $N$ gives $J\triangleleft W$. It is elementary abelian and $r\le2$ by simultaneous diagonalization on $R$. Every nonzero normal subgroup of $W$ contains a central involution by the fixed point count. The only central involution is inversion $\iota$ on $R$, since its two eigenspaces are $W$-invariant. In particular $\iota\in J$.

As in [T19/04 §2](../T19/04-primitive.md#2-odd-elementary-regular-actions), the weights of $R$ over a splitting field in characteristic two occur with multiplicity at most one. They arise from the regular permutation module with $W$ permuting its weight vectors by the same action as on characters. Let $d_*$ count the nontrivial weights. Since inversion interchanges them in pairs, (13) gives

$$
 2\operatorname{ord}_p(2)\le d_*\le 2(r+1)\le6 .
$$

There must be two independent lines of characters by faithfulness. If $\operatorname{ord}_p(2)=3$, inversion doubles the three-term orbits within each of these lines, exceeding six. Order one is impossible. Hence $p=3$. Three lines would give a $W$-fixed one by parity, contrary to irreducibility, so $d_*=4$. The four weights are the two nonzero vectors on each of two independent lines. The action of $W$ interchanges the lines transitively and contains inversion. Thus it is transitive on all four weights.

Use a binary description. The four-dimensional moving summand $F_{\mathrm{mov}}=[F,R]$ is the direct sum of planes $B_1,B_2$, one for each line of weights. They are binary since each pair is closed under Frobenius. Equivalently use the two odd averages over the kernels of the lines to project onto the two planes. On $B_i$ one cyclic coordinate of $R$ acts as a three-cycle on the three nonzero vectors, trivially on the other plane. The involution $\iota$ interchanges the two weights on each plane. Write $f_i$ for the nonzero binary vector fixed there by $\iota$. By spanning, the projections of $u$ to these planes are nonzero, so they are $f_1,f_2$. We have

$$
 [F,\iota]=\langle f_1,f_2\rangle=C_{F_{\mathrm{mov}}}(\iota).
 \tag{Q2}
$$

If $r=2$, the four $J$ is either both independent sign changes on the two lines or acts regularly on the four nonzero weights. Indeed a member exchanging the two lines, together with inversion, is transitive. A regular orbit would give a nonzero second displacement by the two generator differences on one basis element, violating (13). Thus $[F,J]=[F,\iota]$ in both ranks.

Put $E=[U_0,U_1]$. This subgroup is elementary and lies in $U_0\cap U_1$. Its image in $F$ is (Q2). Since $N$ normalizes $E$, $[E,P\cap N]\le E\cap Z$. By (Q1), the annihilator on $F$ of $P\cap N$ lies in $C_F(R)+\langle u\rangle$, whose intersection with $F_{\mathrm{mov}}$ has dimension at most one. Some member of $P\cap N$ therefore acts nontrivially on $E$. Thus $Z\le E$. Reversing the roles gives $Z_1\le E$, so $V\le E$ and $|E|=8$. Now $u\in F_{\mathrm{mov}}$ and the orbit spans, so there is **no constant summand**. In particular (Q1) maps onto the whole dual.

In fact $E$ is the same for every pair of labels. A member of $P\setminus N$ exchanges the other two labels while fixing the image of $E$ in $F$, and $E$ is the full inverse image of that space in $U$. Thus $T$ preserves $E$. The stabilizer already contains the transposition interchanging labels zero and one, by symmetry of the commutator subgroup. These generate the label action, so $E$ is $YT$-normal. In particular the description (Q2) applies at all three points.

If $r=2$, then $U_1\cap P=E$ by order since $|U_1|=32$. Thus $P\cap N$ acts trivially on $U_1/E$ by projection to $T/P$. But the displacement by the central inversion in the action of $N$ on $F_1$ induces an $N$-equivariant isomorphism $U_1/E\to E/Z_1$ by (Q2). Consequently $P\cap N$ centralizes $E/Z_1$. This contradicts $[E,P\cap N]=Z$. Only $r=1$ remains.

## 3. The moving part of a quotient of the two-group

We now have $J=\langle\iota\rangle$. Choose $b\in U_1\setminus P$. Since $b$ acts on $F$ by $\iota$, the common centralizer of $U_1$ in $U$ is contained in $E$ by (Q2). Conversely $E$ centralizes both elementary groups. Exchanging the labels gives $C_{U_1}(U)=E$ too. In particular $[K,b]\le K\cap U_1=E$, since $K\triangleleft H$ and $K\le N$. Define

$$
 L_b=\langle b^H\rangle,\qquad A=U(P\cap L_b),\qquad D=K\cap A .
$$

These groups are normal in $H$ and $[K,L_b]\le U$ since $K,U$ are normal there. In particular $[K,A]\le U$. In $H/P$ the image of $L_b$ contains $R$ since $\iota$ inverts $R$. Choose a Sylow three-group $\mathcal R$ of $L_b$ over $R$. Its order is nine, since the two-part kernel and the quotient $W$ add no odd factors. It centralizes $K/U$. Commuting $P$ with $\mathcal R$ gives all of $P/K$ modulo $K$ by (Q1) and the absence of fixed vectors for $R$ on the dual. Thus $AK=P$.

In $\bar A=A/U$ the subgroup $\bar D=D/U$ is central and $\bar A/\bar D=F^*$. Write $B=\bar A'$ and $D_m=[\bar A,\mathcal R]$. The following facts follow using just commutators and odd averaging.

1. The subgroup $B$ is elementary abelian. Commutators are central and the square of every element is central, so every commutator has square one.
2. We have $\bar A=D_m\bar D$ by the absence of fixed vectors on the dual. Hence $D_m'=B$. On the abelian group $\bar A/B$ the fixed and moving summands for the odd group $\mathcal R$ intersect trivially. Indeed the sum of the nine actions multiplied by the inverse of nine modulo the exponent gives the fixed projection. As $\mathcal R$ centralizes $\bar D$, it follows that $D_m\cap\bar D=B$.
3. The group $D_m$ is normalized by $H$. All choices of $\mathcal R$ in $L_b$ are conjugate there and may be conjugated by $P\cap L_b$ when they have the same image $R$. This last assertion follows by Sylow conjugacy in the preimage of $R$ in $L_b$ and factoring a conjugator into a lift in $\mathcal R$ and an element of $P\cap L_b$. The subgroup $D_m$ is normal in $\bar A$ since it contains $B$. As $R$ is normal in $H/P$, this proves the assertion.

The squares on $D_m$ now define an $R$-invariant quadratic map

$$
 q:F^*=D_m/B\longrightarrow B.
$$

Indeed $B\le\bar D$ is elementary and central, the polar map is the commutator, and $\mathcal R$ centralizes $B$. For any $x\in A$ the element $[b,x]$ belongs to $D_m$ modulo $U$ because $b$ normalizes $D_m$ and centralizes $\bar D$. Its image in $F^*$ is $\lambda(x)+\lambda(x)^\iota$. Also

$$
 [b,x]^2\in U .
 \tag{Q3}
$$

For $x\in N$, both $b$ and $b^x$ belong to the elementary $U_1$. Otherwise they belong to $U_1$ and $U_2$ respectively and their commutator is in $E\le U$. This proves (Q3) as $[b,x]=b b^x$.

Thus $q$ vanishes on $[F^*,\iota]$, which contains the individual fixed lines of $\iota$ on the two dual planes. By invariance and the transitive cyclic actions it vanishes on each whole dual plane. Its cross pairing is zero, since the first cyclic coordinate acts without fixed points on the first plane and trivially on the other and on $B$. Thus $q=0$. Its polar map generates $B$, so $B=1$.

## 4. A contradiction on lifting through the center

Let $D_*$ be the inverse image in $A$ of $D_m$. Then $D_*/U\simeq F^*$ by §3 and $U/Z=F$ is central in $D_*/Z$. The commutator map

$$
 \bigwedge^2 F^*\longrightarrow F
$$

is $R$-equivariant and vanishes. On each plane its alternating square is trivial as a module, whereas $F$ has no fixed points. For the cross term, projecting the value to either target plane gives zero by using the cyclic coordinate trivial on that plane and moving the opposite argument. Thus squaring in $D_*/Z$ defines a **linear** $R$-equivariant map $\sigma:F^*\to F$.

Take $x\in A$ with $\lambda(x)(f_i)=1$ for both $i$, using $AK=P$. This gives $x\in N$ because $u=f_1+f_2$. In particular $[b,x]^2=1$. The vector $\lambda(x)+\lambda(x)^\iota$ has both components nonzero by (Q2) and the dual displacement formula, so its $R$-orbit spans the whole dual. Since $[b,x]\in D_*$ by §3, we obtain $\sigma=0$.

Finally choose $x\in A\setminus N$ by the same surjectivity. The element $b^x$ belongs to $U_2$. I claim

$$
                    [b,b^x]\notin V .
 \tag{Q4}
$$

Indeed at every label $i$, the two subgroups $U_i\cap P_j$ for $j\ne i$ are the same hyperplane of $U_i$. They contain $Z_i$ and have index two by the rank-one assumption and symmetry. Their images in $F_i$ are invariant under $N$, hence equal. To see uniqueness, the four weights are permuted transitively over a splitting field, so there is just one invariant functional up to scalar and hence a unique invariant binary hyperplane. In particular $b\notin P_2$ and $b^x\notin P_1$. Thus $b^x$ induces the central inversion on $F_1$. The inverse image under its rank-two displacement of $V/Z_1$ is a hyperplane, and is $N$-invariant because the displacement commutes with $N$. This must be the same hyperplane by uniqueness. As $b$ is outside it, (Q4) follows.

But $[b,b^x]=(b b^x)^2=[b,x]^2$ belongs to $Z$ by $\sigma=0$ and $[b,x]\in D_*$. This contradiction excludes the last adjacent case.

## 5. Arithmetic and scope

All subgroups are obtained by the finite operations of [T19/01 §6](../T19/01-four.md#6-arithmetic-and-provenance), including closure on the subgroup of all conjugates of one involution. Before restricting $p$, the weights use the bounded splitting field of [T19/04 §3](../T19/04-primitive.md#3-finite-computations-in-the-proof). After restriction the extension is at most the four-element field. All involution displacements are taken on the given binary sections. The odd fixed projection uses the greatest common divisor computation on nine and the exponent of a finite two-group. The alternating-map tests are identities on the two pairs of basis vectors. These are all uniform operations on the finite tables in $I\Sigma_1$. No splitting assumption on $H$ over $P$ entered the proof.
