# The four when the 2-core centralizes it

This note treats the extra case in [A §6](Normalizer.md#6-complementary-case-and-arithmetic) left by weakening the empty-witness hypothesis. We restrict the actual moving module of the centralizer. All actions on elementary abelian groups use binary vector notation. For displacements $a$ we write $1+a$ for the corresponding linear map and use left action in the linear calculations.

## 1. Domain and result

Use [the T20 domain](PROJECT.md). Assume the local conclusion of [T17, (G1)](../T17/Greatest.md) in the four case. Thus $Z=\Omega_1 Z(T)=\langle z\rangle$ has order two and $C=C_G(z)$ and $M=N_G(V)$ are the only maximal 2-locals containing $T$. Also $V=\langle z,v\rangle$ has order four and the induced action of $M$ on $V$ is $\mathrm{GL}_2(2)$. As in [T19, §1](../T19/01-four.md) put
$$
 D=C_G(V),\quad B=C\cap M=N_C(V)=TD,\quad
 Q=O_2(C),\quad S=O_2(M)=O_2(D),\quad U=\langle V^C\rangle.
$$
Here $[B:D]=2$. Both $C$ and $M$ have characteristic two, $N_G(S)=M$, and they cannot have a common nontrivial normal 2-subgroup. These assertions follow from maximality as in [A §1](Normalizer.md#1-terminology-and-elementary-tests).

**Theorem F.** Suppose $[Q,V]=1$. Then $Q<S$, $U\le\Omega_1 Z(Q)$ and
$$
 \operatorname{rad}(C)=C_C(U/Z)=\operatorname{core}_C(B),\qquad
 S\cap\operatorname{rad}(C)=Q,\qquad [S,\operatorname{rad}(C)]\le Q .
 \tag{F1}
$$
In particular $C/\operatorname{rad}(C)$ is nontrivial. There is a nonidentity elementary subgroup of $S/Q$ acting quadratically on $U$, faithfully also on $U/Z$, with $|U:C_U(A)|\le |A|$ for that subgroup $A$. Yet
$$
                     C_S(U/V)=Q.                         \tag{F2}
$$
Consequently no nontrivial element of $S/Q$ has all displacements in $V$. In particular $[U,S,S]\ne1$ if $C_U(S)=V$.

The theorem assumes neither the absence of witnesses nor a catalogue answer. It does not exclude larger displacements, and does not assert that $[Q,V]=1$ is impossible. The conclusion concerns $U=\langle V^C\rangle$, which can be much larger than $V_C=Z$ in A.

## 2. The radical

Since $[Q,V]=1$, characteristic two of $C$ gives $V\le Q$ and $U\le\Omega_1 Z(Q)$. Also $Q\le D$ and $Q\triangleleft D$, so $Q\le S$. Equality would violate the common normal subgroup test. In particular $V$ is fixed pointwise by $S$, which is normal in $B$. Put
$$
 E=U/Z,\qquad J=C_C(E)=\operatorname{core}_C(B),\qquad K=C_C(U).
$$
The core equality holds because $B$ stabilizes $v+Z$, whose orbit spans $E$. Both $J$ and $K$ contain $Q$. We have $S\cap J=Q$ since the intersection is a normal 2-subgroup of $J\triangleleft C$. Further $C/J$ has trivial normal 2-core since any such core fixes $v+Z$ by Sylow and therefore fixes the whole spanning orbit by normality.

First $J$ is solvable. Otherwise take the join $Y$ of its c-components as defined in [A §1](Normalizer.md#1-terminology-and-elementary-tests). It is nontrivial, perfect and characteristic in $J$, so normal in $C$, and lies in $D$ since $B/D$ is abelian. Each such c-component is subnormal in $Y$ by intersection and hence in $M$ via $Y\triangleleft D\triangleleft M$. Minimality as a c-component persists since a smaller perfect subnormal subgroup inside it would be subnormal in it by intersection. By [Lemma A1](Normalizer.md#2-orbits-of-c-components-with-no-outer-hypothesis) each is fixed under conjugation by a 3-element $c$ of $M$ cycling the nonzero vectors of $V$. Such an element exists by Sylow lifting. Thus $Y$ is normalized by $B$ and $c$, hence by $M$. But $O_2(Y)>1$, since otherwise $[Y,Q]\le Y\cap Q=1$ implies $Y\le C_C(Q)\le Q$. Now $O_2(Y)$ is a forbidden common normal subgroup.

For the other inclusion work in $C/Q$. Use bars for images and put $R=\operatorname{rad}(C/Q)$. Its Fitting subgroup $F$ is odd since $O_2(C/Q)=1$. Every odd normal subgroup in $C/Q$ centralizes $U$. Indeed odd averaging splits off the moving summand as a $T$-invariant subspace disjoint from the fixed space, whereas every nonzero $T$-invariant subspace contains $Z=C_U(T)$ and $C$ fixes $Z$. Thus $F\le\overline K$, and $[\overline S,F]=1$ since $S$ and $K$ are normal in $B$ with $S\cap K=Q$. For $s\in\overline S$ and $r\in R$ the displacement $r^{-1}r^s$ centralizes $F$ since $r$ normalizes $F$. Hence it belongs to $C_R(F)=Z(F)$ by the solvable Fitting lemma of [I, Chapter 2](../../OddOrder/02-solvable.tex#L362). It is fixed by $s$, and iterating $s$ shows its order divides $|s|$. It is odd, so trivial. Therefore $\overline S$ centralizes $R$. Since $Q\le S$, the preimage $\operatorname{rad}(C)$ normalizes $S$, hence lies in $N_C(S)=B$. Normality gives $\operatorname{rad}(C)\le J$ and completes (F1).

## 3. A critical pair

Use the connected component of the coset graph on the two types $C,M$ with edge group $B$. Explicitly take left cosets of $C$ and $M$ in $\langle C,M\rangle$ with edges $gB$ between $gC$ and $gM$. A vertex $\alpha=gC$ carries $Q_\alpha=gQg^{-1}$ and $U_\alpha=gUg^{-1}$, and a vertex $\lambda=gM$ carries $S_\lambda$ and $V_\lambda$ in the same way. At every incidence $U_\alpha\le Q_\alpha\le S_\lambda$. Distinct vertices of type $M$ carry distinct fours by the full normalizer equality.

Count distance between vertices of type $C$ by the number of intervening vertices of type $M$ along a shortest path. Choose $\alpha,\beta$ at minimum such distance $b$ with $U_\beta\not\le Q_\alpha$. Otherwise the join of all $U_\beta$ would be contained in $Q$, nontrivial and normalized by $C,M$. Hence $b\ge1$ exists. For a shortest path with first and last $M$ vertices $\lambda,\mu$, minimality gives
$$
                 U_\beta\le S_\lambda,\qquad U_\alpha\le S_\mu .
$$
Indeed $U_\beta$ lies in the $Q$ at the next $C$ vertex after $\alpha$, and the reverse containment uses the same minimum over ordered pairs. Thus the two elementary groups normalize each other, and
$$
 [U_\alpha,U_\beta]\ne1,\qquad
 C_{U_\beta}(U_\alpha)=U_\beta\cap Q_\alpha,\qquad
 C_{U_\alpha}(U_\beta)=U_\alpha\cap Q_\beta
$$
by (F1) at the two incidences. The commutator lies in their intersection, so both actions are quadratic. The elementary image $A=U_\beta Q_\alpha/Q_\alpha$ acts faithfully even on $U_\alpha/Z_\alpha$ by (F1). Comparing the two indices $|U_\beta:U_\beta\cap Q_\alpha|$ and $|U_\alpha:U_\alpha\cap Q_\beta|$ and reversing if needed gives the asserted inequality. Transport the first incidence to the original edge by conjugation.

## 4. No rank-one displacement into the four

Put $\Delta=v^C\subset U$ and $\Omega=\Delta/Z\subset E$ for the projected orbit. The orbit $\Delta$ is closed under $x\mapsto x+z$, since an element of $T$ sends $v$ to $v+z$ and $C$ fixes $z$. Thus $\Delta$ spans $U$ and is the full inverse image of $\Omega$. For $x\in\Delta$ write
$$
 V_x=\langle x,z\rangle,\quad S_x=O_2(N_G(V_x)).
$$
These are conjugates by $C$ of $V,S$. In particular $S_x$ fixes $V_x$ pointwise, $S_x\le C$, $S_{x+z}=S_x$ and $S_x\cap J=Q$. Write $S_x^U$ for its linear image on $U$. Let
$$
 P_x=\{ f\in U^*:1+xf\in S_x^U\},
$$
where $xf$ sends $u$ to $xf(u)$. Such $f$ vanish on $V_x$. Consequently $P_x$ is a subspace, and all have the same dimension $p$ by transitivity. Moreover
$$
                      P_x\cap P_{x+z}=0,
$$
since a common $f$ gives $1+zf\in S_x^U$, which has to be the identity by (F1).

Suppose $p>0$. Choose $f\in P_x$ and $y\in\Delta$ with $f(y)=1$ by spanning. Each $h\in P_y$ with $h(x)=0$ belongs to $P_x$. In fact $1+yh$ fixes $V_x$ pointwise, so its lift normalizes $S_x$, and its commutator with $1+xf$ is $1+xh$ by direct multiplication. Thus
$$
                  P_y\cap x^\perp\le P_x\cap y^\perp.
$$
The right side has dimension $p-1$, so evaluation on $x$ is nonzero on $P_y$. Here $x^\perp$ means the functionals annihilating $x$. Applying this implication to $y,x+z$ gives nonzero evaluation on $y$ in $P_{x+z}$ as well. The inclusion for $x+z,y$ now forces $P_y\cap x^\perp\le P_x\cap P_{x+z}=0$, so $p=1$. For every $y\in\Delta$ the unique nonzero forms in $P_x,P_{x+z}$ agree at $y$ by the same implication in both directions. This contradicts spanning and trivial intersection. Thus $p=0$.

Every rank-one displacement into $V_x$ from $S_x^U$ would have direction $z,x$ or $x+z$, all excluded by (F1) and $p=0$.

## 5. The dimension of the displacement space

Assume toward a contradiction that (F2) fails. For $x\in\Delta$ put
$$
 \mathcal A_x=\{ a:U\to V_x\text{ linear}:1+a\in S_x^U\}.
$$
Every such map kills $V_x$. These are nonzero subspaces, all of the same dimension $d$, and every nonzero map in them has rank two by §4. Write
$$
                  a=xf+zg,\qquad f,g\in E^* .
$$
We use the same symbols for forms and their pullbacks to $U$. The map $a\mapsto f$ is injective by (F1), and its image $F_{\bar x}\le E^*$ depends only on $\bar x=x+Z$ since changing the representative replaces $g$ by $g+f$. Also $\mathcal A_{x+z}=\mathcal A_x$. The family is equivariant for $C$.

Take $a\in\mathcal A_x$ and $y\in\Delta$ with $f(y)=1$. If $0\ne b=yh+zk\in\mathcal A_y$ satisfies $b(x)=0$, then $1+b$ fixes $V_x$ and normalizes $S_x^U$. Now $ba=0$ and $ab=a(y)h$, so the commutator is $1+a(y)h$ in $S_x^U$, contradicting §4. Thus
$$
      \mathcal A_y\longrightarrow V_y,\qquad b\longmapsto b(x)
                         \quad\text{is injective}.                  \tag{F3}
$$
Since such $a,y$ exist, $d\le2$.

Suppose first $d=1$. For each $x\in\Delta$ let $a_x=xf_x+zg_x$ be the unique nonzero map in $\mathcal A_x$. If $f_x(y)=0$, then $1+a_x$ stabilizes $V_y$, so by uniqueness it centralizes $1+a_y$. Thus
$$
                     a_x(y)f_y=a_y(x)f_x .
$$
The left has image in $Z$, so $f_y(x)=0$. By symmetry $f_x(y)=f_y(x)$ holds for all $x,y\in\Delta$. This defines a $C$-invariant alternating form on $E$ by $\langle\bar x,\bar y\rangle=f_x(y)$. Indeed every linear relation in the first variable is respected by testing on the spanning second variable and using symmetry, and the form is alternating since it vanishes on the diagonal of a spanning set and is symmetric.

If $f_x=f_y$, then $\bar x+\bar y$ lies in its radical $W$. The product of the two induced transformations on $E$ is $1+(\bar x+\bar y)f_x$ since $f_x(x)=f_y(y)=0$. This acts trivially on both $W$ and $E/W$. The kernel on these two factors in $C/J$ is a normal 2-group, hence trivial by §2. Therefore $\bar x=\bar y$. From the displayed map equality we now obtain $a_x(y)=0$ whenever $f_x(y)=0$. For distinct projected points the two nonzero forms are distinct, and for equal points the assertion follows from $a_x(V_x)=0$.

Fix $x$ and suppose $f_x(y)=f_x(u)=1$ for $y,u\in\Delta$ with $g_x(y)\ne g_x(u)$. If $f_y(u)=1$, then $\bar y+\bar u\in\Omega$ by applying $1+a_y$ to $u$. Thus $y+u\in\Delta$, but $f_x(y+u)=0$ and $a_x(y+u)=z$, impossible. If $f_y(u)=0$, replace $y$ by $y+x\in\Delta$. This leaves both $f_x(y)$ and $g_x(y)$ unchanged and gives $f_{y+x}(u)=1$ by bilinearity. Both alternatives are impossible. Thus $g_x$ is constant where $f_x$ is one on $\Delta$, and zero where $f_x$ is zero. Spanning forces $g_x$ to be a multiple of $f_x$, contrary to rank two.

Therefore $d=2$, and (F3) is an isomorphism at every such pair.

## 6. The projected action

For this section write $x,y,u,w$ for points of $\Omega\subset E$ itself. Join $x,y$ if $f(y)=1$ for some $f\in F_x$. This is symmetric by the isomorphism (F3), and irreflexive since $F_x\le x^\perp$. For joined $x,y$,
$$
                   F_x\cap F_y=F_x\cap y^\perp=F_y\cap x^\perp
                   \quad\text{has dimension one}.                \tag{F4}
$$
Indeed take $f\in F_x$ with $f(y)=1$ and $h\in F_y$ with $h(x)=0$. Any lift of $1+yh$ from the prescribed $\mathcal A_y$ stabilizes the four over $x$ and thus normalizes the corresponding $S_x$ (subscripts on the latter use any representative). On $E$ the commutator with $1+xf$ is $1+xh$. Its lift in $S_x$ acts on $U$ with displacements in the four over $x$, since the projection of every displacement lies in the line $\langle x\rangle$. Thus $h\in F_x$. The indices and $F_y\le y^\perp$ give (F4).

Choose two neighbors $y,u$ of $x$ whose evaluations on $F_x$ are independent. They exist since $\Omega$ spans $E$ and $\dim F_x=2$. Then $y,u$ are joined. Otherwise every form in $F_y$ would vanish on $u$, contradicting the nonzero member of $F_x\cap F_y$ by (F4) and independence. The three pairwise intersections of $F_x,F_y,F_u$ are distinct lines, since their common intersection is zero. Hence
$$
 L=\langle x,y,u\rangle,\qquad P=F_x+F_y
$$
have dimension three with $F_u\le P$, and restriction identifies $P$ with $L^*$. To see the dimensions, $y,u$ evaluate independently and $x$ vanishes on $F_x$. In $P$ the two-dimensional $F_x$ restricts injectively to $L$, and a form from $F_y$ takes value one at $x$. Thus the pairing is nonsingular. In particular $E=L\oplus\operatorname{ann}(P)$, where $\operatorname{ann}(P)$ is the common zero space. For $l=x,y,u$ we have $F_l=P\cap l^\perp$, so the induced groups $\{1+lf:f\in F_l\}$ generate all of $\mathrm{GL}(L)$ on $L$ and fix $\operatorname{ann}(P)$ pointwise. Indeed these include every elementary addition in the basis $x,y,u$, and swaps are products of three additions. Equivariance gives
$$
            L-\{0\}\subseteq\Omega,\qquad F_l=P\cap l^\perp
                \quad (0\ne l\in L).
$$

Consider any $w\in\Omega$ whose projection $l$ to $L$ along $\operatorname{ann}(P)$ is nonzero. Then $w$ is joined to every $0\ne r\in L$ distinct from $l$, since $F_r=P\cap r^\perp$. By (F4) its $F_w$ contains $P\cap r^\perp\cap l^\perp$ for each such $r$. These lines span $P\cap l^\perp$, by taking two $r$ independent modulo $\langle l\rangle$. Hence
$$
                           F_w=P\cap w^\perp .
$$
The points having nonzero projection form precisely one connected component. Each is connected to $L-\{0\}$ and none can be joined to a point in $\operatorname{ann}(P)$. The span of all functional planes in this component is exactly $P$.

Apply the same argument to each component, writing $P_i,L_i$ for its three-spaces. Each $P_i$ vanishes on all the other components. Thus for $W=\bigcap_i\operatorname{ann}(P_i)$ we have
$$
                         E=\bigoplus_i L_i\oplus W
$$
by the nonsingular pairings, and $W$ is $C$-invariant because the $P_i$ are defined by the components. A point $w$ in component $i$ has the form $l+w_0$ for $0\ne l\in L_i$ and $w_0\in W$ with $F_w=F_l$. For any nonzero $f\in F_l$ the product $(1+wf)(1+lf)=1+w_0f$ lies in $C/J$ and is trivial on $W$ and $E/W$. As in §5 this implies $w_0=0$. The orbit spans, so $W=0$.

Consequently $C/J$ permutes the summands $L_i$ transitively and contains the independent groups $\mathrm{GL}(L_i)$. At most two summands occur. Indeed each independent group supplies an element of order three, and the direct product is a section of $C$. For the case of three factors the **actual** odd rank bound on $C$ must be used with care. Here is a way that avoids any lift through $J$. Each $\mathrm{GL}_3(2)$ is perfect, since generators $1+e_{ij}$ are commutators via the third index. It has order $168$ by counting independent columns, and it has no nontrivial proper normal subgroup. For a short proof, an element $g\ne1$ fixes some vector $x$ or has no eigenvector. In the first case its commutator with a transvection of direction $x$ is a transvection unless $g$ centralizes all those transvections. In this last event $g$ acts trivially modulo $\langle x\rangle$ and itself is a transvection. In the second case, for any nonidentity transvection $t$ the directions of $t$ and $gtg^{-1}$ differ. Their product is nonidentity and fixes a nonzero vector in the intersection of their fixed planes, reducing to the first case within the normal subgroup containing $g$. All transvections are conjugate by choosing bases and generate. This proves simplicity. Each independent group is subnormal in $C/J$ through the product and thus corresponds to a c-component of $C$ by [B6, Theorem 3](../../B6/B6.md#4-faithful-locals-reduce-to-one-factor-or-two-exchanged-factors), since $J=\operatorname{rad}(C)$. Their transitive orbit has size at most two by A1. The faithful linear action therefore yields
$$
                     C/J=\mathrm{GL}_3(2)
                   \quad\text{or}\quad
                     C/J=\mathrm{GL}_3(2)\wr C_2.                \tag{F5}
$$
Indeed in the two-summand case the permutation image has order two and the whole base is present.

## 7. The three centralizers

We return to $U$ and the original edge. Every $\mathcal A_x$ contains a map onto $V_x$. By (F1) the action of $J$ on $U$ commutes with that of $S_x$ for every $x\in\Delta$. Since $[U,J]\le Z$ and $S_x$ centralizes $Z$, it follows that $J$ fixes every displacement from $S_x$. Thus $J$ fixes $V_x$ for all such $x$, proving $J=K\le D$.

In (F5) the stabilizer $B/J$ of the point $v+Z$ is the product of its stabilizer in the first summand and the full second linear group if present. In a basis starting with $v+Z$ the first stabilizer consists of upper block triangular matrices of sizes $1,2$ with top-left entry one. It is $2^2\rtimes \mathrm{GL}_2(2)$ with the natural dual action, and $\mathrm{GL}_2(2)$ permutes the three nonzero vectors as $S_3$. The subgroup $D/J$ has index two. It contains the second linear group by perfectness and contains the normal four by commutation with an element of order three, whose action fixes no nonzero vector in the four. Hence its first projection is $2^2\rtimes C_3$. Its 2-core is exactly this four by simplicity of the optional second group. Now $S/Q$ embeds in $D/J$ as a normal 2-subgroup by (F1). It contains the full four of maps projected from $\mathcal A_v$, so
$$
 |S/Q|=4,\qquad D\ \text{induces }C_3\text{ transitively on }(S/Q)-\{1\}.
 \tag{F6}
$$
In particular **every** $s\in S-Q$ has $[U,s]=V$ and $C_U(s)=C_U(S)$. For the fixed space assertion, the rank-two maps have kernels of codimension two, and their common kernel is the annihilator of the plane $F_{v+Z}$ on $U$. Indeed the projected maps fix precisely this common annihilator, and each actual displacement into $V$ kills it since its two functionals lie in $F_{v+Z}$. Here the latter inclusion needs justification, supplied in the next paragraph.

Fix $x=v$ and a nonzero $a=xf+zg\in\mathcal A_x$. Regard $f,g$ as forms on $E$. The corresponding map $f\mapsto g$ is linear by the injective projection from $\mathcal A_x$. It is equivariant under $D$ because $D$ fixes $x,z$. For the first summand $L_1$ of (F5), $g$ vanishes on $x+Z$, and on the second summand if present it is invariant under the full $\mathrm{GL}(L_2)$ since that group fixes $f$ and occurs in $D/J$. A nonzero invariant form there is impossible by transitivity on nonzero vectors. Thus $g\in F_{x+Z}$, and $f,g$ span it by rank two. This proves the fixed space assertion.

Take the critical path in §3. By (F6) and the nonzero action at each end,
$$
                      V_\lambda=[U_\alpha,U_\beta]=V_\mu .
$$
Thus $\lambda=\mu$ and $b=1$ by shortest length. Transport this vertex to $M$. Its three neighbors have centralizers $C_i=C_G(z_i)$ with $z_i$ the three nonzero vectors of $V$. Indeed $[M:B]=3$ and $B$ is the stabilizer of $z$. Write $U_i,Q_i$ for the corresponding conjugates of $U,Q$. By the full permutation action of $M$ on ordered pairs of distinct neighbors, all three pairs satisfy
$$
 [U_i,U_j]=V,\qquad U_i Q_j=S,\qquad
 C_{U_i}(U_j)=U_i\cap Q_j=C_{U_i}(S)=:W_i\qquad(i\ne j).
 \tag{F7}
$$
For surjectivity use that $D$ normalizes every $U_i$ and acts transitively on the three nonidentity elements of $S/Q_j$. The kernel identities follow from (F1) and (F6). Thus $|U_i/W_i|=4$, and for $i\ne j$ every nonidentity pair of classes in $U_i/W_i,U_j/W_j$ has nonidentity commutator, by the fixed space assertion in (F6).

## 8. The square map contradiction

Put $A=U_1U_2U_3\le S$, a group by (F7), and $W_*=W_1W_2W_3\le Z(S)$. It has $[A,A]=V\le W_*$ and all squares lie in $V$ since the generators are involutions. The natural homomorphism
$$
               A\longrightarrow (S/Q_1)\times(S/Q_2)\times(S/Q_3)
$$
has kernel $Z(A)$ by (F1) applied to each $U_i$. Each $U_i/W_i$ maps isomorphically onto each coordinate other than $i$, with coordinate $i$ zero. These are $D$-equivariant maps. Thus all three coordinate actions of $D$ are equivalent and factor through the **same** quotient of order three by (F6). Choose one common generator of this quotient. It acts on each coordinate and on every $U_i/W_i$ as multiplication by $\omega$ on $\mathbb F_4=\mathbb F_2[\omega]/(\omega^2+\omega+1)$, by taking a nonzero vector and its translate as basis. All the displayed equivariant linear maps are then $\mathbb F_4$-linear.

The elementary group $A/W_*$ is an equivariant quotient of the sum of the three $U_i/W_i$, so the operator $1+\omega+\omega^2$ is zero there. Squaring is a homomorphism $Z(A)/W_*\to V$, since $W_*$ is elementary. It is $D$-equivariant with trivial target action, hence zero by the operator identity and $1+1+1=1$ in characteristic two. As a result
$$
            q:A/Z(A)\longrightarrow V,\qquad aZ(A)\longmapsto a^2
$$
is well-defined, invariant under $D$, equivariant under $M$, and has commutator as its polar map. In particular all these arguments allow relations among the three generating planes. We identify $A/Z(A)$ with its image in $\mathbb F_4^3$ above. The three $U_i$ give distinct $\mathbb F_4$-lines $\ell_i$ on which $q$ vanishes, each having exactly its own coordinate zero on nonzero vectors.

If the image has dimension two over $\mathbb F_4$, a nonzero vector of $\ell_3$ is the sum of nonzero vectors of $\ell_1,\ell_2$. Its square value is their nontrivial commutator by (F7), impossible. Thus the image is the full three-space. On each coordinate axis $q$ is constant on nonzero vectors by the cyclic $D$-action. In the coordinate plane with coordinate $i$ zero take a nonzero vector of $\ell_i$ and split it into its two nonzero axis vectors. The line $\ell_i$ is in the radical of the polar map restricted to that plane. Indeed the plane has preimage $A\cap Q_i$, centralized by $U_i$. Thus the two axis vectors pair to zero, and their $q$-values agree since their sum lies in $\ell_i$. The three axes therefore have the same constant. An element of $M$ cycling the three nonzero vectors of $V$ permutes the coordinate axes by permuting the kernels $Q_i$. By equivariance the constant must be zero. Now $q$ vanishes identically on each coordinate plane since it is spanned over $\mathbb F_4$ by an axis and its radical line $\ell_i$. The polar map therefore vanishes between any two axes and on each axis, hence everywhere by binary bilinearity. This contradicts (F7), completing (F2).

## 9. Uniformity and scope

The uses of A1 and the radical correspondence are on proper local subgroups of the original table. No classification of an ambient completion or of transvection groups is used. For a table of order $n$ the graph has at most $2n$ vertices, with shortest paths of at most $2n-1$ edges found by bounded enumeration. The group masks for $C,M,D,B,J,K,S,Q$ and their conjugates, the radical, the finite quotient actions and the subgroup tests use the operations of [I, Theorem 1.4](../../OddOrder/01-arithmetic.tex#L180) and [A §6](Normalizer.md#6-complementary-case-and-arithmetic). The spaces $U,E$ and their duals have at most $n$ elements each. Linear maps can be tested as function tables with at most $n$ entries in sets of size at most $n$, and bases found by bounded search. All orbit and component lists are bounded by the sizes of their point sets. The exceptional planes and triples in the proof use only $\mathbb F_2$, the displayed four-element extension and matrices of fixed sizes. In particular no search through representation tables, catalogue tags or length-unbounded paths enters this implication in $I\Sigma_1$.

The outstanding case still requires treating the possible nontrivial quadratic action with displacements extending outside $V$. This restriction does not supply an ambient indexed witness by itself.
