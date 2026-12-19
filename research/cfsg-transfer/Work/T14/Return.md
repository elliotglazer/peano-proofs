# Returning from the common quotient to the ambient group

Use [Local §§1,5](Local.md), [Assembly §§3–4](Assembly.md) and their notation. In particular

$$
 W\le Q\lhd N=N_G(W),\qquad Y=N/Q,\qquad T/Q=N_Y(J),
 \qquad J/Z(J)=S(\widehat V),\quad \dim\widehat V=m=n+c.
$$

Here $W,Q$ are odd, $J$ is perfect with odd center, $C_Y(J)$ is odd, $N_Y(J)/J$ is solvable, $H_t\le T$, and (7) of Assembly holds for good signs. We prove

$$
                    H_y\le T\qquad(y\in T,\ |y|=2).           \tag{1}
$$

This extends [ClassicalRecognition](../../HighRank/outer/ClassicalRecognition.md) through $Q$. In particular the subgroup used next in $G$ can have noncentral odd kernel. We give the comparison before asserting it is canonical in $H_y$.

## 1. A large block and its signs

Fix $y$ as in (1). Use a subscript $0$ for projection from $N$ to $Y$, and a bar for projection from $H_y$ to $X_y$. The involution $y_0$ acts nontrivially on $J/Z(J)$ since $C_Y(J)$ is odd. In [TypeAFactors §3](../../HighRank/outer/TypeAFactors.md) choose a largest natural fixed block $A$ in $\widehat V$, of dimension $d\ge m/2$ and parameter $v\ge\sqrt q$. For two equal dimensions choose the larger simple order if they differ. Put $R=S(A)$. Its characteristic is still $p$. In linear, unitary and symplectic type $d\ge15$. For a quadratic $A$ we have $d\ge19$, since a quadratic block from a nonquadratic ambient group arises on the whole space.

Let $B_0$ be the perfect lift in $J$ of the represented special group on $A$. It is a component of $C_J(y_0)$ by perfect lifting through a central kernel and subnormality of the block, including when the two blocks can be exchanged. In particular it is a component of $C_{T/Q}(y_0)$. The map

$$
                  H_y\cap T\longrightarrow C_{T/Q}(y_0)
$$

is onto with odd kernel by conjugacy over $Q$. Let $B$ be the terminal derived subgroup of the preimage of $B_0$. It maps onto $B_0$ with odd kernel by Part I. Every proper normal subgroup of $B$ is solvable, since $B_0$ is quasisimple and $B$ is perfect. In particular $B$ has precisely one nonabelian composition factor, $R$.

Let $e$ be the dimension factor of the represented block. For an ordinary nonsingular split block, a field descent or a polarity $e=1$. For paired duals and the quadratic scalar algebra, including a Hermitian form over that algebra in the skew-adjoint case, $e=2$. Use

$$
                              k=4/e.
$$

In $A$ take the ordinary sign on a $k$-space, hyperbolic when formed. It is special. In the only quadratic case with $k=2$ the field parameter is $q^2$, so the product of the two norms on a hyperbolic pair is a square. In quadratic dimension four use the positive-pair special group of [Signs §1](Signs.md). In the other families the assertion follows from the determinant or the alternating form. These involutions have ordinary support four in $\widehat V$. In a paired action take the selected space and its dual. For restriction of scalars a totally isotropic half-space restricts to one of half the new dimension, and for descent or a polarity use the same hyperbolic pairs. Thus the new support is hyperbolic when formed. This uses the actual block representations of [NaturalSections §4](../../HighRank/lifting/NaturalSections.md).

The involution in $B_0$ over this sign is unique since $Z(J)$ is odd. Choose a lift $r$ to an involution of $B$. It is good. Disjoint choices in $A$ can be lifted simultaneously to commuting signs by Sylow through the two odd kernels. All conjugates of $r$ by $B$ are good. They generate $B$, since their images normally generate the quasisimple $B_0$ and any remaining perfect odd quotient is trivial.

## 2. The entire odd core at $y$

We have

$$
                                U_y\le T.                       \tag{2}
$$

