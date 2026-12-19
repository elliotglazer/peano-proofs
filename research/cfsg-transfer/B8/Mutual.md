# Mutual membership and low ranks

These statements are independent of the odd-prime ranks and of the classification of linear actions. Suppose $x$ is an involution in a finite group, $M_x=C_G(x)$, $Q_x=O_2(M_x)$ extraspecial of order $2^{1+2w}$ with center $\langle x\rangle$, and the action on $V_x=Q_x/\langle x\rangle$ has kernel $Q_x$. For B8 this last condition follows from [Width §1](Width.md). Use the same notation at every member of $\mathcal X=x^G$, and write $\pi_x$ for the quotient map. The norm on $V_x$ is given by squares, the polar form by commutators.

**Theorem.**

1. If $w\ge3$ and $y\in\mathcal X\cap Q_x$, then $x\in Q_y$.
2. Suppose $w\ge5$, with minus type required at $w=5$. For distinct commuting $x,y\in\mathcal X$ with $Q_x\cap Q_y=1$, the binary rank of $\pi_x(y)-I$ is at least five. The same holds in reverse.

## 1. A small pointwise stabilizer calculation

Let $\tau$ be an involution in a binary orthogonal space $V$ of dimension $2w$, $W=(\tau-I)V$ of dimension $r$, and $F=W^\perp=\operatorname{Fix}(\tau)$. Thus $W\le F$. Let $T\le F$ have codimension at most one in $F$. Consider a 2-group $E$ centralizing $\tau$ and fixing $T$ pointwise.

If $W\le T$, then $T^\perp\le T$. Indeed $T^\perp$ equals $W$ or is $W+\langle b\rangle$ where $T=F\cap b^\perp$ and $b\in F$ since $W\le T$. The polar form is alternating, giving $b\in T$. Hence $E$ is elementary abelian, since all its differences from the identity send $V$ into $T^\perp$ and kill $T$.

If $W\not\le T$, then $T$ is a hyperplane of $F$ and $S=W\cap T$ has dimension $r-1$. The space $T^\perp$ has dimension $r+1$ and contains $S$. The group $E$ acts on $T^\perp/S$ with image of order at most two by $|\mathrm{GL}_2(2)|=6$. Its kernel $E_0$ fixes $S$ pointwise and acts trivially on the quotient. Thus $[E_0,E_0]$ fixes $T^\perp$ pointwise. But $\tau$ does **not** fix $T^\perp$ pointwise, since that would give $T^\perp\le W^\perp$.

In particular suppose $E'\le\langle\tau\rangle$ and its commutator form with values in that line has binary rank at least four. This is impossible in either case. In the second case restriction to a subgroup of index at most two lowers the rank by at most two, forcing $\tau\in [E_0,E_0]$. Here one may compute the form on $E/Z(E)$ when $E'=\langle\tau\rangle$ is central, since all squares are then central, and the image of $E_0$ has codimension at most one.

## 2. Mutual membership

Suppose $y\in\mathcal X\cap Q_x-\{x\}$ and $x\notin Q_y$. Write
$$
 C=C_G(x,y),\qquad A_x=C_{Q_x}(y),\qquad A_y=C_{Q_y}(x),\qquad
 K=Q_x\cap Q_y=A_x\cap A_y .
$$
Both $A_x,A_y$ are normal in $C$. The center of $A_x$ is $\langle x,y\rangle$, since $A_x$ projects onto the perpendicular of the nonzero singular vector $y\langle x\rangle$. We have $[K,A_x]\le K\cap\langle x\rangle=1$, so $K=\langle y\rangle$. The group $E=\pi_y(A_x)\simeq A_x/\langle y\rangle$ is extraspecial with central involution $\tau=\pi_y(x)$ and commutator rank $2w-2$. This follows by removing the radical line in that perpendicular.

The group $E$ centralizes $\tau$ and fixes $T=A_y/\langle y\rangle$ pointwise, since $[A_x,A_y]\le K$. By [Fusion §1](Fusion.md) the subspace $T$ is the kernel in $F=\operatorname{Fix}(\tau)$ of the sign on lifts, so has codimension at most one there. Section 1 contradicts $2w-2\ge4$. This proves part 1.

