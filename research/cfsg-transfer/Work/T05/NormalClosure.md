# T05.N. Passing from simple groups to an arbitrary ambient group

We use $x^g=g^{-1}xg$, $[x,g]=x^{-1}x^g$, and $\mathcal I(Q)=\{x\in Q:x^2=1\}$, including the identity. Write $O$ for the odd core. All claims below have the uniform finite interpretation in §7. The proof expands and in part replaces [StrongLocal §§2–3](../../HighRank/lifting/StrongLocal.md) and [StrongStructure](../../HighRank/lifting/StrongStructure.md). In particular §3 proves the pointwise automorphism test without identifying **any** simple group with abelian Sylow group.

## 1. Two statements and their exact simple input

Let $G$ be finite, $P\in\operatorname{Syl}_2(G)$, $A\le P$ abelian, strongly closed in $P$ with respect to $G$. Thus $a^g\in P$ implies $a^g\in A$ for $a\in A$, $g\in G$. The following implication uses this simple input, denoted by S.

> In a nonabelian simple table $L$, if $1\ne V\le R\in\operatorname{Syl}_2(L)$ is abelian strongly closed, then either $R=V$ is elementary abelian, or $L$ is $\mathrm{Sz}(q)$ or $\mathrm{PSU}_3(q)$ with $V=Z(R)=\mathcal I(R)$ of order $q$, as in [II.2](../../Embedding/02-models.tex). The fields have $q=2^n$ with $n\ge3$ odd for Suzuki and $n\ge2$ for unitary.

**N1 (local form).** For every $A\le H\le G$, write $Y=H/O(H)$, $D=O_2(Y)$, $T$ a Sylow $2$-subgroup containing the image of $A$. Identify $A$ with this image. A component means a subnormal quasisimple group. Call one moving when $[A,J]\ne1$. Then
$$
 A=(A\cap D)\prod_{J\ {\rm moving}}(A\cap J),\qquad
 Y=\left(\prod_{J\ {\rm moving}}J\right)N_Y(A).
 \tag{N1}
$$
Here $A\cap D\triangleleft Y$ and $A$ normalizes every component. For each moving $J$ put $Q=T\cap J$, $Z=Z(J)$. The quotient $J/Z$ has one of the forms in S, and
$$
 A\cap J=\mathcal I(Q)\quad\text{is elementary abelian},\qquad
 Z=[Q,A\cap J]\le A .
 \tag{N1a}
$$
In particular $J$ is simple except possibly over $\mathrm{Sz}(8)$, where $Z$ is elementary abelian of order at most four. The action of $A$ on $J$ is precisely the inner action of $A\cap J$. There is no restriction here on the types of components centralized by $A$.

For N1 one need only have S at the moving simple quotients of $Y$ with $V$ the image of $A\cap J$. With $A$ elementary one need only have the elementary version of S there. With $A\le Z(P)$ one need only have its central version there. In particular for $H<G$ in a simple induction these are strictly smaller section tables. No conclusion about $G$ is used to perform this step.

**N2 (generated subgroup).** Put $K=\langle A^G\rangle$, $X=K/O(K)$, $S_2=(P\cap K)O(K)/O(K)$ and $A_*=AO(K)/O(K)$. Then
$$
\begin{gathered}
 G=K N_G(A), \qquad K=\langle A^K\rangle,\qquad
 X=Z(X)J_1\cdots J_k,\qquad O_2(X)=Z(X),\\
 A_*=Z(X)\mathcal I(S_2),\qquad
 \mathcal I(S_2)=\Omega_1(S_2)\quad\text{elementary abelian}.
\end{gathered}
\tag{N2}
$$
The product is central. Its $J_i$ are exactly the components and satisfy N1a. In the absence of a nonsimple component $\mathcal I(S_2)\le Z(S_2)$. The exceptional kernel statement is an upper bound only. Neither (N1) nor (N2) assumes existence of any of the covers. The statements include $A=1$, $H=G$ and the empty product.

## 2. Preliminary group arguments