Suppose otherwise. In the derived series of the odd solvable $U_y$ take the last term $D$ not contained in $T$. Then $D'\le D\cap T$ and $D/(D\cap T)$ is a nonzero abelian odd group on which $B$ acts. For each of the generating conjugates $s$ of $r$ above, $C_D(s)\le T$ by (7) of Assembly. Each fixed coset in the quotient lifts to a fixed element by parity in its odd fiber. Thus $s$ acts without nonzero fixed points, hence acts by inversion since every $a+a^s$ is fixed. The image of $B$ would be of order two, contrary to perfectness. This argument works even when $A$ is symplectic and $k=2$, where three disjoint nonsingular half-blocks for making a four of signs are unavailable.

## 3. The layer in $X_y$

For each good lift $r$ chosen on $A$, let $B_{r0}$ be the perfect lift in $B_0$ on its residual $(d-k)$-space. On the complement of the ambient four-space of $r_0$ the action of $y_0$ is obtained by deleting exactly this chosen summand in the same representation. In the split case keep the chosen residual eigenspace even if the order of the sizes changes. In paired spaces delete the dual part as well, in the quadratic algebra restrict to its complementary space over that algebra, and in a descent or polarity remove the prescribed summand from the fixed basis or form. Consequently $B_{r0}$ is the same perfect lift as the corresponding natural special block in $C_{L_{r_0}}(y_0)$. The equality follows on projecting to $J/Z(J)$, using identity on the deleted four-space and perfect lifting through its central kernel. Thus it is a component there. Since $L_{r_0}\lhd C_Y(r_0)$, it is a component of $C_Y(r_0,y_0)$.

The group $H_y\cap H_r$ lies in $T$ by goodness. Its projections onto

$$
                          C_Y(r_0,y_0),\qquad C_{X_y}(\bar r)
                                                               \tag{3}
$$

are onto with odd kernels. For the first assertion correct a lift in $N$ by $Q$ to fix the commuting pair, using Sylow conjugacy on its elementary group over $Q$. The two images are independent since $y_0$ centralizes $B_0$ and $r_0$ does not. For the second assertion use odd lifting over $U_y$.

Let $B_r$ be the terminal derived preimage of $B_{r0}$ under the first projection in (3). It belongs to $B$, since the relevant preimage lies in the preimage of $B_0$ in $H_y\cap T$. Its image $\bar B_r$ in the second group is the canonical lift of a component modulo the odd core, by (3) of [Local §2](Local.md). Its nonabelian factor is $S(A_r)$, with $A_r$ the residual block. By [LocalTransfer §§1–2](../../HighRank/outer/LocalTransfer.md) it lies in $E(X_y)$, supported on one orbit of components under $\bar r$.

The normal closure of $\bar B_r$ in $\bar B$ is $\bar B$. Indeed it is a nonsolvable normal subgroup, and every proper normal subgroup of $\bar B$ is solvable by the corresponding fact about $B$. Thus $\bar B\le E(X_y)$. In particular $\bar r$ is in the layer and cannot permute its components. The orbit just found is a singleton $F$, normal in the layer. Taking the same normal closure in $\bar B$ now proves

$$
                         \bar B_r\le\bar B\le F .               \tag{4}
$$

Every other residual subgroup uses that same $F$ because two distinct components have central intersection. This argument has not assumed that $\bar B$ is a component.

## 4. Identifying the host

Put $F_*=F/Z(F)$. It has a section $R=S(A)$ by (4), since $\bar B$ has only lost solvable kernels from $B$. Also the canonical lift in the fixed group of $\bar r$ on $F_*$ has simple factor $S(A_r)$ by LocalTransfer (3). The residual dimension $d-k$ is at least 11 in the first three families and at least 15 in quadratic type. Thus the alternating and classical tests in [Blocks §§2–4](Blocks.md) apply to the residual. Apply hypothesis P of Local to $F_*$, using the **whole** factor $R$ for the valuation and binary exclusions of Blocks §5. This leaves the exceptional and half indices to exclude.

In quadratic type use $d\ge19$ and Blocks §5. For the other types the same argument suffices at $d\ge18$. For $15\le d<18$ we spell out the extension of [T07, Exceptional §§2–4](../T07/Exceptional.md) required here. If a perfect group $D$ with $D/O(D)$ quasisimple over $R$ is embedded in an exceptional simple quotient, lift it to the split matrix construction there by taking the terminal derived subgroup $D^*$ of its central preimage. The preimage of $O(D)$ in $D^*$ has central Sylow 2-subgroup from the kernel, so it has a characteristic normal odd complement by transfer. Thus $D^*/O(D^*)$ is a perfect central extension of $D/O(D)$ and is quasisimple by central displacement. In particular for any 2-subgroup $P_0\le R$ a Sylow subgroup of its full preimage in $D^*$ maps onto $P_0$ with **central** kernel. Indeed it embeds on passage modulo $O(D^*)$ and the remaining kernel is central. For the six quaternion planes of T07 §4 this is precisely the input used after passage to the split torus normalizer there. That argument uses only this one lifted 2-subgroup, so excludes $D$. In different characteristic the shear bounds of T07 §2 already exclude the section.

