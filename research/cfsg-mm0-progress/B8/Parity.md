# Removing the index-two extension

**Theorem.** Under the hypotheses of [Nonclosed](Nonclosed.md), one has
$$
                              M/Q=\Omega_8^+(2).
$$
We prove the parity agreement needed for transfer without assuming that an involution in the quotient has an involutory lift.

Write $\mathcal X=z^G$. At $x\in\mathcal X$ use $M_x=C_G(x)$, $Q_x=O_2(M_x)$, $V_x=Q_x/\langle x\rangle$ and $\pi_x:M_x\to\Gamma_x=M_x/Q_x$. Define the additive character
$$
                    \chi_x(g)=\operatorname{rank}(1-\pi_x(g))\bmod 2
                         \qquad(g\in M_x).
$$
It is a character by [Tori §4](Tori.md) and transports under conjugation. Suppose for contradiction that $\Gamma_x=O_8^+(2)$ at each point. Then $\chi_x$ is onto.

## 1. Pairs with a nontrivial intersection of the two cores

First let $y\in Q_x-\langle x\rangle$ be an involution. By Nonclosed §§1,6 it belongs to $\mathcal X$, $x\in Q_y$ and $Q_x\cap Q_y=\langle x,y\rangle$. Put $C=C_G(x,y)$ and $A_x=Q_x\cap C$, $A_y=Q_y\cap C$. The image of $C$ at $x$ is the stabilizer of $v=y\langle x\rangle$ in the full orthogonal group. This is the semidirect product of the elementary kernel of [Width §2](Width.md) by the orthogonal group on the plus six-space $L_x=v^\perp/\langle v\rangle$. The latter group has trivial 2-core by irreducibility and the fixed-vector parity argument. Its irreducibility follows by applying the fixed-line argument of Nonclosed §6 at each vector of a hyperbolic basis. The normal elementary image of $A_y$ has order $2^8/4=2^6$, so is exactly this kernel.

Conjugation on this elementary kernel is the natural action on $L_x$, by the formula for $n_a$ in Width §2, since conjugation by an element of the complementary group takes $n_a$ to $n_{ga}$ and the kernel is abelian. Thus as $C$-modules
$$
                   L_x\simeq A_y/\langle x,y\rangle\simeq L_y.
$$
The rank parity at $x$ on $C$ is precisely the parity on $L_x$. Indeed the elementary kernel has rank difference zero or two by the same formula, and the complementary group acts trivially on the hyperbolic pair. This proves $\chi_x=\chi_y$ on $C$.

Now suppose $x,y$ are any two distinct commuting members of $\mathcal X$ and $Q_x\cap Q_y\ne1$. If neither of the preceding membership conditions holds, the intersection is elementary abelian since all squares lie in the two different centers. Any 2-element $a\in C_G(x,y)$ fixes a nonidentity element $u$ of the intersection by parity. This $u$ lies in $\mathcal X$ by (1) of Nonclosed and differs from $x,y$. Applying the previous paragraph twice gives
$$
                             \chi_x(a)=\chi_u(a)=\chi_y(a).                 \tag{1}
$$

## 2. Pairs with trivial intersection

Let $x,y\in\mathcal X$ be distinct and commuting, and suppose $Q_x\cap Q_y=1$. Set $C=C_G(x,y)$, $A=Q_x\cap C$, $B=Q_y\cap C$. Both are normal in $C$, and $[A,B]=1$. Neither point is in the other's core. At $x$ put
$$
       \tau=\pi_x(y),\quad W=(1-\tau)V_x,\quad F=W^\perp,\quad
       r=\dim W,\quad T=A/\langle x\rangle .
$$
Write $\lambda$ for the sign functional on $F$ of [Fusion §1](Fusion.md). It restricts to $q$ on $W$. Thus $T=\ker\lambda$ in $F$ has dimension $d=8-r-\delta$, with $\delta=1$ for nonzero $\lambda$ and zero otherwise. The reversed parameters are denoted by primes. We have $1\le r,r'\le4$ and $|A|,|B|\ge16$. The image of $B$ in $\Gamma_x$ is injective and fixes $T$ pointwise. When both $\lambda,\lambda'$ are nonzero, $r=r'$. Indeed elements in $Q_x,Q_y$ realize the two transpositions of $x,y,xy$ fixing $x$ and $y$ respectively. They generate a permutation interchanging $x,y$, carrying the actions into one another by conjugation.

