# The 759-point action is forced

In the setting of [Geometry](Geometry.md), exactly one of the two $\Omega_8^+(2)$-orbits of maximal totally singular four-spaces $W\le V_x$ gives an elementary centralizer $J=C_G(A)$ for the inverse image $A\le Q_x$ of $W$. The other gives the nonzero Pfaffian square map. In particular the 759-point conclusion of Geometry §4 holds unconditionally in the surviving width-four case.

Here is a proof from order-five action on an auxiliary 2-group. We retain the edge convention of Geometry.

## 1. A four-space of conjugates

Choose $x,y\in\mathcal X$ commuting at distance two. Put $L=\langle x,y\rangle$, $K=Q_x\cap Q_y$ and $V=LK$. By Geometry §2, $K$ is a plane of order four, disjoint from $L$ since $y\notin Q_x$ and $x\notin Q_y$. Both are elementary and commute. They give a binary four-space $V$. All nonidentity elements of $L$ and $K$ are in $\mathcal X$. Indeed any nonidentity $t\in K$ is a common neighbor, so $x,y\in Q_t$ and $xy\in\mathcal X$ by Nonclosed. Every nonzero point of one plane is adjacent to every nonzero point of the other, since $L\le Q_t$ for each such $t$. Thus the mixed products also belong to $\mathcal X$.

Any two distinct nonzero points $a,b$ in one of the planes commute but are not adjacent. For instance $x,xy$ cannot be adjacent since that would put $y$ in $Q_x$. Distinct $t,t'\in K-\{1\}$ could be adjacent only if $t'=xt$ by their common neighbor $x$ and the unique common neighbor rule, contrary to disjointness. Thus $Q_a\cap Q_b$ is exactly the other plane by the size calculation in Geometry §2. Their moved plane in $V_a$ is the image of that other plane.

Every $Q_a$ for $a\in(L\cup K)-\{1\}$ normalizes $V$. The points of the opposite plane are in $Q_a$ and change by at most a factor $a$ under $Q_a$. Any other nonzero point $b$ in the same plane as $a$ changes by a member of the inverse image of its moved plane, contained in $V$. This proves the assertion on generators. For each adjacent cross pair $a,t$, the two groups $Q_a,Q_t$ realize the two transpositions on $a,t,at$ fixing $a,t$ respectively. These triples together connect all 15 nonzero vectors. Hence $N=N_G(V)$ is transitive on them.

Put $C=C_G(V)$ and $S=O_2(C)$. Write $\tau=\pi_x(y)$, $P=(1-\tau)V_x$ and $F=P^\perp$. The subgroup $A_0=C\cap Q_x$ is the full inverse image of $F$. Indeed this is $C_{Q_x}(y)$ by the zero functional, and it centralizes $K$ by perpendicularity. Thus $|A_0|=2^7$, $A_0'=\langle x\rangle$ since $F/P$ is nonsingular of dimension four, and $A_0\le S$. The subgroup $S$ is normal in $N$. Transitivity gives
$$
                                 V\le S'\le\Phi(S).                        \tag{1}
$$

## 2. The action in the point centralizer

Use the splitting $V_x=P\oplus U\oplus P^\vee$ with $P^\vee$ totally singular dual and $U$ a plus four-space representing $F/P$. The centralizer of $\tau$ in $\Gamma_x$ is the stabilizer of $P$ by uniqueness of the associated two-dimensional alternating form. Its action on $P,U$ is the full $\mathrm{GL}(P)\times\Omega(U)$. Indeed the first factor extends contragrediently and the second by the identity, and the kernel described below is even. Here $\Omega(U)$ is the rank-parity kernel on the four-space.

The kernel $R$ has order $2^9$ with quotient
$$
                         R/\langle\tau\rangle\simeq\operatorname{Hom}(U,P)
$$
by restriction of $g-1$ to $U$. The kernel of restriction consists of $1,\tau$ as in WeakClosure §3. To see surjectivity, for a basis vector $p_i\in P$ and $b\in U$ take the shear (3) of Width §2 at $p_i$, with parameter $b$ and the corresponding dual basis vector. On $U$ it adds $(b,u)p_i$ to $u$. These even isometries supply the two arbitrary rows. This also shows that the entire kernel in the full stabilizer is even.

By Fusion §1, $C_G(x,y)$ has image of index at most two in this centralizer of $\tau$. Denote by $\eta$ the homomorphism to $\mathbf F_2$ with that image as kernel, taking the zero map when the index is one. Equivalently it tests interchange of the two distinct $Q_x$-orbits of $y,xy$ above $\tau$. Those orbits are distinct by the zero functional. The map vanishes on $R$. Indeed $\tau$ is in the image, and the restriction on the quotient would be an invariant linear functional on $\operatorname{Hom}(U,P)$ under $\mathrm{GL}(P)$. Independent row additions force that functional to be zero.

An element of $C_G(x,y)$ centralizes $K$ exactly when its image fixes $P$ pointwise, since $K$ is invariant and projects isomorphically onto $P$. Consequently
$$
                      \pi_x(C)=R\rtimes D,\qquad
                      D=\ker(\eta|_{\Omega(U)}).
$$
The four-space $U$ has its unique decomposition into two anisotropic planes. Its full isometry group is $S_3\wr S_2$ by this uniqueness. The even subgroup contains the independent rotations $T=C_3^2$, a swap of the two planes, and simultaneous reflections within them. These generate its order 36, as seen by parity. Thus $D$ has order 18 or 36 and contains $T$. This $T$ is normal and self-centralizing in $\Omega(U)$, so $O_2(D)=1$. In particular $S$ is the full inverse image in $C$ of $R$, has order $2^{16}$ and $C/S=D$ under this identification.