Any two conjugates of $A$ lying in one $2$-subgroup coincide. Conjugate the latter subgroup into $P$ and use strong closure and order on both. In particular any $2$-subgroup containing $A$ normalizes it and inherits strong closure there. Centrality in $P$, when given, also transfers. Match two copies in $C_G(B^g)$ to see that $N_G(A)$ induces every conjugation $B\to B^g$ for $B,B^g\le A$. Indeed $A,A^g$ are $2$-subgroups of that centralizer by commutativity and may be placed in one Sylow subgroup by conjugating one of them there. When $A\le Z(P)$ the same proof works for $B,B^g\le P$.

For the passage to $Y$, choose a Sylow subgroup of the preimage of $T$ containing the actual $A$. It maps bijectively to $T$. Any conjugated element above $T$ of $2$-power order can be put in this Sylow by $O(H)$, by Sylow conjugacy and deletion of a final Sylow factor in a conjugator. This proves strong closure in $T$. The analogous simultaneous adjustment lifts any member of $N_Y(A)$ to $N_H(A)$ with the same action on $A$, by matching the two complements to $O(H)$ in $AO(H)$. For centralizers of any subgroup of $A$ the identical argument matches the copies pointwise since projection on either is injective.

Here are the component facts used, with the argument of [B5, §§1 and 3.1](../../B5/Components.md). A proper normal subgroup of a quasisimple group is central, by projecting to its simple quotient and taking commutators. A component $J$ either lies in or centralizes a normal subgroup $B$ of $Y$. Indeed if $J\not\le B$ and $J\triangleleft Y$, each $b\in B$ acts on $J$ by a homomorphism $j\mapsto j^{-1}j^b$ into $J\cap B\le Z(J)$, trivial by perfectness. Otherwise apply induction to a proper normal $M$ of $Y$ containing $J$ to see that $[J,M\cap B]=1$. Then $J^b$ too centralizes $M\cap B$ and $j^{-1}j^b$ belongs to $Z(M\cap B)$, so again vanishes by perfectness. Distinct components commute by the same dichotomy and restriction of subnormal chains to an intermediate group containing their bottom. In detail take a proper normal overgroup of one component and descend if it contains the other. Otherwise apply the dichotomy. If one component is itself $Y$ a nontrivial perfect subnormal subgroup is all of $Y$ by the proper normal subgroup property.

Subnormal $2$-subgroups and odd subgroups lie in the respective cores by successively taking characteristic cores up a subnormal chain. Thus $Z(J)$ is a $2$-group in $D$ since $O(Y)=1$. The components centralize $D$. Write $E$ for their product. Conjugation permutes them, and $E/Z(E)$ has direct simple coordinates $J/Z(J)$, since a product is central if and only if its factor at each $J$ centralizes $J$. We need
$$
 C_Y(DE)\le Z(D).
 \tag{3}
$$
Write $B=C_Y(DE)$, $Z_1=Z(DE)=Z(D)$, the latter equality following from $Z(E)\le D$. If $B/Z_1\ne1$, choose a least nontrivial subnormal subgroup of this quotient, necessarily simple. Its preimage $U$ is subnormal in $Y$. In the cyclic prime case $U$ is abelian with central $2$-subgroup $Z_1$, hence either $U\le D$ or its odd part contradicts $O(Y)=1$. The first case gives $U\le B\cap D=Z_1$. In the nonabelian case $U=U'Z_1$, so $U'$ is perfect and a component of $Y$ inside $B\cap E\le Z_1$, impossible. This proves (3).

