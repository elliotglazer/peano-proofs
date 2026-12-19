# Plane actions in the full symplectic alternative

Here we begin the separate [S512 problem](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/MS93/SkItems.lean). Take PUHyp and PUMin, $d>2$, and a full symplectic witness on $V=U/C$, $C=C_U(L)$, with $q=|F|=2^k\ge4$. Keep $X=\Omega_1 Z(Q)$ and the notation of [Theorem S](MS-symplectic.md). This note proves a restriction on critical pairs, excludes a plane action when $|T/Q|=q^2$, and treats one configuration for larger acting groups. It is independent of the field exclusion and **does not yet give S512**.

The image of $L$ equals $S=\mathrm{Sp}_4(q)$ since the quotient by that image is a 2-group and $S$ is perfect. Indeed transvections generate, are all conjugate, and the transvections of a given direction multiply by addition of the field parameters. With $q>2$ this kills their common image in the abelianization. Thus Theorem S §§1–2 applies. The kernel of the action in $T$ is $Q$, $M=LQ$ and $M/Q$ is a perfect central extension of $S$ by a group of odd order. These facts follow from the kernel argument of [Modules](../../B6/Modules.md) §1. Write $\pi:M\to S$ for the action and $P=\pi(T)$.

## 1. A central subgroup and a useful consequence of the translate lemma

At a critical pair $a,b$ let $R=[U_a,U_b]$. The image of $U_b$ at $a$ has order $q^r$ with $r\in\{1,2\}$, and $R$ is the full preimage of an isotropic space of dimension $r$ in **both** natural quotients. We call $r=2$ a plane action. Write $B_i=C_{U_i}(U_j)$ at either endpoint. It is the full preimage of the perpendicular of the displacement space, so $B_i=R$ in a plane action. All these assertions are in Theorem S §2.

We have
$$
        [X,L]\le U,\qquad Z_0=U C_X(L),\qquad \Omega_1 Z(T)\le Z_0.       \tag{1}
$$
Indeed $X_a$ fixes the radius-$d$ ball by rank-zero propagation. At the other end it centralizes $B_b\le Q_a$. Thus its symplectic displacements on $V_b$ are contained in the image of $R$, and $[X_a,U_b]\le R\le U_a$ because $C_b\le R$. Normal generation gives the first assertion. For $z\in\Omega_1 Z(T)$ the displacements by $L$ define a cocycle in $U/C$, factoring through $S$ by the central-kernel argument of Theorem S §1. It vanishes on the image of a critical opposite contained in $T$ since $Q$ centralizes $z$. By Theorem S §2 that image preserves no quadratic form refining the pairing, so the cocycle is a coboundary. Thus $z$ differs from a member of $U$ by an element centralizing $L$ modulo $C$. Perfection gives actual centralization since $C$ is fixed. This shows the inclusion needed in (1). The converse follows from $U\le Z_0$ and $C_X(L)\le\Omega_1 Z(T)$ as $M=LQ$.

The same cocycle proof works for any $z\in X$ centralizing a full root group of transvections in $M/Q$, interpreted on $X$ by the given action. Indeed (3) of Theorem S excludes preserving a compatible quadratic form already for that subgroup.

Put $K=\Omega_1 Z(T)$. We will use the following consequence of [FieldTranslate](../../B6/FieldTranslate.md) §§1–5. Let $T\le H\le M$ be Sylow in $H$ at 2, with $D=O_2(H)$, $H/D$ a binary $\mathrm{SL}_2$ of field order $s>2$, and $T/D$ its translations. Let $Y\le\Omega_1 Z(D)$ be normal in $H$ with $Y/C_Y(H)$ the natural module. Suppose $K=C_Y(T)$ is exactly the preimage of the translation-fixed line, and every nonidentity translation has this same fixed subgroup on $Y$. Suppose some elementary abelian subgroup of maximum order in $T$ projects nontrivially. Then every such moving subgroup projects fully, since replacing $A$ by $(A\cap D)Y$ costs $[A:A\cap D]$ and gains $[Y:C_Y(A)]=s$. Here $A$ contains $C_Y(A)$ by maximality. If every automorphic copy of $Y$ is inside $D$, then
$$
                 H\text{ normalizes }\mathcal J(Y)
                       =\langle Y^\theta:\theta\in{\rm Aut}(T)\rangle .    \tag{2}
