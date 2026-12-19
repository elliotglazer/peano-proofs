# The number of noncentral factors and the commutator bounds in the symplectic case

Use the exact full-image hypotheses of [MS-plane](MS-plane.md) with $q=2^k\ge4$. No hypothesis on the size or shape of $P=T/Q$ will be added. Let $a$ be an $M$-vertex. Put
$$
 W_a=\langle Z_{0,\delta}:\delta\text{ an }M\text{-vertex at distance at most two from }a\rangle.
$$
This is the group denoted $V_v$ at $a$ in [S5Stmt](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/MS93/S5Stmt.lean). It is normal in $M_a$ and contained in $Q_a$ by $d>2$.

**Theorem.** The following assertions hold.

1. If there is a critical plane pair, $W_a/Z_{0,a}$ has exactly one noncentral $M_a$-chief factor. Here centrality can equally be tested by $L_a$. In particular $[W_a,L_a]\not\le Z_{0,a}$, and for any chain of $M_a$-invariant groups $Z_{0,a}\le A\le B\le D\le W_a$, one of $[B,L_a]\le A$ and $[D,L_a]\le B$ holds.
2. For all critical pairs, including the case where only root groups occur,
$$
       [W_a,Q_a]\le Z(W_a),\qquad W_a'\le X_a.                 \tag{10}
$$
In particular $\big[[X_b\cap Q_a,W_a\cap Q_c],W_a\cap Q_c\big]=1$ where $c$ is two steps from $b$ towards $a$.

This proves the $k\ge2$ part of the source assertion S52. The argument uses only the two critical actions and avoids any classification of modules in defining characteristic.

## 1. A dimension estimate with its integer proof

Write $S=\mathrm{Sp}_4(q)$. Any nontrivial irreducible binary $M$-module has dimension at least $4k$. The action factors through $M/Q$ and its image maps onto $S$, as in [MS-plane](MS-plane.md) §5. Thus it suffices that $q^2+1$ has a prime divisor $\ell$ with $\operatorname{ord}_\ell(2)=4k$, since $S$ contains a cyclic group of order $q^2+1$ by the same proof. An element of order $\ell$ in the binary image has a nonidentity eigenvalue of that order, with Frobenius period $4k$.

For clarity here is the primitive-prime argument in exactly the required case. Set $n=4k$ and use the finite product
$$
                D_n=\prod_{d\mid n}(2^d-1)^{\mu(n/d)}.
$$
For any odd prime $r$, put $h=\operatorname{ord}_r(2)$. Its valuation in this product is zero if $h\nmid n$. Otherwise for $d=he$ use
$$
                v_r(2^{he}-1)=v_r(2^h-1)+v_r(e).
$$
Indeed a power prime to $r$ does not change the valuation by the geometric sum, and an $r$-th power increases it by exactly one by binomial expansion. Writing $u=n/h$, the constant term in the valuation sum survives only at $u=1$. The sum $\sum_{e\mid u}\mu(u/e)v_r(e)$ is one for $u$ a positive power of $r$ and zero otherwise. This follows by writing $v_r(e)=\sum_{j\ge1}[r^j\mid e]$ with the sum cut off by $u$. Thus $D_n$ is an odd integer. Apart from primes of order $n$ the only possible divisor is the largest prime divisor of $n$, to the first power, since $n=h r^j$ with $h\mid r-1$.

On factoring out powers of two and discarding denominator factors less than one, we get
$$
       D_n\ \ge\ 2^{\varphi(n)}\prod_{d=1}^{n}(1-2^{-d})
                \ >\ 2^{\varphi(n)-2}.
$$
The last inequality follows from separating $d=1$ and bounding the remaining product below by one minus the sum of the remaining negative terms in absolute value. The exponent identity is the inclusion-exclusion formula for $\varphi$. If $n$ is a power of two there is no possible exceptional odd prime and $\varphi(n)\ge4$. Otherwise the largest odd prime divisor $r$ gives $\varphi(n)\ge2(r-1)$ since $4\mid n$. Even for $r=3$ the lower bound exceeds $r$, and $2^{2r-4}>r$ persists by induction. Hence some prime has order $4k$. Such a prime divides $2^{2k}+1$, as required.

## 2. Two conjugates suffice for every plane action

