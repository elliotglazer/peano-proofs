# The smaller sections in a triple escape

These are necessary conditions on the **actual escaping quotient**. No almost simple classification is used. An additional test in §5 concerns the quotient on the other side.

Let $T\in\operatorname{Syl}_p(Y)$, $p$ odd, $r_p(T)=3$, $O_{p'}(Y)=1$ and
$$
                    A=A_Y(T)\le B_0<Y.                               \tag{1}
$$
Here $A$ is the weak core of [Graph §1](../../B7/Graph.md). These hypotheses hold for $Y=X/O_{p'}(X)$ for every triple escape $X$ of [Escape §2](Escape.md), with $B_0=(M\cap X)/O_{p'}(X)$. No extremal choice is needed until §5. We treat $Y$ **not** constrained, writing
$$
               U=O_p(Y),\qquad C=C_Y(U),\qquad C\not\le U .
$$

## 1. The $p$-core is cyclic or trivial

It has rank at most two since a normal $p$-group of rank three has its whole normalizer in $A$. Suppose it has rank two. As in [Escape §5](Escape.md), the unique-normal-plane case is impossible and two distinct normal planes force $U=JZ(U)$ for $J=\Omega_1(U)$ characteristic extraspecial of order $p^3$ and exponent $p$, with $Z(U)$ cyclic. But $C/Z(U)\ne1$ has trivial $p$- and $p'$-cores by the transfer argument in [Escape §4](Escape.md). Lift any simple socle factor there to the last derived subgroup $F$ of its preimage. This is perfect and has center in $Z(U)$. A Sylow $p$-subgroup of $F$ contains an order-$p$ element outside that center by [Intersections §3](../../B7/Intersections.md), since the simple quotient has order divisible by $p$. Use $F\cap T$, Sylow by subnormality. That element extends a plane of $J$ inside $JC_T(J)$ since $F\cap U\le Z(U)$. Hence $Y=N_Y(J)\le A$, impossible. Thus $U$ is cyclic or trivial by the odd rank-one argument of [Overgroups §2](../../B7/Overgroups.md).

## 2. Number of components

Now $C/U$ is nontrivial with both cores trivial as in §1. Let $F_1,\ldots,F_k$ be the perfect lifts of its simple socle factors in $C$, and $D=UF_1\cdots F_k$. They commute across factors since commutators into a central kernel vanish on the derived groups. They are permuted by $Y$ and $D\triangleleft Y$. Choose $a_i\in F_i\cap T$ of order $p$ noncentral in $F_i$ as in §1. Together with the order-$p$ line $Z$ of $U$ if nontrivial, these elements generate an elementary group of rank $k+r_p(U)$ by projection on the separate factors.

In fact $k+r_p(U)\le2$. In case of equality to three, each $F_i$ centralizes a plane of the other generators extending by $a_i$, so $D\le A$. But $T\cap D$ then has rank three, giving $Y=D N_Y(T\cap D)\le A$. Thus $k=1$, or $k=2$ with $U=1$. The group $T$ preserves every factor.

When $k+r_p(U)=2$ and all factors $F_i$ are centerless, at least one $F_i$ lies outside $B_0$. Indeed suppose $D\le B_0$. We can assume $r_p(T\cap D)=2$ by the same Frattini argument. For $k=2$ both $T\cap F_i$ are cyclic, so $\Omega_1(T\cap D)$ is a plane normal in $T$. For $k=1$ and $U\ne1$, again $T\cap D$ is a product of two cyclic groups and the same argument applies. In both direct-product cases the normal plane extends in $T$ and is characteristic in $T\cap D$, so $N_Y(T\cap D)\le A$ and Frattini contradicts $D\le B_0$. For a nontrivial central extension we retain the possibility $D\le B_0$ unless this plane argument applies.

## 3. The direct-product cases yield an almost simple rank-two test

Suppose $k+r_p(U)=2$ and all $F_i$ are centerless. Fix $F=F_i\not\le B_0$, as guaranteed in §2. Write $V=F\cap T$ and let $Z_1$ denote the order-$p$ line of $U$ if $U\ne1$, or a central order-$p$ line of $T\cap F_j$ in the other factor otherwise. In the latter case choose the line $T$-invariant, by the fixed vector argument in the center. Thus $Z_1\le Z(T)$, $Z_1\cap F=1$ and $[Z_1,F]=1$.

If $r_p(V)=2$, take $J=F$. Every line of $V$ lies in a plane of $V$, by adjoining a central line if the original line is noncentral, or another commuting line otherwise. Each therefore spans a plane with $Z_1$ extending to a triple in $T$. The normalizers in $J$ of the lines of $V$ thus lie in $A$. Also $N_J(V)\le A$ since $VC_T(V)$ contains a triple. This proves $J\cap B_0$ strongly $p$-embedded in $J$ by the argument below.

If $r_p(V)=1$, $V$ is cyclic and $C_T(F)$ has rank one. Indeed any plane centralizing $F$ extends by $a_i$, putting $F$ in $A$. Hence $T\cap F C_Y(F)=V C_T(F)$ has rank two, since $F$ is centerless and the commuting direct factors on the right have Sylow order in $F C_Y(F)$. For this order assertion $T$ lies in $N_Y(F)$, in which both factors are normal. Take a triple in $T$ and $u$ in it outside $V C_T(F)$. Then $u$ acts on $F$ by an outer automorphism of order $p$. Put $J=F\langle u\rangle$. This is almost simple with socle $F$, and $S=V\langle u\rangle$ is Sylow of rank two by cyclicity of $V$ and centrality of its order-$p$ line in $S$. We have $Z_1\le C_Y(J)$ and $Z_1\cap J=1$ by faithfulness on $F$. Thus every line in $S$ has normalizer in $J$ contained in $A$ by extension with $Z_1$ as above. Also $N_J(S)\le A$ by the extra rank test.

For clarity, let $S$ denote the indicated Sylow in either case and $B_1=J\cap B_0$. Suppose $g\in J-B_1$ and $D_1\ne1$ is Sylow at $p$ in $B_1\cap B_1^g$. If $D_1$ is properly contained in a Sylow of $B_1^g$, a $p$-element outside $D_1$ in its normalizer there centralizes a line of $D_1$ by the fixed point count. Conjugate the line into $S$ by $B_1$ to see that the element is in $B_1$, contradicting the choice of $D_1$. Otherwise $D_1$ is Sylow in both and $N_J(S)\le B_1$ gives $g\in B_1$ by Sylow conjugacy. This proves strong embedding without assuming that the ambient $B_0$ is strongly embedded.

## 4. The two remaining one-factor possibilities

If $U=1$ and $k=1$, $Y$ itself is almost simple by the trivial centralizer of the socle. It has $p$-rank three and $A_Y(T)<Y$.

If $U\ne1$ and $Z(F_1)\ne1$, we have
$$
      1\ne Z(F_1)\le U\cap T',\qquad
                   Y/C_Y(F_1)\text{ almost simple}.                   \tag{2}
$$
For the inclusion use transfer in the perfect group $F_1$ to the abelianization of $F_1\cap T$. Central elements in the $p$-kernel go to their index powers, and the map is trivial. The almost simple assertion uses the action on $F_1/Z(F_1)$, since an automorphism of a perfect group trivial modulo the center is trivial. In particular $U\cap T'$ contains the characteristic line of $U$. Thus [Commutator (3)](Commutator.md) excludes this case for a largest escape when $R\le L$ and $O_{p'}(B_0)$ is odd. The rank of the simple quotient is not asserted to be three.

