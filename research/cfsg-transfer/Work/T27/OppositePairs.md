# Nonclosed cores · A shorter reduction from opposite pairs

Assume the [T27 hypotheses](PROJECT.md) with $M=C_G(x)$ and $Q=Q_x=O_2(M)$ extraspecial of width $w\ge5$, as supplied by [Conway](Conway.md). Here $\mathcal X=x^G$ meets $Q$ off the center. We give a direct route to the input of [Shared](../../HighRank/large/Shared.md). This route uses characteristic two type at a second class of involutions early in the argument. It avoids the preliminary irreducibility theorem, the analysis of arbitrary families of plane shears and the later analysis of a proper nonzero radical of the cubic's trilinear form.

## 1. Local setup and the first pair

Use the form $q$ given by squares and polar pairing $(\, ,\, )$ given by commutation on $V=Q_x/\langle x\rangle$. The group $\Gamma=M/Q_x$ acts faithfully and has trivial 2-core. Write $\mathcal O$ for the nonzero vectors of $V$ represented by members of $\mathcal X$. For $v\in\mathcal O$ represented by $y$ use

$$
 L=\langle x,y\rangle,\quad K=Q_x\cap Q_y,\quad
 X_v=K/\langle x\rangle,\quad D_v=\pi_x C_{Q_y}(x),\quad
 d_v=\dim X_v-1,\quad c_v=w-1-d_v .
$$

The two lifts of $v$ are conjugate by $Q_x$. By [Mutual §§1–2](../../B8/Mutual.md), $x\in Q_y$, so $K$ is elementary and contains $L$. Conjugating between the two lifts preserves $K$ and $D_v$. Membership $u\in X_v$ for class vectors is symmetric by mutuality applied at their lifts. Each $X_v$ is totally singular. The group $D_v$ is elementary of rank $2w-2-d_v$, acts on $X_v$ by all additions of multiples of $v$ fixing $v$, and satisfies $[v^\perp,D_v]\le X_v$. These assertions, including equivariance, use [Commuting §1](../../HighRank/large/Commuting.md). The centralizer of the two lifts of the ordered pair $x,v$ maps onto $\Gamma_v$ by adjustment inside $Q_x$.

Call points *opposite* when their polar pairing is one. There is an opposite pair by [Commuting §§2–5](../../HighRank/large/Commuting.md). To specify this input, if the class members in $Q_x$ commute, take $T$ their span modulo $x$. At $v$ the span from $Q_y$ projects to all additions with center $v$ on $T$ annihilating $T\cap X_v$. The intersection is proper by maximality of $M$ among full normalizers, since $Q_y$ moves $x$. The additions imply every nonzero vector of $T$ is a class vector and act transitively. The simultaneous kernel on $T,T^\perp/T$ is trivial by duality and $O_2(\Gamma)=1$. Thus the kernel on $T$ centralizes these additions, and its intersection with $D_v$ is independent of $v$ and trivial. The symmetric incidence on $T$ gives lines or hyperplanes as in §4 there. Both bounds force $\dim T=w$ and $d_v=w-1$. In the line case the full linear group on $T/\langle v\rangle$ would preserve an isomorphism with its dual. In the hyperplane case the form defined by incidence is symplectic and the induced transvections on $T$ have unique lifts by faithfulness. [Seven](../../HighRank/large/Seven.md) applies with $w$ even and at least six. Its seven-term relation on a totally isotropic three-space forces those lifts to act trivially on $v^\perp/\langle v\rangle$, including at $w=6$. Commuting §5 then confines $D_v$ on $T$ to the identity and the single symplectic transvection, contradicting faithfulness. No hypothesis on an alternating form on $V$ other than its given polar form is needed in the line case.

## 2. An inequality before knowing the dimension of $X_v$

For opposite $u,v$ one has

$$
 X_u\cap X_v=0. \tag{1}
$$

