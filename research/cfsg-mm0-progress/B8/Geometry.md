# The first two neighborhoods in the surviving case

Assume the conclusions of [Nonclosed](Nonclosed.md) and [Parity](Parity.md). Use $\mathcal X=z^G$, $M_x=C_G(x)$, $Q_x=O_2(M_x)$, $V_x=Q_x/\langle x\rangle$, $\Gamma_x=M_x/Q_x=\Omega_8^+(2)$ and $\pi_x:M_x\to\Gamma_x$. This note concerns the graph on $\mathcal X$ with the edges
$$
                          x\ne t,\qquad t\in Q_x .
$$
The relation is symmetric by Nonclosed. Some commuting pairs do not give edges. We derive the exact first and second neighborhoods, and a contingent normalizer of order $2^{11}\cdot244823040$. No ambient identification is presumed.

## 1. Lines and six-spaces

The neighbors of $x$ are the two lifts of each of the 135 nonzero singular vectors of $V_x$. For neighbors $x,t$, their common neighbors are exactly $xt$ because $Q_x\cap Q_t=\langle x,t\rangle$. Thus there are 135 lines of three points through $x$ and valency 270.

Put $A_x=C_{Q_x}(t)$, $A_t=C_{Q_t}(x)$, $L=\langle x,t\rangle$, $v=t\langle x\rangle$ and $U_x=v^\perp/\langle v\rangle=A_x/L$. Define $U_t$ similarly. These are nonsingular plus six-spaces. As in Parity §1, $\pi_x(A_t)$ is the full elementary kernel of the stabilizer of $v$. The parameter of $n_a$ from [Width §2](Width.md) identifies this kernel with $U_x$. Indeed the induced image of $C_G(x,t)$ on $U_x$ contains $\Omega_6^+(2)$, which has trivial 2-core by irreducibility. The kernel has order $2^6$, exactly $|A_t/L|$.

These constructions give inverse isometries
$$
                        f:U_t\longrightarrow U_x,\qquad g:U_x\longrightarrow U_t .
$$
Both are equivariant for $C_G(x,t)$. To see preservation of norm, the even six-dimensional group is transitive separately on the 35 nonzero singular and the 28 nonsingular vectors. For singular vectors split off hyperbolic pairs and use a symmetry in the perpendicular complement to adjust parity. For nonsingular vectors use the symmetry argument of Tori §4 and adjust by the symmetry in the target vector itself. Thus the different orbit sizes force preservation of norm. To see that the maps are inverse, the only invertible map centralizing the even group on this six-space is the identity. In fact for each nonzero singular vector $e$ the kernel (3) of Width §2 at $e$ lies in the even group and has fixed space exactly $\langle e\rangle$ by Nonclosed §6. A commuting isomorphism preserves each such line and therefore fixes every member of a hyperbolic basis. Apply this to the composite.

Consequently the following commutator rule holds for $a\in A_x$ and $b\in A_t$, where bars denote the corresponding cosets modulo $L$.
$$
                     [a,b]=(xt)^{(\bar a,f(\bar b))}.                      \tag{1}
$$
In fact $[A_x,A_t]\le L$ by normality in $C_G(x,t)$. Its image in $V_x$ is $(\bar a,f(\bar b))v$ by the shear formula. Its image in $V_t$ has the same coefficient since $g=f^{-1}$ is an isometry. These two images determine the element of $L$.

## 2. Distance two

Fix a neighbor $t$ of $x$. Of the other neighbors $y$ of $t$ discard $x,xt$. For 128 of the remaining choices the singular vectors of $x,y$ in $V_t$ pair to one. Indeed a fixed pairing of one leaves six arbitrary coordinates and the norm equation determines the last free bit, with two lifts. These give $(xy)^2=t$ and $t$ is their unique common neighbor, since the commutator identifies any such point. There are $270\cdot128=34560$ vertices at distance two of this kind.

For the remaining 140 choices $x,y$ commute. In $\Gamma_x$ the image of $y$ is $n_a$ at $v$, where $a=f(\bar y)$ is nonzero singular. Formula (3) in Width §2 gives a totally singular moved plane $W$ spanned by $v$ and a representative of $a$. Moreover $y$ centralizes the whole inverse image of $W^\perp$ in $Q_x$ by (1). In particular the sign functional in [Fusion §1](Fusion.md) is zero. We have $y\notin Q_x$ by the core intersection at $x,t$.