$$
This is the intermediate assertion at the start of §5 of that proof. Its proof through (34) requires the all-translates assumption, but the condition excluding a nonidentity characteristic subgroup normal in $H$ is used only **after** this intermediate assertion. We cannot impose that condition separately on arbitrary subgroups $H$ here.

Every $\mathrm{SL}_2(s)$ in $S$ for binary $s>2$ lifts isomorphically to $M/Q$. To check this, take the perfect residual of its inverse image. It still maps onto the subgroup, by perfection of the latter, and has central odd kernel. Odd Sylow groups of $\mathrm{SL}_2(s)$ are cyclic since the two tori have orders $s-1,s+1$ and account for all the odd prime powers. They are realized by diagonal and quadratic norm-one multiplications. Thus Sylow groups at odd primes in the residual are abelian. Transfer to such a Sylow group would take any central element of prime order there to its power by the index, nontrivially, contrary to perfection. This proves the lift. A 2-subgroup of $S$ has a unique isomorphic Sylow lift in its preimage in $M/Q$, since that preimage is the product of its central odd kernel and any Sylow lift. In particular $N_M(T)$ maps onto $N_S(P)$. We use these lift statements to form the actual subgroups $H$ in (2).

## 2. A binary symplectic pencil forced by the two actions

Suppose there is a critical plane action. At $a$ choose a symplectic basis with the displacement plane first. Write $A=U_a$, $E=U_b$ and $D_a=R/C_a$. Then the opposite action on $V_a$ is given by a binary additive family of $q^2$ symmetric matrices
$$
       (u,x)\longmapsto(u+S_y x,x),\qquad
       x\in A/R=F_a^2,\qquad y\in E/R=F_b^2.                        \tag{3}
$$
Here $F_a,F_b$ denote the two vertex fields, each of size $q$. The indexing $y\mapsto S_y$ is binary linear and injective. We use $\pi_a$ also for the natural projection on $R$, so the commutator pairing $f(x,y)\in R$ satisfies $\pi_a f(x,y)=S_y x$. The pairing is well defined and biadditive as $R\le A\cap E$. The analogous statement at $b$ interchanges $x,y$.

**Proposition.** In suitable coordinates at $a$ the family in (3) is one of the following, and has the same type at $b$.

* The diagonal plane $\{\operatorname{diag}(t,u):t,u\in F\}$.
* The plane $\{\left(\begin{smallmatrix}t&u\\u&0\end{smallmatrix}\right):t,u\in F\}$, with one singular direction.
* An $F$-linear plane in which every nonzero matrix is invertible. Its action is the translation group of $\mathrm{SL}_2(q^2)$ on the four-dimensional binary-field extension model over $F$.

In particular the additive family is always $F$-linear. We give the proof, since linearity of the individual matrices alone does not prove this.

For $x\ne0$, the kernel of evaluation $y\mapsto S_y x$ has size one or $q$. Indeed by the lifting rule it is exactly the kernel for the action of $x$ in the opposite coordinates, where the corresponding nonzero matrix is of rank one or two. If a nonzero singular member occurs at $a$, take $x$ in its kernel. The entire one-dimensional $F$-space of symmetric matrices with that kernel therefore belongs to the family. Put that direction at $e_{11}$. If some matrix has nonzero bottom-right entry we can add a multiple of $e_{11}$ making it singular, producing a second singular direction. The two full spaces of rank-one matrices give the whole family by order, and a congruence transformation makes them diagonal. Otherwise the family is the second plane by order. Interchanging $x,y$ shows the number of singular nonzero members is the same at the other end, by counting nonzero pairs with $f(x,y)=0$.

