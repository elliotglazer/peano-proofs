# Characteristic hyperplanes after the plane exclusion

Assume PUHyp, PUMin, $d>2$ and IsSp4Full with $q=2^k\ge4$. Keep $M,L,Q,T,S=M/Q=\mathrm{Sp}_4(q)$, $P=T/Q$, $Z_0,U,C=C_U(L),V=U/C$ as in [MS-cost](MS-cost.md). By [the plane exclusion](MS-no-plane.md) all critical opposite images are full transvection groups. This note studies this remaining case.

For a chosen incidence $(a,T)$ let $D$ be the $F$-span in $V$ of all root directions of critical images through the indicated edge. Any two of the directions are perpendicular, since nonorthogonal directions would give the special linear group of a hyperbolic plane in $P$. Hence $D$ is an isotropic line or plane. Put
$$
       Y=\text{preimage of }D^\perp\text{ in }U,\quad
       J_Y=\langle Y^\theta:\theta\in\operatorname{Aut}(T)\rangle,\quad
       H=\langle J_Y^M\rangle .
$$
The group $Y$ is $T$-invariant since $T$ permutes the critical opposites through the edge. It is exactly the subgroup of $U$ centralized by all those opposites, by the lifting rule.

**Proposition.** One of the following holds.

1. $Y=C_U(T)$, $D$ is a plane, and $P$ lies in the upper symmetric shears with fixed plane $D$. It contains the product of two full root groups at independent points of $D$, strictly.
2. $|C|=q$. The group $H/U$ has exactly one noncentral factor for $L$, the additive natural $V$. For every critical pair $a,b$, writing $R=[U_a,U_b]$, $B_b=C_{U_b}(U_a)$, one has
$$
 C_a\cap C_b=1,\qquad R=C_a C_b,\qquad [H_a,B_b]=C_a.                \tag{25}
$$
Moreover the group induced by $H_a$ on $V_b$ is the full plane of symmetric shears with one singular direction, the critical root direction there. This is an action by the enlarged subgroup $H_a$, whereas the excluded critical actions in MS-no-plane were those by $U_a$.

The proposition restricts the remaining possibilities. It is not itself a contradiction.

## 1. A group fixing the full ball

At $a$, $H_a\le W_a\le Q_a$ and $U_a\le H_a$ since $Y$ projects nontrivially on $V$ and $U=[U,L]$. The group $H_a$ centralizes $W_a$. To check this take a generator transported from $Y_\delta$ at distance two and a generating $Z_{0,\epsilon}$ of $W_a$. If the distance between the two generating vertices is less than $d$ or equal but noncritical, they commute. The only other possibility is $d=4$ and a critical pair through $a$. Then $Y_\delta$ by definition centralizes $U_\epsilon$, and the central part of $Z_{0,\epsilon}$ centralizes $U_\delta$. Thus $H_a$ is elementary abelian.

It fixes the radius-$d$ ball. At every $M$-vertex $c$ at distance at most $d-2$ from $a$, each generating $Y_\delta$ belongs to $Q_c$. It suffices again to check $\delta,c$ critical of distance $d$. The path then runs through the incidence defining $Y_\delta$, and centralization of $U_c$ gives membership in $Q_c$ by the kernel calculation, after the usual induction on the earlier vertices. In particular $H_a$ lies in the edge group at every opposite $b$.

At a critical pair $a,b$ let $E=U_b$. The opposite action of $H_a$ on $V_b$ is quadratic, since $[H_a,E]\le H_a\cap E$ and $H_a$ is abelian. Its displacements span an isotropic $F$-space containing the root line. At either end $R$ is the full preimage of the respective root line, so
$$
                \left|[H_a/U_a,E]\right|\le q .                      \tag{26}
$$
Indeed $[H_a,E]$ lies in the full preimage of a space of dimension at most two in $V_b$ and $[H_a,E]\cap U_a$ contains $R$. The bound concerns the span of displacements here, whereas (13) in MS-cost concerned the fixed index.

## 2. At most one additional factor

