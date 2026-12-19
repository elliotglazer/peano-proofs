# An invariant elementary subgroup of rank at least four

**Lemma F.** Let $P$ be a finite $p$-group, $p\ge5$, and let an elementary abelian 2-group $B$ act on $P$. If $r_p(P)\ge4$, there exists a $B$-invariant normal elementary subgroup of $P$ of rank at least four.

We prove this by an order-$p$ lifting calculation. The hypotheses on $B$ are used for simultaneous sign lines, so we do not infer this result for an arbitrary 2-group.

## 1. An elementary centralizer

Choose $E$ of maximum order among normal elementary subgroups of $P$ invariant under $B$. Put $K=C_P(E)$. Then all elements of order $p$ in $K$ lie in $E$. Here is the argument, also useful at smaller ranks. Suppose $x\in K\setminus E$ has order $p$, and maximize the order of the preimage $D$ in $P$ of $C_{P/E}(xE)$ among such choices. If $D<P$ choose $y\in N_P(D)\setminus D$. The elements $x^{y^i}$ lie in $D\cap K$ and are central in $D$ modulo $E$. Together with $E$ they generate a group of exponent $p$ since the commutators lie in $E\le Z(K)$ and $p$ is odd. Its image modulo $E$ has a nonzero $y$-fixed vector. A lift contradicts maximality of $D$ since its coset centralizer contains both $D$ and $y$. Thus $D=P$.

Now the order-$p$ lifts in $K$ of elements of $\Omega_1 Z(P/E)$, including identity, form a subgroup by the same class-two power formula. Its image modulo $E$ is nonzero and admits a simultaneous sign line for $B$. The preimage of this line is a larger normal elementary subgroup invariant under $B$, impossible.

We will use two further facts about this construction.

1. In a $p$-group $K$ with all elements of order $p$ central, write $E=\Omega_1 K$. The group $K/E$ also has every element of order $p$ central. Indeed for $xE$ of order $p$ and $D/E=C_{K/E}(xE)$, if $D<K$ choose $w\in N_K(D)\setminus D$. Then $x$ and $x^w$ commute modulo $E$ and have the same $p$th power in $E$. By the class-two power formula $(x^{-1}x^w)^p=1$, so $xE=x^w E$, impossible. On the full preimage of $\Omega_1(K/E)$ the $p$th power map induces an equivariant injection $\Omega_1(K/E)\to E$, again by central commutators of exponent $p$.
2. The actions of $B$ on $P$ and $E$ have the same kernel. Indeed an involution fixing $E$ fixes $K$ by iterating the preceding injections and lifting fixed cosets of odd size. For $v\in P$ the actions of $v$ and its transform on $E$ agree. Hence their difference lies in $K$ and is both fixed and inverted, so is trivial.

These arguments use only oddness of $p$ and maximality by inclusion of $E$, as in the elementary lemmas of [T22, 22.1](../T22/Sectional.md).

## 2. A power formula for a transvection

Let $K$ be as in fact 1 and let $x$ have order $p$ in an overgroup, normalize $K$, and satisfy $(x-1)^2=0$ on $E$ in operator notation. We claim

$$
                         (kx)^p=1,\ k\in K
                             \quad\Longrightarrow\quad k\in E .
\tag{1}
$$

Equivalently the product of the $p$ consecutive transforms of $k$ under the order-dividing-$p$ automorphism induced by $x^{-1}$ is identity. Use this formulation, including the identity automorphism. Induct on $|K|$, with elementary $K$ immediate. Fact 1 preserves the hypotheses on passing to $K/E$, including the square-zero condition. It follows that $k^p\in E$.

Write $\alpha$ for the indicated automorphism and put $h=k^{-1}k^\alpha$, $c=h^{-1}h^\alpha$, $z=c^{-1}c^\alpha$. Since the action on $\Omega_1(K/E)$ has square-zero difference, $c\in E$ and $z\in E$ is fixed by $\alpha$. All commutators among $k,h$ lie in $E$ since their cosets are central in $K/E$. Thus

$$
                  k^{\alpha^i}=k h^i c^{\binom i2}z^{\binom i3}.
$$

Multiply for $0\le i<p$. The exponents of $c,z$ sum to $\binom p3,\binom p4$, divisible by $p$ since $p\ge5$. The commutator from collecting the $k$'s has exponent up to sign $\sum_i i(p-1-i)=\binom p3$. Therefore

$$
             1=k^p h^{\binom p2},\qquad
             h^p=(k^p)^{-1}(k^p)^\alpha.
$$

In additive notation on $E$, the operator $1+\frac{p-1}{2}(\alpha-1)$ therefore kills $k^p$. It is invertible by the square-zero condition, proving (1).

## 3. Rank four

Take any elementary subgroup $F\le P$ of rank four. Write $u=\dim E$. The image of $F$ on $E$ has kernel $F\cap K=F\cap E$ by §1. If $u\le2$ this is impossible, since the $p$-part of $|\mathrm{GL}_2(p)|$ is $p$. If $u\ge4$ there is nothing to prove.

Suppose $u=3$. An elementary subgroup of the upper unitriangular three-space has rank at most two, since that Sylow subgroup has order $p^3$ and is nonabelian. Also $F\cap E$ cannot have rank three, since $F$ would centralize $E$. Thus $C=F\cap E$ is a plane. The image of $F$ on $E$ is exactly the group $I$ of all transformations fixing $C$ and $E/C$ pointwise, since the order is $p^2$. In particular every such operator has square-zero difference. The plane $C$ is the unique $I$-invariant plane, by taking the differences of a vector outside it. The $p$-group induced by $P$ has an invariant plane by fixed vectors on the dual. This plane must therefore be $C$, so $P$ and $B$ both preserve $C$ and normalize the group $I$ on $E$.

In the preimage of $I$ in $P$, every element of order $p$ belongs to $EF$. Indeed compare such an element with a member $x$ of $F$ having the same image. Their difference is in $K$ and (1) applies for $x\ne1$, with the identity case supplied by §1. Hence $EF$ is generated by all elements of order $p$ in that preimage and is invariant under $P,B$.

Now $C$ is central in $EF$. On the three-space $EF/C$ the alternating commutator map onto $C$ induces a linear map from the exterior square with one-dimensional kernel. Surjectivity follows from the full action of $I$. Thus there is at most one totally isotropic plane, since such a plane has exterior line equal to that kernel, and the line of $v\wedge w\ne0$ recovers the plane by taking the kernel of exterior multiplication into the third exterior power. The plane $F/C$ is such a plane. Consequently $F$ is the unique elementary subgroup of rank four in $EF$, since each would have image of dimension at least two and a totally isotropic image. So $F$ is normal in $P$ and invariant under $B$. This contradicts the chosen maximum of $E$ and proves F. $\square$

The only parameter restriction beyond oddness was divisibility of $\binom p4$ in §2. No claim of an extension of (1) at three is used. The induction takes at most $|K|$ quotients, and the additional exterior products in §3 are in dimension three.
