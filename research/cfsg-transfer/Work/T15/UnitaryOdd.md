# T15.V. The extra unipotent subgroup in odd unitary dimension

## 1. The odd model

Put $S=\operatorname{PSU}_{2r+1}(q)$, $q=2^f$, $r\ge6$, and retain $k,l,R,A,d$ from [Hermitian](Hermitian.md). Use the two paired $r$-spaces with one additional middle coordinate of norm one. In the upper radical $L$ of the three blocks $r,1,r$ from [Roots §7](Roots.md), the central top block is $A$, and
$$
           L/A=Z=l^r,\qquad
           \operatorname{sq}(x)=xx^*,\qquad
           [x,y]=xy^*+yx^*.                                    \tag{55}
$$
Use the column in the first-middle block as coordinate $x$. These equations follow by block multiplication. In particular every involution in $L$ belongs to $A$. The pointwise centralizer of $A$ in $\operatorname{Aut}(S)$ has normal Sylow group $L$ and cyclic odd quotient acting faithfully by norm-one scalars on $Z$. Indeed as in [UnitaryEven §2](UnitaryEven.md) the common image and kernel give the flag, testing all rank-one directions kills the field change and forces the outside diagonal blocks to be the same scalar of norm one. The middle entry is a norm-one scalar also and only the ratio remains projectively. Its action on $Z$ is this ratio. In particular $O(C_{\operatorname{Aut}(S)}(A))=1$, since an odd normal subgroup centralizes $L$.

A Sylow group of $S$ is $L$ extended by the upper unitriangular group of $R$, by the order formula. Any elementary subgroup meets $L$ inside $A$, so (50) again gives maximum rank $d$, with equality just for conjugates of $A$. Every involution lies in one such radical by extending the image to a maximal totally isotropic space in its perpendicular. Its kernel then contains the perpendicular of that maximal space. The outer bound in [Hermitian §2](Hermitian.md) works here too. On the fixed symmetric space in odd dimension the distinguished vector is nonsingular since the alternating form $b+\ell\otimes\ell$ must be degenerate in odd dimension. The isometry group acts faithfully on its nondegenerate alternating perpendicular of dimension $2r$.

## 2. Projected covers

As in [Hermitian §5](Hermitian.md) it suffices to exclude a perfect central extension by a group of order two. Pull back the diagonal special group $R$ and lift it as there, and take its invariant elementary section $A'$ in the preimage of $A$. The subgroup $A'$ centralizes the preimage of $L$. Indeed the remaining commutator gives an invariant binary pairing $A\times Z\to\mathbf F_2$, zero since $A$ is irreducible and $\dim A>\dim Z$. Quotient that preimage by $A'$. It is a central extension of $Z$ by the order-two kernel. Its commutator pairing is zero. A binary bilinear invariant pairing on the natural module is constant on ordered independent pairs and hence zero by addition with a third independent vector. Dependent pairs then follow by addition. The square map is an invariant functional, also zero.

The elementary extension of $Z$ by a fixed line splits equivariantly by [Algebra §1](Algebra.md) on the dual, which is the ordinary dual over $l$ followed by the binary field trace. Its special action is natural precomposed with inverse transpose. The lifted complement together with $A'$ therefore gives a subgroup mapping isomorphically to $L$ and normalized by the lifted $R$. Use its upper unitriangular complement and transfer on the central involution as in Hermitian §5. This excludes the cover, and every projected component of the indicated type is simple.

## 3. The two starting situations for shears

Use $H_i,X_i,M_i,K_i,Q_i,R_i,U_i$ for the involution centralizer, its odd quotient, normal component, canonical lift, projected centralizer, full preimage and odd kernel, respectively. We will use the following common configuration at a label $b$, with $M_b\simeq S$. In $H_b$ there is a lifted elementary $E=T\oplus A$ projecting onto $Q_b\times A$ with $T\simeq Q_b$ elementary of rank $h$, containing $b$, $1\le h\le f$. Write $b$ for the vector in $T$ and take $\lambda:T\to k$ additive injective with $\lambda(b)=1$. The normalizer of $E$ induces all shears
$$
       t+Y\longmapsto t+Y+\lambda(t)X,\qquad X\in A,            \tag{56}