Let $a,b$ be a critical plane pair. For $E=U_b$ at $a$ and each nontrivial irreducible binary $M_a$-module $B$ we have
$$
                         [B:C_B(E)]\ge q^2.                        \tag{11}
$$
As in [MS-plane](MS-plane.md) §5 it suffices to generate $S$ by two conjugates of $\Delta=\pi_a(E)$. Indeed then two conjugates of $E$ together with $Q_a$ generate $M_a$, and the two conjugate fixed spaces intersect trivially. The dimension estimate gives (11).

For the one-singular-direction plane the generation proof is in that section. For the two remaining planes put the symmetric matrices of $\Delta$ in the upper shears, in coordinates with $I_2$ among them. The diagonal case is already of this form. In the nonsingular case there is an invertible nonalternating symmetric member since alternating matrices span just a line. An orthogonal basis for its form is obtained by taking a vector of nonzero norm and its perpendicular line, and both norms may be scaled to one by square roots. Thus the same coordinates are available by a change of basis on the displacement plane with inverse transpose on the opposite plane.

There is an orthogonal matrix $H$ for $I_2$ which does not preserve the plane of matrices by congruence. Consider
$$
                    H_t=\begin{pmatrix}1+t&t\\t&1+t\end{pmatrix}
                    \qquad(t\in F).
$$
These form an elementary abelian group of order $q$. For the diagonal plane any $t\notin\{0,1\}$ works. In the nonsingular case write the plane as $F[I_2,D]=F[D]$ for a symmetric matrix $D$ with irreducible quadratic minimal polynomial, using §2 of MS-plane. Congruence here is conjugation. A stabilizer in the displayed group maps injectively to the $F$-automorphisms of this quadratic field. Its kernel centralizes $D$, so lies in the odd group $F[D]^\times$ since the vector space has dimension one over this field. Therefore the stabilizer has order at most two.

Choose this $H$ and take the second conjugate to be the lower shears with matrices $H\Delta H^t$, writing $\Delta$ also for its plane of matrices. Both groups include the shear of matrix $I_2$ on their respective sides. The product upper-lower-upper of these gives the interchange, so the generated group contains all upper shears of both distinct planes, hence of the whole three-dimensional space. It likewise contains all lower shears. These supply the individual transvections at the basis vectors and a mixed transvection, giving all of $S$ by the argument of [MS-plane](MS-plane.md) §3. This proves (11).

## 3. The image at the preceding vertex

On a path from $a$ to a critical opposite $b$ put $c$ two steps from $b$ towards $a$. Then $W=W_a$ lies in the edge group at $c$ towards $a$. This follows as in (8) of MS-plane, taking the whole $Z_{0,\delta}$ for vertices at distance at most two from $a$. We prove
$$
                        \pi_c(W)\text{ is elementary abelian},
              \qquad [W:W\cap Q_c]\le q^3.                          \tag{12}
$$

The generators of this image are the images $A_\delta=\pi_c(Z_{0,\delta})$ of critical opposites. Distances less than $d$ and noncritical pairs of distance $d$ contribute the identity. The images are precisely the corresponding images from $U_\delta$ by (1) of MS-plane since the central summand at $\delta$ centralizes $U_c$. For $d>4$ the generating subgroups at any two such $\delta$ commute, since their distance is at most four and the cores centralize the respective $Z_0$. For $d=4$ the group $Q_a$ normalizes each $Z_{0,\delta}$ and $W\le Q_a$. Consequently all the $A_\delta$ normalize each other.

In fact mutual normalization forces commutation. Fix nontrivial $A=A_\delta$ and $B=A_\epsilon$. If $A$ is a root group, $B$ preserves its direction, hence fixes that direction pointwise by oddness of the scalar group. This gives commutation. If $A$ is a plane, $B$ preserves the common fixed plane $D$ of $A$ and acts on the matrices by congruence on that plane, as seen in the symplectic basis of MS-plane §2. This also follows by noting the action on $V_c/D$ is the inverse transpose of that on $D$.