The common neighbor set of $x,y$ now has size three. In detail, $K=Q_x\cap Q_y$ contains $t$, is elementary and injects into $V_x$ since $x\notin Q_y$ by mutual membership. It centralizes $C_{Q_x}(y)$ since their commutators lie in $K\cap\langle x\rangle$. Its image therefore lies in $W$. The action of $C_G(x,y)$ on $W$ contains a group of order three. By Fusion §1 the image on $V_x$ has index at most two in the centralizer of $n_a$, which contains the contragredient block extension of $\mathrm{GL}(W)$ since the commutator form on $W$ is alternating of dimension two. The image of $K$ is therefore all of $W$. Every nonzero member of $K$ belongs to $\mathcal X$ by Nonclosed, and all are common neighbors. We obtain $270\cdot140/3=12600$ commuting vertices at distance two.

This exhausts the possible class members in $M_x$ with a totally singular moved plane and zero sign functional. Indeed there are $135\cdot70/6=1575$ totally singular planes, counting ordered independent singular vectors pairing to zero. For each plane exactly one involution of the orthogonal group has that moved space by uniqueness of its nonsingular alternating form in dimension two. Over a given involution at most eight lifts have zero functional. Any two differ by an element over the moved plane by Fusion §1. The upper bound $1575\cdot8=12600$ is attained, so all planes and all eight lifts occur.

For a commuting pair $x,y$ outside the first two neighborhoods with $x\ne y$ we must have $Q_x\cap Q_y=1$. The argument of Parity §2 still applies to $\Omega_8^+(2)$. The symplectic block extensions used there have even rank difference, and the shears supported on the three-space are alternating, hence also even. All pointwise stabilizer upper bounds apply to subgroups. Thus such a $y$ has binary rank four on $V_x$ after subtraction of the identity, a totally singular moved space equal to its fixed space, and zero sign functional. We will also use this implication for pairs without a common neighbor.

## 3. Centralizers of maximal singular spaces

Let $W\le V_x$ be a maximal totally singular four-space, let $A$ denote its full inverse image in $Q_x$, and put $J=C_G(A)$. The group $A$ is elementary of order $2^5$. We have $J\le M_x$, $J\cap Q_x=A$, and its image lies in the group of alternating shears $\Lambda^2 W$ of dimension six as in WeakClosure §4. Every nonzero decomposable bivector $u\wedge v$ gives a rank-two shear with moved plane $\langle u,v\rangle$. By §2 it has zero-functional lifts in the class, each of which centralizes $A$. These shears span, so
$$
                            |J|=2^{11},\qquad J/A=\Lambda^2 W .
$$
The normalizer $N_{M_x}(A)$ acts by all of $\mathrm{GL}(W)$ since contragredient extensions are even. It normalizes $J$. Squaring and commutation on $J$ take values in $A\le Z(J)$.

In fact $J'\le\langle x\rangle$. The induced alternating bilinear commutator on $J/A$ with values in $W=A/\langle x\rangle$ is equivariant. For two decomposable vectors on complementary planes their common stabilizer contains the product of the two general linear groups and has no nonzero fixed vector on $W$. Hence the value is zero. If the two planes meet in a line, use a basis in which the vectors are $e_1\wedge e_2$ and $e_1\wedge e_3$. Write the latter as $(e_1+e_4)\wedge e_3+e_4\wedge e_3$ and apply bilinearity. Equal vectors give zero already. This proves the assertion on a spanning set.

The square map has values in $\langle x\rangle$ since $J$ is generated by the elementary $A$ and the order-two lifts above, with commutators in that line. On $J/A$ it is zero on rank-two vectors and constant on rank-four vectors by transitivity of $\mathrm{GL}(W)$ there. Hence $J$ is elementary or its square map is the binary Pfaffian
$$
                       s_{12}s_{34}+s_{13}s_{24}+s_{14}s_{23},
$$
using the six coordinates in a wedge basis. In the second case $Z(J)=A$ by nonsingularity of the polar form. In the first case $C_G(J)=J$ since $J$ contains $A$ and is abelian.

## 4. The elementary case forces 759 points

Assume in this section that $J$ is elementary. Put $N=N_G(J)$ and $\mathcal O=x^N\subseteq J$. We show
$$
              \mathcal O=\mathcal X\cap J,\qquad
              |\mathcal O|=759,\qquad |N/J|=244823040.                    \tag{2}