Here use $D$ equal to the image of $\bar B$ on $F_*$. It is a perfect quotient of $B$. The quotient $B/O(B)$ is quasisimple since $B\to B_0$ has odd kernel. The same conclusion holds for $D/O(D)$ because the image of $O(B)$ is normal odd and the remaining quotient is a nontrivial perfect quotient of that quasisimple group. This justifies exactly the needed extension of the six-plane exclusion. It does not require arbitrary sections of exceptional groups to be centrally lifted.

Therefore $F_*$ is odd classical in characteristic $p$. Each $\bar B_r$ is the actual perfect lift of the corresponding natural residual block by [Blocks §6](Blocks.md), with simple coordinates identified up to natural semilinearity, allowing duality. In particular its normal odd subgroups are central. This is the first use of quasisimplicity of the residual image in $X_y$.

## 5. Two disjoint small supports

Take simultaneous commuting $r,s$ on disjoint $k$-spaces of $A$. Then $r\in B_s$ and $s\in B_r$. For example $r_0$ belongs to $B_{s0}$ by the odd center of $J$. The full preimage defining $B_s$ contains $r$, and its quotient by $B_s$ has odd order, proving the inclusion.

In the ordinary special group on the residual space of $s$ write the sign of $r$ as a product of quaternion commutators on ordinary or nonsingular planes or on positive pairs with their partners as in Signs §1. For a quadratic two-space over $q^2$ use the commutator of a two-line sign and a three-cycle on four equal-norm lines of [Signs §3](Signs.md). The hyperbolic plane has an equal-norm basis since $-1$ is square, and a disjoint second such plane is available. Lift the arguments to $B_s$ via $B_{s0}$. The 2-part of the resulting product projects to $r_0$ by the odd center of $J$. Its image in $\bar B_s$ equals $\bar r$, because the image of the kernel of $B_s\to B_{s0}$ is an odd normal subgroup of the quasisimple $\bar B_s$ and is therefore central. In particular the two involutions agree through this kernel.

On $F_*$ the commutator calculation uses the same ordinary arguments up to block scalars by the natural identification of the simple quotients. The scalars disappear in commutators. Hence $\bar r$ acts on $F_*$ as an ordinary split sign on $k$ or $2k$ dimensions, hyperbolic in the formed case. The same holds for $\bar s$. The fixed block of each carrying the residual factor has dimension $d-k>2k$, so it is necessarily the ordinary complementary eigenspace. In particular both block representations just used have dimension factor one. The supports have dimension exactly $k$. It follows that $F_*$ has dimension $(d-k)+k=d$, the family and parameter of $A$, and the same type. In the quadratic case one adds back the same $k/2$ hyperbolic pairs to the identified residual form.

Thus $|F_*|=|R|$. The image of $\bar B$ on $F_*$ still has a factor $R$ and must fill $F_*$. Since $F$ is perfect, (4) gives

$$
                               \bar B=F.                       \tag{5}
$$

## 6. Conjugates in the whole centralizer

Now $B$ is the canonical lift in $H_y$ over $F$. Indeed $U_y\le T$ by (2), and its image modulo $Q$ is normal odd in $C_{T/Q}(y_0)$, hence centralizes the component $B_0$. Thus $U_y$ normalizes the preimage that defines $B$ and normalizes $B$ itself. The terminal derived subgroup of $BU_y$ is $B$ by perfectness and odd solvability. This proves the assertion by (5), and in particular $B$ is subnormal in $H_y$.

Let $g\in H_y$. If $F^{\bar g}=F$ then $B^g\le BU_y\le T$. Otherwise $F^{\bar g}$ commutes with $F$. Every element of $B^g$ then centralizes $\bar r$ modulo $U_y$, and can be corrected by an element of $U_y$ to centralize $r$ by conjugacy of involution lifts. By (2) above and (7) of Assembly we obtain $B^g\le T$ again.

