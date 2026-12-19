# Excluding the separated attachments for odd classical components

## 1. Scope

Use the separation alternative of [Four, §§1–4 and 6](../standard/Four.md) for the conjugates $K_i$ of a perfect group $K$. We allow either an actual quasisimple group or a perfect lift with odd kernel $I=O(K)$ and quasisimple quotient $M=K/I$. Write $S=M/Z(M)$. Suppose $S$ is a simple classical group of odd defining characteristic in the ranges of [FixedGeneration §1](FixedGeneration.md). We prove that separation is impossible.

Here are the exact separation properties used. In the faithful transitive action of a nonabelian simple $G$ on the indices $\Omega$, the stabilizer $N_i=N_G(K_i)$ has odd index and controls fusion of $2$-subgroups. The centralizer $C_i=C_G(K_i)$ has all its involutions in
$$
               V_i=Z(K_i)[2],\qquad |V_i|\ge4.
$$
Each nonidentity member of $V_i$ fixes exactly $i$. The product of any such member with one from a different $V_j$ has odd order. Each $N_i$ is transitive on $V_i^\#$. Every noncentral involution in $K_i$ fixes at least two points. All these assertions are proved in Four in this alternative. The action of the simple group on more than one point is faithful.

There is no surjection from $N_i$ to $C_2$. Indeed any such homomorphism transfers to a homomorphism on $G$ with the same restriction to a Sylow $2$-subgroup of $N_i$. In the transfer cycles of lengths $d$ for $x$ in this Sylow subgroup, the elements contributed in $N_i$ are conjugate in $G$ to $x^d$. Fusion control permits these conjugations inside $N_i$, and the sum of the lengths is odd. This contradicts perfectness.

## 2. Central involutions and the field action

We first give a useful observation on an arbitrary perfect central extension $M$ of a simple group $S$. If an automorphism of $M$ induces on $S$ a map centralizing some Sylow $2$-subgroup pointwise, then it fixes $Z(M)_2$ pointwise. In a Sylow lift $P$, the central $2$-subgroup belongs to $P'$ by transfer exactly as in [FourAxes §1](FourAxes.md), and all commutators of lifted elements of that Sylow subgroup are fixed, since the displacements are central. The assertion is unchanged if the action downstairs is adjusted by an inner automorphism, which lifts. It also suffices that the **outer class** of the induced map downstairs is a product of classes having such representatives. Conjugate each representative separately by inner automorphisms to fix the same Sylow subgroup before multiplying. There is no need to lift those representatives individually to $M$.

For the classical groups here every odd-order automorphism of $S$ has such an outer class, with the possible exception of the three-family permutation in split dimension eight. We give details of the order comparisons. Use the automorphism calculations cited in [FixedGeneration §1](FixedGeneration.md). In the linear case an odd-order element cannot have graph image of order two. In the orthogonal case at split dimension eight we first restrict to automorphisms preserving the point family. All the actions in question are thus projective semilinear transformations or similitudes.

A pure field change of odd order fixes a Sylow $2$-subgroup pointwise in suitable coordinates. Use a model over the fixed field, with the full field an extension of odd degree $d$. A nonsquare stays nonsquare, so the orthogonal Witt type is preserved. In the unitary case the defining conjugation on the quadratic field restricts to that of the smaller unitary field, since $d$ is odd. The orders of the full linear, unitary, symplectic and orthogonal **isometry** groups in these models have unchanged $2$-parts. Here in the linear case use the full general linear group. Apart from powers of the field size the factors are
$$
\begin{array}{ll}
 \operatorname{GL}_n(q) & \prod_{j=1}^n(q^j-1),\\
 \operatorname{GU}_n(q) & \prod_{j=1}^n(q^j-(-1)^j),\\
 \operatorname{Sp}_{2m}(q) &\prod_{j=1}^m(q^{2j}-1),\\
 O_{2m+1}(q)& 2\prod_{j=1}^m(q^{2j}-1),\\
 O_{2m}^{\pm}(q)&2(q^m\mp1)\prod_{j=1}^{m-1}(q^{2j}-1).
