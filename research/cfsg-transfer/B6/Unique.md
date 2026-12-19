# Minimal parabolics and the single $A_3$ case

Continue the unique-local branch of [B6.md](B6.md), Theorem 1, with $r_2(G)\ge3$. Use $S$ for the subgroup called $U$ in that theorem, so $S=H\cap T<T$. We reduce to a minimal subgroup $J$ and prove a whole exclusion from the [source constrained setting](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/QuasithinUnique/Constrained/Setting.lean). The argument uses no classification of groups with small Sylow subgroups.

## 1. The local setting

Choose $J$ inclusion-minimal subject to $S\le J\le H$ and $J\nleq M$. Then $S\in\operatorname{Syl}_2(J)$, $P=O_2(J)$ contains $O_2(H)>1$ and $C_J(P)\le P$ by characteristic two of $H$. The subgroup $B=J\cap M$ is the unique maximal proper subgroup of $J$ containing $S$, by minimality. We will use
$$
 1\ne A\triangleleft J,\ A\le S
 \quad\Longrightarrow\quad
 S\in\operatorname{Syl}_2(N_G(A)),\quad N_T(A)=S .             \tag{5}
$$
Indeed $N_G(A)$ contains $J$ and has nontrivial 2-core. Its 2-part cannot exceed $|S|$ by Theorem 1. In particular $S$ is not normal in $J$, since $N_T(S)>S$. For any nontrivial characteristic subgroup of $S$ the same argument shows it is not normal in $J$. Thus this is a minimal parabolic with no such characteristic subgroup, as in [Setup/Interfaces](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/QuasithinUnique/Constrained/Setup/Interfaces.lean). It inherits the odd-rank and $K_C$ conditions inside $H$. No identification of the two catalogues is needed for the argument below.

One further elementary observation will be useful. Put $C=\bigcap_{j\in J} B^j$. Then
$$
             S\cap C=P,\qquad |C:P|\ \text{odd}.             \tag{6}
$$
Indeed $P\le C$, and $S\cap C$ is Sylow in $C$. Sylow conjugacy in $C$ gives $J=C N_J(S\cap C)$. The normalizer contains $S$, hence if proper would lie in $B$, which is impossible. This proves (6).

## 2. A normal $A_4$ is impossible

**Theorem.** There is no normal subgroup $L\cong A_4$ of $J$ with $J=LS$. In particular the single $A_3$ block of the source is excluded in the combined domain.

To see the latter implication directly, unpack [PushingUp/Blocks](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/QuasithinUnique/PushingUp/Blocks.lean). In that case $L/O_2(L)$ has order three, $U=[O_2(L),L]$ is elementary abelian central in $O_2(L)$, and $L$ has no nontrivial 2-group quotient. Write $L=O_2(L)\langle c\rangle$ with $|c|=3$. Modulo $U$ this is a direct product, so $O_2(L)=U$. Thus $[U,c]=U$, and the endomorphism $c-1$ on $U$ has zero kernel. The block's quotient by $C_U(L)$ is the even-weight space of length three over $\mathbb F_2$, of order four. Hence $|U|=4$ and $L\cong A_4$. The single-block join condition gives $J=LS$ with $L$ normal. This only uses the indicated block properties, so it also works when a normal $A_4$ is supplied directly.

### The structure of $S$

Suppose such $L$ exists. Write $L=U\rtimes\langle c\rangle$ where $U$ is a four, and $c$ acts transitively on $U-\{1\}$. Let $D=C_J(L)$. This group embeds in the 2-group $J/L$, since $Z(L)=1$. It is normal, so $D\le S$, and $U\le S$ by normality as well. We have
$$
                C_S(U)=U\times D,\qquad [S:UD]=2.
$$
In fact an element centralizing $U$ must send $c$ to $uc$ for some $u\in U$, as $c$ and $c^{-1}$ give distinct actions. Multiplication by a suitable element of $U$ cancels this change since $c-1$ is bijective. The index bound follows from $|\operatorname{GL}_2(2)|=6$, and equality follows since $S$ is not normal in $J$.

If $D=1$, (5) gives $C_T(U)=U$. This is impossible for a 2-group of rank at least three. Here are details. Such a 2-group has a normal four $F$ by the elementary proof in [B4, §2](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B4/OddCores.md). Set $T_0=C_T(F)$ of index at most two. If $U\le T_0$, then $F\le U$ and hence $U=F$, so $|T|\le8$, contrary to rank at least three and self-centralization. Otherwise choose $v\in U-T_0$. The unique fixed involution $z$ of $v$ in $F$ is central in $T$ since $T/T_0$ has order two, so $z\in U$ and $U=\langle v,z\rangle$. We have $T_0>F$, again by rank and self-centralization. The involution $v$ fixes a nonidentity coset $tF$ in $T_0/F$ by parity. Write $t^v=ta$ with $a\in F$. Then $a^v=a$, so $a=b^{-1}b^v$ for some $b\in F$ since that image is $\langle z\rangle$. Now $tb$ centralizes $v,z$ and lies in $T_0-F$, hence outside $U$. This is the required contradiction.