Consider henceforth the nonsingular case. We first prove
$$
                            C_a=C_b.                               \tag{4}
$$
In fact the commutator values $f(x,y)$ for nonzero $x,y$ form $R\setminus C_a$. They certainly avoid $C_a$. Fix $0\ne v\in D_a$. For every $x\ne0$ there is a unique $y$ with $S_y x=v$ by bijectivity. As $x$ varies we claim that the corresponding commutators run over the whole fiber of $v$ in $R$.

To see this, take any binary linear functional on $C_a$, extend it to a functional $h$ on $A$, and evaluate on these commutators. When the original functional is nonzero, its cocycle in Theorem S §1 cannot be a coboundary, since otherwise subtracting a functional on the natural quotient would give an invariant functional on $A=[A,L_a]$ with nonzero restriction to $C_a$. Thus for some $\kappa\ne0$ and quadratic refinement $P_0$, the values are
$$
       h(f(x,y))={\rm Tr}_{F_a/\mathbf F_2}
                      \left(\kappa\sqrt{P_0(v)+x^t v}\right).         \tag{5}
$$
Indeed in (2) of Theorem S the input vector can be taken to have coordinates $(0,x)$ and the acting element is an involution adding $(v,0)$. The scalar $x^t v$ runs over $F_a$ even with $x\ne0$, since the kernel has positive dimension. Formula (5) is a nonconstant affine binary function of that scalar. For the zero original functional the value is constant because the projection is fixed. Thus the commutators in this fiber are the image of an affine binary map on $F_a$ into the fiber. This follows directly by taking a basis of functionals on $C_a$. Every nonzero linear functional on its direction space is nonconstant on that image, so the image is the whole fiber. Interchanging endpoints proves (4).

Now scalar multiplication by $c\in F_b$ on $R/C_b$ is an additive operator $H(c)$ on $D_a$ by (4). Linearity at $b$ gives $S_{cy}=H(c)S_y$. Since $S_y$ is invertible when $y\ne0$, $H(c)$ is $F_a$-linear. If all $H(c)$ are scalars, they run through all $F_a$-scalars by cardinality. Otherwise $H(c)S=S H(c)^t$ for one nonscalar $H(c)$ cuts out a proper linear subspace of the three-dimensional space of symmetric matrices. Indeed the off-diagonal equation is nonzero unless the off-diagonal entries of $H(c)$ and the difference of its diagonal entries are all zero. In either event the family is an $F_a$-linear plane by its size.

Take a basis $S_0,S_1$ of this plane. The matrix $D=S_1 S_0^{-1}$ has no eigenvalue over $F$, since otherwise a nonzero matrix in the plane is singular. Hence $K_1=F[D]$ is a field of order $q^2$. With coordinates $u,S_0x$ on the two planes, both viewed as $K_1$, the actions are $u\mapsto u+\lambda S_0x$ with $\lambda\in K_1$. The pairing between the two coordinates is represented by $S_0^{-1}$ and $D$ is self-adjoint for it. Therefore the pairing is $B(u,w)={\rm Tr}_{K_1/F}(c u w)$ for some $c\ne0$. Indeed $B(u,w)=B(1,uw)$ and every functional on the quadratic field has this trace form. Thus the determinant-one group over $K_1$ preserves the original alternating pairing, proving the last assertion of the proposition.

## 3. Three exclusions when the relevant translations fill $P$

Let $J_2(D)$ denote the group generated by elementary abelian subgroups of maximum order in a 2-group $D$. At least one such subgroup of $T$ moves $U$. Otherwise all lie in $Q$, so $1\ne J_2(T)=J_2(Q)$, a characteristic subgroup of $T$ normal in $M$.