We claim that only $r=r'=4$ and $\lambda=\lambda'=0$ can occur.

**Large fixed spaces.** A pointwise stabilizer of a six-space in $O_8^+(2)$ has order at most eight. If the space is nonsingular it acts faithfully on a complementary two-space. Otherwise the perpendicular two-space is in the given space and the stabilizer is represented by symmetric two-by-two additions to dual vectors, as in Width §2. A 2-subgroup fixing a five-space pointwise has order at most 16. In fact if its radical has dimension one, split off a nonsingular four-space fixed pointwise. The binary orthogonal group on the remaining four-space has order 72 or 120, with 2-part eight in both cases. These counts follow by the finite basis test of [width_checks.py](width_checks.py). If the radical has dimension three, the five-space is its perpendicular. Symmetric three-by-three additions $S$ are required with $s_{jj}=\sum_i q(e_i)s_{ij}$ in a basis of the radical. When the restricted norm is zero there are at most $2^3$ possibilities, and when nonzero choose the first basis vector of norm one and the others of norm zero to get at most $2^4$.

Thus $d\le5$. Equality forces $|B|=16$, so $r'=4$ with $\lambda'\ne0$. If $\lambda\ne0$ then $r=r'=4$, contrary to $d=5$. If $\lambda=0$ then $W$ is totally singular and $r$ even by the alternating form of Fusion §2, again impossible for $d=5$. Hence $d,d'\le4$.

**Rank three.** If $r=3$ then $\lambda\ne0$, and $A$ is nonabelian. Indeed $q|_W$ is nonzero since otherwise a nonsingular alternating form exists on a three-space. Consequently $T$ projects onto the nonsingular two-space $F/W$, so its polar form is nonzero. If $B$ were nonabelian, $B'_{\rm der}=\langle y\rangle$ by the extraspecial commutator. This would put $\tau$ in a derived group, impossible since $r=3$ is odd. Thus $B$ is abelian. The reversed rank cannot be three by the same argument on its fixed space, so $r'=4$. Then $\lambda'=0$ by the equal-rank observation. But in that case $B/\langle y\rangle$ is a totally singular four-space fixed pointwise by an injective image of $A$. The pointwise stabilizer is elementary abelian, a contradiction. This rules out rank three in both directions.

**The rank-four choices.** Now $r=r'=4$ and $F=W$. The sign functional is $q|_W$. The centralizer of $\tau$ acts on $W$ preserving the nonsingular symmetric form $b((1-\tau)v,(1-\tau)w) = ((1-\tau)v,w)$. Its kernel fixes $W$ pointwise and is a 2-group. If $q|_W=0$ the image contains $\operatorname{Sp}(W,b)$ by contragredient extension on a totally singular dual, and has order divisible by five. Count ordered symplectic bases to get $15\cdot8\cdot3\cdot2=720$. Also the image of $C$ in $C_{\Gamma_x}(\tau)$ has index at most two by Fusion §1. If $q|_W\ne0$, the isometries on $W$ preserve a nonzero linear functional and cannot have order divisible by five. An element of order five on a binary four-space requires a full irreducible four-space since $\operatorname{ord}_5(2)=4$. These two cases cannot occur in opposite directions because the 5-part of $|C|$ would differ. Thus either both signs vanish or neither does.

Suppose both are nonzero. Let $w\in W$ have $q(w)=1$ and lift it to $u\in Q_x$. Conjugation by $u$ interchanges $y,xy$. The image of $C$ at $x$ is the entire centralizer of $\tau$. Indeed a lift of a commuting isometry preserves the functional $q|_W$ and so takes $y$ to a $Q_x$-conjugate of $y$ or $xy$ by the calculation of Fusion §1. Here the two possibilities coincide. Write $D=Q_{xy}\cap C$. The transpositions above show $B\cap D=1$ by conjugating $A\cap B=1$. The group $A$ is elementary of order 16 since its image is the singular hyperplane in the totally polar-isotropic $W$. The same holds for $B,D$ by conjugation.