For any nontrivial irreducible binary $M_a$-module $B$, the span $[B,X_v]$ for a root group $X_v$ has binary dimension at least $k$. Indeed two opposite root groups on a hyperbolic plane generate $\mathrm{SL}_2(F)$. The displacement span of this group is the sum of those of the two root groups, by expanding displacements of products. Its action on that span is faithful. For if it were trivial, then each displacement there would be fixed and perfection would force the whole action to be trivial. The group is perfect by the same transvection argument as for $S$, and a nonidentity element of its kernel would otherwise be excluded by simplicity or the following elementary calculation. The translation and opposite translation actions of order $q$ generate the group, and a kernel on the displacement span acts by adding vectors in that fixed span to representatives of the trivial quotient. Such a kernel is a normal 2-group in the original faithful action and hence trivial by the natural two-space action of $\mathrm{SL}_2(F)$. The original $S$-action is faithful by simplicity. In particular the cyclic torus of order $q+1$ acts faithfully on the span.

For this order a binary matrix needs dimension at least $2k$. To see it, choose one eigenvalue of each nontrivial Frobenius orbit and write $m_i$ for its order. Each $m_i\mid 2^k+1$ is odd and $2^k$ acts as inversion on the corresponding roots. Its period is $2d_i$, where $d_i\mid k$ and $k/d_i$ is odd. If no $d_i=k$, the total dimension with $\sum 2d_i<2k$ would be insufficient as follows. Each $2^{d_i}+1$ is divisible by $2^{2^{v_2(k)}}+1\ge3$ since each $d_i$ has the same 2-part as $k$. Consequently
$$
 \operatorname{lcm}_i(m_i)\ \le\
          \frac{\prod_i(2^{d_i}+1)}{3^{m-1}}\ \le\
             2^{\sum d_i}\frac{(3/2)^m}{3^{m-1}}
$$
for $m$ nontrivial orbits. For $m\ge2$ this is at most $2^{\sum d_i}$, and the one-orbit case is immediate. Thus $\sum d_i\ge k$. This argument includes $k=3$.

If $[B,X_v]$ has dimension exactly $k$, the special linear group on a perpendicular hyperbolic plane centralizes $[B,X_v]$. Indeed it commutes with the first root group, and a nontrivial action would again require dimension at least $2k$ by the torus argument, using simplicity of $\mathrm{SL}_2(F)$ for $q\ge4$. For any independent perpendicular $v,w$ we may choose the two planes containing them this way. Thus all $X_w$ centralize $[B,X_v]$ for independent perpendicular vectors. They also generate a group containing $X_v$. In fact in $v^\perp$ the transvections of directions $w+t v$, $t\in F$, give commuting shears with matrices spanned over $F$ by $(w+t v)(w+t v)^t$ in the basis $v,w$. Choosing three distinct $t$ and using the Vandermonde determinant gives all symmetric matrices of that plane. Thus (18) of MS-cost holds and its proof identifies $B$ with the natural module.

The dimension of the displacement span in (26) bounds the sum of the corresponding dimensions on a series of invariant factors. Indeed the span projects onto that of the quotient, and its intersection with a submodule contains the span on that submodule. Hence there is at most one noncentral factor for $H/U$, and when present it is the natural $V$.

## 3. The case with no extra factor

If $H/U$ has no such factor, $[H,L]\le U$ by perfection. For each $w\in Y^\theta$ the subgroup $[w,Q]\le U^\theta$ is $L$-invariant by this commutator bound and $U\le Z(Q)$. Its order is strictly less than $|U|$ since the 2-group $Q$ fixes a nonzero functional on the transported natural quotient. Thus $[w,Q]\cap U\le C$ by irreducibility and $[U,L]=U$. It follows that $[w,Q]$ centralizes $L$, since all its displacements by $L$ lie in $C$.

For a critical opposite $b$ through the marked edge, every such $w$ centralizes $U_b$. Indeed the originating vertex $\delta$ through the same holomorph vertex as $a$ has distance at most $d$ from $b$ and in the critical case the relevant direction was included in the choice of $Y_\delta$. Therefore the cocycle proof of MS-symplectic §4 applies, using only a full root group to exclude a noninner cocycle. It gives $w\in U C_Q(L)$, hence $J_Y\le Z(T)$ by minimality. The lifting rule gives $Y=C_U(T)$.

If $D$ is a line, $P$ fixes its perpendicular hyperplane pointwise. Thus it is exactly one full root group, excluded by §3 of MS-plane. If $D$ is a plane, its pointwise stabilizer on the symplectic space consists of the upper symmetric shears. There are at least two distinct critical root directions, so $P$ contains a full diagonal plane. Equality is again excluded by §3 of MS-plane. This gives the first outcome.