* For a plane with one singular direction, $B$ preserves it. Its restriction to $D$ therefore has upper triangular unipotent matrices in the indicated coordinates. These fix every matrix $\left(\begin{smallmatrix}t&u\\u&0\end{smallmatrix}\right)$ by congruence in characteristic two.
* For a diagonal plane the group preserving its two singular directions has order with 2-part two. For the nonsingular plane the same bound holds for its congruence stabilizer. Indeed the products $S_1 S_2^{-1}$ of matrices in the plane with $S_2\ne0$ run through the quadratic field in MS-plane §2. A congruence stabilizer acts on that field by conjugation, with kernel in its odd multiplicative group. Thus in either case the image of $B$ on $D$ has order at most two. But $B$ consists of identity plus an $F$-linear space of matrices, by the plane proposition or the root description. If any acts nontrivially on $D$, the restrictions give at least $q>2$ different transformations. This proves commutation also in these cases.

Thus $\pi_c(W)$ is elementary abelian. To bound its order, more generally let an elementary abelian subgroup $A$ of $S$ fix a nonzero vector $e$, obtained by orbit counting. Write $V=Fe\oplus D_0\oplus Ff$ with $D_0$ the perpendicular plane to a hyperbolic pair $e,f$. The kernel of the vector stabilizer on $e^\perp/Fe$ consists of transformations
$$
 e\mapsto e,\quad x\mapsto x+\langle x,v\rangle e\quad (x\in D_0),
       \quad f\mapsto f+v+t e,\qquad (v,t)\in D_0\times F,
$$
by preservation of the pairing. This kernel has order $q^3$. Its quotient given by $v$ is the natural plane for the induced $\mathrm{SL}_2(F)$, as is seen by conjugating by a transformation fixing $e,f$ and noting that the kernel is abelian. The 2-group induced by $A$ on the plane has order at most $q$ by fixing a vector. If nontrivial, it fixes just a line, so $A$ intersects the kernel in order at most $q^2$ by commutativity. Both cases give (12).

## 4. Counting the factors

Assume $a,b$ is a plane pair. As $W\cap Q_c$ is contained in the edge group at $b$ and centralizes $R_{ab}\le U_a$, its displacements on $U_b$ lie in $R_{ab}$. Indeed the displacement plane at $b$ is its own perpendicular and $R_{ab}$ is its full preimage, including $C_b$. Thus
$$
                  [W/Z_{0,a}:C_{W/Z_{0,a}}(E)]\le q^3              \tag{13}
$$
by (12). In any $M_a$-chief series of $W/Z_{0,a}$ the product of the corresponding fixed indices is at most the index in (13). For a normal step, the projection of a fixed subgroup is contained in the fixed subgroup of the quotient and its kernel is fixed in the lower step. Each factor is elementary abelian, by choosing central involutions in a 2-group. By (11) at most one factor has nontrivial $M_a$-action, since $q^4>q^3$. On each irreducible factor triviality for $L_a$ implies triviality for $M_a=L_a Q_a$.

There must be such a factor. In fact
$$
                            [W,L_a]\not\le [W,Q_a] Z_{0,a}.           \tag{14}
$$
For a chosen edge at $a$ take $J$ generated by the automorphic copies of $Z_{0,a}$ inside its edge group $T$. Then $Z_{0,a}\le J\le W\le Q_a\le T$ and $W$ is the normal closure of $J$ in $M_a$. If (14) failed, $W=J[W,Q_a]$ by normal generation. Since $J$ is normal in $Q_a$, this would imply $W/J=[W/J,Q_a/J]$, hence $W=J$ by nilpotence. A nontrivial characteristic subgroup of $T$ would be normal in $M_a$, impossible. Now if every factor above $[W,Q_a] Z_{0,a}$ had trivial action then perfection would give the reverse of (14), by descending the series as in MS-plane §5. This proves both existence and uniqueness. Applying the same descent below that step gives
$$
                         [[W,Q_a],L_a]\le Z_{0,a}.                   \tag{15}
$$
Refining any proposed invariant chain gives the assertion in part 1 of the theorem.

## 5. The two commutator bounds

For the plane case take any $\delta$ at distance two from $a$, using the edge at $a$ towards $\delta$ for $J$ in §4. Then $J\le Q_\delta$ because all its generating vertex groups lie at distance at most two from $\delta$ along the same holomorph incidence. As $Q_a$ normalizes $J$, also $[J,Q_a]\le Q_\delta$. We have
$$
              [W,Q_a]=\langle[J,Q_a]^{M_a}\rangle
                      \le [J,Q_a] Z_{0,a}\le Q_\delta .