For $s\in B$ we have $s^u\in D$ and $s^{-1}s^u\in A$. The latter values are distinct for distinct $s$ since equality would give an element common to $B,D$ on cancellation. Hence they exhaust $A$. On projection to $V_x$ this says that the differences of $w$ from its images by $B$ exhaust $T$. The image of $B$ on $W$ therefore has order at least eight. Its kernel has order at most two and contains $y$, which fixes $W$. Thus the kernel is exactly $\langle y\rangle$.

For alternating shears on $W$ the norm condition requires the shear to annihilate the covector $q|_W$. Fix a polar-dual system and write elements fixing $W$ pointwise as additions by symmetric matrices $S$. The norm condition is $\operatorname{diag}S=S l$, where $l$ lists the norms of a basis of $W$. Such matrices commute with $\tau$ since additions compose by sum. In particular the kernel contains **all alternating shears supported on $T=\ker l$**, the space $\Lambda^2 T$. For a member $h$ of the action of $B$ on $W$ these shears transform by $S\mapsto hSh^{\mathsf T}$. Their commutators with $\pi_x(B)$ must belong to $\langle\tau\rangle$, since the latter group $\pi_x(B)$ is normal in the entire centralizer and its kernel on $W$ has just been determined. But the matrix of $\tau-1$ is nonalternating in these coordinates. Indeed it is invertible as a map $V_x/W\to W$ and its diagonal equals its product with the nonzero $l$. A difference of alternating matrices is alternating. Consequently every $h$ fixes $\Lambda^2 T$ pointwise.

On a binary three-space the action on its exterior square is faithful. A fixed nonzero wedge gives an invariant plane via the kernel of wedging once more, so fixing all wedges fixes all planes and their intersection lines. Hence $h$ fixes $T$ pointwise. Since $h$ preserves $b$, it can move $w$ only by a vector in the one-dimensional $b$-perpendicular of $T$. This contradicts the orbit size at least eight. The claim is proved.

When $r=r'=4$ and both signs vanish, both centralizers preserve a maximal totally singular four-space. Its full stabilizer has even rank parity, since it is a product of alternating shears of even rank and a contragredient extension with even rank difference. Thus $\chi_x$ and $\chi_y$ both vanish on $C$. Together with §1 this proves (1) for all commuting pairs and all 2-elements in their common centralizer.

## 3. Transfer

For any 2-element $a$ the values $\chi_x(a)$ are equal at **all** $x\in\mathcal X$ commuting with $a$. To compare $x,y$, conjugate $y$ by an element of $C_G(a)$ so that it and $x$ lie in a common Sylow 2-subgroup of $C_G(a)$. This does not change the value at $y$. That Sylow contains $a$ since $a$ is central in $C_G(a)$. Embed it in a Sylow 2-subgroup of $G$ and choose its central involution $s\in\mathcal X$ from Width §1. Each of $x$ and the moved $y$ commutes with $s$. The equality follows by (1), including the immediate case of coinciding vertices.

For clarity choose $g_x$ with $z^{g_x}=x$. For $g\in G$ the expression
$$
            \theta(g)=\sum_{x\in\mathcal X}
                 \chi_z(g_x g g_{x^g}^{-1}) \quad\text{in }\mathbf F_2
$$
is a homomorphism. Indeed every argument belongs to $M_z$, and for a product insert the two inverse factors at the intervening vertex and reindex the second sum. Take a 2-element $a\in M_z$ with $\chi_z(a)=1$ by raising a character-odd element to the odd part of its order. An orbit of length $m$ of $a$ on $\mathcal X$ contributes $\chi_x(a^m)$ by multiplying around it. This equals $\chi_z(a^m)=m\bmod 2$ by the preceding paragraph, since $a^m$ fixes $x,z$. Hence $\theta(a)=|\mathcal X|\bmod 2=1$ because $M_z$ contains a Sylow 2-subgroup of $G$. This contradicts simplicity.

Thus the quotient is exactly the even orthogonal group as claimed. This step uses finite Sylow and transfer calculations, masks for orbits of size at most $|G|$, and binary spaces of dimension at most eight. It is a paper argument in the same arithmetic framework as Nonclosed, without an ambient recognition conclusion.