## 4. The additional natural factor

Suppose now $H/U$ has the extra natural factor. It occurs in
$$
                             A=H/[H,Q]U.
$$
Indeed otherwise $[H,L]\le[H,Q]U$. Then $H=J_Y U[H,Q]$ by normal generation, and $J_Y U$ is normalized by $Q$ since $J_Y$ is characteristic in $T$. Nilpotence of $Q$ gives $H=J_Y U$. But $J_Y$ centralizes the opposite $E$ through the marked edge, contradicting nontrivial action on the natural factor. By the same cocycle argument as in (20)–(21) of MS-no-plane there is a surjective equivariant linear map
$$
       \lambda:H\longrightarrow V,\qquad [H,Q]U\le\ker\lambda .
$$
Indeed the generating $J_Y$ is fixed by the entire opposite root group on $A$ and that group preserves no compatible quadratic form. No splitting of the kernel in $H$ is used.

Take a critical pair $a,b$ and write $p_a,p_b$ for the opposite root directions in the respective natural spaces. Equation (26) is now an equality by projection to $V_a$. In fact
$$
           \lambda_a([H_a,E])=p_a,\qquad
                   [H_a,E]\cap\ker\lambda_a=R.
$$
The second equality uses the order bound $|[H_a,E]|\le q|R|$ established before (26). In particular $[H_a,B_b]\le R$ since $B_b=E\cap Q_a$.

Use a basis with $p_b=Fe_1$ and the displacement plane of $H_a$ on $V_b$ equal to $\langle e_1,e_2\rangle_F$. This is a plane by equality in (26). The relation $[H_a,B_b]\le R$ and the lifting rule say that all matrices of the shears are of the form
$$
                          \begin{pmatrix}t&u\\u&0\end{pmatrix}.     \tag{27}
$$
The induced group contains all $t$ with $u=0$ by the critical root. Moreover for each $x\in H_a$,
$$
 u(x)=0\quad\Longleftrightarrow\quad [x,E]\le R
           \quad\Longleftrightarrow\quad\lambda_a(x)\in p_a^\perp.
$$
The second equivalence is the kernel calculation above. Hence $u$ has $q$ values and (27) is the full indicated plane.

For any $x$ with $u(x)\ne0$, as $y$ runs over $B_b$, the individual commutators $[x,y]$ run through a **fixed subgroup** $R_b^0$ of $R$ projecting bijectively onto $p_b$. To check it, use $B_b$ as the preimage of $p_b^\perp$. The displacements range over $p_b$ by (27). For a prescribed displacement $v$ the symplectic product of the input and $v$ is zero. Thus every binary functional on $U_b$ has the same value on the commutator regardless of $x,y$ producing it. This is exactly (5) of MS-plane for a functional nonzero on $C_b$ and is immediate by projection for the other functionals. For a fixed $x$ the commutator map is additive on $E$ and proves the subgroup assertion.

We claim
$$
                                 R_b^0\le C_a.                       \tag{28}
$$
Choose $x\in Y^\theta$ with $\lambda_a(x)\ne0$ for some automorphism of the edge group at $a$. Such a generator exists since the normal closure of these subgroups is $H_a$. Now $[x,Q_a]$ lies in $Y^\theta$ and has order strictly less than $q^4$. Indeed $Y^\theta/C^\theta$ has dimension at most three over its transported field and admits a nonzero $Q_a$-fixed linear functional, so
$$
                  |[x,Q_a]|\le q^2 |C|\le q^3.
$$
Here $|C|\le q$ follows directly from the cocycle calculation in MS-symplectic §1. The map from binary functionals on $C$ into cocycles modulo coboundaries obtained by extending a functional to $U$ is well defined, linear and injective since $[U,L]=U$. That quotient has dimension at most $k$ because the scalar $\kappa$ in that proof is additive with kernel the coboundaries.

