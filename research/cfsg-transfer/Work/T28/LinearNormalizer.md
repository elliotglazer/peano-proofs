# A torus plane and the normalizer of a linear subgroup

The following implication gives a way of finishing a standard-type argument after identification of a linear subgroup. The ambient fusion needed here is at the **selected odd prime**. There is no assumption on the ambient conjugacy of transvections.

## L1. Statement

Work under (1) and the connectivity condition of [N1](Normalizer.md). Suppose $G$ is nonabelian simple, $q=2^f$, $p$ is an odd prime dividing $q-1$, and $d\ge4$. Let $H\le G$ have an isomorphism with $\mathrm{PSL}_d(q)$ and set $N=N_G(H)$. Assume $[N:H]$ odd. Suppose an elementary plane $E\le N$ of order $p^2$ acts on $H$ by the projective conjugations of all diagonal matrices

$$
                \operatorname{diag}(a,b,1,\ldots,1),\qquad a^p=b^p=1
                \tag{2}
$$

in some common basis. Require

$$
     e\in E\setminus\{1\},\quad e^g\in N\qquad\Longrightarrow\qquad g\in N
     \quad (g\in G).
     \tag{3}
$$

Then $G=H$. The test (3) is imposed on the elements in the ambient table, even if they induce outer diagonal automorphisms. In particular we do not require $p\nmid d$.

Write $x^g=g^{-1}xg$. For linear actions we use the homomorphism $g\mapsto (x\mapsto gxg^{-1})$. The set of conjugations in (2) is unchanged on inverting all the parameters. Fix $\lambda$ of order $p$ in the field. Such an element exists by the Sylow argument. The $p$ powers of $\lambda$ exhaust the roots of $X^p-1$ by polynomial division. None of the nonidentity matrices in (2) induces the identity automorphism, by conjugation on an elementary matrix connecting a changed coordinate to an unchanged coordinate. Thus the map from $E$ to these conjugations is bijective.

### L2. A consequence of the plane

Every conjugate of $E$ by an element of $N$ satisfies (3). In particular the centralizer of each nonidentity element of such a plane lies in $N$. Every $2$-subgroup $R$ of $G$ normalized by this plane lies in $N$, hence in $H$ by odd index.

Here are details of the generation step. Denote the plane by $D$. On the vector space $R/F$ over $\mathbf F_2$, with $F=R^2[R,R]$, sum the operators of each line $A$ of $D$. Their sum over all lines minus the sum over $D$ is $p$ times the identity, since each nonidentity element occurs once and $1$ occurs $p+1$ times. Modulo two the result is the identity. Each summand has image in a line's fixed space. A fixed coset of $F$ has a representative fixed by the line, since its size is a power of two and the nontrivial orbits have length $p$. Hence the $C_R(e)$ for $1\ne e\in D$ generate modulo $F$. Every maximal subgroup of $R$ is normal of index two by the normalizer condition and the existence of order-two elements in nontrivial $2$-groups. It contains $F$. The fixed-point subgroups therefore generate $R$ itself. This proves the assertion, also for the trivial $R$.

For later use, (3) holds on the plane acting by (2) on any prescribed pair of lines in an ordered decomposition of the natural space into lines. Transport the basis by an invertible matrix and adjust its determinant to one by rescaling a basis vector, which preserves the diagonal conjugations. With an ordered pair inside a fixed coordinate block of dimension at least two, the change can instead be made in the special linear subgroup on that block.

## L3. The core at a transvection

Use the order of blocks $1,m,1$ with $m=d-2\ge2$. Let $V=\mathbf F_q^m$, and write $V^*$ for row covectors. Rearrange the basis so the two varying entries in (2) are in the middle block. Put

$$
 u(v,\alpha,c)=
 \begin{pmatrix}
 1&\alpha&c\\
 0&I&v\\
 0&0&1
 \end{pmatrix},\quad
 U=\{u(v,\alpha,c)\},\quad Z=\{u(0,0,c)\},\quad r=u(0,0,1).
$$

Use the same notation for the projective images, since no distinct matrices in $U$ differ by a scalar. Multiplication adds the first two arguments and has last argument $c+c'+\alpha(v')$. Thus

$$
 Z=Z(U)=U',\qquad X=U/Z=V\oplus V^*,\qquad
 Q_X(v,\alpha)=\alpha(v),\qquad
 B_X((v,\alpha),(w,\beta))=\alpha(w)+\beta(v).
 \tag{4}