The proof of [Opposites §§1–2](../../HighRank/large/Opposites.md) only uses the properties in §1 and characteristic two type. In detail, a common nonzero vector would be outside $\mathcal O$ since otherwise its totally singular space contains both $u,v$. A lift $z$ is then an involution in $Q_x,Q_y,Q_b$ where $b$ represents $u$. Inside $C_G(z)$ the elements $x,y,b$ are conjugate. At $x$ and $y$ take the two transpositions of $x,y,xy$ centralizing $z$, possible by independent vectors in the respective extraspecial quotients. Use the same argument at $x,b$. Also $zy,zb$ are conjugate to $z$ by the respective cores.

Put $R=O_2(C_G(z))$. Then $z\in R$ and $C_G(R)\le R$. If $x\in R$, conjugacy and $[y,b]=x$ put $x$ into each derived term of $R$, impossible. Hence $R\cap Q_x=\langle z\rangle$ by commuting this intersection with $C_{Q_x}(z)$ and taking the double perpendicular. For $A=C_R(x)$ we have $[A,y],[A,b]\le\langle z\rangle$. Both are trivial since $zy,zb$ are outside $\mathcal X$. If $A<R$, choose a nonidentity coset $rA$ of $N_R(A)/A$ fixed by $\langle y,b\rangle$ using parity. The map $d\mapsto r^{-1}r^d$ on that group takes values in $Z(A)$ since $d$ centralizes $A$ and $r$ normalizes it. It is a homomorphism and kills $x=[y,b]$, impossible. Thus $A=R$, forcing $x\in C_G(R)\le R$. This proves (1) without maximal singular spaces.

Use [Tensor §§1–3](../../HighRank/large/Tensor.md). In the nonsingular space $U=v^\perp/\langle v\rangle$ let $E=X_v/\langle v\rangle$. Write $\eta:D_v\to E^*$ for the surjection giving the additions on $X_v$. The brackets of the two point centralizers in their cores, taken modulo $L$, define an alternating trilinear form $\tau_v$ on $E^*$. For a singular dual vector $e$ of $v$ take $U$ in $\langle v,e\rangle^\perp$ and write $te=e+a_t+q(a_t)v$. In these coordinates the map $t\mapsto a_t+E$ is a linear isomorphism onto $U/E$. The injectivity uses $Q_y\cap Q_{xy}=K$, obtained by conjugating $Q_y\cap Q_x$ by a member of $Q_y$ sending $x$ to $xy$. In particular $D_v$ acts freely at every vector pairing to one with $v$, including nonsingular ones by adding $v$. For $t\ne1$ the formulas are

$$
 \operatorname{rk}(t-I)=2+\operatorname{rk}\tau_v(\eta(t),-,-),\qquad
 (p,tp)=(v,p) f_v(t),\qquad f_v(t)=q(a_t).
$$

Here the second identity holds for every $p\in V$, using singularity of the differences on $v^\perp$ and linearity of the norm on the difference space. The degree of $f_v$ is at most three with third polarization $\tau_v\circ\eta^{\times3}$. The elements of $\ker\eta$ are shears

$$
 s(v,a)p=p+(p,v)a+\big((p,a)+q(a)(p,v)\big)v .
$$

Their parameter space maps isometrically onto $E^\perp/E$, nonsingular of dimension $2c_v$ in $U$.

If $f_v(t)=1$ and $(u,v)=1$ for class vectors, $tu$ is opposite $u$. Equation (1) makes $t-I$ injective on $X_u$ since $X_{tu}=tX_u$. Therefore

$$
 f_v(t)=1\quad\Longrightarrow\quad \operatorname{rk}(t-I)\ge d_u+1 .
 \tag{2}
$$

This step requires no transitivity.

## 3. Positive residual dimension at an endpoint is impossible

Suppose $c_v>0$ with $u$ opposite $v$. The residual space has a norm-one vector since its polar form is nonzero. The associated shear has $f_v=1$ and rank two after subtracting the identity. Thus $d_u\le1$ by (2), so $c_u>0$ as well and $d_v\le1$. Moreover $v$ has an opposite in its own orbit by applying a norm-one shear from $D_u$ to $v$. For either endpoint the form $\tau$ vanishes by dimension. Hence the whole point group consists of shears. Its parameter space $Y_v$ has codimension $d_v$ in $U$, with the analogous assertion at $u$.