$$
The equality follows by commutator expansion and normality of $Q_a$, and the middle inclusion by (15) using $M_a=Q_aL_a$. Thus $[W,Q_a]$ centralizes every $Z_{0,\delta}$ including $Z_{0,a}$.

If only root images occur, fix such $\delta$ again. For any generating vertex $\epsilon$ of $W$ the group $[Z_{0,\epsilon},Q_a]$ lies in $Z_{0,\epsilon}$ since $Q_a$ fixes $\epsilon$. If $\epsilon,\delta$ are closer than $d$, or at distance $d$ but noncritical, this commutator therefore centralizes $Z_{0,\delta}$. The only case left is $d=4$ and a critical pair $\epsilon,\delta$. Then $Q_a$ acts at $\delta$ and normalizes the image of $Z_{0,\epsilon}$ there, a root group. As in §3 it centralizes this image because it is a 2-group. Hence $[Z_{0,\epsilon},Q_a]\le Q_\delta$. As $\delta$ was arbitrary this again gives $[W,Q_a]\le Z(W)$ by commutator expansion. This proof also covers the case of distance greater than four directly.

Finally $W'$ is central in $W$ and generated by commutators of involutions. It is elementary abelian, since those central commutators square to one. Every element of $Q_a$ changes each $w\in W$ by a central element of $W$, hence fixes every commutator in $W$. This gives $W'\le X_a$. The last displayed triple commutator in the statement follows immediately from the first inclusion of (10).

## 6. Two further consequences for plane pairs

At a fixed incidence $(a,T)$ let $\mathcal D$ consist of the images of all critical opposite groups starting along that edge. Write $U=U_a$. Assume a critical plane pair exists, and put $C=C_U(L)$. Then

$$
                          C_U(\mathcal D)=C_U(T).                    \tag{16}
$$

The action on $U$ of the images in $P$ is well defined since $Q$ centralizes $U$. For $Y=C_U(\mathcal D)$ put $J_Y=\langle Y^\theta:\theta\in{\rm Aut}(T)\rangle$ and $W_Y=\langle J_Y^{M_a}\rangle$. The opposite plane pair exists at every vertex and through every edge, and $Y/C$ contains a nonzero vector by the orbit count on the natural space and the lifting rule. Thus $U\le W_Y$ by irreducibility and $U=[U,L]$. Indeed the normal closure projects onto $U/C$ inside $U$ already using $Y$, and applying $L$ removes the fixed central part.

At any critical plane pair $a,b$ we have $W_Y\le Q_c$ with $c$ as in §3. Each transported generator at $\delta$ projects trivially at $c$, since either its distance is less than $d$, or the pair is noncritical, or the relevant critical action is one of those centralized in the definition of $Y_\delta$. In the last case the path goes through $a$ with the correct edge at $\delta$. By the perpendicular-space argument of §4, $[W_Y,U_b]\le U$. The conjugates of $U_b$ in $M_a$ generate a group containing $L_a$, so $[W_Y,L_a]\le U$.

For $w\in Y^\theta$ the subgroup $[w,Q_a]\le U^\theta$ is $L_a$-invariant as in §5 of MS-plane. Its order is strictly less than $|U|$. Indeed the image of $[U^\theta,Q_a]$ in $U^\theta/C^\theta$ lies in the kernel of a nonzero invariant functional, so $|[w,Q_a]|\le q^3 |C|$ by taking the functional over $F$. If its intersection with $U$ projects nontrivially to $U/C$, that intersection is all of $U$ by irreducibility and $[U,L]=U$, impossible since $q^3|C|<|U|$. Hence the intersection is contained in $C$. In particular $[w,Q_a]$ centralizes $L_a$ by perfection, since its displacements by $L_a$ lie in $C$.

Choose $b$ through the original edge at $a$. Then $w$ centralizes $U_b$. In fact its originating vertex $\delta$ through that same holomorph vertex is at distance at most $d$ from $b$, and in the critical case the action is among those defining $Y_\delta$. Thus the cocycle given by $[w,L_a]$ modulo $C$ factors through $S$ and vanishes on the image of $U_b$, exactly as in [MS-symplectic](MS-symplectic.md) §4. That proof gives $w\in U C_{Q_a}(L_a)$ and hence $J_Y\le Z(T)$ by minimality. This proves (16).