For all the applications here $Y$ is contained in $Z_0$. Since $d>2$, all automorphic copies of $Z_0$ in $T$ are in $Q$, by the distance-two step in the amalgam. Every characteristic subgroup of $T$ has normalizer containing $N_M(T)$. If such a normalizer projects onto $S$ it equals $M$, because it contains $Q$ and $M/Q$ is perfect with central kernel over $S$. We will use (2) to get this contradiction.

**One root group.** Suppose $P$ is all transvections of one direction $e$ together with the identity. For each $f$ with $\langle e,f\rangle=1$, use the copy of $\mathrm{SL}_2(F)$ on $\langle e,f\rangle_F$, fixing the perpendicular plane pointwise. Let $H$ be the preimage in $M$ of the lift from §1. Then $T$ is Sylow in $H$, $D=Q$, $Y=Z_0$ meets the module assumptions of (2) by (1) and the lifting rule. Indeed the quotient by the pointwise fixed part is exactly this natural plane, and every nonidentity translation fixes the preimage of $e^\perp$. We get that all these $H$ normalize the same $\mathcal J(Z_0)$. They supply transvections in every direction nonorthogonal to $e$. For a direction orthogonal to $e$ with nonzero vector $v$, take $x$ nonorthogonal to both $e$ and $v$. Then $x+v$ is also nonorthogonal to $e$ and is carried to $v$ by a transvection of direction $x$. Thus the normalizer maps onto $S$, impossible.

**Extension field.** Suppose $P$ is the nonsingular plane in §2. For $H$ take the preimage of the lift of $\mathrm{SL}_2(K_1)$. Again $T$ is Sylow, $D=Q$, $Y=Z_0$ works in (2), this time over $K_1$, with $K$ the preimage in $Y$ of the fixed $K_1$-line. Here and below the projection on $Y$ uses the quotient by $C_X(L)$ in (1). The abelian group of **all** symmetric upper shears of the displacement plane normalizes $P$, so is in the image of the normalizer of $\mathcal J(Z_0)$. It contains a transvection. As $\mathrm{SL}_2(K_1)$ acts transitively on nonzero vectors, conjugation supplies every transvection, again impossible.

**Diagonal.** Suppose $P=P_1P_2$ with $P_i$ the full transvection groups in independent perpendicular directions $e_1,e_2$. Complete these to a symplectic basis and write $V_i$ for the plane on $e_i$ and its dual partner $f_i$, so $V=V_1\perp V_2$. For $\{i,j\}=\{1,2\}$ let $S_i=\mathrm{SL}(V_i)$ fix $V_j$ pointwise. Take $H_i$ the preimage of the product of the lift of $S_i$ with the lift of $P_j$. The lifts commute since a lift of $S_i$ normalizes the unique 2-group lift of $P_j$ and centralizes its faithful image. Thus $O_2(H_i)=D_i$ is the preimage of the lift of $P_j$, and $T$ is Sylow in $H_i$.

In $Z_0$ take $Y_i$ the preimage of $V_i+F e_j$. It lies in $\Omega_1 Z(D_i)$ by the lifting rule. It is $H_i$-normal with natural quotient by the pointwise fixed group, and $K$ is the fixed subgroup on $Y_i$ of every nonidentity translation of $H_i/D_i$. The interchange of the symplectic pairs normalizes $P$ and lifts to $N_M(T)$. As some maximum elementary subgroup of $T$ moves $U$, using this interchange gives such a subgroup with nontrivial projection onto $P_i$ for either choice of $i$. The interchange also gives $\mathcal J(Y_1)=\mathcal J(Y_2)$. Now (2) puts both $H_i$ in its normalizer. As before all symmetric upper shears are in the image of this normalizer. They supply a transvection of direction $e_1+e_2$. Conjugating by $S_1 S_2$ supplies all transvections with both components nonzero, and those with only one nonzero component already belong to $S_1 S_2$. This is the required contradiction.

In particular, if $|P|=q$ no critical image is possible, and if $|P|=q^2$ every critical image of order $q^2$ is the second plane in §2. We have used the existence of a critical pair with the indicated image through a prescribed directed edge, obtained by transitivity on incident edges. A subgroup of $P$ of the indicated kind need not give a Sylow subgroup of the $H$ used in this argument.

