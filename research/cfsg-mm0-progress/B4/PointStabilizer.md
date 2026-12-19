# An almost simple point stabilizer in the transfer obstruction

This is an extra reduction for [B2's normal supplement problem](../B2/reduction.md), conditional on the stated local arguments. It uses the [centralization conclusions](../B2/centralization.md), [transfer formulas](../B2/transfer.md) and [Frobenius-case exclusion](../B2/frobenius.md) at their stated interfaces. The catalogue argument in [CatalogueParity.md](CatalogueParity.md) supplies all odd-section solvability for an even input with $K_C(G)$. The additional smaller-action recognition hypothesis $P(G)$ in those notes must still be supplied where used.

Let $G$ be nonabelian simple of 2-rank at least two, $H=G_a$ strongly embedded in $G$, acting in the doubly transitive action of $G$ on its cosets. Let $b\ne a$, let $D=G_a\cap G_b$, let $t$ interchange $a,b$ and have order two, and write $I$ for the involutions of $H$. As in the linked notes put
$$
 k=|I|,\quad K=\{x\in D:x^t=x^{-1}\},\quad
 V=C_D(t)=C_D(u),\quad L=\langle K\rangle
$$
for the specified $u\in I$. We use the following consequences at the residual obstruction (7)–(10).

* $D$ is odd and solvable, and acts transitively on $I$. The set $K$ acts sharply transitively there under conjugation, $D=KV$ and $C_D(I)=C_V(K)=1$. Each prime divisor of $k$ has a full Sylow subgroup of $G$ in $D$ by centralization §5(4). Hence
  $$
                  \gcd(k,[H:D])=1.                                    \tag{a}
  $$
* If $X\le D$ fixes a third point, then some member of $I$ centralizes $X$, and $X$ is conjugate under $D$ into $V$. If $1\ne R\le V$ and $C_K(R)\ne1$, transfer (1) gives
  $$
                   N_H(R)=S_R N_D(R)                                  \tag{b}
  $$
  with $S_R$ a 2-group.
* There exists $E\le D$ with $E'\cap V\ne1$ by the first assertion of (10).

**Conclusion.** Then $S=\langle I\rangle$ is a nonabelian simple group and
$$
            S\ \le\ H\ \le\ \operatorname{Aut}(S).
$$
Here the second inclusion uses the conjugation action, and the first identifies $S$ with its inner automorphisms. Every nontrivial normal subgroup of $H$ contains $S$. The original $K_C(G)$ supplies $C(S)$, since $S\le H<G$. In particular a solvable point stabilizer cannot give this obstruction.

## 1. The involutions do not all commute

Suppose otherwise. Then $U=I\cup\{1\}$ is elementary abelian, and the action of $D$ on $U$ is linear, faithful and transitive on the nonzero vectors. For each prime $r$ dividing $|D|$, the normal subgroup $O_r(D)$ is cyclic and acts freely off zero by [B2, elementary §2](../B2/elementary.md). That lemma only uses the faithful transitive binary linear action and oddness of the normal prime-power group. In particular it does not require a regular normal subgroup of $H$ for this use. One can see the argument directly. If a normal odd $r$-subgroup $R$ of $D$ is noncyclic, take a plane $C_r^2$ normal in $R$ by the calculation there. The averaging projectors for the lines of the plane split $U$ into $R$-permuted summands fixed by nontrivial subgroups of the plane. There are at least two nonzero summands by faithfulness. For nonzero vectors $v,w$ from different summands, $R_{v+w}=R_v\cap R_w$ since no odd-order element swaps the two summands. All these stabilizers have equal size by $D$-transitivity, hence they coincide. This forces every summand vector to have trivial stabilizer by faithfulness, a contradiction. For cyclic $R$, the fixed space of its subgroup of order $r$ is $D$-invariant and proper, hence zero.

Write $F=\prod_r O_r(D)$. The factors commute and their orders are pairwise coprime, so $F$ is cyclic. Each nonidentity member has a prime-order power in some factor, so $F$ acts freely on $I$. In particular $C_F(t)=F\cap V=1$. The involution $t$ normalizes $F$ by characteristicity in $D$, and inverts $F$ by bijectivity of $x\mapsto x^{-1}x^t$. For $x\in K$, $tx$ is another interchanging involution. It is conjugate to $t$ under $D$ since $D$ is odd and a power of $x$ supplies a conjugator. Thus $tx$ also inverts $F$. It follows that $x$ centralizes $F$.

By self-centralization of the Fitting subgroup of a solvable group, $K\subseteq C_D(F)\le F$. The free action gives $|F|\le k=|K|$, so $K=F$. Now $V$ embeds in the abelian automorphism group of this cyclic group because $C_V(K)=1$. It follows that $D/K$ is abelian, so $E'\le D'\le K$, contrary to $E'\cap V\ne1$. This proves the assertion. In particular $O_2(H)=1$, since otherwise its center contains an involution and its center is normal in $H$. Transitivity on $I$ would make all the involutions central there.

## 2. The odd core also vanishes

Suppose $O_{2'}(H)\ne1$. As it is solvable, its last nontrivial derived subgroup gives a nontrivial **abelian** normal subgroup $Y$ of $H$ of odd order. Some $y\in Y$ moves $b$. Otherwise normality and transitivity of $H$ on the complement of $a$ would put $Y$ in the action kernel, trivial by simplicity of $G$. Since $Y$ is abelian, $Y\cap D$ fixes the three distinct points $a,b,yb$. Some involution in $I$ therefore centralizes $Y\cap D$. As $D$ normalizes $Y\cap D$ and is transitive on $I$, every involution in $I$ centralizes it. Hence
$$
                  Y\cap D\le C_D(I)=1 .
$$
Thus $|Y|=[YD:D]$ divides $[H:D]$. By (a), $Y$ acts trivially on $I$. Indeed the orbits of any normal subgroup of a transitive group have the same size, here dividing both $|Y|$ and $k$.

Put $A=C_H(Y)$. This normal subgroup of $H$ now contains $I$. We claim $|A\cap D|$ is prime to $k$. Otherwise choose $R\le A\cap D$ of order $r$ for a common prime divisor. As $R$ centralizes $Y$, it fixes $a,b,yb$. Conjugate it by $D$ into $V$, retaining $R\le A\cap D$ by normality of $A$. The set $K$ is invariant under $V$. Orbit counting on it gives $|C_K(R)|\equiv k\equiv0\bmod r$. It contains the identity, so it has size at least $r$. Formula (b) applies.

But $Y\le C_H(R)\le S_R N_D(R)$. Writing any $z\in Y$ as $s d$ in that product gives $s=z d^{-1}\in YD$, a subgroup of odd order by normality of $Y$ in $H$. Hence $s=1$ and $z\in Y\cap D=1$, a contradiction. This proves the claim. Since $[A:A\cap D]$ divides $[H:D]$, (a) now gives $\gcd(|A|,k)=1$. The same equal-orbit argument makes $A$ centralize $I$. Because $I\subseteq A$, all the involutions commute, contradicting §1. Therefore $O_{2'}(H)=1$.

## 3. A single simple subgroup

Every nontrivial normal subgroup of $H$ now has even order, so contains an involution. It contains all of $I$ by transitivity and hence contains $S$. In particular $S$ is the unique minimal nontrivial normal subgroup of $H$.

Choose a minimal nontrivial normal subgroup $J$ of $S$. Its distinct $H$-conjugates commute pairwise, since they are distinct minimal normal subgroups of $S$ and hence intersect trivially. Their product is $S$ by minimality in $H$. Thus $J$ is even and nonabelian by §1, and $Z(J)=1$ by minimality in $S$. If there were two different conjugates $J_1,J_2$, involutions $x_i\in J_i$ would give another involution $x_1x_2$. By $H$-conjugacy it belongs to some conjugate of $J$. It belongs to neither $J_1$ nor $J_2$ by their trivial intersection. A third such conjugate would commute with $J_1$, forcing $x_1\in Z(J_1)$, again impossible. Thus $J=S$ and $S$ is simple. Finally $C_H(S)$ is normal in $H$ with trivial intersection with $S$, so it is trivial. This proves the conclusion.

## 4. Scope

The only new extrema are subgroup choices inside the given finite table. Orbit counts, centralizers, products, conjugates and tests of normality use the bounded masks of v2 §4. The element orders and subgroup sizes divide the order of $G$. To encode the conjugation action one may use lists of permutations of at most $|G|$ labels. The deductions are paper arguments for $I\Sigma_1$.

This eliminates the residual configuration for every point stabilizer with a nontrivial solvable normal subgroup. The simple group $S$ need not itself have a strongly embedded subgroup under the arguments here. Its catalogue witness is therefore not automatically a Bender recognition witness. The later [B2 normal supplement argument](../B2/normal.md) treats the full obstruction independently.