**A hyperplane of parameters.** Suppose $d_v=1$. Write $\mathcal P=\Gamma v$ and use opposite pairs in $\mathcal P$. For each pair $v,u$ use the representatives of both parameter spaces in $J=\langle v,u\rangle^\perp$. Their intersection has dimension at least $2w-4>w-1$, so it contains a norm-one vector $a$. The product $s(v,a)s(u,a)s(v,a)$ interchanges $v,u$ and on $J$ adds $(p,a)a$ to $p$. It preserves $Y_v$ there, whence $Y_v=Y_u=Y$ by equivariance. This holds for every opposite pair in $\mathcal P$.

Let $b$ be the unique nonzero vector of $Y^\perp$ in $J$. Then $b\in Y$ by alternation. Define $P=\langle v,u\rangle+Y=b^\perp$ in $V$. The radical of the lifted parameter space at $v$ for the polar form is $\langle v,b\rangle$, and at $u$ it is $\langle u,b\rangle$. If $z\in\mathcal P-P$ is opposite $v$, replace $z$ by $s(v,a)z$ for a suitable $a\in Y$ to make it opposite $u$ as well. Indeed the change in pairing with $u$ is $(z,a)+q(a)$, nonconstant because the polar rank on $Y$ is $2w-4$. The new vector stays outside $P$. Compare the radicals at $z$ via the pairs $v,z$ and $u,z$. The common-perpendicular representatives of the radical direction are $b+v$ and $b+u$, since $(z,b)=1$. Consequently

$$
 \langle z,b+v\rangle=\langle z,b+u\rangle .
$$

Intersecting with $P$ is impossible since $b+v\ne b+u$. Thus all opposites in $\mathcal P$ of either endpoint belong to $P$. Any exterior point perpendicular to both would be sent by $s(v,b)$ to an exterior opposite of $u$, also impossible. Now $\langle\mathcal P\rangle=P$ since $u^{D_v}$ consists of $u+a+q(a)v$ for $a\in Y$. Thus $\Gamma$ fixes $b$.

Each class vector $p$ is perpendicular to $b$ by freeness of the nontrivial group $D_p$ at dual vectors. Apply the fixed-line transfer of [Irreducible §2](../../HighRank/large/Irreducible.md) directly. The action of $M$ on the lifts of $b$ gives a character whose value at a lift of a singular dual $f$ is one. A singular dual exists since the polar rank on $b^\perp$ is positive. At an involution $a$ over $f$, transfer to $G$ has only the contribution at $x$ modulo two. Indeed $C_{Q_x}(a)$ has derived group $\langle x\rangle$, and any class member fixed by this centralizer belongs to $M$ and fixes $f^\perp$ pointwise. Its action on $V$ is trivial as $f$ is singular. The class member must therefore lie in $\langle x,a\rangle$, whose only class member is $x$ by perpendicularity to $b$. Transfer is nonzero, impossible by perfection of $G$.

**All parameters.** Thus any positive-residual endpoint has $d_v=0$ and all shears. The orbit $\mathcal P$ contains an opposite of $v$ and hence every singular dual of $v$. For a second singular vector $p\perp v$, take a common dual and adjust by $v$ to make it singular. Its full shears carry $v$ to $p$. Now every nonzero singular vector occurs, and $\Gamma$ contains $\Omega(V)$ by the products of two symmetries in [Natural §1](../../HighRank/large/Natural.md). This argument used the known opposite in the orbit in place of irreducibility.

The contradiction is [Orthogonal §§1–4](../../B8/Orthogonal.md) together with [Natural §§2–4](../../HighRank/large/Natural.md) for plus type at $w=5$. The latter case is needed because the disjoint-core bound could initially allow rank four with nonzero sign and a singular five-space of commuting lifts modulo the center. In that case the reversed sign also has to be nonzero by parity of the alternating form on its difference space. The two orders agree by the transpositions, so the opposite image has dimension six in the bivectors of that five-space. The transvections adding the difference four-space to a fifth direction and the symplectic action on the four-space lift to the common centralizer by sign adjustment. They force the six-space to be exactly the bivectors on the four-space. The basic wedges then lift from class involutions of rank two and zero sign, incompatible with the initial nonzero sign. With this boundary covered, the four-space construction gives an elementary group of rank eleven with normalizer orbit of size $31+35\cdot8=311$, impossible in $\mathrm{GL}_{11}(2)$.