## 4. The plane with one singular direction

For this type of critical image, even when $P$ is larger, we have
$$
                              C_a=C_b=1.                             \tag{6}
$$
Take all $x=(0,t)^t$ with $0\ne t\in F_a$. As $y$ varies the values of $S_y x$ run over the line $F_a e_1$, and $x^t S_y x=0$. A commutator lifting each such value is independent of both $t$ and the choice of $y$. Indeed every binary functional on $A$ killing $C_a$ sees only $S_y x$. For one whose restriction is nonzero use (5), which was derived from the cocycle and remains valid for these actions. Thus the subgroup of commutator values for any one of these $x$ is the same subgroup of order $q$.

At $b$ these $q-1$ nonzero $x$ act by singular matrices, by the kernel count of §2. They consequently give the entire transvection group of a single direction, apart from the identity. Its commutators on $U_b$ generate a group of order $q$ by the preceding paragraph. But its displacement on $V_b$ is a full line, and the commutator subgroup on $U_b$ contains $C_b$ by Theorem S §2, whose proof uses only failure of quadratic invariance of that full root group. Thus $C_b=1$. Interchanging the endpoints proves (6).

## 5. Excluding a common singular direction even for larger $P$

At an incidence $(a,T)$ use critical pairs starting from $a$ along the indicated edge. The opposite images belong to $P$. We say their singular directions agree if there is one point $p$, meaning a one-dimensional $F$-space in $V_a$, such that **every** one of these images is either the transvection group at $p$ or a plane of the second type in §2 whose nonidentity singular elements are the nonidentity transvections at $p$. This condition concerns the images at the given end. By transitivity it holds at every incidence, with point transported accordingly.

**Theorem.** If there is a critical plane action, the singular directions cannot agree in this sense.

In particular this excludes the last plane of §3 for $|P|=q^2$. Indeed a plane action then fills $P$, and in the second plane every transvection lies in the one singular direction. Every other critical plane image at this incidence is again $P$.

### An index test

Under the common-direction assumption let $a,b$ be a critical plane pair. Write $E=U_b$ at $a$. Then for a nontrivial irreducible binary $M_a$-module $B$,
$$
                           [B:C_B(E)]>q.                             \tag{7}
$$
Here nontrivial refers to the action. The normal 2-group $Q_a$ acts trivially, by taking fixed vectors and using irreducibility. The quotient $M_a/Q_a$ is a perfect central extension of $S$, quasisimple by the hypotheses. Thus the nontrivial image on $B$ has $S$ as a quotient.

Two conjugates of the indicated plane group generate $S$. In coordinates $e_1,e_2,f_1,f_2$ use the group $A$ with the matrices $\left(\begin{smallmatrix}t&u\\ u&0\end{smallmatrix}\right)$ and its image $A^-$ interchanging the two halves of this basis. The long-root groups at $e_1,f_1$ give the entire $\mathrm{SL}_2(F)$ on their plane by elementary elimination. Write $t_v$ for the transvection with vector $v$ and parameter one as in Theorem S §1. Conjugation by the shear with $t=0$ gives $t_{f_1+u e_2}$, hence $t_{e_1+u e_2}$ by the first plane group. Multiplying the latter by $t_{e_1}$ and the shear with $t=0$ and this same $u$ gives $t_{u e_2}$, by addition of symmetric matrices. The interchanged calculation gives the transvections at $f_2$. As in §3 the two plane special linear groups and a mixed transvection give every transvection. Lifting the interchange to $m\in M_a$ now gives $M_a=Q_a\langle E,E^m\rangle$ by perfection modulo $Q_a$ and centrality of the kernel over $S$.

