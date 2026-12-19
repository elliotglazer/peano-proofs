# Separating the binary incidences at distance eight

Assume the distance-eight hypotheses of [MS-eight-frattini](MS-eight-frattini.md) and take $q=2$. This note and [MS-eight-fixed](MS-eight-fixed.md) treat the last fixed central layer. We use **all** transports through one incidence, including the possibility that two vertices give the same subgroup $X$ and different actions of their perfect groups. The separation proved here concerns actual subgroups of $T$.

For a vertex $a$ use
$$
 V_a=[Q_a,L_a],\quad X_a=\Omega_1 Z(Q_a)=U_a\times Z_a,\quad
 A_a=R_a X_a,\quad I_a=C_{Q_a}(A_a),\quad
 J_a=J_a(b),\quad C_a=C_{Q_a}(J_a).
$$
Here $b$ is active at $a$ through the given incidence, $R_a=[W_a,L_a]$, $H_a=[R_a,Q_a]$. Independence of $J_a$ follows from (289). At this incidence $K=\Omega_1 Z(T)$, $P_a=[X_a,T]$, $P_b=[X_b,T]$. Thus
$$
 K=P_a\oplus Z_a=P_b\oplus Z_b,\qquad P_b=H_a,\quad P_a=H_b.
$$
We reserve $D_a$ for $C_{Q_a}(L_a)$ as before, and introduce a different centralizer
$$
                     Y_a=C_{Q_a}(V_a).
$$

## 1. The central decomposition at a vertex