Apply the preceding commutator assertion to all $M_a$-conjugates of the opposite $b$. For each conjugate whose direction at $a$ is nonorthogonal to $\lambda_a(x)$, all elements of the corresponding conjugate of $R_b^0$ belong to $[x,Q_a]$, since $B_b\le Q_a$. If the projection of $R_b^0$ onto $p_a$ were nonzero, we could send a fixed such nonzero vector to **every** vector nonorthogonal to $\lambda_a(x)$ by transitivity on $V_a^\#$. Thus $[x,Q_a]\cap U_a$ would project onto all of $V_a$ since the vectors outside a hyperplane additively span. This contradicts the order bound. This proves (28).

Now $|R_b^0|=q$ and $|C|\le q$ show $R_b^0=C_a$. By the bijective projection at $b$ this group is disjoint from $C_b$. The order of $R$ gives $R=C_a C_b$, and $[H_a,B_b]=C_a$ was just proved. This gives the second outcome.

## 5. A second displacement bound excludes the additional factor

We keep outcome 2 for a contradiction. A useful consequence of the proof of (28) is
$$
           \lambda_a(x)\ne0\quad\Longrightarrow\quad
                             C_a\le [x,Q_a]\qquad(x\in H_a).         \tag{29}
$$
Indeed choose a conjugate of the opposite whose direction is nonorthogonal to $\lambda_a(x)$. The commutators with the corresponding conjugate of $B_b$ fill $C_a$ by (25) and (27), and $C_a$ is $M_a$-invariant.

The following stronger order bound is decisive.
$$
           \lambda_b(y)\ne0\quad\Longrightarrow\quad
                           |[y,Q_b]|\ge q^2\qquad(y\in H_b).         \tag{30}
$$
Conjugate $y$ by an element of $M_b$ so that $\lambda_b(y)$ is nonorthogonal to $p_b$, using transitivity on nonzero vectors. This preserves the order in question. Its shear on $V_a$ has nonzero mixed parameter by (27) with the ends interchanged. On the other hand,
$$
                         \lambda_a(H_a\cap Q_b)=p_a^\perp .
$$
Indeed these elements have zero mixed parameter. Conversely, if $\lambda_a(x)\in p_a^\perp$, then $x$ acts on $V_b$ by a shear with mixed parameter zero, hence by an element of the root group induced by $U_a$. Multiplying by a member of $U_a$ kills its action without changing $\lambda_a(x)$, and the kernel in the edge group at $b$ is $Q_b$.

It follows that $[H_a\cap Q_b,y]$ projects under $\lambda_a$ onto the full line $p_a$, since the nonzero mixed shear of $y$ maps the root hyperplane onto this line by displacement. These commutators belong to $H_a$, as $y$ acts at $a$. By (29), $[y,Q_b]$ contains $C_b$ of order $q$, and $C_b\le U_a$ by (25). Thus $[y,Q_b]\cap H_a$ already contains a subgroup of order $q$ in the kernel of $\lambda_a$ and maps onto a group of order at least $q$. This proves (30).

We apply this to the $T$-invariant space defining $Y$ at any incidence. If $D$ is a plane, $T$ induces on $D$ a 2-group fixing a nonzero vector. Hence every $y\in Y$ satisfies $|[y,T]|\le q$. To check the bound on lifts, all displacements on $D$ are in a fixed line. Its full preimage is fixed pointwise by $T$ by the lifting rule. Thus $t\mapsto [y,t]$ is a homomorphism, and any value projecting to zero is trivial by the same rule. The bound carries to every automorphic copy of $Y$ in the original $T$, contradicting (30) since these generators cannot all be in $\ker\lambda$.

Now $D=p$ is a line. The group $P$ fixes it pointwise and preserves $p^\perp$. Let $Y_0$ be the preimage in $Y$ of the fixed space on $p^\perp/p$. The latter has dimension at least one by the orbit count, so $Y_0$ projects onto a space of dimension at least two in $V$. Again $|[y,T]|\le q$ for $y\in Y_0$, since its displacements lie over the fixed line $p$. By (30) the characteristic closure of $Y_0$ and its $M$-normal closure $H_0$ are in $\ker\lambda$. Hence $[H_0,L]\le U$ by the uniqueness of the noncentral factor in $H/U$ and perfection. More explicitly $H_0$ contains $U$ as in §1, and all factors of $\ker\lambda/U$ have trivial action. The proof in §3 applies to the characteristic closure of $Y_0$ since $Y_0\le Y$, and gives $Y_0\le Z(T)$.