For later use, when membership holds both ways write $k=\log_2|K|$, $v=y\langle x\rangle$ and $X=K/\langle x\rangle$. Then $X$ is totally singular, contains $v$ and is invariant under the full stabilizer $\Gamma_{x,v}$ in $\Gamma_x=M_x/Q_x$. Indeed squares in $K$ lie in the two different centers, and $C$ projects onto the stabilizer since $Q_x$ interchanges the lifts of $v$. As in [Nonclosed §2](Nonclosed.md),
$$
             D=\pi_x(A_y)\triangleleft\Gamma_{x,v}
             \quad\text{is elementary of rank }2w-k.                     \tag{1}
$$
Its actions on $X$ are all the maps
$$
              u\mapsto u+\ell(u)v,\qquad
              \ell\in (X/\langle v\rangle)^* .                             \tag{2}
$$
This follows by pairing in $V_y$ with the full perpendicular of $x\langle y\rangle$, which realizes all linear forms on $K/\langle x,y\rangle$. In particular the induced rank is $k-2$.

## 3. A commuting pair with disjoint cores

Assume the hypotheses of part 2 and suppose $r=\operatorname{rank}(\pi_x(y)-I)\le4$. Use $C,A_x,A_y,K$ as before, with $K=1$. Thus $[A_x,A_y]=1$. Write $\tau=\pi_x(y)$, $W=(\tau-I)V_x$, $F=W^\perp$, $T=A_x/\langle x\rangle$. With $\lambda$ the sign on $F$ of Fusion §1 and $\delta=1$ if nonzero and zero otherwise, one has
$$
            T=\ker\lambda,\qquad \dim T=2w-r-\delta,
            \qquad \lambda|_W=q|_W .
$$
Use primes for the reversed data at $y$. The subgroup $\pi_x(A_y)\simeq A_y$ satisfies the hypotheses on $E$ in §1, and likewise in reverse.

The space $T$ cannot be totally singular. For $w\ge6$ its dimension exceeds $w$, and for $w=5$ its dimension is at least five but minus type has maximal singular dimension four. The latter follows by splitting off hyperbolic pairs or the sign rule in [Tori §4](Tori.md). Thus $A_x$ is not elementary abelian. Section 1 in reverse requires $W'\not\le T'$, in particular $\lambda'\ne0$.

Suppose first $\lambda\ne0$ as well. Then the two transpositions of $x,y,xy$ fixing $x$ and $y$ respectively occur in $Q_x,Q_y$ by the signs. In particular $xy\in\mathcal X$, the three points are permuted as the symmetric group, and all pairwise core intersections are trivial. Hence $|A_x|=|A_y|$, and $W\not\le T$ by symmetry. Choose $a\in Q_x$ over a vector in $W$ with $\lambda=1$. It interchanges $y,xy$ and centralizes $A_x$ since $T\le W^\perp$. For $b\in A_y$ the element $b^{-1}b^a$ lies in $Q_x$ and centralizes $x,y$ since $b$ centralizes both and $a$ permutes their four-group. It centralizes $A_x$ as well. These elements of $Z(A_x)$ are distinct for distinct $b$. Equality for $b,c$ would give $bc^{-1}=(bc^{-1})^a$ in $Q_y\cap Q_{xy}$. Thus $A_x$ is abelian by the equality of orders. But $T$ projects onto the nonsingular polar space $F/W$, since $W\not\le T$ and $T$ is a hyperplane of $F$. Its dimension there is $2(w-r)>0$, a contradiction.

It remains that $\lambda=0$. Now $T=F$, and the commutator form of $A_x$ has rank $2(w-r)$ by its radical $W$. Its image in $\Gamma_y$ has derived group $\langle\pi_y(x)\rangle$ since $r<w$. Section 1 permits rank at most two, forcing $w=5,r=4$. Since $W\le T$, the group $A_y$ is elementary by §1. Its image $T'$ in $V_y$ is totally singular, so $10-r'-1\le4$ and $r'=5$. This is impossible for a derived element since rank after subtraction of identity modulo two is a character of the binary orthogonal group. For this last fact the symmetry generation and one-step parity argument of Tori §4 applies in every even dimension at least six. This proves part 2.

All arguments use finite subspaces, kernels and subgroup products. The only rank estimates on unbounded dimensions are codimension of a hyperplane, the maximal dimension of a totally isotropic subspace, and row and column deletion in a commutator matrix.