$$
preserves $A$ and has these shears as its entire kernel on $A,E/A$. The induced special action on $A$ fixing $T$ is the one from $R$.

* If $G$ is nonabelian simple and $r_2(Q_b)=1$, then $Q_b=\langle\bar b\rangle$ by [Roots](Roots.md). Take $T=\langle b\rangle$. The argument of [UnitaryEven §§1–2](UnitaryEven.md) up to the full shear assertion uses just the elementary equality case of §1 here, the orbit calculation on the Hermitian matrices and [HermitianLines](HermitianLines.md). For an outer displacement use the $r$ hyperbolic pairs over $k$ in the alternating perpendicular to the distinguished vector. All conclusions on the induced action on $E$ hold, including $E\cap b^G=b+A$. The later centralizer calculation is replaced by §4 below.
* In the singleton higher-rank situation of [UnitaryCrossing §1](UnitaryCrossing.md) with the present odd type and no internal labels, its §2 through the two decompositions applies using §1 here and [UnitaryInternal §5](UnitaryInternal.md). The next alignment and shear argument in that §2 requires only the special action on $E$, (54), the rank-orbit counts and HermitianLines. Hence (56) holds, $2\le h\le f$, $\Delta\cap E=E\setminus A$ and (24) holds. For every $t\in E\setminus A$ the conclusions of the first paragraph of UnitaryCrossing §3, including (29), still apply because (54) holds in both parities. Here $b$ plays the role of $d$ in (15).

## 4. The full kernel and its Sylow lift

Put $B=N_G(E)$ and let $J$ be the preimage in $B$ of the shears (56). Thus $J\lhd B$. In the projected group at $b$, $C_G(E)$ maps onto $C_{X_b}(\bar E)$ by fixed odd fibers for $E$, or by adjusting the transported lift using the odd kernel. It contains the lifts of the radical $L$ centralizing $E$, since elements above its projection can be adjusted by this argument. The projected centralizer contains $\bar T\times L$ normally with cyclic odd quotient acting faithfully by norm-one scalars on $Z$, by §1 and the action kernel $Q_b=\bar T$. Thus
$$
               I=O(C_G(E))=C_{U_b}(E)
$$
and in $C_G(E)/I$ there is a unique Sylow group $\bar T\times L$. It is characteristic there. Conjugation by $J$ on its quotient by the image of $E$, identified with $Z$, preserves $xx^*$ pointwise as a function of $x$, by (55) and the fixed action on $A$. An additive bijection with this property is multiplication by a norm-one scalar. Indeed it sends every nonzero vector to such a multiple of itself and the sum of two independent vectors forces equal multiples, giving the general case by a third vector.

The homomorphism from $J/I$ to these scalars has kernel a 2-group by its restriction to $C_G(E)/I$ and the 2-group shear quotient. Its image is odd, so the kernel is the unique Sylow group of $J/I$. Lift to $Q\in\operatorname{Syl}_2(J)$ containing $E$. It is unique up to $I$-conjugation, so all operations of $B$ on $E$ lift to $N_B(Q)$, and $I\cap N_B(Q)$ centralizes $Q$. In $Q$ use actual names $T,L$ for the lifted two factors in $C_Q(E)$, identified through the odd projection at $b$. Thus
$$
            C_Q(E)=T\times L,\qquad Q/(T\times L)\simeq A
$$
by evaluation of a shear at $b$. Also $Q\le C_G(A)$. The lifted actions of $R$ projecting to the pure special blocks in $M_b$ normalize $Q$ after the indicated adjustment by $I$. They act as the natural group on $Z$, the Hermitian group on $A$ and the trivial group on $T$.

## 5. Splitting off the shear parameters

The group $Q$ acts trivially on $C_Q(E)/E=Z$. Its commutator with $L$ modulo $A$ defines a binary bilinear map
$$
                        A\times Z\longrightarrow T .