$$

Here $Q_X$ gives squares and $B_X$ commutators using the displayed parametrization of $Z$. The latter form is nonsingular.

The subgroup $C_H(r)$ consists of the images of $U$ times the block diagonal matrices $(a,D,a)$ with $a^2\det D=1$. Indeed a projective centralizer lift sends the unipotent $r$ to a scalar multiple with the same characteristic polynomial. Its sole eigenvalue forces the scalar to be one. Commutation with the single matrix unit then gives the described upper blocks. On $X$ the diagonal part acts by $D/a$ on $V$ and its inverse transpose on the dual. The kernel in $C_H(r)$ is exactly $U$, since $D=aI$ leaves only a scalar. The image contains the natural $\mathrm{SL}_m(q)$, realized by the middle block subgroup $L_0$ of $H$. In particular

$$
                         O_2(C_H(r))=U .
$$

A normal $2$-subgroup of the image has a common fixed nonzero vector on $V$ by parity. Its fixed vectors are invariant under $\mathrm{SL}_m(q)$, transitive on the nonzero vectors by extension to bases and determinant correction at a different vector. Thus it acts trivially.

Now put $C=C_G(r)$ and $Q=O_2(C)$. The plane centralizes $r$, so L2 gives $Q\le H$. Hence $Q\le U$ by normality in $C_H(r)$. By (1) of N1, $C_C(Q)\le Q$. Since $Z$ centralizes $U$, this yields

$$
          Z\le Q,\qquad C_G(H)\le C_C(Q)\le Q\le H.
$$

The center of $H$ is trivial. A central lift in $\mathrm{SL}_d(q)$ commutes with every elementary transvection by the eigenvalue argument, hence with the off-diagonal matrix units and so is scalar. It follows that $C_G(H)=1$. In particular the element of $E$ with parameters $(\lambda,\lambda^{-1})$ **belongs to** $L_0$, by comparing its action on $H$ with that of the determinant-one diagonal matrix.

The additive subgroup $Q/Z$ of $X$ is invariant under $L_0$ and $E$. Any nonzero projection to a summand is onto by transitivity, as is any nonzero intersection with a summand. A subgroup projecting onto both with both intersections zero would be the graph of an equivariant additive bijection $V\to V^*$. In the coordinate basis of (2) the image of the first varying vector would be fixed by its $\mathrm{SL}_m(q)$ stabilizer. For $m\ge3$ there is no such nonzero covector. Indeed the shears adding a multiple of this vector to each other vector force the covector to vanish on the first, and shears among the remaining vectors force it to vanish on the rest. For $m=2$ the image must vanish on the first vector by the first shear, and then on the second by invariance under scaling just the second coordinate in $E$. This rules out the graph, including the case where the natural and dual $\mathrm{SL}_2$-modules are isomorphic. Finally $Q=Z$ is impossible, for then $U\le C_C(Q)\le Q$. We have exactly the alternatives

$$
                   Q=U,\qquad Q/Z=V,\qquad Q/Z=V^* .
                   \tag{5}
$$

The last two give elementary abelian $Q$ by the multiplication formula.

## L4. The normalizer of $U$ in $C$

Set $Y=N_C(U)$. The kernel of the action of $Y$ on $X$ is $U$. To see this, an element trivial on $X$ is trivial on $Z=U'$ by commutators. Its action on $U$ then differs from the identity by an additive map $X\to Z$ and these maps add under composition. The kernel on $U$ itself is in $Q$ because $C_C(U)\le C_C(Q)\le Q$. Thus the kernel on $X$ is a $2$-group. The plane normalizes the kernel, so L2 places it in $H$. The computation in L3 finishes the proof.

In this faithful action of $Y/U$, every element acts semilinearly over $\mathbf F_q$. Indeed if $A$ and $\delta$ are the additive bijections of $X$ and $Z$ induced by an element of $Y$, then

$$
     B_X(Ax,Ay)=\delta(B_X(x,y)),\qquad
     Q_X(Ax)=\delta(Q_X(x)),\qquad\delta(1)=1 .
$$

