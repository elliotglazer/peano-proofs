# The two primes in a minimal failure

Assume the minimal failure in [Completion §§1–2](Completion.md) has prime set $\pi=\{2,3\}$. Thus $p\ge5$. All operators and labels are as there. In particular $C=K_E$, and $U(V)$ denotes the join of the values in $N_X(V)$ for a nontrivial soluble admissible $V$. **Every admissible subgroup is soluble**, since it has no prime divisors outside $\pi$ by fixed generation and [II.5, Two primes including two](../../Embedding/05-frobenius.tex#L129-L146) applies. It follows that $X$ is not admissible and all admissible groups are proper.

We prove the following tests in $I\Sigma_1$.

* **A.** The fixed subgroup $C$ contains elementary abelian subgroups of orders nine and eight.
* **B.** For either prime $q\in\{2,3\}$, a maximal admissible $q$-subgroup $S$ lies in a unique maximal admissible subgroup $M$, and $C\nleq M$.

These tests correspond to steps (3)–(5) in [Kurzweil and Stellmacher, §11.3.2](https://homes.psd.uchicago.edu/~sethi/Teaching/P342-W2017/Kurzweil-Stellmacher_Theory%20of%20finite%20groups.pdf#page=338). We establish them with [the elementary abelian generation test](Planes.md) and the parity argument below.

## 1. Uniqueness

Fix the other prime $r\ne q$. Suppose $S\le M_1,M_2$ with each $M_i$ maximal admissible. Then $S$ is Sylow at $q$ in both by invariant extension and its maximality. Take invariant Sylow $r$-subgroups $R_i$ of $M_i$, so $M_i=SR_i=R_iS$ by orders. Extend $R_i$ to maximal admissible $r$-subgroups $T_i$. By [Completion §2](Completion.md) these are conjugate by $C$. Their intersections with $C$ are Sylow at $r$ in $C$, and $S\cap C$ is Sylow at $q$ there. Therefore $C=(C\cap T_1)(C\cap S)$, so we can take $c\in C\cap S$ with $T_1^c=T_2$.

The group $R=\langle R_1^c,R_2\rangle\le T_2$ is admissible and an $r$-group. Each generating subgroup permutes with $S$ as a set, so $SR=RS$ by moving $S$ across words in the two subgroups. Thus $SR$ is admissible and contains $M_1^c=M_1$ and $M_2$. Maximality gives $M_1=M_2$.

## 2. A normalizer that cannot be controlled

Use the unique $M$ through $S$ and write $D(Y)=O_r(Y)$. By [Completion §4](Completion.md), equation (5) there cannot hold with this $M$ on every nontrivial admissible $q$-subgroup. Conjugating the offending subgroup into $S$ by $C$, we find a nontrivial invariant $V\le S$ such that for $U=U(V)$,
$$
                          U\ne D(U)(U\cap M).                   \tag{1}
$$
Choose such a $V$ to maximize $|U\cap M|_q$. Let $T$ be an invariant Sylow $q$-subgroup of $U\cap M$. It contains $V$ by normality. By invariant Sylow extension and conjugacy in $M$, after conjugating $V,T$ by an element of $C_M(E)\le C$ we may assume $T\le S$. This preserves $M$, (1) and the maximum because the normalizer construction is $C$-equivariant. If $T=S$, uniqueness in §1 gives $U\le M$, impossible. Thus $T<S$.

Write $Z_1$ and $J$ as in [Planes](Planes.md), in particular using elementary abelian subgroups of greatest rank. We have
$$
                     Z_1(S)\le Z_1(T)\le J(T).
$$
Indeed $Z_1(S)$ centralizes $V$ and lies in $U\cap M$. It centralizes $T$ and so lies in $T$. Every elementary abelian subgroup of greatest rank in $T$ contains $Z_1(T)$. The admissible completion in $C_X(Z_1(S))$ contains $S$, so by §1 lies in $M$. Thus every admissible subgroup centralizing $Z_1(S)$ lies in $M$.

Set $U_1=U(J(T))$. Normalizer growth gives $T<N_S(T)\le U_1\cap M$, since $J(T)$ is characteristic in $T$. By maximality in (1), $U_1=D(U_1)(U_1\cap M)$. The group $D(U_1)$ centralizes $J(T)$ since both are normal in $U_1$ and have coprime orders. Thus $D(U_1)\le M$, proving $U_1\le M$. It follows that
$$
                   N_U(J(T)),\ C_U(Z_1(T))\le M .              \tag{2}
$$
Moreover $N_U(T)\le U_1\le M$, so $T$ is already Sylow in $U$ by normalizer growth.

## 3. Using the plane action

Write bars for images in $U/D(U)$. This soluble quotient has trivial $r$-core. The isomorphism $T\to\bar T$ preserves $J(T)$ and $Z_1(T)$. The normalizer of $J(T)$ and centralizer of $Z_1(T)$ in $U$ project onto their indicated counterparts. For the normalizer, lift an element and adjust by Sylow conjugacy inside $D(U)J(T)$. For the centralizer, use the fixed lift count under $Z_1(T)$ on a coset of $D(U)$. By (1) and (2) those two projected groups do not generate the quotient.

Apply [the generation test](Planes.md) to $\bar U$ with operators $E$ and the invariant Sylow $\bar T$. Also $C_U(E)$ maps onto $C_{\bar U}(E)$ by fixed lifting on fibers of order prime to $p$. Thus $C_U(E)\nleq M$ by (1) and (2). Since $C_U(E)\le C$, this finishes B for either $q$.

The same test gives an elementary abelian subgroup $\bar W$ of order $q^2$ in $C_{\bar U}(E)$ and a subgroup inducing $\operatorname{SL}(\bar W)$ on it. Lift both within $C_U(E)$. More precisely let $W$ be a Sylow $q$-subgroup in the preimage of $\bar W$, mapping isomorphically to $\bar W$ since the kernel has order prime to $q$. The normalizer of $W$ maps onto the normalizer of $\bar W$ by Sylow conjugacy in this preimage. Thus the inverse image within this normalizer of the given acting group acts on $W$ as the full $\operatorname{SL}(W)$. Both lie in the original common group $C$. We have proved
$$
              W_q\le C,\quad |W_q|=q^2,\quad W_q
              \text{ elementary abelian},\quad
              D_q\le N_C(W_q),\quad
              D_q/C_{D_q}(W_q)\cong\operatorname{SL}(W_q)        \tag{3}
$$
for $q=2,3$, with the natural actions. In particular A holds at nine.

## 4. A fixed-point-free action at rank two

We need a small lemma. Suppose a $3$-element $d$ acts faithfully, meaning its cyclic group acts faithfully, on a nontrivial $2$-group $P$ of elementary rank at most two. Suppose $C_P(d)=1$. Then $|d|=3$.

Assume $d^3$ acts nontrivially and choose a smallest $d$-invariant subgroup $Y\le P$ on which $d^3$ acts nontrivially. Coprime displacement gives $[Y,d^3,d^3]=[Y,d^3]\ne1$, so $[Y,d^3]=Y$. Every proper $d$-invariant subgroup is centralized by $d^3$. Thus $\Phi(Y)$ is centralized by $d^3$, and by $[Y,d^3]$ as well, since $Y$ normalizes $\Phi(Y)$. Hence $\Phi(Y)\le Z(Y)$. On $Y/Y'$ coprime abelian displacement gives $C_{Y/Y'}(d^3)=1$, since its displacement subgroup is the whole abelianization. Therefore $\Phi(Y)=Y'$. If $Y$ were abelian, then $Y$ would be elementary abelian of rank at most two, and no element of $\operatorname{GL}_2(2)$ has order divisible by nine.

In the nonabelian case $Z(Y)$ is proper and centralized by $d^3$, so $Z(Y)=Y'=\Phi(Y)$ by the same fixed point calculation on $Y/Y'$. Commutators have square one since squares are central and $[a,b]^2=[a^2,b]$ in class two. Thus $Z(Y)$ is elementary abelian. It has rank two since $d$ acts without nonidentity fixed points, and every involution of $Y$ lies there by the rank bound.

Let $m=\dim_{\mathbf F_2}(Y/Z(Y))$. The square map from this quotient to $Z(Y)$ is well-defined. Its two components $f_1,f_2$ are polynomials over $\mathbf F_2$ of degree at most two. Indeed expressing representatives by ordered products of basis lifts gives the squares as linear terms and the central pair commutators as quadratic terms. Their only common zero is zero. If $m>4$, sum $(1+f_1)(1+f_2)$ over the entire quotient. Each monomial omits some variable and gives zero in characteristic two, whereas counting the common zero gives one. Hence $m\le4$. But every orbit of $d$ on the nonzero vectors has length divisible by nine, since $d^3$ has no nonzero fixed vector and $d$ has $3$-power order. None of $2^m-1$ for $1\le m\le4$ is divisible by nine. This proves the lemma.

## 5. Finding the eight

Put $G=C/O_3(C)$ for this section. The action of $D_3$ on $W_3$ factors through its image in $G$, because $D_3\cap O_3(C)$ maps to a normal $3$-subgroup of $\operatorname{SL}_2(3)$, which has none nontrivial. Its Sylow $3$-subgroups have order three and the upper and lower shears give distinct ones. Thus a subgroup of $G$ maps onto $\operatorname{SL}_2(3)$, so $G$ contains an element of order six by lifting the product of a nontrivial shear with $-1$ and taking a power. The plane $W_2$ embeds in $G$. Denote its image by $W$. Some $3$-element $d\in G$ induces a three-cycle on its nonzero elements by (3), taking the $3$-part of a lift if necessary. The group $G$ is soluble with $O_3(G)=1$, so $P=O_2(G)=F(G)$ satisfies $C_G(P)\le P$.

Suppose $G$ has elementary $2$-rank at most two. Let $Z=Z_1(P)$, nontrivial and characteristic in $P$. Then $C_Z(W)\ne1$ by the orbit count. Since the elementary abelian product $W C_Z(W)$ has rank at most two, $C_Z(W)\le W$. This is a nonzero $d$-invariant subgroup of $W$, hence all of $W$. Consequently $Z=W$. In particular every involution of $P$ lies in $Z$.

Take a Sylow $3$-subgroup $D$ of $G$ containing $d$. Any $x\in D$ moving $Z$ acts without fixed points on $Z^\#$, so $C_P(x)=1$. By $C_G(P)\le P$ the action of $\langle x\rangle$ on $P$ is faithful. Thus $|x|=3$ by §4. If $|D|>3$, the kernel of the action on $Z$ is nontrivial since its image has order three. Choose a central element $b$ of order three in this kernel in $D$, using the action on the kernel by conjugation. Then $\langle b,d\rangle$ is elementary abelian of order nine. All elements outside $\langle b\rangle$ in this plane have trivial fixed group on $P$. Coprime generation gives $P=C_P(b)$, impossible.

Thus $D=\langle d\rangle$ has order three. The element of order six and Sylow conjugacy supply an involution $t$ centralizing $d$. Its action on $Z$ commutes with a three-cycle in $\operatorname{GL}_2(2)\cong\operatorname{Sym}(3)$, so is trivial. It lies outside $Z$ because $d$ has no nonzero fixed point on $Z$. This gives the eight $\langle Z,t\rangle$, again impossible. Hence $G$ has an eight. Its inverse image in $C$ has odd kernel, and a Sylow $2$-subgroup of this preimage maps isomorphically onto the eight. This proves A.

## Bounds

All maximality conditions use subgroup masks of the given ambient table. The orders in (1) are bounded by $|X|$, and failure of the product equation there is decided by testing finite sets. Quotient images and all inverse images use their given finite labels. Section 4 chooses among subgroups of $P$, with at most $|P|$ vectors in the parity sum. The two small linear groups and the shear tests are over the indicated fields and their orders and element orders follow by the given counts. The generation test has its own bounded inductions. Thus [I.1.4](../../OddOrder/01-arithmetic.tex) applies with the original table and operators as parameters.