The image $(B^g)_0$ is perfect and lies in $C_J(y_0)$ by (6) of Assembly. It is subnormal there. Intersect the subnormal chain in $H_y$ with $H_y\cap T$, project onto $C_{T/Q}(y_0)$ and intersect with $C_J(y_0)$. It has the same one nonabelian factor $R$ since the projection has odd kernel. In the fixed-group table this forces $(B^g)_0$ to be $B_0$ or the analogous group on an equal opposite block. Here are the details.

The perfect image belongs to the product of the represented special groups, lifted through $Z(J)$, since the rest is solvable. A second block occurs only in the ordinary split case, with dimension $d'\le d$. At $d'<d$ its special group has order less than $|R|$. For $d'\ge8$ the bounds of Local §2 for ordinary upper and simple lower orders give an exponent gain at least $2d-2$ in linear and unitary type and $d-1$ in the other types, dominating $2d$ or $64$ in the denominators at $d\ge15$. The ordinary upper bound follows directly from the same products without removing scalars. For $d'<8$ use $q^{98}$, less than the corresponding lower bounds. At $d'=d$ the opposite simple order is at most $|R|$ by choice, and equality gives the same quadratic type by [TypeAFactors §2](../../HighRank/outer/TypeAFactors.md).

A nontrivial projection on a simple coordinate is therefore onto. Only one can occur. In fact a subnormal subgroup projecting onto one such coordinate contains its whole perfect lift. Intersect a subnormal chain with the product of the lifted special groups. Starting with the corresponding perfect lift in that product, commute it with the projecting subgroup to descend one step at a time. Its image still covers the full simple coordinate by perfectness, so each intersection contains the lift through its central kernel. Two such coordinates would supply two nonabelian factors. Any remaining projection to a smaller special group is trivial modulo its scalars by perfectness and the order comparison, as a nontrivial perfect quotient would have to retain $R$. The scalar remainder also vanishes by perfectness. This proves the asserted equality.

Finally $r^g$ is good. Use the same commutator product as in §5 in $B$, but compare the projections to $B_0$ and to $(B^g)_0$ through conjugation by $g$. They have the same projective simple quotient by the unique maximal proper normal subgroup of $B$. Their coordinate change is natural. The kernel in the first projection is odd and maps centrally into the second quasisimple group, so the 2-part comparison still gives $(r^g)_0$. The resulting $k$-space is ordinary or hyperbolic with the same dimension factor $e$, since an opposite block can occur only in a split action. Thus it gives an ambient support-four sign in $J$. By (7) of Assembly we conclude $g\in T$. This proves (1).

## 7. Recognition

By (1) every vertex of the commuting involution graph connected to $t$ belongs to $T$, since $t\in T$. The graph is connected by the common domain. Thus $T$ contains all conjugates of $t$ and is $G$ by simplicity. Now $N=G$, $W=Q=1$, $Y=G$ and $J\lhd G$ is nontrivial, giving $G=J=S(\widehat V)$ by (5) of Assembly. The action of $t$ there is the sign on $D$.

If $c\ge3$ in linear or unitary type, the even changes of sign on three ordinary or orthonormal coordinates of $D$ give a four centralizing $K$. In alternating type at $c\ge4$ take the signs on two hyperbolic pairs. In quadratic type at $c\ge3$ take three orthogonal vectors of equal nonzero norm spanning a nonsingular three-space. Such a basis exists by the determinant-class argument of [Blocks §2](Blocks.md). The even signs have determinant one and square spinor norm. Each four survives scalar projection since it fixes $V$ pointwise. It centralizes $t$ and survives the odd kernel $U_t$, contradicting (1) of Local. Hence $1\le c\le2$, necessarily $c=2$ in alternating type.

The indexed acceptance is in [Indices](Indices.md). For internal transfer all projections, canonical lifts, normal closures, subnormal chains and the last derived term in §2 are bounded by subgroup masks and chains in the original finite table. The 2-subgroup check in §4 uses the same finite split matrix extension and binary lattice bounds as T07, Exceptional §§2–4. The field and auxiliary word bounds are those of Blocks, Signs and Assembly. The proper-section answers used in the return are only for quotients inside $H_y<G$. In particular the proof never calls recognition on $T$ or $Y$.