The other consequence is quadratic action. For every plane pair $a,b$ with $E=U_b$,
$$
                             [W_a,E,E]\le U_a.                       \tag{17}
$$
Indeed $E\le Q_c$ by $d>2$ and $\operatorname{dist}(b,c)=2$. Since $W_a\le M_c$, $[W_a,E]\le W_a\cap Q_c$ and the proof of (13) applies. Thus the unique noncentral factor of $W_a/Z_{0,a}$ is quadratic for every occurring plane group. The next calculation identifies it in two of the cases.

## 7. Identification when a diagonal or nonsingular plane occurs

First $M/Q=S$ under our hypotheses. Indeed $S$ has order $q^4(q^2-1)^2(q^2+1)$ by choosing the four successive vectors in a symplectic basis. Its odd Sylow groups are abelian. Those for primes dividing $q^2-1$ occur in the product of the two special linear groups on perpendicular hyperbolic planes. Those for primes dividing $q^2+1$ occur in the cyclic group of §1. The two odd orders are coprime. For clarity an abelian Sylow group in the quotient alone need not give an abelian preimage. For the first set of primes, both special linear groups lift isomorphically by MS-plane §1, and the lifts commute since their commutators are central and both are perfect. Thus any Sylow subgroup over the product is abelian at the indicated primes. Over a cyclic group a central extension is abelian. If the odd central kernel of $M/Q$ were nontrivial, a central element of prime order would transfer nontrivially to an abelian Sylow subgroup at that prime, by the index power formula. This contradicts perfection.

Let $B$ be the unique noncentral irreducible factor from §4. Suppose that at least one critical plane is diagonal or nonsingular. We prove that $B$ is the natural binary module, meaning the additive group of the natural $F$-space with the specified action of $S$.

For a nonzero vector $v$ write $X_v$ for all transvections at $Fv$ with the identity, and $D_v=[B,X_v]$. These groups are nonzero because transvections generate $S$. We first claim
$$
               X_u\text{ centralizes }D_v
                         \quad\text{if }\langle u,v\rangle=0,\ u\ne0.      \tag{18}
$$
For a diagonal plane (17) gives this directly, since all independent perpendicular pairs are conjugate as ordered pairs after extending to symplectic bases, and the assertion for one direction also follows from (17).

For a nonsingular plane let $R$ be all upper symmetric shears on its fixed plane. By §2 there are two distinct conjugates of the occurring plane in $R$ sharing the invertible shear $I_2$. Their sum is $R$, so this shear centralizes $[B,R]$ by (17). Here the commutator with $R$ is the sum of those with the two constituent groups, since $R$ is abelian. The same holds for every invertible nonalternating symmetric matrix by change of basis as in §2. Such matrices span all of $R$ even additively. The diagonal invertibles additively generate all diagonal matrices since $q>2$. For a given off-diagonal entry $u$ one can choose both diagonal entries nonzero with product different from $u^2$, again since $q>2$. This supplies every remaining entry by addition. Therefore $R$ centralizes $[B,R]$. Taking conjugates and using that perpendicular vectors lie in some isotropic plane proves (18).

The groups $X_u$ with $u\perp v$ generate the stabilizer of the vector $v$ in $S$. Indeed in the decomposition of §3 with $e=v$ we obtain the entire special linear group of the perpendicular plane $D_0$ from its transvections. The kernel in §3 is obtained by $t_{e+x}t_x$ with $x\in D_0$, which supplies each parameter $x$ modulo the central group $X_e$, and by $X_e$ itself. Thus $D_v$ is fixed pointwise by the vector stabilizer. If $v,w$ are nonorthogonal, the two vector stabilizers generate $S$. Every direction not already perpendicular to one of them has a vector $a v+b w+z$ with $ab\ne0$ and $z\perp v,w$. It is the sum of $a v+z$ and $b w$, nonorthogonal vectors with both transvection groups available. Conjugating such groups supplies the transvections at the sum. Thus $D_v\cap D_w=0$ by irreducibility.