\end{array}                                                       \tag{2}
$$
For clarity, the linear count is by ordered bases, the symplectic count by successive pairs. In the unitary count the number of vectors of prescribed norm one at dimension $j$ is $q^{j-1}(q^j-(-1)^j)$. If this number at dimension $j-1$ is $b$, adjoining a last coordinate gives $(q+1)q^{2j-2}-q b$ by the norm fibers, proving the formula. For orthogonal spaces let $Z_n$ count all zero-norm vectors including zero. Splitting a hyperbolic pair gives $Z_n=q Z_{n-2}+(q-1)q^{n-2}$, starting at $Z_d=1$ on an anisotropic space of dimension $d\le2$. The nonzero count is $q^{2m}-1$ in odd dimension $2m+1$, and $(q^m\mp1)(q^{m-1}\pm1)$ in even dimension $2m$. Each chosen nonzero singular vector has $q^{n-2}$ singular partners of prescribed nonzero pairing. The last isometry groups have orders $1,2,2(q+1)$ in dimensions $0,1,2$ on the anisotropic parts, the last by the norm-plane action. This proves (2). Replacing $q_0$ by $q_0^d$ in each factor gives odd ratios. Intersect the resulting fixed Sylow subgroup with the normal special or derived group and project to $S$.

After the field correction one has to account for linear outer classes. In the symplectic and orthogonal cases the linear similitude quotient by the inner group is a $2$-group. Indeed the multiplier is taken modulo squares for projectivities, and the full orthogonal isometry quotient by its derived group has exponent two by reflections. The field and point-preserving descriptions used here are faithful modulo scalars. In the linear and unitary cases the linear quotient is cyclic, given by determinant modulo $n$th powers of the scalars in $k^\times$ or in the norm-one group. The field correction can be made within the odd part of the field image. In both cases the odd-order part of this diagonal quotient has representatives centralizing a Sylow subgroup, as follows.

Write $b=2^{v_2(n)}$. If $b=n$ there is no odd diagonal part. Otherwise the stabilizer of a direct decomposition of dimensions $b,n-b$ in the full group, using perpendicular summands in the unitary case, contains a Sylow $2$-subgroup. For $Q=q$ or $-q$ as appropriate, the absolute values of the factors are $|Q^j-1|$. Their $2$-valuations are $v_2(Q-1)$ for odd $j$, and
$$
                 v_2(Q-1)+v_2(Q+1)+v_2(j)-1
$$
for even $j$, by successive squaring. The counts of even indices add across those dimensions. Also $v_2(n!)=v_2(b!)+v_2((n-b)!)$, by the floor sum at powers of two since removing the lowest binary digit gives no borrow. This proves the assertion. A scalar on the first summand centralizes the block subgroup, and its $b$th power as determinant gives all odd diagonal classes.

More precisely, the odd-order outer element and the chosen pure field element lie over the same field exponent. In the quotient by the odd diagonal part their ratio might a priori still be a linear $2$-element. In the linear and unitary cases the field element of odd order acts trivially on a cyclic $2$-group, so that ratio is trivial. In the symplectic and orthogonal cases the same conclusion **up to conjugation** suffices. In the preimage of the selected cyclic odd field group in the corresponding semilinear outer group the kernel is a $2$-group. The two odd complements are conjugate by coprime complement conjugacy, since the element and the field element have the same order there as their image. Choosing the conjugate of the pure field element with this exponent still centralizes a Sylow subgroup. This last argument also applies after dividing by the odd diagonal part in the linear and unitary cases. It proves the claimed observation on all the odd-order automorphisms.

## 3. The remaining parameter and action

As $I$ has odd order, $V_i$ embeds in $Z(M)[2]$. Thus outside split dimension eight all odd-order elements of $N_i$ act trivially on $V_i$, by §2. A $2$-group cannot be transitive on $|V_i|-1>1$ points of odd cardinality. In split dimension eight let
$$
       \pi:N_i\longrightarrow \operatorname{Sym}(3)
$$
be the action on the three families of [OrthogonalGeometry §3](../balance/OrthogonalGeometry.md) on the quotient $S$. Its kernel acts on $V_i$ by a normal $2$-group by §2. The orbits of that normal subgroup have equal size, a power of two dividing the odd size of the transitive set, hence are singletons. By §1 the image of $\pi$ has no quotient of order two. We conclude
$$
        |V_i|=4,\qquad \pi(N_i)\simeq C_3,\qquad
        \ker\pi=C_{N_i}(V_i).                                     \tag{3}