$$
Indeed $E/A$ is central in $Q/A$, $[L,L]\le A$ and the first argument factors through the shear parameter. Equivariance under the lifted special group forces zero by irreducibility and dimension as in §2. Thus $(T\times L)/A$ is central in $Q/A$. The new commutator on the shear quotient is an equivariant binary bilinear map $A\times A\to T\oplus Z$. The first part is zero by [Hermitian §3](Hermitian.md). For the natural part test $vv^*,ww^*$ with independent vectors. Their stabilizer fixes no nonzero natural vector by the complementary transvections and independent norm-one scalings of the two lines with determinant correction. The dependent case follows by the span argument of Hermitian §3. Squaring modulo $A$ is now an equivariant additive map $A\to T\oplus Z$, again zero. Thus $Q/A$ is elementary and the lifted special group acts on it through $R$. In fact any two lifts of a fixed pure special block differ by an element of $I$ centralizing $Q$, by projection at $b$ and the normalizer of $E$.

We need an $R$-equivariant complement to $T\oplus Z$ in $Q/A$. First quotient out $Z$ and split off $T$ by [Hermitian §4](Hermitian.md). In the inverse image of the resulting copy of $A$ we have an extension of $A$ by $Z$. The determinant-one diagonal group $D$ with norm-one entries has odd order. It has a unique invariant complement. Indeed existence follows by averaging a projection, and there are no $D$-maps $A\to Z$. To check the latter, extend binary scalars to $l$ and use the characters of $D$. On $Z$ they are powers $2^a$ of single-coordinate characters. On $A$ they are powers $2^a$ of ratios of two coordinate characters, including the trivial character, by extending Hermitian matrices to the full matrix space as in HermitianLines §1 and using all embeddings of $k$. These cannot be equal. The exponent vectors are taken modulo $q+1$ and modulo adding a constant vector, and there is a spare coordinate. The same is true on $D_{ij}=\{g\in D:g_i=g_j\}$. Merge the two positions. The determinant relation now has weight two on the merged position and weight one elsewhere. There is still a spare unmerged coordinate since $r\ge6$. No single nonzero coordinate can equal a difference supported on two distinct positions or zero. Hence the $D$-invariant complement is also the unique $D_{ij}$-invariant one. Each elementary $1+aE_{ij}$ commutes with $D_{ij}$, so preserves the complement. This proves invariance under $R$.

Call its preimage $V$. Commutation gives an equivariant binary bilinear map $A\times Z\to A$ from $V/A$ and $L/A$, since $[V,L]\le A$. It vanishes. On $vv^*,x$ with $v,x$ independent the output is supported on the two-space and has form $\alpha vv^*+\beta xx^*$ by norm-one scalings of $v$ and the stabilizer. The coefficients are constant by transitivity. Comparing $x,y,x+y$ for $v,x,y$ independent first gives $\beta=0$ by an off-diagonal term and then $\alpha=0$. Dependent arguments follow by addition. Thus $[V,L]=1$. By Hermitian §3 the commutator of $V$ is zero and its square is a scalar times the identification $V/A\to A$. The scalar vanishes by the four-position lift of [UnitaryEven §3](UnitaryEven.md). The pure special lifts act through $R$ on $V$ as observed above. We have proved
$$
 Q=(VL)\rtimes T,\quad V\cap L=A,\quad [V,L]=1,\quad
 \dim V=2d,\quad V\text{ elementary},\quad [v,t]=\lambda(t)[v,b] .
                                                               \tag{57}
$$
Here $[v,b]$ identifies $V/A$ with $A$. Write coordinates $(a,x,t)$ on $Q/A$ using $V/A,Z,T$. The square in $A$ is
$$
                           \lambda(t)a+xx^*.                 \tag{58}
$$
In particular every involution of $VL$ lies in $V$. An elementary group in $Q$ meeting its complement intersects $V$ in at most $A$ and has rank at most $d+2fr+h<2d$. Hence $V$ is characteristic in $Q$, $A=Z(Q)$ by the nondegenerate commutators in (55) and (57), and $VL=C_Q(V)$.

## 6. Bounds

All new groups lie in normalizers or centralizer quotients of the given table. The numbers $q^{r^2}$ and $q^{2r}$ are bounded by the order of the component via $L$. Scalar extension for the diagonal weights uses the coefficient field $l$ of order $q^2$, and determinants and character exponents are finite lists modulo $q+1$. Additive actions, complements and subspaces use binary dimension at most $2d+2fr+h$ in (57). These are bounded operations of [Part I](../../OddOrder/01-arithmetic.tex) as in [Hermitian §6](Hermitian.md).