For the action of $D$ in the two successive layers above $V$, we have
$$
           A_0 V/V\simeq U,\qquad S/(A_0 V)\simeq\operatorname{Hom}(U,P)
                                                \simeq U\oplus U.          \tag{2}
$$
Indeed $A_0\cap V=K\langle x\rangle$ and $\pi_x(V)=\langle\tau\rangle$. The first action is the residual action on $F/P$ and the second the action by restriction on the two rows. The action on $P$ is trivial and the polar pairing identifies $U^*$ with $U$. In particular both actions of $C$ factor through $D$. Equation (1) implies that $S/\Phi(S)$ has a two-step filtration by subquotients of the modules in (2), also as $D$-modules.

## 3. Simultaneous inversion is impossible

We claim that $D$ contains no element $j$ simultaneously acting by a reflection on each anisotropic plane. Such a $j$ inverts both factors of $T$. Suppose otherwise.

By transitivity on 15 points there is an element $a\in N$ of order five. It acts nontrivially on $V$ since $5\nmid |C|$. Its induced action on $D=C/S$ is trivial. Indeed $T$ is the unique Sylow 3-subgroup of $D$, and $\mathrm{GL}_2(3)$ has order 48, so an automorphism of order dividing five fixes $T$ pointwise. It also acts trivially on the quotient of order at most four. Thus each $d$ is taken to $d t$ with $t\in T$ fixed, and five iterations force $t=1$.

It follows that $a$ acts on $S/\Phi(S)$ commuting with $D$. On $U$ the two rotations act separately on the two anisotropic planes. In any subquotient of the filtration (2), and in the filtered module itself, the contributions of these two types split for the action of $T$. To see this explicitly, for generators $t_i$ of the two factors the commuting projections $1+t_i+t_i^2$ project to their respective fixed spaces in characteristic two. Products of the projections and their complements give four direct summands, preserved by $j,a$. The only nonzero ones are the two in which one generator acts trivially and the other without fixed points. The other two are zero on each layer, hence zero on the filtered space. Each surviving summand has binary dimension at most six by (2).

On either summand use the generator without fixed points as multiplication by $\omega\in\mathbf F_4$, since its polynomial is $X^2+X+1$. Then $a$ is linear over $\mathbf F_4$ and $j$ acts as a semilinear involution with field conjugation. Its fixed vectors contain a basis by the fixed basis argument of Fusion §2. The linear centralizer of $j$ is therefore $\mathrm{GL}_d(2)$ with $d\le3$, of order prime to five. Thus $a$ acts trivially on the Frattini quotient of $S$. By Width §1 the kernel on that quotient in the automorphism group of $S$ is a 2-group. Hence $a$ centralizes $S$ and so $V$, a contradiction. This proves the claim.

## 4. Opposite choices of the Pfaffian

Identify the two anisotropic planes of $U$ by an isometry. Let $h$ interchange them and let $h'$ interchange them while applying a fixed reflection on both. The product $h h'$ is simultaneous inversion on the two rotation groups, with a reflection in each plane. By §3,
$$
                               \eta(h)\ne\eta(h').
$$
Both $h$ and $h'$ have rank two after subtraction of the identity, and their moved planes $P_h,P_{h'}$ are totally singular graphs of isometries. Extend them to the eight-space by the identity on $P,P^\vee$.

Consider $h$. By Geometry §2 choose a lift $b\in\mathcal X\cap M_x$ of $h$ with zero functional. Then $b,y$ both centralize the full inverse image $A$ of the maximal singular four-space $P+P_h$. Their images in the alternating-shear quotient of $J=C_G(A)$ are decomposables on complementary planes. Their sum has rank four by a basis adapted to this direct sum. Since $b,y$ are involutions, $(yb)^2$ is their commutator. By Geometry §3 it is 1 in the elementary case and $x$ in the Pfaffian case. Thus $y^b=y$ in the first case and $y^b=xy$ in the second. By the orbit description of $\eta$, this says exactly that $\eta(h)=0$ in the elementary case and 1 in the Pfaffian case. The same argument applies to $h'$. Consequently both cases occur.

The full orthogonal group is transitive on maximal totally singular four-spaces by choosing totally singular dual bases. Their stabilizer lies in the even subgroup, by the alternating kernel and the contragredient extension. Its order is $2^6|\mathrm{GL}_4(2)|$, so the 270 four-spaces split into two even-group orbits of size 135. The centralizer type is constant on each by conjugation inside $M_x$. Thus exactly one orbit gives each type, proving the theorem.

## 5. Consequences

For a four-space in the elementary orbit, [Geometry §4](Geometry.md) gives
$$
   J\cong C_2^{11},\qquad C_G(J)=J,\qquad
   |N_G(J)/J|=244823040,\qquad |\mathcal X\cap J|=759
$$
with the last set a single orbit. This is an order and action statement, requiring a further argument to identify the group or the ambient simple group.

The number of class elements commuting with $x$, including $x$, is now
$$
                     271+12600+135\cdot28\cdot16=73351 .
$$
Indeed a rank-four class member with maximal singular moved space $W$ belongs to the corresponding $J$ by its zero sign functional. The nonzero Pfaffian excludes its being an involution in that alternative, and each elementary four-space contributes 28 rank-four fibers with 16 class members each. The remaining contributions are those of Geometry §§1–2.

All new group actions have dimensions at most sixteen over the binary field or three over the four-element field. The Frattini argument is a bounded application of the lift test of Width §1. The finite orbit and table operations therefore stay within the arithmetic framework of the preceding files.