In the argument below a central involution of a Sylow subgroup of a group $W$ with $O(W)=1$ which is noncentral in $W$ has a distinct conjugate in that Sylow subgroup. By [III.1, isolated-involution theorem](../../RankTwo/01-isolation.tex#L795) it has a distinct commuting conjugate. Move the latter into the given Sylow inside the centralizer of the first involution. We also use the odd index power formula for central elements. Given $Q\in\operatorname{Syl}_2(J)$ and a homomorphism $\pi:Q\to B$ with abelian image, write $t_i g=u_i(g)t_{i^g}$ on right cosets $Qt_i$. Then $g\mapsto\prod_i\pi(u_i(g))$ is a homomorphism by multiplication of the equations and permutation of the indices. On $z\in Z(J)\cap Q$ its value is $\pi(z)^{[J:Q]}$. Hence $\pi$ kills $Z(J)\cap Q$ if $J$ is perfect. This use requires no fusion hypothesis on $Q$.

## 3. Detecting the moving factors and their inner actions

Fix a component $J$, and set $Q=T\cap J$, $Z=Z(J)$, $L=J/Z$, $R=Q/Z$. Sylow intersection with a subnormal subgroup is Sylow by iteration along its chain. Thus $Q$ is the full preimage of $R$, and $R\ne1$ by [I.11](../../OddOrder/11-conclusion.tex) on odd order.

Suppose $a\in A$ moves $J$ to a different component. For $x\in Q$ we have
$x^{-1}x^a=(a^x)^{-1}a\in A\cap E$ by strong closure. As $x$ varies, the $L$-coordinates fill $R$, so $R$ is abelian. For a nontrivial coordinate the support consists of $J,J^a$ and $a$ must interchange them because it centralizes the element. Choose an involution in $R$. It has a distinct conjugate there by §2, and this can be achieved by $N_L(R)$ by matching the two Sylow subgroups in the centralizer of the target (both centralize it). Lift the involution to $x$ and the conjugator to $h\in N_J(Q)$. Conjugating $x^{-1}x^a$ by $h$ changes its $J$-coordinate alone and leaves the product in $T$. Hence the new element lies in $A$ too, contradicting the unique first coordinate prescribed by the second for an $a$-fixed pair. So $A$ normalizes every $J$.

Suppose $[A,J]\ne1$. An automorphism of $J$ trivial on $L$ is trivial by central displacement and perfectness. Also $[A,Q]\le A\cap J$ by strong closure. Put $V=(A\cap J)Z/Z$. If $V=1$, then $A$ acts trivially on $R$. Choose $a\in A$ whose induced action on $L$ is of order two, by taking a power. Form $W=L\rtimes\langle b\rangle$ where $b$ is an abstract involution acting as $a$. Its odd core is trivial, being contained in $L$ by the index two and normal there. The involution $b$ is central in the Sylow $R\times\langle b\rangle$, noncentral in $W$. By §2 it has a distinct conjugate $b^g$ in this Sylow with $g\in L$. A lift $h\in J$ of $g$ gives $a^{-1}a^h\in J$ with nontrivial image $b^{-1}b^g\in R$, so $a^{-1}a^h\in Q$. Then $a^h\in T$ and strong closure gives $a^{-1}a^h\in A\cap J$, a contradiction. This works even when $a$ has order greater than two.

Now $V\ne1$ is strongly closed in $R$ with respect to $L$ since elements mapping into $R$ already lie in $Q$. If $A$ was central in $P$ then $V\le Z(R)$. Apply S at precisely this point. For each $a\in A$ its action $\alpha$ on $L$ fixes $V$ pointwise and is trivial on $R/V$.

**Abelian case.** For any nonabelian simple $L$ with abelian Sylow subgroup $R$ at two, every automorphism $\alpha$ of $2$-power order centralizing $R$ is inner by a member of $R$. To see this, embed $L$ as the inner automorphisms and let $W=L\langle\alpha\rangle\le\operatorname{Aut}(L)$. Here $C_W(L)=1$, hence $Z(W)=1$, and $O(W)=1$ by intersection with $L$ and the $2$-power index. The intersection $\langle\alpha\rangle\cap L$ lies in $R$ because it centralizes $R$. Consequently $U=R\langle\alpha\rangle$ is abelian Sylow in $W$. Its normalizer controls fusion within $U$ by Sylow matching as above. The induced automizer is odd and acts trivially on $U/R$ because $W/L$ is cyclic. If $\alpha\notin L$, multiply its images under this odd automizer. The product is fixed, and its coset in $U/R$ is nontrivial by oddness. Take the involution power of the product. It is central in $U$ and has no other conjugate in $U$, contrary to §2. Hence $\alpha\in L$ and $\alpha\in R$. In our application $R=V$.

**Root group cases.** The groups of II.2 act faithfully on their Sylow subgroups at two, indexed by points. The subgroup $R$ fixes its point $i$ and acts regularly on the other points. The two-point stabilizer $F$ is cyclic, and the action on $R/V$ is by the following faithful scalars, with a generator or its inverse according to the conjugation convention.
$$
\begin{array}{c|c|c|c}
 L&R/V& |F| &\text{action on }V=\mathbf F_q\\ \hline
 \mathrm{Sz}(q)&\mathbf F_q&q-1&\lambda^{1+\theta},\
                     \theta=2^{(n+1)/2}\\
 \mathrm{PSU}_3(q)&\mathbf F_{q^2}&(q^2-1)/(3,q+1)&\lambda^{q+1}
\end{array}
\tag{4}
$$
These follow by conjugating the upper triangular matrices as in [II.2.9](../../Embedding/02-models.tex#L749). In the unitary row the first-coordinate multiplier on the lower of the two adjacent entries is $d^{2q-1}$ or its inverse, with kernel of order $(3,q+1)$ in $\mathbf F_{q^2}^\times$. The scalar actions on $V^\#$ are transitive. For Suzuki, $1+\theta$ is prime to $q-1$ since $\theta^2\equiv2$ there. For unitary the scalar subgroup has order $(q-1)(q+1)/(3,q+1)$ with relatively prime odd factors, and the norm kills exactly the second factor.

Correct $\alpha$ by a member of $R$ to fix a second point. This preserves both trivial actions, since $V=Z(R)$ and $R/V$ is abelian. The corrected automorphism fixes $F$ pointwise by faithfulness on $R/V$, so its displacement on $R$ is an $F$-equivariant additive map $R/V\to V$. For unitary it is zero by the nontrivial subgroup of order $(q+1)/(3,q+1)$ acting freely off zero on the source, trivially on the target (subtract the identity from a generator). For Suzuki an additive map has form $\sum_{j<n}c_j x^{2^j}$ by the polynomial root bound and counting binary linear maps. Equivariance requires $2^j=1+\theta\bmod(q-1)$ for some nonzero coefficient, impossible by the distinct one-digit and two-digit residues for $n\ge3$. The corrected automorphism fixes $R$ and a second point, hence every point, and so is trivial by faithful permutation action.

Thus $\alpha$ is inner by some $u\in R$. For $h\in J$ lifting any member of $F$, the element $a^{-1}a^h\in J$ projects to $u^{-1}u^{\bar h}\in R$. It belongs to $Q$, hence to $A\cap J$ by strong closure as before. Consequently $uV$ is fixed by $F$ and is trivial by (4). This step excludes inner elements outside $V$ without assuming $\alpha^2=1$.

In either case a lift in $A\cap J$ of the resulting member of $V$ has the same action on $J$ as $a$ by perfectness. Write the action by inner elements as $\rho_J:A\to V$, an epimorphism with kernel $B_J=C_A(J)$.

## 4. The full product and its normalizer

The subgroup $D_0=A\cap D$ is normal in $Y$ by strong closure since $D\le T$ is normal. Correct each $a\in A$ by elements of $A\cap J$ from §3, one at each moving component. The corrections centralize the other components. The remaining member of $A$ centralizes $E$, acts trivially on $D_0$ and on $D/D_0$ by $[A,D]\le D_0$. The subgroup of $Y$ with these three properties is normal and a $2$-group. Its image on $D$ acts by translations on every $D_0$-coset, hence is a $2$-group. Its kernel lies in $Z(D)$ by (3). Thus the remaining member belongs to $D_0$, proving the first equality in (N1).

Since $DE\triangleleft Y$ contains $A$, every conjugate $A^g$ can be put in $T\cap DE$ by $DE$. There it equals $A$ by strong closure and order. This gives $Y=DE N_Y(A)$. The subgroup $D$ normalizes $A$, and the components not moving centralize it. Moving components commute with these groups, proving the second equality in (N1). In particular the moving product is normal in $Y$ since it is preserved by $N_Y(A)$.

## 5. Central kernels

If $R$ is elementary abelian, $Q=(A\cap J)Z$ is abelian and transfer from $J$ to $Q$ kills $Z$ by §2. Thus $Z=1$ and N1a holds.

In the other two rows take an odd lift $h\in N_J(Q)$ of a generator of $F$ (raise a lift to a power killing its $2$-part and prime to $|F|$). By strong closure $h$ preserves $A\cap J$. Put
$$
 V_0=[A\cap J,h].
$$
This maps isomorphically onto $V$. Indeed on the abelian $2$-group $A\cap J$ averaging over $\langle h\rangle$ is defined since its order is invertible. It projects to the fixed group $A\cap Z$ by transitivity on $V^\#$, with kernel the differences (containment and order by the kernel of $h-1$). Thus $V_0$ is elementary abelian even for $A$ of higher exponent. In particular $A=B_J\times V_0$. The element $h$ normalizes $A$ since it preserves $A\cap J$ and centralizes $B_J$. It induces a cyclic group transitive on $V_0^\#$.

The commutators $[Q,V_0]$ are in $Z$ since $V=Z(R)$, and in $A$ by strong closure. Hence
$$
 Z_0=[Q,V_0]\le A\cap Z,\qquad
 Q/(V_0 Z)\times V_0\longrightarrow Z_0,\qquad
 (xV_0 Z,v)\longmapsto[x,v]
 \tag{5}
$$
is a binary bilinear pairing whose values span $Z_0$, elementary abelian since $V_0$ is. It is invariant under (4) since the output is central in $J$. In the unitary case it is zero by the same norm-kernel subgroup as in §3.

In the Suzuki case, use $Q/(V_0 Z)=\mathbf F_q$, $V_0=\mathbf F_q$ as in (4). Each scalar functional on the output gives an $\mathbf F_2$-valued form, uniquely expanded over the field in monomials $x^{2^i}v^{2^j}$ by the additive expansion in §3 in each variable. Invariance requires
$$
 2^i+2^j+2^{j+(n+1)/2}=0\bmod(2^n-1).
$$
Read the positions cyclically modulo $n$. Replacing an equal pair by the next digit decreases the number of digits without emptying the sum. A nonempty sum of distinct positions is zero modulo $2^n-1$ only for all $n$ positions, hence $n=3$. In this case the allowed terms are precisely the conjugates of $x^2v$. Squaring the form does not change it, so its expression is uniquely
$$
 \operatorname{Tr}_{8/2}(c\,x^2v).
 \tag{6}
$$

In the group $Q$ we have $Q'\le V_0Z$, $[Q',Q]\le Z$, and the commutator on $R$ in first coordinates $u,w$ is $uw^4+wu^4$. The class-three commutator identity gives the product of cyclic triple commutators equal to one here. For clarity, rewrite $xyz$ as $zyx$ times commutator factors, using $ab=ba[a,b]$ and successively swapping positions $12,23,12$ or $23,12,23$. The first order contributes the extra central factors $[[y,z],x]$ and $[[x,y],z]$, the second contributes $[[x,z],y]$, and the three ordinary pair factors agree since $Q'$ is abelian. This gives the identity. Applying (6) to the three first coordinates $x,u,w$ gives
$$
 \operatorname{Tr}_{8/2}
 \left(c\sum_{\rm cyc}x^2(uw^4+wu^4)\right)=0 .
$$
The sum is the determinant of the three rows of powers $1,2,4$. It is unchanged by squaring. Taking a binary basis makes it nonzero since a nonzero linearized polynomial of degree at most four cannot vanish on all eight elements. Hence $\operatorname{Tr}_{8/2}(c)=0$. The trace has rank one ($\operatorname{Tr}_{8/2}(1)=1$), and $Z_0^\vee$ maps injectively into its kernel by (6) because the values span. This proves $|Z_0|\le4$.

Finally $Z=Z_0$. In $Q/Z_0$ the image of $V_0$ is central. Thus $Q/(V_0 Z_0)$ is a central extension of the additive first-coordinate space $M=Q/(V_0 Z)$ by $Z/Z_0$. Its commutator is an invariant binary bilinear map into $\mathcal I(Z/Z_0)$. For a nonzero coordinate form the scalar generator on $M$ of order $e=|F|$ would require $2^i+2^j=0\bmod e$ by the same additive expansion. For Suzuki the order of $2\bmod e$ divides the odd number $n$, impossible since $e>2$. For unitary the order is $2n$, as $e>q+1$ and a proper divisor of $2n$ is at most $n$. A power equal to $-1$ could only have exponent $n\bmod 2n$, impossible again by $e>q+1$. Thus the extension is abelian. Averaging over $h$ on it projects onto $Z/Z_0$ because $M$ has no nonzero fixed vector. Composing this projection with $Q\to Q/(V_0 Z_0)$ and using §2 gives $Z/Z_0=1$. We obtain
$$
 Z=Z_0,\qquad A\cap J=V_0Z=\mathcal I(Q),\qquad Z=[Q,A\cap J].
$$
Indeed the preimage of $\mathcal I(R)=V$ is $V_0Z$, itself elementary. If $Z\ne1$ some element of $Q$ acts on $A=B_J\times V_0$ by a nonzero map from $V_0$ into $Z\le B_J$ added to the identity, of rank at most two. It fixes $B_J$ pointwise by definition. This also gives the precise shear used in the simple induction.

## 6. The normal closure

Every $A^g\le K$ is carried into $P\cap K$ by $K$, hence onto $A$. This proves $G=K N_G(A)$ and $K=\langle A^K\rangle$. Apply N1 with $H=K$. Since the moving product is normal, the first equality in N1 and generation by the conjugates give
$$
 X=D_0\prod_{J\ {\rm moving}}J,\qquad D_0=A_*\cap O_2(X).
$$
Here $D_0$ is central since it is abelian and centralizes the components. All component centers are in $D_0$ by N1a. Modulo $D_0$ the product is the direct product of the simple quotients, by the direct coordinate argument of §2. Consequently $D_0=Z(X)=O_2(X)$ since this quotient has trivial center and trivial normal $2$-core. No other component could commute with all these factors and $D_0$.

The Sylow subgroup $S_2$ contains $D_0$ and each $Q_i=S_2\cap J_i$. Its image in the direct product is the product of the $Q_i/Z(J_i)$ by Sylow orders. Each element of $\mathcal I(S_2)$ maps in every coordinate to a value supplied by $A_*\cap J_i=\mathcal I(Q_i)$, by S and §5. Hence the element itself belongs to $A_*$. This proves that $\mathcal I(S_2)$ is elementary abelian, and the reverse inclusion $A_*\le D_0\mathcal I(S_2)$ follows from N1. When all components are simple, each $\mathcal I(Q_i)$ is central in its Sylow factor by S, giving the stated centrality.

In particular if $O(G)=O_2(G)=1$ then $O(K)=O_2(K)=1$ by characteristicity. Now $K$ is a direct product of actual simple groups permuted by $G$ and $A=\mathcal I(P\cap K)$. No passage to actual components through an odd kernel in the general case has been made.

## 7. Arithmetic and witness boundary

For input order $m$, there are at most $3^m$ subgroup-section pairs with tables on least coset representatives, at most $2^m$ subgroups per table and at most $m$ strict steps per subnormal or generated-subgroup chain. Components can be tested by these lists, normality tests and quotient tables. Subnormal induction in §2 uses chain length or subgroup order in the fixed original group. The group $W$ used for detection has at most $2m$ entries, the group used for the abelian automorphism test is listed among at most $m^m$ maps (use $m=1$ separately). We invoke III.1 on these tables, without recursive use of S on them. Averaging uses orders of the finite operator images and inverses modulo the order of the abelian $2$-group, obtained by finite search. Field sizes in §5 are at most $m^2$, coefficients and forms are finite tables and the binary carrying has at most three initial terms. All these tests and inductions therefore use [I.1, Theorem 1.4](../../OddOrder/01-arithmetic.tex#L180).

The section inputs to N1 have representatives in $H$. For instance $J/Z(J)$ is represented by inverse images of $J,Z(J)$ in $H$. A list of images transports by composition with the representative bijection. For a presentation one transports generator images by the inverse and reindexes words and signed transitions by the forward map as in [T05.S §4](Simple.md). For an ambient assertion using $K_C(G)$ only when $H<G$, the pullback numerator then is proper. The implication here uses no $K_C(G)$, even at $H=G$. N2 classifies a central product in the stated quotient. It makes no claim of a catalogue answer on a nonsimple group or a lift of an individual presentation. Only naming all the simple groups with **abelian** Sylow group in S requires the further step beyond VI.1.3.