## 5. A lift for the almost simple group on the other side

In the situation of [Constrained](Constrained.md), use $W=M/L$ and let $S$ be its simple socle. Let $\rho:M/Q\to W$ be projection with kernel $L/Q$. Then
$$
      D=\big(C_{M/Q}(L/Q)\cap\rho^{-1}(S)\big)^{(\infty)}
$$
is a perfect central extension of $S$ by an **odd** $p'$-group and is normal in $M/Q$. Its elementary ranks at odd primes are at most three, and at most two at odd primes other than three when $p=3$ is selected.

Indeed (1) of [Constrained](Constrained.md) supplies the unique central order-$p$ line $Z$ of $T$ inside $T'$. The proof of §4 there puts this line in $S$ by the fixed point argument. The action bound of [Commutator §1](Commutator.md) implies $T'$ centralizes $L/Q$, so $\rho(C_{M/Q}(L/Q))\cap S$ is a nontrivial normal subgroup of $S$. It is therefore $S$. Taking the last derived subgroup preserves surjectivity by perfection. The kernel lies in $Z(L/Q)$ and is central in $D$. This center has odd order since $O_2(L/Q)=1$. All odd-rank bounds follow from $D\le M/Q$ by actual Sylow lifts through the 2-group $Q$. Thus using these bounds need not rely on odd ranks being monotone through the unrelated kernel $L$.

## 6. Scope in arithmetic

The lifts and control tests above are on subgroups or quotients of a given table. The only auxiliary operations are fixed point counts, transfer to Sylow abelianizations and characteristic and last derived subgroup constructions on finite lists. All series have at most the starting table order many strict decreases. The two rank tests for $A$ are on masks in the current Sylow, without assigning an unproved rank to a central quotient. In B7 the almost simple groups of §§3–4 are sections of $X<G$ and the simple group of §5 is a section of $M<G$. All corresponding **simple** quotients have their indexed answers by preimage in the proper 2-local. These are bounded finite arguments as in [Escape §6](Escape.md).

The lists separate weak generated cores at rank three, strongly embedded subgroups at rank two and the nontrivial central cover (2). They do not provide exclusions for all those tests or a uniform proof of the competing-core implication.