Fix $0\ne d_v\in D_v$ for a single $v\ne0$, and transport this choice by $S$ to all nonzero vectors, well defined by the stabilizer conclusion. Set $d_0=0$. For nonorthogonal $v,w$, transvections at $w$ and $v$ respectively give $d_{v+w}-d_v\in D_w$ and $d_{v+w}-d_w\in D_v$. The zero intersection proves $d_{v+w}=d_v+d_w$. For orthogonal $v,w$ with $v,w,v+w$ nonzero choose a vector $z$ nonorthogonal to all three. Such a vector exists by avoiding three hyperplanes since $q\ge4$. Comparing $d_{(v+w)+z}$ with $d_{v+(w+z)}$ gives additivity for this case too. It is automatic when any of $v,w,v+w$ is zero. Thus $v\mapsto d_v$ is a nonzero additive equivariant map. The natural module is binary irreducible by transitivity on nonzero vectors, and $B$ is irreducible, so this map is the required isomorphism.

## 8. The remaining irreducible module

Assume now the only critical planes are of the one-singular-direction type. If $D$ is an isotropic plane, let $Y_D$ denote its alternating shears. Thus in a symplectic basis with $D$ first, the matrices of the shears have both diagonal entries zero. This is independent of the chosen basis, since alternating forms are preserved by congruence. For every point $p\le D$ the group $X_p Y_D$ is a conjugate of the occurring plane, where $X_p=X_v$ for any nonzero $v\in p$. All such incident pairs are conjugate by extension to symplectic bases. Equation (17) therefore gives
$$
                  [B,X_pY_D,X_pY_D]=0 \qquad (p\le D).             \tag{19}
$$
We show that either (18) holds or its counterpart holds with points and planes interchanged.

### Interchanging points and planes

Take
$$
 V^*=\ker\big(\bigwedge\nolimits^2 V\longrightarrow F,\ 
                       v\wedge w\longmapsto\langle v,w\rangle\big)
                /\langle e_1\wedge f_1+e_2\wedge f_2\rangle_F .
$$
In this paragraph the star denotes this new four-space, and the binary dual of a module will be written with a superscript $\vee$. The determinant-one symplectic action respects the wedge pairing into $\bigwedge^4 V=F$ and the map in the display. Its radical on the kernel is exactly the indicated line by evaluation on basis wedges. The quotient has symplectic pairs $e_1\wedge e_2,f_1\wedge f_2$ and $e_1\wedge f_2,f_1\wedge e_2$. A plane $D$ of $V$ gives a point $p_D$ of $V^*$ by wedging its basis. A point $p$ gives the plane $D_p^*$ of classes of wedges $v\wedge u$, $v\in p$ and $u\in p^\perp$. In particular $p\le D$ gives $p_D\le D_p^*$.

For $D=\langle e_1,e_2\rangle_F$ its alternating shear of parameter $u$ acts on $V^*$ by adding $u^2 e_1\wedge e_2$ to $f_1\wedge f_2$, fixing the other basis vectors. The two terms linear in $u$ sum to a multiple of the removed line. For $p=Fe_1$ the transvection adding $t e_1$ to $f_1$ adds $t e_1\wedge e_2$ to $f_1\wedge e_2$ and $t e_1\wedge f_2$ to $f_1\wedge f_2$. Thus under the new action $Y_D$ and $X_p$ give respectively the full transvection group at $p_D$ and the full alternating shear group at $D_p^*$. By conjugation this holds for all such flags. The homomorphism to $\mathrm{Sp}(V^*)$ is injective by simplicity of $S$, and onto by the order. The point and plane correspondences are onto by transitivity. They are bijective since the number of points equals the number of planes in either geometry, by counting incident pairs. A point or a plane has $q+1$ incident objects of the other kind, the former count by taking the two-dimensional quotient of the perpendicular hyperplane. Thus incidence is also reflected.

### A pairing test

Suppose some independent perpendicular points $p,r$ give
$$
                              [B,X_p,X_r]\ne0.