Assume $D\ne1$. Choose $x\in N_T(S)-S$ with $x^2\in S$, possible by the normalizer condition and Cauchy's theorem. Write $V=U^x$, so $V\triangleleft S$ and $V^x=U$. If $V\le UD$, then $UV$ is normalized by $S$ and by $c$, since it contains $U$ and $c$ centralizes $D$. It is also normalized by $x$, contradicting (5). Thus $[U,V]\ne1$. By normality this commutator lies in $U\cap V$, so $|U\cap V|=2$. Put $U\cap V=\langle z\rangle$. The group $R=UV$ is dihedral of order eight. Indeed for $u\in U-V$, $v\in V-U$ their commutator is $z$, so $uv$ has order four and $u$ inverts it.

The subgroup $D$ centralizes $R$. In fact $[D,V]\le D\cap V$ by normality in $S$, and if $D\cap V$ were nontrivial it would contain the unique $S$-fixed involution $z$ of $V$, impossible. Thus $D\cap R\le Z(R)=\langle z\rangle$, giving $D\cap R=1$. Counting yields $S=R\times D$. Also $D^x$ centralizes $R$ since $R^x=R$. We have $D\cap D^x=1$ by (5), since the intersection is normalized by $S,x$ and by $c$ acting trivially on $D$. Inside $C_S(R)=\langle z\rangle\times D$ this forces $|D|^2\le2|D|$. Thus $D=\langle y\rangle$ of order two, and $y^x=yz$.

### The Sylow group and fusion

The resulting data are the [second configuration of the source dichotomy](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/QuasithinUnique/Constrained/SingleA3/ZTwoConfig.lean). The next steps give a direct proof of its impossibility.

First $T=\langle S,x\rangle$. To see this, $N_T(S)$ fixes $z$ because $S'=\langle z\rangle$. It permutes $y,yz$ in the center of $S$. The stabilizer of $y$ in $T$ is $S$ by (5), so $N_T(S)=\langle S,x\rangle=:T_*$. This group has $S$ as a characteristic subgroup. Indeed each element outside $S$ interchanges $U,V$ and swaps $y,yz$. Every involution of $R$ lies in $U$ or $V$. It follows that the only involution of $S$ fixed by any given element outside $S$ in $T_*$ is $z$, by separating the $R$ and $y$ coordinates. Hence any elementary abelian eight in $T_*$ lies inside $S$, since otherwise its intersection with $S$ would be a four centralizing an element outside. Now $S$ is generated by the eights $U\langle y\rangle,V\langle y\rangle$. This proves characteristicity. If $T_*<T$, its normalizer in $T$ would be larger than $T_*$ but would normalize $S$, impossible.

Since $S$ and $x$ normalize $R$, the group $R$ is normal in $T$ with abelian quotient of order four. Every involution of $R$ is conjugate to $z$ in $G$, first using $c$ in $U$ and then $x$ for $V$. But $y$ is not conjugate to $z$, since $S$ is Sylow in $C_G(y)$ by (5), whereas $T$ centralizes $z$. Thus all conjugates of $y$ in $S$ belong to $yR$.

If there exists an involution $e\in T-S$, all involutions in $T-S$ lie in $eR$. Otherwise some $eyr$ with $r\in R$ would have square one, forcing $r^e r=z$ since $y^e=yz$. This is impossible. To verify it, take a rotation generator $a$ of $R$ and a reflection $b\in U-\langle z\rangle$. The involution $e$ swaps the reflection classes, so $b^e=a^j b$ for odd $j$. Necessarily $a^e=a^{-1}$, since $a^e=a$ would imply $b^{e^2}=a^{2j}b\ne b$. For a rotation $r$ we get $r^e r=1$, and for a reflection we obtain an odd power of $a$. Neither is $z$.

### Transfer

If no involution exists outside $S$, take the homomorphism $f:T\to T/R$. All conjugates of $y$ in $T$ have common nonidentity image $yR$. If an involution $e$ exists outside $S$, then $T/R$ is a four generated by $yR,eR$. Compose the quotient map with the homomorphism to $C_2$ sending both generators to the nonidentity element. Again all conjugates of $y$ in $T$ have the same nonidentity image.

In either case choose representatives $g_i$ for the right cosets $Tg_i$ in $G$ and form
$$
             v(h)=\prod_i f(g_i h g_{i\cdot h}^{-1}),
 \qquad Tg_{i\cdot h}=Tg_i h.
$$
This is a homomorphism by inserting the intermediate representatives in a product and permuting the factors in the abelian target. At $h=y$ the two-cycles cancel since $y^2=1$. The fixed cosets contribute the common nonidentity value, of order two, an odd number of times since $[G:T]$ is odd. Thus $v(y)\ne1$, contradicting perfectness of $G$. This proves the theorem.

## 3. Remaining interface

The [source assembly](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/QuasithinUnique/Constrained/Setting.lean) first produces a block and then has four exclusions. In our domain the single $A_3$ exclusion now has a direct arithmetic proof. [Dihedral.md](Dihedral.md) strengthens the exclusion, [Production.md](Production.md) establishes block production for solvable $J$ and [Double.md](Double.md) excludes that branch. [Blocks.md](Blocks.md) reduces the remaining exclusions to one natural linear block, conditional on nonsolvable block production. All of §1 and the single-block proof are finite bounded deductions. The new searches use subgroups of $G$, coset representatives, products of length at most $|G|$, and automorphism or normalizer tests. In particular transfer does not require an unbounded choice principle.