The group $S$ contains an element of order $q^2+1$. Indeed take the norm-one group of the quadratic extension of $\mathbf F_{q^2}$ acting by multiplication on its two-dimensional vector space over $\mathbf F_{q^2}$. Its determinant is one. Taking the field trace to $F$ of the determinant pairing gives a nondegenerate alternating form of dimension four. The group is cyclic of order $q^2+1$. It follows that the binary dimension of $B$ is greater than $2k$. Otherwise a lift of a generator in the image on $B$ would have odd part of order at least $q^2+1$, whereas a binary matrix of odd order in dimension $n$ has order at most $2^n-1$. This last bound follows by factoring its square-free minimal polynomial of degrees $d_i$, so the order divides the least common multiple of $2^{d_i}-1$ and $\sum d_i\le n$. The two fixed spaces of $E,E^m$ intersect trivially, so the square of the index in (7) is at least $|B|>q^2$. This proves (7).

### A characteristic closure

By (6), $C=1$ at every vertex. Identify $U=V$. For the common point $p$ at $(a,T)$ put
$$
 Y=p^\perp\le U,\qquad J=\langle Y^\theta:\theta\in{\rm Aut}(T)\rangle,
             \qquad W=\langle J^{M_a}\rangle .
$$
Then $J$ is characteristic in $T$ and $W\le Q_a$ by $d>2$. The subgroup $W$ contains $U$ by irreducibility, and is generated by the hyperplanes $Y_\delta$ transported to adjacent incidences at distance two from $a$ with the edge towards $a$, also allowing $a$ itself. This is just the automorphism action of the other vertex group followed by the action of $M_a$.

On the path from $a$ to $b$ let $c$ be the $M$-vertex at distance two from $b$. We claim
$$
             W\le T_{c,\mathrm{back}},\qquad [W:W\cap Q_c]\le q.      \tag{8}
$$
The edge group in this formula is the one at $c$ towards $a$. Each earlier $M$-vertex along the path is at distance at most $d-2$ from every generating vertex $\delta$, hence $W$ belongs to its core by minimality of the distance. At a vertex coinciding with $\delta$ use $Y_\delta\le Q_\delta$. This gives the first assertion also for $d=4$ when the only earlier vertex is $a$.

For each $\delta$ at distance less than $d$ from $c$, its $Y_\delta$ lies in $Q_c$. At distance $d$ the path runs through $a$, with the indicated edge at $\delta$ and the back edge at $c$. The only case to consider is a critical pair $\delta,c$. For a root group action the chosen hyperplane at $\delta$ is the whole fixed space, hence lies in $Q_c$. For a plane action, the hyperplane at $\delta$ consists modulo $R_{\delta c}$ of exactly the $x=(0,t)^t$ of §4. Thus its image at $c$ belongs to the transvection group of the singular direction there. This is the **same** group for all these $\delta$, by the common-direction assumption at $(c,T_{c,\mathrm{back}})$. This proves (8).

Now $W\cap Q_c$ is in the edge group at $b$ and centralizes $R_{ab}$, since $W\le Q_a$ and $R_{ab}\le U_a$. Its displacements on $U_b$ lie in $R_{ab}$ by the perpendicular-space argument, since the common displacement plane is its own perpendicular. Thus
$$
                       [W\cap Q_c,E]\le U_a.
$$
Consequently $[W/U_a:C_{W/U_a}(E)]\le q$. If $W/U_a$ has any nontrivial irreducible $M_a$-factor this contradicts (7). Indeed refine by normal subgroups of $M_a$ to elementary abelian factors of this 2-group, and observe that the fixed index on a section cannot exceed the fixed index on the whole group, by intersecting and projecting the fixed subgroup. If the actions on all factors are trivial, the perfect group $L_a$ centralizes $W/U_a$. One can descend the series directly. When it centralizes a quotient modulo the next factor, the remaining displacements there for each fixed element give a homomorphism to that fixed abelian factor, hence vanish. We have proved
$$
                             [W,L_a]\le U_a.                          \tag{9}
$$

### Applying minimality