We claim
$$
 C_a=A_aY_a,\qquad Q_a=V_aY_a,\qquad
 Y_a\cap J_a=X_a,\qquad [Y_a',L_a]=1.                              \tag{298}
$$
Suppress $a$ for this step. Since $J=(V\cap J)X$, the subgroup $Y$ lies in $C$. By (285), (290) we have $Q=VC$ and $[V,C]\le UH$. We first strengthen the latter bound to $[V,C]\le H$.

For this use the two continuations $a,b,c$ giving (288), where $a=3$ on the path used there, and all their transports about $a$. Recall $A_c\le Q$. We have $C\le Q_b$ since $X_b\le A$, and $C\le Q_c$ since $X_c\le A_b\le J$. In each case we used the centralizer of the corresponding $X$ inside the incidence. Thus for $w\in A_c$
$$
                       [w,C]\le H_c\le U_b\le A.
$$
Write $w=v_w c_w$ with $v_w\in V$, $c_w\in C$. Then $[c_w,C]\le A$ by (290). The group $C'$ is fixed pointwise by $L$, since $[C,L]\le A\le Z(C)$. It follows that $[c_w,C]\le Z$, first by the absence of fixed vectors on $A/X$ and then by the decomposition of $X$. We now have $[w,C]\le X\cap U_b=P_b$ by (290), (264). Hence $[v_w,C]\le UH\cap Z=H$.

The images of these $A_c$ in $Q/I$ span the two copies of the fixed plane for the specified incidence by (288) and its proof. Their transports span $Q/I$. Since $C\le I$ and $V\cap I\le J$ centralizes $C$, this proves the claimed strengthening.

For $z\in C$, the commutator $[z,-]$ is now a binary map from $V/(V\cap I)=U^{\oplus2}$ to $H$, fixed modulo the subspace of maps supplied by $A$, since $[C,L]\le A$. This subspace is an $L$-submodule. The whole Hom space is a direct sum of dual columns, hence every quotient has no fixed vectors. Indeed a direct sum of simple modules is semisimple, by successively adjoining simple summands outside a given submodule to form a complement. Thus $z$ can be multiplied by a member of $A$ to centralize $V$. This gives $C=AY$ and $Q=VY$ as $A=RX$, $R\le V$ and $X\le Y$. Finally $Y\cap J\le C\cap J=A$, and $C_A(V)=X$ by (275). The last assertion follows from $Y'\le C'$. This proves (298).

## 2. Coupling an active pair

The following common subgroup will be useful:
$$
 Y_*=Y_a\cap Y_b,\qquad
 Y_a=X_aY_*,\quad Y_b=X_bY_*,\qquad
 T=(V_aV_b)Y_*,\quad [V_aV_b,Y_*]=1 .                              \tag{299}
$$
All groups in the products here are normal in $T$. First $Y_a$ centralizes $J_a$, so it centralizes $X_b$ and $A_b$ and lies in $I_b$. In particular $T=V_aQ_b=V_bQ_a$ by (261), (298). Also $I_b=J_b Y_b$ by (285), (298).

For $y\in Y_a\cap V_b$ we have $y\in I_b\cap V_b\le J_b$. Its image in $J_b/A_b$ is fixed by $V_a$, whose image at $b$ is the full additive radical. This fixed space is $A_aA_b/A_b$ by the calculation of (286). Hence $y\in A_aA_b\le J_a$, so $y\in X_a$ by (298). Consequently
$$
           [Y_a,V_b]\le Y_a\cap V_b\le X_a,\qquad
           [Y_a,V_b]\le[J_b,V_b]\le X_b ,
$$
the second bound using $I_b=J_bY_b$. Therefore $[Y_a,V_b]\le K$, and the same statement holds on interchanging the letters.

Write $z\in Y_a$ as $j e$ with $j\in J_b$, $e\in Y_b$. Then $[j,V_a]\le K$ because $[z,V_a]=1$. The same fixed-space calculation gives $j\in A_a A_b$. Also $[j,V_b]\le K$ as $[e,V_b]=1$. Reducing the latter assertion modulo $X_a$, using $[A_b,V_b]\le H_b\le X_a$, shows that the $A_a$ component of $j$ lies in $X_a X_b$. Indeed this is the inverse image of the fixed line of the radical on $A_a/X_a$ by (264). Hence $j\in A_b$. Now $[j,V_a]\le K$ on $A_b$ gives $j\in X_b X_a$ by the same argument. This proves $Y_a\le X_a Y_b$ and thus $Y_a=X_a Y_*$. The reverse equality is symmetric. Finally $T=Q_aQ_b$ and $X_a=U_aK$, $X_b=U_bK$, with $U_a\le V_a$, $U_b\le V_b$ and $K\le Y_*$. This proves (299).

Two consequences are
$$
     J_a\le V_b Z(Y_b),\qquad U_a\le V_b',\qquad
                    [Y_a,V_b]\le P_a .                             \tag{300}
$$
Indeed $J_a\le Q_b$ by centralization of $X_b\le A_a$ and $[J_a,Y_*]=1$. Thus $J_a$ centralizes $Y_b=X_bY_*$ and (298) gives the first assertion. The second follows from $J_a'=U_a$, and the last from (299).

## 3. The alternating map on the outer layer

For any vertex, with subscripts suppressed, consider
$$
        V/(V\cap I)=Q/I=U\oplus U,\qquad
                     A/X=U^\vee .
$$
Commutators and squares on $V$ induce respectively an alternating bilinear map and its quadratic refinement between these spaces. Indeed $V'\le\Phi(V)\le A$, $[J,Q]\le X$, and $J$ is generated by elementary abelian subgroups with $J'\le X$, whence $J^2\le X$. These maps are equivariant for $\mathrm{SL}(U)$.

The square on either single summand is zero, since the stabilizer of a nonzero vector has no nonzero fixed covector. In a basis with this vector first, the last two coordinates are acted on by $\mathrm{SL}_2(2)$ and the additions into the first coordinate exclude the remaining covector. Thus the commutator vanishes on each single summand. Its cross term is nonzero by (292). With $\wedge$ denoting the identification of $\bigwedge^2 U$ with $U^\vee$ by a volume form, the commutator is
$$
                ((u,v),(x,y))\longmapsto u\wedge y+x\wedge v .    \tag{301}
$$
Indeed the equivariant cross term vanishes on $(u,u)$ by the same stabilizer test. On a pair of distinct basis vectors, the common stabilizer fixes only the covectors annihilating their plane. Transitivity on independent pairs, the binary field and nonvanishing give the asserted formula. In particular the map has zero radical.

For elements of $Q$ decomposed by $Q=VY$, their commutator is the product of the commutator in $V$ and one in $Y'$. The latter is fixed by $L$ and its intersection with $A$ lies in $Z$. Hence **commuting elements of $Q$ are orthogonal for (301)** on $Q/I$, without any assertion that $Q'\le A$.

## 4. A different pair through the same incidence

Every transport $i$ of $a$ through the incidence with $X_i\ne X_a,X_b$ is inactive both at $a$ and at $b$ by uniqueness of the active group, proved in [MS-eight-pairs §2](MS-eight-pairs.md). We claim
$$
                X_i\le Y_*,\qquad
               (V_aV_b)'\le Y_i'\le C_{Q_i}(L_i).                 \tag{302}
$$

First use (272) at $a$. Since $|X_i:K|=2$, choose a representative $x=u d$ of its nontrivial coset, with $u\in U_a$ and $d\in D_a\cap B_a$ in that formula. Then $[d,T]\le Z_a$ by (259), $[d,L_a]=1$ and $M_a=L_a Q_a$. If $u\notin P_a$, the projection of $[x,T]$ to $P_a$ covers $P_a$. But $[x,Q_a]\le Z_a$ is nontrivial, as otherwise the involution $x\in Q_a$ would belong to $X_a$ and hence $X_i=X_a$. This would give $|[X_i,T]|>4$, impossible. So $u\in P_a$ and $x$ centralizes $V_a\le L_a$. This proves $X_i\le Y_a$ and likewise $X_i\le Y_b$.

Write $S=V_a V_b$, $Y=Y_*$. Then $S\le Q_i$ by centralization of $X_i$. By (299),
$$
               Q_i=S(Y\cap Q_i),\qquad T=SY,\qquad [S,Y]=1 .
$$
On $Q_i/I_i=U_i\oplus U_i$ the image of $S$ is fixed pointwise by the full radical, since $Y$ induces that radical. Thus its image is in $P_i\oplus P_i$. The image of $Y\cap Q_i$ maps onto the entire quotient by $P_i\oplus P_i$. These two images are orthogonal for (301). This forces the image of $S$ to be zero. Indeed test $(u,v)\in P_i\oplus P_i$ first against a vector with first coordinate in $P_i$ and second coordinate outside, reducing the result modulo $\bigwedge^2 P_i$ to obtain $u=0$. Interchanging the coordinates gives $v=0$.

We have proved $S\le I_i=J_iY_i$. With $j$ active at $i$, its image modulo $A_iY_i$ lies in the fixed space of the full radical on $J_i/A_i$, since $Y$ centralizes $S$. This image therefore comes from $A_j$ by (286), giving $S\le A_i A_j Y_i$. Now $A_i A_j$ is abelian by (277) and is centralized by $Y_i$ since it lies in $J_i$. This proves (302) by (298).

In particular $(V_aV_b)'\cap K\le Z_i$ for every such $i$. The restriction to **different** $X$-groups is important. Distinct vertices through the incidence can have equal $X$.

## 5. Intrinsic subgroups when the $X$-group is repeated

Suppose $X_i=X_a$. Then $Q_i=Q_a=C_T(X_a)$ and $P_i=P_a$. Moreover $b$ is active at $i$: activity at $b$ depends just on $X_i=X_a$, and reversal preserves activity by (261). Hence $H_i=P_b=H_a$.

We prove further that
$$
           I_i=I_a,\qquad C_i=C_a,\qquad U_i=U_a,\qquad
        N:=C_{I_a}(C_a)=C_{I_i}(C_i)=J_a Z(Y_a)=J_i Z(Y_i).        \tag{303}
$$
These are group equalities and do not assume equality of $Z_i$ and $Z_a$.

Suppress $a$. An element $x\in Q$ lies outside $I$ exactly when there are $y,z\in Q$ such that
$$
                        1\ne [[x,y],z]\in H .
$$
For $x\in I=JY$, the $J$ component has all its commutators with $Q$ in $X$. Thus all such triple commutators lie in $Y'$. This subgroup is fixed by $L_b$ as well as $L_a$, since $Y'=Y_*'=Y_b'$ by (299), and hence misses $H=P_b$. For $x\notin I$, choose $y\in V$ making $[x,y]$ nonzero in $A/X$ by (301), and then $z\in V$ detecting that nonzero image by (275). This gives the stated criterion, intrinsic in $Q,H$.

For $x\in I$ one has $x\notin C$ precisely when some $[x,y]$ with $y\in I$ is a nonidentity member of $P_a$. For $x\in C=AY$ such commutators lie in $Y'$ and miss $P_a$. Otherwise write $x=j e$ with $j\in J\smallsetminus A$, $e\in Y$. On the two dual summands of $J/A$ in (284) and (286), both individual summands have zero internal commutator, and the cross term is a nonzero equivariant alternating map
$$
                    U^\vee\times U^\vee\longrightarrow U .
$$
Indeed if the inputs are equal then their stabilizer fixes no nonzero member of $U$. For independent inputs the common stabilizer fixes their common kernel, and nothing outside it. Hence the cross term is the dual wedge map by the same argument as (301). It follows that $[j,J]$ contains a plane of $U$, which meets $P_a$ nontrivially. Since $[Y,J]=1$, this proves the criterion. Finally $I=JY$, $C=AY$, $[J,A]=[J,Y]=1$ and $A\le J$ yield $C_I(C)=J Z(Y)$, with derived group $U$. Both criteria apply verbatim at $i$, proving (303).

## 6. Verification and scope

The next note compares the projections of $X_a$ onto $U_a$ on a specific subgroup by using (303). It also supplies the source references for the binary center question. At this stage the following distinctions matter.

* The lower central series of $Q_a$ has not been identified with that of $V_a$. The tests in §5 require commutator values **inside** the two specified planes. The equalities $Y_a'=Y_b'$ and $[Y_a',L_a]=[Y_a',L_b]=1$ separate any contribution from the other factor.
* In §4 the group $Y\cap Q_i$ need only cover the quotient by the two planes in the outer layer. The reduction of the wedge map modulo $\bigwedge^2 P_i$ works even if both lifts have arbitrary components in the planes.
* Formula (303) gives the same $N$ at repeated $X$. No equality of $J_a,J_i$, of $V_a,V_i$ or of the two coordinate projections onto $U_a$ is asserted. In particular, proving $Z_i=Z_a$ by assuming uniqueness of a complement in $K$ would be unjustified.
* The tests use only binary maps on three-dimensional spaces, fixed subgroup products, and bounded quantification over $T$ and the local groups. A computation on automorphism lists is not needed.

Local SHA-256 inputs follow.

```
MS-eight-pairs.md CC0AA9C3E46FD7ABBD96DF9CEC8C9491F5CF6AEAAE86A8953AD550AE927F778F
MS-eight-binary.md F28A864664296B9C265F516754CD2A808E689E35606BB64761BBDC294026760D
MS-eight-layers.md 6826EB1928D774F42A6576D337BDB01ACDD224096CB51A12B6401D1B6B62C3FC
MS-eight-residual.md E92FF272D9EA616E98D8B58C93356E7E458608ED6082AAA88FC98871BF601D79
MS-eight-frattini.md 70B9BDF451DD5134AD9A77C04324EE5E535FFECC5C5A3F4154D53A3993BC4E89
MS-linear-eight.md 2BEBFAD185CBBE6F30FEDFA296926A033752B8A975074719029F7630B866491C
```