We have proved $d_v=w-1$ at every endpoint of any opposite pair. There may still be points with no opposite at this stage.

## 4. Nonzero and zero cubics

At any endpoint now $\eta$ is an isomorphism. If $f_v$ takes the value one, then (2) forces difference rank $w$, since a square-zero map on $V$ has rank at most $w$. Thus $w$ is even by the rank formula, $\tau_v\ne0$, and each such $t$ has contraction radical exactly $\langle t\rangle$ on $D_v$. There are at least two such $t$. In fact the sum of the values of any binary polynomial of degree at most three on $w-1\ge4$ coordinates is zero modulo two by summing its square-free monomials. Hence the full radical of $\tau_v$ vanishes. For every opposite $u$, its $D_v$-orbit spans $V$ by [Tensor §3](../../HighRank/large/Tensor.md). To see this, the differences at $u$ give all cosets of $X_v$ inside $v^\perp$, the pair sums give all trilinear contractions modulo $v$ by the zero radical, and the triple sums give $v$ itself by nonzero third polarization.

If $f_v=0$, third polarization gives $\tau_v=0$. Conversely if $\tau_v=0$, (2) would exclude $f_v=1$. In this case $D_v$ consists of shears with totally singular parameter space $Y_v$ of dimension $w-1$. Its full inverse image $F_v$ in $v^\perp$ is the fixed space of $D_v$, a maximal totally singular space with $F_v\cap X_v=\langle v\rangle$.

We exclude the following two situations together.

1. All endpoints have zero cubic. Take $\mathcal P=\mathcal O$.
2. A point $p$ with zero cubic has a spanning orbit. Take $\mathcal P=\Gamma p$. This orbit has opposite pairs by nonsingularity, so all its members are endpoints.

In both cases $\mathcal P$ is invariant, contains opposite pairs, and every endpoint in it has zero cubic. If for every opposite pair $v,u$ in $\mathcal P$ the spaces agree in $J=\langle v,u\rangle^\perp$, let $Y=Y_v=Y_u$ and $P=\langle v,u\rangle+Y$. An exterior opposite $z$ of $v$ has nonzero pairing on $Y$, since $Y^\perp=Y$ inside $J$. A shear from $D_v$ makes it opposite $u$ too without changing its pairing on $Y$. Then $F_z$ intersects $P$ both in $\{a+(z,a)v:a\in Y\}$ and in $\{a+(z,a)u:a\in Y\}$. Projection onto $Y$ contradicts the nonzero pairing. The opposites of $v$ together with $v$ span exactly $P$, as $u^{D_v}=u+Y$. This description agrees at both ends of every edge, so the component containing this pair in the graph of opposites has span $P$. All other components lie in $P^\perp=Y$, which is totally singular. Thus this is the unique component with an edge, and $P,Y$ are invariant. But $D_v$ acts trivially on the factors of $0\le Y\le P\le V$, using duality on the last factor. The flag kernel is a normal 2-group, impossible.

Consequently there is a pair with unequal parameter spaces. We record why [Pure §§1–4](../../HighRank/large/Pure.md) applies here even without assuming irreducibility.