For nonzero $x$, two nonzero scalar multiples have the same orthogonal hyperplane. Conversely equality of those hyperplanes implies proportionality, by nonsingularity. Hence $A(tx)=\sigma_x(t)Ax$ for an additive bijection $\sigma_x$. Taking $y$ with $B_X(x,y)=1$ gives $\sigma_x(t)=\delta(t)$. Applying this twice shows that $\delta$ is multiplicative. This proves semilinearity and shows that every conjugate of a linear isometry is again linear and isometric.

We claim $Y\le N$. For $g\in Y$ and a transvection $a$ of $L_0$ put $h=a^g$. In its linear action on $X$, the image

$$
                      P=(h-1)X
$$

is a totally singular plane over $\mathbf F_q$. For $a$ arising from $I+v\alpha$ with $0\ne v$, $0\ne\alpha$, $\alpha(v)=0$, the two image summands are $\langle v\rangle,\langle\alpha\rangle$. The calculation for $h$ follows by semilinearity. The kernel of $h-1$ equals $P^\perp$ by invariance of $B_X$ and $h^{-1}=h$.

Choose a basis $x_i=(v_i,\alpha_i)$ of $P$, $i=1,2$. The matrix $(\alpha_i(v_j))$ is alternating, since $Q_X(x)=0$ on $P$. There are two cases.

**Zero pairing.** Let $W=\langle v_1,v_2\rangle$, possibly of dimension less than two. Then

$$
                   P\le A_0=W\oplus\operatorname{ann}(W)=A_0^\perp .
$$

In $Y/U$ the subgroup of linear isometries fixing $A_0$ pointwise acts trivially on $X/A_0$ by the pairing. It is a $2$-group, since it embeds by subtraction of the identity in the additive maps $X/A_0\to A_0$. Its preimage in $Y$ is a $2$-group containing $h$. Choose a basis of $V$ adapted to $W$. A conjugate plane from L2 on two middle coordinates of this basis normalizes $Y$, stabilizes $A_0$ and therefore normalizes this preimage. L2 gives $h\in N$.

**Nonzero pairing.** Now $\alpha_1(v_2)=\alpha_2(v_1)\ne0$. Thus $v_1,v_2$ are independent and their span complements $\ker\alpha_1\cap\ker\alpha_2$. In this splitting choose $e$ scaling $v_1,v_2$ by $\lambda,\lambda^{-1}$ respectively and fixing the complement. This is a nonidentity member of a conjugate plane in L2. It acts on $x_1,x_2$ with those same two multipliers, since the dual coordinates are paired across the two lines.

On $X$ one has

$$
         (h-1)x=c\bigl(B_X(x,x_1)x_2+B_X(x,x_2)x_1\bigr)
$$

for some $c\in\mathbf F_q^\times$. Indeed the two coefficients on $P$ factor linearly through the two pairings because the kernel is $P^\perp$. The matrix of this factorization is alternating, by $B_X(x,(h-1)x)=0$ from preservation of $Q_X$ and total singularity of $P$. The pairings are jointly onto, so this forces the displayed form. The two multipliers have product one, hence $e$ centralizes the action of $h$ on $X$. Consequently $e^h\in eU\subseteq N$ and (3) yields $h\in N$ again.

All transvections of $L_0$ generate it. Row additions clear columns successively, swaps in characteristic two are products of three additions, and a diagonal pair $(t,t^{-1})$ is the product of

$$
 \begin{pmatrix}1&t\\0&1\end{pmatrix}
 \begin{pmatrix}1&0\\t^{-1}&1\end{pmatrix}
 \begin{pmatrix}1&t\\0&1\end{pmatrix}
$$

with the swap. Such pairs clear a determinant-one diagonal. Hence $L_0^g\le N$ for every $g\in Y$. Since the nonidentity element with parameters $(\lambda,\lambda^{-1})$ lies in $L_0\cap E$, (3) gives $g\in N$. This proves the claim.

## L5. Passing from $Y$ to $C$

When $Q=U$ we already have $C=Y\le N$. In the two other cases of (5), first consider $C_0=N_C(Z)$. The kernel $K$ of its joint action on $Q/Z$ and $Z$ is a $2$-group. The kernel on $Q$ lies in $Q$, and the remaining actions in $K$ are additive shears $Q/Z\to Z$. The plane normalizes $K$, so $K\le H$ by L2. In $C_H(r)$ the action on either one of the two summands of $X$ already has kernel $U$. Since $U$ acts trivially on $Z$, this proves $K=U$. Therefore $C_0\le Y\le N$. Conversely $C\cap N$ preserves $U=O_2(C_H(r))$ and $Z=Z(U)$, so $C_0=C\cap N$.