The image of $Y_0$ is therefore fixed by $P$. It has dimension exactly two since $P$ contains the full group (27) at some critical pair through this incidence. Call this plane $D_0$ and take the coordinates in (27). Then $P$ lies in the upper symmetric shears at $D_0$, and contains the whole plane (27). If $|P|<q^3$, every $y\in Y$ has $|[y,T]|\le |P|/q<q^2$, since the whole root at $p$ fixes $Y$ pointwise and the displacements are in the fixed preimage of $D_0$. This contradicts (30) as before.

It remains here to suppose $P$ is the full group of order $q^3$. The normalizer of $P$ induces the full general linear group on $D_0$, and lifts to $N_M(T)$. While these lifts can move the specified incident edge, they induce automorphisms of $T$. Thus $J_Y$ contains **all** of $U$ by taking the span of the transported hyperplanes, and hence every $U^\theta$ for $\theta\in\operatorname{Aut}(T)$. Pick $\theta$ with nontrivial $\lambda$ on $\widetilde U=U^\theta$ and let $\widetilde C=C^\theta$. Such a $\theta$ exists because the translates of $Y$ cannot all be killed.

Fix $0\ne z\in C$. By (29), for every $x\in\widetilde U$ with $\lambda(x)\ne0$ we have $z\in[x,Q]\le[x,T]$. The map $t\mapsto[x,t]$ is a homomorphism since all displacements are fixed by $T$. Thus $z$ is an individual commutator for each such $x$, with nonzero projection $v$ in $\widetilde U/\widetilde C$ by the lifting rule. Work now in the transported coordinates and let $\overline x$ be the projected input. The binary-functional calculation (5) of MS-plane, applied to each of these shears, recovers
$$
                       \langle\overline x,v\rangle
$$
uniquely from $z$. Indeed for each binary functional on $\widetilde C$ choose a linear extension to $\widetilde U$. The resulting map of functionals to the cocycle parameter $\kappa$ is bijective by the injectivity proved in §4 and $|\widetilde C|=q$. The value of the extension on $z$ is the trace of $\kappa\sqrt{P_\kappa(v)+\langle\overline x,v\rangle}$ for a fixed refinement $P_\kappa$ when $\kappa\ne0$. Taking differences for two inputs and varying $\kappa$ gives equality of the pairings by nondegeneracy of the trace. This formula is independent of the chosen shear giving the displacement.

But the complement of the kernel of $\lambda$ on $\widetilde U$ contains at least $|\widetilde U|/2$ vectors, whereas a specified pairing with $v\ne0$ permits just $|\widetilde U|/q$ vectors. This contradiction excludes the full shear group in outcome 2 and completes that outcome's elimination.

## 6. Audit

The remaining possibility in the proposition is now exactly outcome 1. This reduction assumes the entry conditions of [MS-no-plane](MS-no-plane.md), SHA-256 11E84DFD95101C9B45F53D7A5764022B7272EFB2929DF8DB69FFF529F5FC8FA2. It concerns [S512 in the pinned SkItems file](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/MS93/SkItems.lean) and makes no use of S511. It does not settle $k=1$. The rank-one simplicity used here can also be verified directly. In the two-transitive projective action of $\mathrm{SL}_2(q)$ for even $q$, a nontrivial normal subgroup is transitive since the action is faithful and primitive. Its product with a point stabilizer is therefore the whole group. The point stabilizer is solvable, and perfection forces the quotient to be trivial.

* In (26) it is the displacement span, rather than an index of a fixed subgroup, which is bounded. The induction on sections uses the displacement-span inequality. The bound in (30) applies to the subgroup generated by individual commutators, with the kernel term supplied separately by (29).
* For the direction count it is essential that all roots are taken through a designated edge. A normalizer of the edge group can move that edge. In the final full-shear case of §5 the normalizer acts through automorphisms of $T$, which is sufficient to generate all transported copies inside $J_Y$.
* The trace argument uses $|C|=q$, proved before it is used. Without bijectivity of the map to $\kappa$ a value of $z$ could determine only some binary traces of the pairing.
* The bounds on root displacements are strict already for $q=4$ because $1/2>1/q$. The computations use only finite traces, line and plane searches and the automorphism and path bounds in MS-no-plane. No numerical certificate is assumed.
