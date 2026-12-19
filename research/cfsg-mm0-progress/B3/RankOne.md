# B3.1 · Excluding 2-rank one in existential induction

**Result.** In the arithmetic framework of the [v2 paper, §§2, 4 and 27](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex), every even-order nonabelian finite simple group contains a Klein four-group. In particular its 2-rank is at least two. The argument below is a paper proof. No MM0 verification is claimed.

The proof specializes the ordinary-character method of Brauer and Suzuki to the simple input. The source comparison is with [Axiom's rank lemma](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Walter/TwoRank.lean), its [quaternion reduction](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ZStar/BrauerSuzukiShortcut.lean) and [Suzuki VI §2.2, Example 3 in the pinned source](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ThirdParty/QiuzhenCFSG/BenderSuzuki/External/Suzuki/VI/section_2_2/example_3.lean#L4098-L4892). The full image-in-the-centre assertion modulo the odd core is unnecessary here. We bypass induction on smaller groups, use one transfer to fuse the three order-four subgroups in the small case, and compute a second moment on a set of one quarter of the group.

## 1. The Sylow subgroup

Let $G$ be such a group of order $n$ with no Klein four-group, and let $P$ be a Sylow 2-subgroup. A central involution $t$ of $P$ exists by the class equation. Any other involution in $P$ would commute with $t$ and give a four-group. All involutions in $G$ are therefore conjugate. Every product of two involutions has odd order. Indeed, if $ab$ has even order, the unique involution in $\langle ab\rangle$ commutes with $a,b$ since each inverts $ab$. It must equal both of them, contradicting even order of $ab$.

Every abelian subgroup $A$ of $P$ is cyclic. For nontrivial $A$, the squaring homomorphism has kernel of size two. A generator $u$ of $A^2$ exists by bounded induction on the subgroup order, with the trivial group as base. Any square root of $u$ has order $2|A^2|$ if $A^2\ne 1$. The remaining case has $|A|=2$. The cyclic Sylow case gives a normal odd complement by §4, impossible since $G$ is perfect and would have a nontrivial abelian quotient.

Take $x$ of largest order $m=2^a$ in $P$ and put $X=\langle x\rangle$. Here $m\ge4$ since exponent two implies commutativity. Also $C_P(X)=X$, by the preceding cyclicity and maximality argument. Hence $N_P(X)/X$ embeds into the units modulo $m$, and is nontrivial by the normalizer property.

Lift an involution of this quotient to $y$. Write
\[
 yxy^{-1}=x^r,\quad y^2=x^b,\quad r^2=1\bmod m,\quad (r-1)b=0\bmod m.
\]
The action is nonidentity. The congruence $b+(1+r)c=0\bmod m$ has no solution, since $yx^c$ would be an involution outside $X$. For $m=4$ the only possible nonidentity action is inversion. For $m\ge8$, one of $r-1,r+1$ has 2-part two, so the other is divisible by $m/2$. Besides inversion the two possibilities are
* $r=1+m/2$, which forces $b$ even and $\gcd(1+r,m)=2$,
* $r=-1+m/2$, which forces $m/2\mid b$ and $\gcd(1+r,m)=m/2$.

Both would give a solution. Thus $r=-1$ and $y^2=t=x^{m/2}$. Inversion cannot be a square modulo four. The quotient has no element of order four, and its only involution is inversion. It has order two. Write $Q=\langle x,y\rangle=N_P(X)$.

If $m\ge8$, every element of $Q\setminus X$ has order four. The elements of order greater than four generate $X$, so $X$ is characteristic in $Q$. Therefore $N_P(Q)\le N_P(X)=Q$ and $P=Q$. For $m=4$, any two nonidentity elements outside $\{1,t\}$ with distinct cyclic subgroups have squares $t$, as does their product. They commute up to the factor $t$, by expanding the square. If $z\notin Q$, then $z$ commutes up to $t$ with both $x$ and $y$, so commutes with $xy$. This contradicts cyclicity of $\langle z,xy\rangle$ and the order bound four. Again $P=Q$. This gives all the quaternion facts we need by calculation inside the input.

## 2. A virtual character with small norm

Let $U=\langle x^{m/4}\rangle$, $H=N_G(U)$ and $C=C_G(U)$. Then $P\le H$ and $[H:C]=2$ since $y$ inverts $U$. The subgroup $X$ is cyclic Sylow in $C$. By §4 it has a characteristic odd-order normal complement $K$ in $C$. In particular $K\triangleleft H$, $C=KX$ and $H/K\simeq P$.

Write $T=\{c\in C:4\mid |c|\}$, where $|c|$ denotes element order. For $c\in T$, the subgroup of order four in $\langle c\rangle$ is $U$. Indeed every Sylow 2-subgroup of $C$ is cyclic and contains the central $U$. Thus $T$ is invariant under $H$ and if $T\cap T^g$ is nonempty then $g\in H$. This is the sole trivial-intersection property required.

Choose a linear character $\lambda$ of $C/K$ sending $xK$ to a root $\omega$ of exact order $m/2$. Inflate it and form
\[
 \eta=\operatorname{Ind}_C^H(1-\lambda),\qquad
 \theta=\operatorname{Ind}_H^G\eta.
\]
These are differences of actual characters. Explicitly, induction of a representation of $L$ to $D$ uses one copy of its vector space for each left coset $dL$. The action of $g$ sends that copy to the $d'L$ copy by the matrix of $d'^{-1}gd$ when $gdL=d'L$. The trace is the sum over fixed cosets. Applied here, $\eta$ vanishes off $C$ and
\[
 \eta(x^j k)=2-\omega^j-\omega^{-j}\qquad(k\in K).
\]
It is supported on $T$ since the odd kernel preserves the 2-part of the order. At any $g\in G$ at most one coset contributes a nonzero summand to $\theta(g)$, by the intersection property. The support is $S=\bigcup_{g\in G}T^g$ and $\theta$ on each translate is the corresponding transported $\eta$. Consequently its normalized sum and squared norm over $G$ equal those of $\eta$ over $H$. Summing the displayed values and their squares using geometric sums gives
\[
 \langle\theta,1\rangle=1,\qquad
 \langle\theta,\theta\rangle=
 \begin{cases}3&m>4,\\4&m=4.\end{cases}
\]
For $m=4$ specifically, $T=xK\sqcup x^{-1}K$, $\theta=4\,1_S$ and $|S|=n/4$.

The ordinary character construction of §27 gives the irreducibles and orthogonality. To see integrality of the coefficients here, use the simultaneous splitting field of that construction. Split each induced representation by averaging projections onto invariant subspaces. At most its dimension many simple blocks occur. A simple module is a quotient of the regular representation, so all its constituents are on the given list. Thus the norm calculation implies
\[
 \theta=1+\sum_{i=1}^s \epsilon_i\chi_i,\qquad
 s=2\ (m>4),\quad s=3\ (m=4),
\]
with distinct nonprincipal irreducibles and $\epsilon_i=\pm1$.

## 3. Three exact equations

Put $d_i=\chi_i(1)$, $e_i=\chi_i(t)$ and $f_i=d_i-e_i$. The representation is faithful by simplicity and nonprincipality. Its determinant is one by perfectness. In particular $d_i>1$. The involution has eigenvalues $\pm1$ with positive even multiplicity of $-1$, so $f_i$ is positive and divisible by four.

We have
\[
 1+\sum_i \epsilon_i d_i=0,\qquad
 \sum_i \epsilon_i f_i=0,\qquad
 \sum_i \epsilon_i f_i^2/d_i=0. \tag{1}
\]
For the first two equations evaluate $\theta$ at $1,t$, where it vanishes. For the third let $D=t^G$. The class sum acts by $|D|e_i/d_i$ on the $i$th simple representation, by centrality and trace. Its square therefore has trace $|D|^2 e_i^2/d_i$. The sum of $\theta(ab)$ over $D\times D$ vanishes since each product has odd order. This gives $1+\sum_i\epsilon_i e_i^2/d_i=0$, and expansion proves (1).

For $s=2$, positivity and the last two equations force opposite signs, equal $f_i$ and equal degrees. That contradicts the first equation. It remains to handle $P$ of order eight.

## 4. The order-eight case

**Fusion.** The six elements of order four in $P$ generate three cyclic subgroups of order four. These subgroups lie in a single $G$-conjugacy class. Otherwise one, say $A$, is alone in its class among those three. Use the right-coset transfer of §4 followed by $P\to P/A$ in each factor. This is a homomorphism $G\to P/A$ since $A$ has index two and the target is abelian. Choose $u\in P\setminus A$. In the action of $u$ on right cosets $Pr$, each cycle of length $\ell$ contributes $ru^\ell r^{-1}A$. Cycles of length two or four contribute $A$ by uniqueness of the involution in $P$. A fixed coset contributes the nonidentity element, for otherwise $\langle u\rangle$ is conjugate to $A$. There are oddly many fixed cosets since $[G:P]$ is odd. This contradicts perfectness. Inversion of any order-four generator occurs in $P$, so all order-four elements of $G$ are conjugate to $x$.

**Integrality.** Each $\chi_i$ is integer-valued. Indeed the substitutions $\zeta_{4n}\mapsto\zeta_{4n}^a$ for $\gcd(a,4n)=1$ permute the irreducible list by the tests in §27. They preserve $\theta=4\,1_S$, and hence preserve the signs of the permuted constituents. They also preserve the integers $d_i,f_i$. Two different constituents of the same sign cannot have the same pair $(d,f)$. If they did, (1) would force the third sign opposite, $f_3=2f$ and $d_3=2d$, violating the degree equation. Thus each $\chi_i$ is fixed. An invariant sum of powers of $\zeta_{4n}$ is rational by averaging the substitutions. For each power the sum over unit exponents is an integer, by subtracting the sums over proper divisor orders from the geometric sum over all exponents. The value is integral over $\mathbb Z$ since multiplication by it on the integral power basis of $\mathbb Z[\zeta_{4n}]$ is an integer matrix. A rational root of a monic integer polynomial is an integer.

**A second moment.** Fix one constituent $\chi$ and its sign $\epsilon$. Write $b=|S|=n/4$. Orthogonality and the character of the tensor square give
\[
 \frac1b\sum_{g\in S}\chi(g)=\epsilon,\qquad
 \frac1b\sum_{g\in S}\chi(g)^2=M\in\mathbb Z.
\]
Indeed $M=\langle\theta,\chi^2\rangle$. Each average equals the average on $xK$ because $S$ consists of disjoint translates of $T$ indexed by $G/H$ and the two cosets in $T$ are inverse to each other. The values are real. Multiplying both averages by the odd integer $|K|$ and using $z^2\equiv z\bmod 2$ for integers shows $M$ is odd.

On $G\setminus S$, $\chi(g)^2\ge-\epsilon\chi(g)$ by integrality, with strict inequality at the identity since $\chi(1)>1$. The total first moment of $\chi$ vanishes and its squared norm is one. Thus $n-bM>b$, giving $M<3$. Positivity now forces $M=1$. Equivalently $\sum_{g\in S}(\chi(g)-\epsilon)^2=0$. In particular $\chi_i(x)=\epsilon_i$ for every $i$.

**Parity contradiction.** The average projection onto $P$-fixed vectors has integer trace. Using the fusion result yields
\[
 8\mid d_i+e_i+6\epsilon_i.
\]
Whenever $8\mid f_i$, this implies $d_i\equiv\epsilon_i\bmod4$. Divide the three $f_i$ by their gcd to obtain $w_i$. The middle equation of (1) shows exactly two of the $w_i$ are odd. Relabel so $w_1$ is even. Since all $f_i$ are divisible by four, $8\mid f_1$. Cancel the square of the gcd in (1), clear the three denominators and reduce modulo four. This gives
\[
 d_1(\epsilon_2 d_3+\epsilon_3 d_2)\equiv0\bmod4.
\]
But $d_1\equiv\epsilon_1$ is a unit. Multiplying by $\epsilon_2\epsilon_3$ and using the degree equation gives $0\equiv-1-\epsilon_1d_1\equiv2\bmod4$, the final contradiction.

## 5. Arithmetic boundary and integration

All group searches use the input masks, conjugations, coset products, and subgroup enumeration of §4. For the abelian cyclicity argument one may induct on $j\le n$ for all abelian subgroups of size at most $j$ among the $2^n$ masks of $P$. This is a primitive recursive predicate with finite traces as in §2. Transfer can use the same cycle invariant as §4, projecting each factor to $P/A$ before reordering. The integer congruences use bounded powers, division, gcd and finite sums. There is no induction on arbitrary group-theoretic assertions.

The algebraic argument uses the ordinary-list construction in §27, with exponent $4n$. The ordinary list can be chosen simultaneously for $G,H,C,P$. If desired, include the named induced modules and their tensor products in the same finite flag maximization after choosing the linear character. The field operations and the regular-module flag argument are those of §27. Equivalently a quotient of a finite sum of regular modules splits by averaging, which supplies the required decompositions directly over the chosen field. Each simple dimension is at most $n$, induced modules in the displayed induction from $C$ have dimension at most $n$, and the tensor squares have dimension at most $n^2$. A nonzero homomorphism from a simple summand of the regular module into a given nonzero module exists by mapping the identity basis vector to a nonzero vector. The space of such maps is found by linear equations. Removing a summand by averaging reduces the dimension, so no separate search through arbitrary-length subspace data is needed. The only inequalities after §27 concern rational integers. In particular this proof uses neither modular block theory nor the odd-order theorem.

For the **combined** B2–B3 routing there is also a shorter shortcut. If $r_2(G)\le1$, the commuting-involution graph has no edge. It has at least two vertices since a unique involution would be central. Its disconnectedness invokes B2 directly. The independent theorem proved here permits the stronger rank reduction without any B2 premise.