Suppose some $W=Z^g$, $g\in C$, differs from $Z$. Choose one maximizing $|W\cap Z|$ among the distinct images. All images lie in $Q$ and contain $r$. Take $w\in W\setminus Z$. In the coordinates of L3 it has one nonzero vector or covector in the middle block. An element $e$ of a conjugate plane as in L2 fixes $Z$ pointwise and centralizes $w$. In the vector case put the vector on one coordinate and scale a different coordinate by $\lambda$. In the covector case choose a coordinate in its kernel and scale just that coordinate in an adapted basis. These diagonal actions fix the central coordinate too. Thus $e\in C_0$ and

$$
             W\cap W^e\ \supseteq\ \langle W\cap Z,w\rangle .
$$

If $W^e\ne W$, conjugating the pair by $g^{-1}$ contradicts maximality. Hence $e\in N_C(W)=C_0^g\le N^g$. By (3) for the conjugate plane, $g^{-1}\in N$. This gives $g\in C\cap N=C_0$, contrary to $Z^g\ne Z$. We conclude $C=C_0\le N$ in these cases as well.

## L6. Fusion, normality and the exact answer

If $r^g\in N$, odd index gives $s=r^g\in H$. Every involution of $H$ has a lift $I+T$ in $\mathrm{SL}_d(q)$ with $T^2=0$. Indeed the square of any lift is scalar, and the unique square root $\mu$ of this scalar satisfies $\mu^d=1$ by taking determinants and injectivity of squaring. Divide by $\mu$. A basis of $\operatorname{im}T$, lifts of its vectors and a complement to $\operatorname{im}T$ in $\ker T$ give the direct sum of two-dimensional and one-dimensional blocks, with at least one two-dimensional block. A conjugate plane of L2 has a nonidentity element $e$ which scales such a two-dimensional block by $\lambda$ and fixes the other blocks. Then $e$ commutes with $s$ and $e^{g^{-1}}\in C_G(r)\le N$. Applying (3) gives $g\in N$.

Thus $r$ fixes precisely $N$ on $G/N$. It is central in the upper unitriangular subgroup, Sylow in $H$ because counting independent ordered columns gives $|\mathrm{GL}_d(q)|=\prod_{i=0}^{d-1}(q^d-q^i)$ with $2$-part $q^{d(d-1)/2}$. Determinants and scalar quotients have odd order. This subgroup is also Sylow in $N$. [N2](Normalizer.md) gives $N=G$, and simplicity gives $G=H$. This proves L1.

In the notation of [v2, §3](../../../../releases/cfsg-v2.0.0/cfsg.tex#L446-L511) the answer has **tag $2$, index $(0,d-1,2,f)$**. Here $q\ge4$ and $d\ge4$, so no small omission applies. For the precise matrix comparison use the elementary commutator and field transport in [the root calculation](LinearRoots.md). Compose the given isomorphism with that comparison, keeping the table labels in their original order.

## L7. Scope and arithmetic checks

The deduction uses no proper-section input and no theorem classifying overgroups of a linear group. The graph argument requires only (1) of N1. Hypotheses (2), (3), the existence and identification of $H$, and oddness of $[N:H]$ are still necessary inputs to this proof. They have not been inferred here from the GL83 marking.

With the multiplication table, the field table and the displayed identification supplied, all group scans have the bounds in [N4](Normalizer.md). Each matrix scan over $a$ rows and $b$ columns has at most $q^{ab}$ entries in its search space. Linear maps of additive groups can be checked by lists of at most the order of their source. Row reduction, images, kernels, bases, and orthogonal complements use Gaussian elimination or bounded scans of those lists. The choice in L5 scans at most $|G|$ conjugates, using intersection counts on the original table. L2 needs no choice of a splitting field for the action on a $2$-group. Its line sum is a finite additive identity and its fixed-coset argument uses only orbit counts. The inductions on columns, generator products and group closures, and the comparisons of maxima, are thus primitive recursive finite calculations in $I\Sigma_1$ with the list and trace convention of [v2, §2](../../../../releases/cfsg-v2.0.0/cfsg.tex).
