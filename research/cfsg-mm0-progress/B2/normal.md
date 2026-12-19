# A regular normal subgroup of the point stabilizer

**N.** Under D and the assumptions of [centralization.md](centralization.md), $H=G_a$ has a normal subgroup $Q$ acting regularly on $\Omega\setminus\{a\}$. Equivalently for the pair stabilizer $D=G_a\cap G_b$ one has $H=Q\rtimes D$.

Take $W\triangleleft H$ minimal with $H=WD$ and suppose $W\cap D\ne1$. Then all the conclusions (7)–(21) of [transfer.md](transfer.md), [frobenius.md](frobenius.md) and [residual.md](residual.md) apply. In particular
$$
V=C_D(u)=C_D(t)=A\rtimes P,\qquad |P|=p\ge7,\qquad q=2^p,\qquad |K_A|=q-1,
$$
where $u$ fixes $a$, $t$ interchanges $a,b$, and both are involutions. Moreover
$$
R=F(V)=[A,P]=[R,P]\ne1
$$
is the unique Sylow $r$-subgroup of $V$ for a prime $r\mid q-1$. We will show $N_H(P)\le N_H(R)$, contradicting (15) with $Y=RP$. The construction follows the strategy of [Peterfalvi, Chapter III §5](https://www.numdam.org/item/AST_1986__142-143__141_0.pdf#page=45). Section 4 supplies the only extra facts needed about odd-order tori, directly from the catalogue equations.

## 1. The product of two involutions

Write $T_X=\mathrm{Fix}(X)$ and $F_X=O^{2'}(C_G(X))$ for $1\ne X\le V$ as in [transfer.md §1](transfer.md). First $F_A/Z(F_A)$ is a simple model with parameter $q$, since $|K_A|=q-1$. We show that the unitary case is impossible.

We have $F_A\cap V\le A$. Otherwise a member projecting nontrivially to $V/A$ has a nonidentity $p$-part centralizing $A$ because $F_A\le C_G(A)$. By Sylow conjugacy in $V$ and normality of $A$, this makes $P$ centralize $A$, contrary to $[A,P]=R\ne1$. Now $F_A\cap A\le Z(F_A)$, so $F_A\cap V$ has trivial image in the model. Yet in the unitary case the diagonal torus on an ordered pair has order $(q^2-1)/\gcd(3,q+1)$, and the image of $t$ acts there by raising to $-q$ as shown in [transfer.md §1.1](transfer.md). The fixed subgroup has order $(q+1)/\gcd(3,q+1)>1$. Every such fixed element lifts to a $t$-fixed member of $F_A\cap D$ because the kernel is odd. That member lies in $F_A\cap V$, a contradiction.

Thus the model is linear or Suzuki. Its root subgroup has exponent dividing four by the matrices in [models.md](models.md), so the same is true of the 2-group $S_A$ in the point stabilizer. Since $A\triangleleft V$, formula (1) of [transfer.md](transfer.md) gives $S_V=C_{S_A}(V)$, regular on $T_V\setminus\{a\}$. It has just one involution $u$, by $K_V=1$ since $P$ acts freely on $K\setminus\{1\}$. A finite 2-group with a unique involution and exponent dividing four has size $2,4$ or $8$. For a direct check, if it has elements of order four, all such elements square to that involution. Two from distinct cyclic subgroups commute up to that involution by squaring their product, which has order four since it is neither the identity nor the unique involution. They generate a subgroup of order eight, and an element outside that subgroup would commute up to the involution with each of the first two but commute with their product, impossible. The other possibilities are cyclic of order two or four.

The group $F_V$ is doubly transitive on $T_V$ since $S_V$ acts regularly off $a$ and $t\in F_V$ interchanges $a,b$. Its point stabilizer is strongly embedded with unique involution $u$. Hence the affine argument [residual.md §2](residual.md) applies with degree $1+|S_V|\in\{3,5,9\}$. Put
$$
z=ut.
$$
Its image is a nonidentity translation because the two involutions have distinct fixed points. Thus the image has order $f=3$ or $5$. The element $z^f$ lies in the odd action kernel, normalized by $u$ and contained in $D$. The centralization criterion makes $u$ centralize this kernel. But $u$ inverts $z$, so $z^f=1$. In particular $z$ itself has order $f$ and has that order also in $F_A/Z(F_A)$, since $z$ moves $a$.

## 2. A subgroup inverted by $u$

Let
$$
B=C_G(z),\qquad M=J(B,u)=\{x\in B:x^u=x^{-1}\}.
$$
The automorphism by $u$ stabilizes $B$, and $C_B(u)=C_G(u)\cap C_G(t)=V$. Indeed any element of the intersection fixes $a$ and $b=ta$, hence belongs to $D$, and the reverse inclusion holds by definition. Thus $B$ is odd by the orbit count of $u$ on $B$. By the local odd-order hypothesis it is solvable.

The element $z$ has no fixed point in $\Omega$. If it fixed $c$, then $c\ne a$ and it would fix $uc$ as well. The inverted set in the pair stabilizer of $c,uc$ for the interchanger $u$ is conjugate to $K$. To see conjugacy, first transport the ordered pair by double transitivity. Two involutions interchanging that pair lie in the same coset of the odd pair stabilizer and are Sylow-conjugate in its extension by either involution, hence conjugate by the pair stabilizer. Thus $f\in\pi(L)=\pi(k)$. By (20) every such prime divides $q-1=2^p-1$ and is greater than $p$ since $p$ is prime. This contradicts $f\in\{3,5\}$.

Every nonidentity $x\in M$ has at most two fixed points. If one is $c\ne a$, use $c,uc$ and the two-point property of the inverted set in [centralization.md §5](centralization.md). If there is no such $c$, there is at most one fixed point. But $z$ centralizes $x$ and has odd order, so it would fix each point of any nonempty set of at most two fixed points. Hence every nonidentity $x\in M$ acts without fixed points.

In particular $r\nmid |M|$. Otherwise $|M|=[B:V]$ by the inverted-set count and a $u$-invariant Sylow $r$-subgroup of $B$ cannot be centralized by $u$. A nonidentity difference $y^{-1}y^u$ in this Sylow belongs to $M$. Yet every $r$-element of $G$ fixes at least two points since $D$ contains a Sylow $r$-subgroup of $G$ by [centralization.md §5](centralization.md). This is a contradiction.

In fact $M$ is an abelian subgroup. By the general proof of [transfer.md (3)](transfer.md), applied to the odd solvable group $B$ with involution action by $u$, the normal subgroup $[B,u]=\langle M\rangle$ has the same prime divisors as $|M|$. Its intersection with $V$ is normal in $V$ and misses the prime $r$. Since $F(V)=R$ is an $r$-group, the intersection must be trivial. Indeed a nontrivial normal subgroup of a solvable group contains a nontrivial elementary abelian normal subgroup. Now $B=VM$, so the trivial intersection forces $[B,u]=M$. Inversion acts as an automorphism on this group, proving commutativity.

## 3. The action of $N_H(P)$

Recall from [residual.md §2](residual.md) that the kernel on $T_P$ in $N_G(P)$ is $P$, and $Q_P/P$ is a normal elementary abelian translation group there. As $z=ut\in N_G(P)$ moves $a$, its image is a nonidentity translation of order $f$. Thus $Q_P/P$ has exponent $f$, with $f\ne p$. Every involution of $N_G(P)$ centralizes $P$ by [transfer.md §1](transfer.md). All translations are products of two images of involutions. Indeed $u$ acts by inversion, so its product with its conjugate by a translation gives a translation by twice the displacement up to sign, and these run over the translation group. Hence $Q_P$ is generated by $P$ and products of such involutions, and $P\le Z(Q_P)$.

Taking a Sylow $f$-subgroup $T$ of $Q_P$ now gives $Q_P=P\times T$ by order and centrality, with $T$ elementary abelian and characteristic in $Q_P$. It contains $z$ and $u$ inverts $T$ by its action on the translations. Thus $T\le M$. Conversely every odd-order element in $N_G(P)$ inverted by $u$ maps to a translation by [residual.md §2](residual.md), so lies in $Q_P$ and has trivial component in $P$ since $u$ centralizes $P$. In particular
$$
C_M(P)\le T.
$$
Because $M$ is abelian and $z\in T\le M$, we have
$$
M=J(C_G(T),u).
$$
Since $N_H(P)$ normalizes $T$ and centralizes its own unique involution $u$, it normalizes $M$. Put
$$
N=O_{f'}(M).
$$
This characteristic subgroup is normalized by $N_H(P)$ and by $V$, the latter centralizing $u,t$. We have $C_N(P)=1$. It remains important to show that $N$ is nontrivial.

## 4. A large inverted cyclic subgroup in the model

In the model $F_A/Z(F_A)$ denote the images of $z,u$ by $x,v$. Then $|x|=f$ and $x^v=x^{-1}$. We show directly that $x$ belongs to a cyclic subgroup inverted by $v$ of order greater than $f$ with $f$-part exactly $f$. We use $q=2^p$ with $p$ an odd prime at least seven.

### 4.1. Linear model

The order $q(q^2-1)$ is prime to five since $q^2\equiv-1\bmod5$. Hence $f=3$. A nonidentity element of order three in $\mathrm{SL}_2(q)$ has two distinct eigenvalues $\alpha,\alpha^{-1}$ of order three, exchanged by $q$-power Frobenius since $q\equiv-1\bmod3$. In those eigenlines use the diagonal maps with entries $y,y^{-1}$ where $y^{q+1}=1$ in the field of $q^2$ elements. They descend to the base field by Frobenius invariance, have determinant one and form a cyclic group of order $q+1$ containing $x$. The element $v$ interchanges the lines, so inverts this subgroup. Finally $q+1$ is greater than three and divisible by three just once, since
$$
(2^p+1)/(2+1)\equiv p\pmod 3
$$
by the alternating geometric sum and $p\ne3$.

### 4.2. Suzuki model

Here the group order $q^2(q^2+1)(q-1)$ from [models.md §5](models.md) is prime to three, so $f=5$. Set $\theta=2^{(p+1)/2}$. We work in the symplectic coordinates of that section with the defining equation $\Lambda(g)=g^{[\theta]}$, where $\Lambda$ acts on the four-dimensional quotient of the exterior square described there.

The order of $q$ modulo five is four since $p$ is odd. Over the field of $q^4$ elements the matrix $x$ is diagonalizable. A primitive fifth root $\alpha$ must occur, and its four distinct conjugates exhaust the eigenvalues. Write $L_i$ for the eigenline with eigenvalue $\alpha^{q^i}$, indexing modulo four. The $q$-power Frobenius cycles these lines, and only opposite lines $L_i,L_{i+2}$ pair nontrivially under the symplectic form, by the reciprocal eigenvalue condition and nondegeneracy.

For each $y^{q^2+1}=1$ in this field define $g_y$ by the scalar $y^{q^i}$ on $L_i$. These maps are Frobenius invariant, hence defined over the base field. They preserve the form because the opposite scalars are reciprocal. They form a cyclic subgroup of the symplectic group of order $q^2+1$ containing $x=g_\alpha$. The element $v$ exchanges opposite lines, so it inverts every $g_y$.

We calculate which $g_y$ satisfy the fixed equation. In the exterior quotient the four wedges of nonopposite lines survive as independent lines. Indeed their pairings vanish and the invariant line divided out lies in the sum of the two opposite wedges, since only those have eigenvalue one under $x$. In the coordinates of $\Lambda$, the eigenvalues of $\Lambda(g_y)$ on the four surviving lines are therefore
$$
y^{\varepsilon+\delta q}\qquad (\varepsilon,\delta\in\{1,-1\}).
$$
For $y=\alpha$ these exponents are distinct modulo five since $q\equiv\pm2\bmod5$. On the other side $g_y^{[\theta]}$ acts on the entrywise $\theta$-powers of the $L_i$ by $y^{\theta q^i}$. The identity $\Lambda(x)=x^{[\theta]}$ identifies the two sets of eigenlines by their distinct eigenvalues. In particular on the $\theta$-power of $L_0$ the exponent for $\Lambda(g_y)$ is the unique $\varepsilon+\delta q\equiv\theta\bmod5$. Squaring this congruence and using $\theta^2=2q$, $q^2\equiv-1\bmod5$ gives $\varepsilon\delta=1$. Write that exponent as $\eta(1+q)$ with $\eta=\pm1$.

It suffices to check the two maps on this line, as Frobenius cycles the other three and both maps are defined over the base field. Consequently each $y$ satisfying
$$
y^{q+1-\eta\theta}=1
$$
gives a member of the Suzuki model. The exponent divides $q^2+1$ since
$$
(q+1-\theta)(q+1+\theta)=q^2+1.
$$
This subgroup has order $q+1-\eta\theta$, is cyclic and inverted by $v$, and contains $x$. Its order is at least $q+1-\sqrt{2q}>5$. It has five-part exactly five, since $(4^p+1)/5\equiv p\bmod5$ by the alternating geometric sum and $p\ne5$.

### 4.3. Lifting

The full preimage in $F_A$ of either displayed cyclic subgroup is abelian because its kernel is central and its quotient cyclic. It has odd order, is normalized by $u$, and $u$ centralizes the kernel. The elements inverted by $u$ form a subgroup mapping isomorphically onto the cyclic subgroup. Indeed every coset with representative $g$ has a unique inverted lift after multiplying by the square root of $(g^u g)^{-1}$ in the odd central kernel. This lifted cyclic subgroup contains $z$ and lies in $M$, since it is abelian and inverted by $u$. Its order has a nontrivial $f'$-part, proving $N\ne1$.

## 5. Finishing the obstruction

The group $R\rtimes P$ acts on $N$ since $R\le V$. The orders are coprime because $r\nmid |M|$ and the action of $P$ has only the identity fixed in $N$, so $|N|\equiv1\bmod p$. By [coprime.md §2](coprime.md) the subgroup $[R,P]=R$ centralizes $N$. Thus
$$
R\le C_H(N).
$$
The subgroup $C_H(N)$ fixes $a$. If it fixed only one or two points in $\Omega$, the odd group $N$ centralizing it would have to fix them pointwise. This contradicts §2 because $N\ne1$. Hence $C_H(N)$ fixes at least three points. Transport two of them to $a,b$ and use [centralization.md §5](centralization.md) to put $C_H(N)$ inside a conjugate of $V$. Since $R$ is the unique Sylow $r$-subgroup of $V$, every such conjugate has a unique Sylow $r$-subgroup of order $|R|$. The inclusion above forces it to equal $R$. In particular $R$ is characteristic in $C_H(N)$.

Now $N_H(P)$ normalizes $N$ by §3 and hence normalizes $C_H(N)$ and $R$. The subgroup $Y=RP$ satisfies the hypotheses of [residual.md (15)](residual.md), yet $Y>P$ because $R\ne1$. This is the required contradiction.

We conclude that the original minimal normal supplement $W$ satisfies $W\cap D=1$. Since $WD=H$ and $H$ is transitive off $a$, $W$ is transitive there and has trivial stabilizer at $b$, hence at every point there. Taking $Q=W$ proves N.

## 6. Arithmetic scope

All normalizers and centralizers are subgroups of the original table. The affine proof uses the derived series and linear actions specified in [residual.md](residual.md). The field extension in §4 has size at most $q^4$ with $q-1\le |D|$, and the exterior square and its quotient have fixed dimensions six and four. The descent statements can be checked entrywise since the fixed elements of $q$-power in that field are precisely the $q$ base-field elements. All the operations, lifts, primality and order tests are bounded by primitive recursive functions of the input, using the trace convention in v2. The proof is conditional on the local odd-order solvability and the smaller recognition hypothesis $P(G)$ used above. It is a paper proof and does not assert a checked MM0 derivation.