$$

First take $a\in A-\langle x\rangle$. The intersection $J\cap Q_a$ has order $2^5$. Indeed $J\cap Q_a$ lies in $C_{Q_a}(x)$ and is the subgroup there centralizing $A$. In the paired six-spaces of (1), $A/\langle x,a\rangle$ is a maximal totally singular three-space. Its pairing annihilator has dimension three, so the inverse image on the other side has order $2^{3+2}$. Since $J$ is elementary, $A_a=J\cap Q_a$ is the inverse image of a maximal singular four-space in $V_a$. The size result of §3 gives $J=C_G(A_a)$. As $Q_a$ normalizes $A_a$ it normalizes $J$. Also $Q_x\le N$. These two groups interchange the pairs of vertices in $\langle x,a\rangle$ other than their respective central involutions. Thus $a\in\mathcal O$. We have proved $A-\{1\}\subseteq\mathcal O$.

Now let $y\in\mathcal X\cap J$ project to rank two. Its sign functional must be zero by §2, since it commutes with $x$ and the only other commuting possibilities outside $Q_x$ have rank four. Its three common neighbors with $x$ lie in $A$, since their images in $V_x$ lie in the moved plane in $W$. Take any such $a$. Then $y\in J\cap Q_a=A_a$. Repeating the preceding paragraph with $a$ in place of $x$ gives $y\in\mathcal O$. Thus every rank-two fiber contributes all its eight class members. The total so far is $31+35\cdot8=311$.

The stabilizer of $x$ in $N$ is $N_{M_x}(A)$ since $A=J\cap Q_x$ and $J=C_G(A)$. The action on $W$ is all of $\mathrm{GL}_4(2)$. Hence the odd part of $|N/J|$ is divisible by the odd part of $|\mathrm{GL}_4(2)|$ already in this stabilizer. The group $N/J$ embeds in $\mathrm{GL}_{11}(2)$ by faithful action on $J$. On the 28 rank-four shear fibers the stabilizer $N_{M_x}(A)$ is transitive. Within each fiber $Q_x$ has two orbits of size 16, since these elements centralize $A$ and their fixed space on $V_x$ is exactly $W$. The possible orbit sizes for $\mathcal O$ are consequently
$$
                       311,\qquad 311+28\cdot16=759,\qquad
                       311+28\cdot32=1207 .
$$
Only 759 divides $\prod_{i=5}^{11}(2^i-1)=67680026672805855$, as required by the order and stabilizer. Thus the orbit has size 759.

There is no other rank-four class member in $J$ outside $\mathcal O$. For any such candidate $y$, the pair $x,y$ has no common neighbor by §2. Write $A_y=C_{Q_y}(x)$. By the same paragraph in the reversed direction $A_y$ is elementary of order 32. Since $Q_x\cap Q_y=1$, the groups $A=C_{Q_x}(y)$ and $A_y$, normal in $C_G(x,y)$, commute. Thus $A_y\le J$, $J=C_G(A_y)$ by size, and $Q_y\le N$. The image of $A_y$ on $V_x$ is a five-space in the six-space of alternating shears. It contains a nonzero rank-two vector because any subspace of dimension five meets a three-dimensional subspace of decomposables, for instance all $u\wedge W$ with one fixed nonzero $u$. The lift $b\in A_y$ over this vector belongs to $\mathcal X$ by Nonclosed at $y$, so it is already in $\mathcal O$ by the rank-two argument. Since $b\in Q_y$, the same five-space argument with $y$ as base and $b$ as neighbor, or the first paragraph of this section applied at $y$, puts $y$ and $b$ in a common $N$-orbit. This proves equality of sets.

Finally $|N_{M_x}(A)|=2^9\cdot2^6|\mathrm{GL}_4(2)|$ by the alternating kernel and the contragredient extension. Dividing by $|J|=2^{11}$ and multiplying by 759 gives the asserted order of $N/J$.

## 5. Remaining boundary

The first two neighborhoods and the two alternatives for $J$ required no additional identification. Formula (2) is conditional on $J$ being elementary. Even a group of the displayed order acting on 759 vectors requires a separate identification and an ambient recognition argument. All computations use at most eleven binary coordinates and the stated finite group tables. The orbit divisibility checks are supplied in [fusion_checks.py](fusion_checks.py).