* For $a\in Y_v,b\in Y_u$ pairing to one, the product $h=s(v,a)s(u,b)s(v,a)$ interchanges $v,b$ and $u,a$. In particular $a$ is a class vector and an endpoint. When $D_v$ fixes a class vector $a\ne v$, it preserves $X_a$. A nonzero intersection with $X_v$ would contain $v$ by the additions on $X_v$, so $a\in X_v$ by mutuality, impossible since $F_v\cap X_v=\langle v\rangle$. Thus $X_a$ is complementary to $X_v$ here. The fixed space on $X_a$ has dimension $w-1$ by duality. As $a=hu$ has zero cubic, $F_a\cap X_a=\langle a\rangle$. Hence $\dim(F_v\cap F_a)\le2$. This intersection contains $v,a$ and $Y_v\cap Y_u$ by the displayed action of $h$, so the last intersection vanishes.
* Put $W=\langle v\rangle+Y_u$, $Z=\langle u\rangle+Y_v$. The groups $D_v,D_u$ give all row additions through $v$ on $W$ and act dually on $Z$. They generate the full $\mathrm{GL}(W)$ in this action. The graph describing $X_v/\langle v\rangle$ over $Y_u$ gives an invariant map to its dual for $\mathrm{GL}(Y_u)$, necessarily zero in dimension at least three. Thus $X_v=W$ and likewise $X_u=Z$. Both summands consist of class vectors and zero, regardless of whether $u,v$ were in a common orbit. Every nonzero vector now has a class opposite. A mixed class vector $a+b$ with $0\ne a\in W,0\ne b\in Z$ is fixed by $D_a,D_b$ by singularity. Its $X$ has dimension $w$ and is disjoint from both summands as above. It would identify the actions of $D_a$ on the two summands, whose fixed dimensions are one and $w-1$.
* Thus $\Gamma$ permutes the two summands. If it fixed $W$, the inverse image of $W$ in $Q_x$ would be normalized by $M$ and by $Q_y$ since this inverse image is $Q_x\cap Q_y$ and contains $y$. This violates maximality as $Q_y$ moves $x$. Hence the unordered pair has its full stabilizer, giving 3-rank $\lfloor w/2\rfloor$ in $M$.
* The two elementary subgroups of rank $w+1$ through $x$ now transport to all class members. For such a subgroup $P$ one has $C_G(P)=P$ and full linear normalizer action by the additions from all $Q_a$ with $a\in P^\#$. For a plane in $P$ with points $x,y,z$, take the centralizer of the plane in the other subgroup at each of the three points. These give the three rank-$w$ groups of Pure §4. In the product of the first two the class points are exactly the union of the three sets of nonidentity members. The count of two class lifts above each nonidentity addition uses the two summands at its center, so it also proves the third subgroup lies in the product. The full normalizer of this elementary product induces $\mathrm{GL}_w(2)\times S_3$ on the two summands and diagonal as proved there. Its kernel fixes $x$ and a hyperplane of a summand pointwise, hence is a 2-group. A Sylow lift in the inverse image of the indicated elementary 3-subgroup gives rank $1+\lfloor w/2\rfloor$. This contradicts attainment of $e_3$ by $M$ for both parities of $w$.

## 5. Conclusion

There is now an endpoint $v$ with nonzero cubic. For $u$ opposite $v$ the orbit of $u$ spans $V$, so $u$ too has nonzero cubic by §4. Every class vector has an opposite in this orbit. Each class vector therefore is an endpoint and its own orbit spans $V$, by applying the spanning argument with a member of $\Gamma u$ in place of $v$. All have nonzero cubic with zero trilinear radical.

At each point the fixed space of $D_v$ is precisely $\langle v\rangle$. Indeed the differences on $v^\perp$ span $X_v$ by the additions and the zero radical, and the differences at a dual vector span $v^\perp$ modulo $X_v$. Take the perpendicular. Every nonzero invariant subspace contains this line by parity for the action of $D_v$, so $\Gamma$ is irreducible. Any Sylow 2-subgroup containing $D_v$ fixes this same line by parity, hence Sylow conjugacy gives one orbit on class vectors. The normalizer of $D_v$ is $\Gamma_v$ by the fixed line and equivariance. Each difference rank for a nonidentity element of $D_v$ is even and at least four. The ambient form has plus type since $\dim X_v=w$, and $w$ is even and at least six. In particular the hypotheses used after the shear exclusion, including (1), hold.

All spaces, normalizers and transporters here are finite objects bounded by the input table and the elementary sets of matrices and maps on its sections. The transfer sum, flag kernels, existence of opposites and changes of coordinates use only bounded searches and induction on list lengths. This part uses no rank hypothesis on odd primes except attainment of $e_3$ in §4.