$$
In particular every member of this last group acts on $S$ by a semilinear similitude. This did not require producing or lifting a triality automorphism.

In fact $Z(M)$ is a $2$-group since $I$ is the whole odd core of $K_i$ and any odd normal subgroup of $M$ would have odd preimage. Hence [FourAxes](FourAxes.md) applies. Equality must hold in its bound on the kernel. It identifies $V_i$ with all of $Z(M)$, and gives four commuting $\operatorname{SL}_2(q)$ subgroups with respective central involutions
$$
             a_0,\ a_0 z_1,\ a_0 z_2,\ a_0 z_3
       \qquad(V_i^\#=\{z_1,z_2,z_3\})
$$
in $M$. Take an involution $a$ lifting $a_0$ to $K_i$. It is noncentral. Put $F=\operatorname{Fix}_\Omega(a)$, of size at least two. The group $C_G(a)$ is transitive on $F$: for distinct points in it the odd-product conjugations of attached involutions carry one point to the other and centralize $a$. The action need not be faithful. Every $V_j$ at $j\in F$ belongs to this group, since $a\in N_j$ and an involution acts trivially on the four by (3). Its action on $F$ remains faithful by the unique fixed point condition.

## 4. The action on the smaller fixed set

Use the faithful permutation image $H$ of $C_G(a)$ on $F$ and its point stabilizer $H_i$, the image of $C_G(a)\cap N_i$. Each $V_j$ has a unique fixed point and acts freely outside it, and products across points still have odd order. Each point stabilizer normalizes its four and acts on it through the cyclic group of order three.

We check the remaining input of [TripleAction §1](TripleAction.md) very carefully. The preimage $C_{K_i}(a)$ maps onto $C_M(a_0)$ by parity on odd fibers. Over the three rank-one groups different from that centered at $a_0$ take their full preimages **in this fixed subgroup**. The common odd kernel $C_I(a)$ is normal in $C_G(a)\cap N_i$. Its image dies on passing to $H_i/O(H_i)$, where $O$ denotes the largest normal odd subgroup. Thus the three images are quotients of the three $\operatorname{SL}_2$ groups. Their central involutions survive as $z_j$, since $a z_j$ lifts $a_0 z_j$ and $a$ acts trivially on $F$. This also keeps the four injective after factoring out $O(H_i)$.

A quotient of $\operatorname{SL}_2(q)$ retaining its center is faithful for odd $q$. At $q\ge5$ use simplicity of the projective quotient and perfectness. At three a nontrivial normal subgroup disjoint from the center would be odd since the only involution is central. It cannot project to a nontrivial odd normal subgroup of $A_4$. This proves faithfulness. The three images commute and their centers now multiply to one. Every element of $H_i$ permutes them according to its action on $V_i$ by FourAxes §3. If the four is centralized, representatives already centralize it before taking the permutation image since its restriction is injective. By (3) their actions on the three groups have the same field exponent. The choice of identifications with the matrix groups is the one in FourAxes.

These are exactly the hypotheses of the impossibility theorem [TripleAction](TripleAction.md), which finishes the argument. In particular the extra factor centered at $a_0$ need not disappear in $H_i$ before applying that theorem. No assertion that $C_I(a)$ centralizes the whole action, or that it lies in $O(C_G(a))$, was used.

## 5. Bounds and use

All assertions concern tables of subgroups or images with sizes at most the original order $n$. An action on conjugates has at most $n$ points. Field orders, dimensions, direct decompositions and odd-order complements have the bounds in [FixedGeneration §9](FixedGeneration.md). The floor sums in (2) stop at the dimension bound. Adjusting automorphisms means searching induced permutations, at most $n^n$ on a section. The four-space calculation uses the separate fixed rank bounds of FourAxes. The descent after taking the permutation image is bounded by the number of points. These use [I.1](../../OddOrder/01-arithmetic.tex).

The conclusion excludes precisely the separation alternative. A quasisimple standard component over the indicated odd-classical parameter with centralizer rank at least two is thereby impossible by [Four](../standard/Four.md) and [FixedGeneration](FixedGeneration.md). For a defective single active lift one must still exclude commuting mates as appropriate and apply the no-four crossing analysis. The argument does not assume the outcome of either of those steps.