For each $w\in Y^\theta$, the subgroup $[w,Q_a]$ is $L_a$-invariant by (9). In fact $w^\ell$ differs from $w$ by an element of $U_a\le Z(Q_a)$ for every $\ell\in L_a$, and $Q_a$ is normal. Moreover $[w,Q_a]\le U^\theta$ since $Q_a\le T$, and $\lvert[w,Q_a]\rvert<q^4$. The latter follows since the 2-group $Q_a$ acting on the binary vector space $U^\theta$ has a nonzero fixed functional by the orbit count. The group $[w,Q_a]$ is contained in $W$ and its commutators with $L_a$ lie in $U_a$ by (9). Thus
$$
                         [w,Q_a]\cap U_a=1
$$
by irreducibility of $U_a$ and the strict order inequality.

Put $I=C_T(J)$, characteristic in $T$. Each $x=\ell i\in L_a I\cap Q_a$ displaces $w$ by an element of $U_a$ by (9) and the fact that $i$ centralizes $w$. That displacement also lies in $[w,Q_a]$ and is therefore trivial. This holds for every generator $w$ of $J$, so $L_a I\cap Q_a\le I$. Minimality gives $I=T$. This contradicts the nontrivial action on $Y$ of the critical plane group, which has the mixed shears of §2. This proves the theorem.

## 6. Scope and audit

The comparison is with [the pinned MS93 directory](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/MS93). SkHyp at Git blob d0eb16adf6d32944150024779deaf5fc86cca1e7 supplies PUHyp and PUMin. SkItems at e2fdf22d5ffb1f9fb657e3a9d59d9db485063ae9 defines IsSp4Full with $k\ge1$ and the S512 target. S5Stmt at 22d24ce025c79ee2e9ccd3b720e8f1ec143e02b2 uses a separate maximal-subgroup condition on the groups with a fixed-space bound in S51. S51Main at 50363b61c37ed0ee834fa18460be05ee2dbe5cb4 gives the source route. The exclusions above concern the image of $T$ itself or a geometric condition on the critical images. They do not identify that image with the maximum-order groups from S51. The critical image is unchanged if computed with $Z_0$ in place of $U$ since $C_X(L)$ is central in $M$ and hence centralizes any opposite group in $M$.

The entry proofs used here are [MS-symplectic](MS-symplectic.md) SHA-256 0F3021B869EBC642BCFF1D1BA511E5A10B6EB6B75BFA5922F85D19B88190C3C0 and [FieldTranslate](../../B6/FieldTranslate.md) SHA-256 E725C3F1385F385937A9AE7B53B59F544AB1058B2667B0766D81774F29DB6F7F. The latter is used through (34) as detailed in §1.

Tests on the argument include the following.

* A general additive family of symmetric matrices of order $q^2$ need not be $F$-linear. The opposite quotient's linearity and the fixed-vector lifting rule supply the extra information used in §2.
* Having a singular matrix does not imply simultaneous diagonalization. The one-direction case has singular matrices but cannot be diagonalized. It requires the separate argument of §§4–5.
* In (8) the directed edge is shared by all summands which can contribute to the index, even at $d=4$. The point at $c$ must be common. Bounding each image by $q$ separately would give no such bound on the subgroup generated by them.
* The final use of PUMin relies on $C=1$, proved in §4 for the plane with one singular direction. In general the argument with order less than $q^4$ gives at most containment of the intersection in $C$. No cancellation modulo an uncontrolled central subgroup is made.

The operations use finite incidence tables on paths of length at most $d+2$, under the same $d\le2\log_2 |Q|$ bound as in [MS-linear](MS-linear.md). The labels for automorphisms of $T$ are bounded by $|T|!$. The largest extra fields have order $q^4$, and factorization, basis choice and composition-series selection are bounded searches on the indicated finite objects. Matrix and commutator sums are finite table operations. No external numerical computation or analytic estimate enters the proof.

The cases with only root images, with larger acting groups and more general critical plane images, and with $q=2$ remain beyond these exclusions.