$$
Take a nonzero $v$ in this space. It is in both $[B,X_p]$ and $[B,X_r]$ since the operators commute. By (19) it is fixed by every $Y_D$ through $p$ or $r$. In a basis with $p=Fe_1$, $r=Fe_2$, the alternating shears on $\langle e_1,f_2\rangle_F$ and $\langle e_2,f_1\rangle_F$ induce both elementary shear groups on $D_0=\langle e_1,e_2\rangle_F$. They generate the full special linear action there. Since they fix $v$, we have
$$
                         v\in[B,X_s]\quad\text{for every point }s\le D_0.
                                                                    \tag{20}
$$

If the same nonvanishing occurs for two independent perpendicular points in $V^*$ acting on $B$, it occurs on $B^\vee$ also. Indeed the two displacement operators are commuting differences of involutions, and a nonzero product has nonzero transpose. Equation (19) likewise holds on the dual for the interchanged geometry. Applying (20) there gives $0\ne h\in B^\vee$ and a point $p_0$ of $V$ such that
$$
                        h\in[B^\vee,Y_D]\quad\text{for every }D\ge p_0.
$$
Consequently $h$ is fixed by $X_s$ for every $s\le p_0^\perp$, by taking $D$ through $p_0,s$ and applying (19). Every translate of $D_0$ meets $p_0^\perp$ in at least one point. Equation (20) then shows that $h$ vanishes on every translate of $v$, contradicting irreducibility.

We have proved (18) in at least one of the two geometries, using (19) for repeated points. The proof of §7 following (18) identifies $B$ with the additive natural module in that geometry. This completes the identification for **all** critical plane cases. Only the latter geometry, when it occurs, uses the exterior action. In that case the original natural module and $B$ are inequivalent, since a transvection on one has displacement of $F$-dimension two on the other.

## 9. Interface and checks

Source comparison at [AxiomMath/CFSG, pinned MS93](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/MS93).

| Source | Git blob | Use |
| --- | --- | --- |
| Amalgam.lean | 4dbc07482839c4fd41eeba9143f5c8c7a45d80c3 | $V_v$ takes all $Z_v$ through distance two. At adjacent holomorph vertices those groups are already in $Z_{0,a}$. |
| S5Stmt.lean | 22d24ce025c79ee2e9ccd3b720e8f1ec143e02b2 | S52 and OneNoncentral, with the first clause conditional on opposite image of order at least $q^2$ |
| S5A52Main.lean | eb7292c96522a0cf01a43de299870920e23692bf | comparison of root-image and plane-image branches of the commutator argument |
| S5BStmt.lean | 69ae18b89597a6ca301f199cc1a17480b501fd75 | S511 and S512b4 remain separate targets |

The preceding proof uses [MS-plane](MS-plane.md) SHA-256 0B9A655626C8601363B4BF5B70F776D1D19246225F7C37A78E2459CB1E17A913, whose §6 records the earlier calculations. No classification of modules or theorem on primitive divisors is cited.

Adverse tests addressed here include the following.

* A normalizer of a nonsingular or diagonal matrix plane can have an involution on its fixed plane. The full $F$-linear parameter space for the other generator rules out that image even at $q=4$, where $q>2$ is essential.
* Two conjugates of the group of one singular direction need not generate the whole group if the flags are not chosen carefully. The particular conjugates in MS-plane yield both first-coordinate long roots and then both second-coordinate long roots. Orthogonal congruence is used only for the other two types.
* Equation (13) bounds an index on the whole possibly nonabelian quotient. The fixed groups may fail to project onto fixed groups. Only the direction proved by intersection and projection is used.
* The dimension bound uses the primitive prime for exponent $4k$, where the exceptional exponent six cannot arise. The elementary valuation argument includes $k=2$ with $n=8$.
* In §8 the pairing is with the **dual** module. Nonvanishing for a product transfers by transposition and does not require an assumed self-duality. The point and plane switch uses squares on the alternating parameter, a bijection over the finite field.

All extra constructions use finite sums, field extensions up to degree four over $F$, basis choices in dimension at most $\log_2 |M|$ for the binary sections, and finite subgroup and element tables. The divisor product has at most $4k$ factors with numerators and denominators bounded by $2^{4k}$. Its finite-rational bounds and valuation sums are suitable for the same arithmetic induction as in MS-plane. There is no computational input. The explicit identification in §§7–8 feeds [the distance-four argument](MS-four.md). The case $k=1$ has not been included.
