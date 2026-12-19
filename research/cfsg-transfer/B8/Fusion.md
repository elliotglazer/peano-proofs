# Weak-core exclusion at extraspecial width four

**Theorem.** In the [width-four situation](Width.md) let $G$ be nonabelian simple. Then $\beta=\{3\}$ and the weak core for 3 is **not contained in any 2-local**. In fact for $M=C_G(z)$ there is a conjugate $t\ne z$ of $z$ with $r_3(C_M(t))\ge2$.

This proves the exclusion requested by the [large-even assembly](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/LargeEven.lean#L2692-L2727) in this overlap with the $\mathrm{GF}(2)$ alternative. It uses the [isolated-involution theorem of B3](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/ZStar.md), the [torus calculation](Tori.md) and the [graph argument of B7](../B7/Graph.md). No smaller simple-group classification is used. The calculation below derives the needed fusion restriction for **all five** rows of the torus table.

## 1. A sign on the fixed space

Write $Z=\langle z\rangle$, $V=Q/Z$, $\Gamma=M/Q\le O(V)$, with $q$ given by squares and $(\ ,\ )$ by commutators. For the moment take any involution $t\in M$. Put $\tau=tQ$, $N=\tau-1$ on $V$, $F=\ker N$, $W=\operatorname{im}N$. Then $N^2=0$, $W\le F$ and $F=W^\perp$ since $\tau$ is its own inverse. In particular $W$ is totally isotropic for the polar form. If $xZ\in F$, write
$$
                          x^t=x z^{\lambda(xZ)}
$$
using right conjugation. This defines a binary linear functional on $F$, since $z$ is central in $M$. Its restriction to $W$ equals $q$. Indeed for $x\in Q$ the element $y=x^{-1}x^t$ maps to $N(xZ)$ and $y^t=y^{-1}=y z^{q(yZ)}$.

Suppose $\lambda=0$. Then $W$ is totally singular, and the image of $C_M(t)$ in $C_\Gamma(\tau)$ has index at most two. To prove this, take $g\in M$ whose image centralizes $\tau$. The involution $t^g$ has the same fixed space and zero functional by conjugation. Write $t^g=t y$ with $y\in Q$. The difference between the two functionals on $F$ is pairing with $yZ$, so $yZ\in F^\perp=W$. As $x$ runs over $Q$ the elements $t^{-1}t^x$ map onto $W$. Thus $t^g$ is $Q$-conjugate to $t$ or $tz$. The inverse image of $C_\Gamma(\tau)$ acts on the $Q$-conjugacy classes with orbit of the class of $t$ of size at most two. Its stabilizer is $Q C_M(t)$, as claimed.

## 2. Centralizers of totally singular moved spaces

We claim that for every nonidentity $\tau\in\Gamma$ of order two with $q|_W=0$,
$$
                              r_3(C_\Gamma(\tau))\ge2.                    \tag{1}
$$
We use the lower and upper bounds in [Tori §4](Tori.md) simultaneously.

**Monomial row.** An involution in $S_3\wr S_4$ permutes the four planes with cycles of length one or two. On a fixed plane it must act trivially, since otherwise its moved space there has a nonzero vector of norm one. On a two-cycle the two isometries are inverse. In the base group $T_0$ the centralizer thus has one independent rotation per cycle, with the second rotation in a two-cycle determined from the first by conjugation. There are at least two cycles.

**Orthogonal rows.** Work on the full eight-space or the invariant six-space according to the row. In the latter case the action on the separate anisotropic plane is trivial for the reason just given. On the chosen space of dimension $2m$, $m=4$ or 3, write $r=\dim W$. The form
$$
                 d(Nx,Ny)=(Nx,y)
$$
on $W$ is well-defined, symmetric and nonsingular by $F=W^\perp$ and self-adjointness of $N$. It is alternating since $(Nx,x)=q(Nx)=0$. Thus $r$ is even, and $0<r\le m$. Choose a symplectic basis of $(W,d)$ and pair $W$ with a totally singular polar-dual space $W'$. Such duals are obtained by splitting off hyperbolic planes through a basis of $W$, or by first choosing dual vectors, canceling their mutual pairings by adding elements of $W$, then canceling each norm by its own dual in $W$. Every isometry of $d$ acts on $W$ and contragrediently on $W'$, trivially on the perpendicular complement. It commutes with $N$ by the defining pairing for $d$. Consequently $r/2$ independent rotations of order three occur, one on each symplectic pair of $d$. If $r=4$ this suffices. When $r=2$, the complement of $W+W'$ is a plus four-space for $m=4$, or an anisotropic plane for $m=3$, by the sign calculation of Tori §4. It contributes at least one additional independent rotation. All the odd rotations used here belong to the indicated $\Omega$ subgroup by its index two.

**Unitary rows.** Write the unitary dimension as $m=3$ or 4. Again any separate anisotropic plane has trivial action. Use the Hermitian form $h$ of Tori §4. If $\tau$ is linear over $\mathbf F_4$, $N$ is self-adjoint for $h$ and $W$ is totally isotropic for $h$ because $N^2=0$. Put $r=\dim_{\mathbf F_4} W\le m/2$. The form $d(Nx,Ny)=h(Nx,y)$ is nonsingular Hermitian on $W$ by the same kernel calculation. Choose an orthonormal basis $w_i$ for $d$ and preimages $x_i$ with $Nx_i=w_i$. Then $h(w_i,x_j)=\delta_{ij}$. By adding combinations of the $w_i$ to the $x_i$ make all $h(x_i,x_j)=0$. Indeed the Gram matrix can be changed by $D+\bar D^{\mathsf T}$ with arbitrary $D$, and this runs over all Hermitian matrices by the trace map onto $\mathbf F_2$ on the diagonal and free choices above it. Now each pair $w_i,x_i$ spans a separate nonsingular plane over $\mathbf F_4$. A scalar of order three on that pair commutes with $\tau$. Its perpendicular companions and the $m-2r$ orthonormal lines of the common complement give in all $m-r\ge2$ independent such elements of $U_m(2)$.

If $\tau$ is semilinear, its fixed space has an $\mathbf F_2$-basis which is an $\mathbf F_4$-basis of the whole space. Indeed $v+\tau v$ and $\omega v+\bar\omega\tau v$ are fixed and span $v$ over $\mathbf F_4$, for $\omega\notin\mathbf F_2$. Independence of fixed vectors over $\mathbf F_2$ implies independence over $\mathbf F_4$ by conjugating a relation and adding. Thus $W=F$ here, of binary dimension $m$. The restriction of $h$ to that fixed space is binary, nonsingular by the basis assertion and alternating by $q|_W=0$. Hence $m=4$. The two independent rotations in its binary symplectic group extend linearly over $\mathbf F_4$ to commuting unitary elements centralizing $\tau$. This proves (1) in every row.

By §1, if $\lambda=0$ and $\tau\ne1$, a rank-two elementary abelian 3-subgroup in (1) lies in the image of $C_M(t)$. It lifts isomorphically by taking a Sylow 3-subgroup in its inverse image, since the kernel is a 2-group. If $\tau=1$, $t\in Q$, and a zero functional implies $t=z$ by nonsingularity of the polar form. We have proved
$$
      1\ne t\in M,\quad t^2=1,\quad t\ne z,\quad r_3(C_M(t))\le1
                           \quad\Longrightarrow\quad \lambda\ne0.         \tag{2}
$$

## 3. Closure under products and fusion into $Q$

Suppose for contradiction $r_3(C_M(t))\le1$ for every $t\in z^G-\{z\}$. This assumption would follow from weak-core-local by [Tori §5](Tori.md). For any $t\in z^G\cap M-\{z\}$, (2) gives $x\in Q$ with $[x,t]=z$ and therefore $t^x=tz$. Conjugating this implication by $G$ gives a useful closure property.

> The product of two **distinct commuting** conjugates of $z$ is again conjugate to $z$.

First $z^G\cap Q=\{z\}$. A noncentral involution in $Q$ has nonzero singular image, of coordinate support two or four. At support two the other two coordinate rotations of $B$ centralize the lift by parity on its two-point fiber, contradicting the rank bound. If a conjugate $t$ has support four, rotate exactly two of its coordinates by an element $b\in B$. Then $t$ and $t^b$ are distinct and their product has image of support two. This product is an involution by the norm formula, hence $t,t^b$ commute. Closure puts their product in $z^G$, contradicting the preceding exclusion.

Next let $t\in z^G\cap M-\{z\}$. We have $\tau\ne1$. For any nonzero $w\in W$ choose $x\in Q$ with $t^{-1}t^x$ mapping to $w$. If $q(w)=0$ then $t,t^x$ are distinct commuting conjugates and their product is a noncentral involution of $Q$, again impossible. Thus $W$ has no nonzero singular vector. Since $W$ is totally isotropic for the polar form, its norm is a linear functional on it. It follows that
$$
                  \dim W=1,\qquad W=\langle w\rangle,\quad q(w)=1.         \tag{3}
$$

## 4. The last rank-one action

We rule out (3) by using all three points of the four-group $L=\langle z,t\rangle$. For each $s\in L-\{1\}$ put $Q_s=O_2(C_G(s))$. These are conjugate extraspecial groups with centers $\langle s\rangle$ by closure and $M=C_G(z)$. Each contains only its own central involution from $z^G$ by §3. Define
$$
 C=C_G(L),\qquad A=Q_z\cap C=C_Q(t),\qquad
 B_1=Q_t\cap C,\qquad D=Q_{zt}\cap C .
$$
All three groups are normal in $C$. Thus $[A,A\cap B_1]\le\langle z\rangle\cap B_1=1$, giving
$$
                             A\cap B_1\le Z(A).                            \tag{4}
$$

Lift $w$ in (3) to $x\in Q$. Since $\lambda(w)=q(w)=1$, conjugation by $x$ fixes $z$ and interchanges $t,zt$. Moreover **$x$ centralizes $A$** since $A$ maps into $F=W^\perp$. Therefore $B_1^x=D$, and for $b\in B_1$ the difference $b^{-1}b^x$ belongs to $Q\cap C=A$. It centralizes $A$ because $b$ normalizes $A$ and $x$ centralizes it. We obtain
$$
                              D\le B_1 Z(A).
$$
For the reversed pair $t,z$, (2) in the conjugate centralizer gives $y\in Q_t$ interchanging $z,zt$ while fixing $t$. Here the rank hypothesis is symmetric since $C_M(t)=C_G(z,t)$. Then $A^y=D$ and $a^{-1}a^y\in Q_t\cap C=B_1$ for $a\in A$. Consequently
$$
                           A\le D B_1\le B_1 Z(A).
$$
By (4) this forces $A=Z(A)$. But $A$ maps onto $\ker(\lambda:F\to\mathbf F_2)$ of dimension $7-1=6$, and the image of an abelian subgroup of $Q$ is totally isotropic for a nonsingular alternating form of dimension eight, of dimension at most four. This is a contradiction.

## 5. Conclusion and bounds

We have shown that the assumed rank bound would isolate $z$, meaning it commutes with no other conjugate. The [B3 proof of Glauberman's theorem](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/ZStar.md) gives an odd normal subgroup modulo which $z$ is central. In a nonabelian simple group containing an involution this is impossible. Hence some $t\in z^G-\{z\}$ has $r_3(C_M(t))\ge2$. Writing $t=z^g$ gives $g\notin M$ and $C_M(t)=M\cap M^g$. Formula (1) of [Tori](Tori.md) disproves weak-core-local. The prime set follows from [Width](Width.md).

All new choices in §§1–4 are finite subgroup or conjugation tables of the input group, binary vectors with at most eight coordinates, or unitary vectors with at most four coordinates over the four-element field. The order and dimension arguments are bounded by these tables. The only uses of more substantial induction are the stated B3 and B7 inputs and the earlier width and torus arguments. The proof is intended for the finite-table interpretation of $I\Sigma_1$ and has no MM0 derivation. The result excludes the weak core in this case. The independent task of proving $C(G)$ in this $\mathrm{GF}(2)$ case remains.
