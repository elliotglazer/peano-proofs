# 22.2. The center estimate for a possibly nonabelian Sylow image

We use $G,H$ at $p=3$ as in [PROJECT](PROJECT.md). Thus three is the only prime attaining elementary rank three in a $2$-local. In particular the preuniqueness step is a hypothesis here. Let
$$
 K=O_{3'}(H),\quad D=H/K,\quad
 T\in\operatorname{Syl}_2(H),\quad U=T\cap K,\quad
 S=T/U,\quad A=\Omega_1 Z(U),\quad \sigma:T\to S.
$$
An elementary subgroup of $S$ is **realized** if it is $\sigma(L)$ for an elementary $L\le T$. We put $d_V(B)=\dim V-\dim C_V(B)$ for a group acting on a binary space.

**Theorem 22.2.** Suppose $D$ has a $3$-subgroup of elementary rank three normalized faithfully by $S$, identifying $S$ with the image of $T$. Suppose some involution of $S$ acts nontrivially on $A$. Then
$$
                d_A(B)<2r_2(B)                                      \tag{1}
$$
for some nonidentity realized elementary subgroup $B$ of $S$.

The result is conditional on the inherited primitive estimates recorded in §1. The argument generalizes [Twice](../../HighRank/three/Twice.md) in the presence of a faithful action on the normalized $3$-group. We treat both the problem of getting $A$ inside the escaping $2$-core and the equality case of two regular modules. We do not assume that $S$ has a complement in $T$, nor that the normalized $3$-group is Sylow.

## 1. The primitive inputs

The following are the precise inherited inputs we use. Let $N_G(T)\le H$. There is a maximal $2$-local $X_0\ne H$ over $T$. Choose $X\le X_0$ minimal over $T$ escaping $H$. Put
$$
 R=O_2(X),\quad M=X\cap H,\quad C=\operatorname{core}_X(M),
 \qquad Y=X/R,\quad W=T/R.
$$
Here $T$ is Sylow in $G$ by normalizer growth. A maximal $2$-local of $3$-rank at least two is conjugate to $H$, by moving a plane into $H$ and using the containment hypothesis. No other such conjugate contains $T$, by Sylow conjugacy and the normalizer assumption. Thus existence of $X_0$ follows from [U2](../../HighRank/quasithin/Unique-escape.md) as applied in [Primitive §4](../../HighRank/three/Primitive.md). If $H$ were unique, the escaping maximal local there with smaller Sylow subgroup would have to be conjugate to $H$. This is the only use of U2.

We have $r_3(X_0)\le1$, and every odd rank in $X_0$ is at most two. Also $1<O_2(X_0)\le R<T$ and $C_X(R)\le R$, since this centralizer lies in $O_2(X_0)$ by characteristic two. The unique maximal proper subgroup over $T$ in $X$ is $M$. The Frattini argument in $C$ gives $X=C N_X(T\cap C)$, so $T\cap C$ is normal in $X$ by uniqueness, whence $T\cap C=R$. The simple sections in the calculations below are sections of $X_0<G$. Thus $K_C(G)$ gives the indexed certificates at exactly these uses.

Here is a list of the primitive results needed about $X$.

* **P1.** For $L\le T$ elementary with $j=r_2(LR/R)>0$, any binary $X$-module with image larger than a $2$-group has displacement at least $j$ on $L$. Equality implies $LR=T$, $j$ odd, $Y=\mathrm{SL}_2(2^j)$ and $M=N_X(T)$. This is [RegularSigns §1](../../HighRank/three/RegularSigns.md) and the offender result of [Primitive §§1–3](../../HighRank/three/Primitive.md). Indeed a simple factor on which the image is larger than a $2$-group has kernel in $C$ by uniqueness, since otherwise the kernel times $T$ is $X$. It kills $R$ by fixed vectors. The displacement on the whole module dominates the sum on the factors, and triangularity supplies such a factor. For equality, the rotation case of Primitive has rotation order three since a larger rotation group would put a three in $C$, contrary to strong embedding. For the even-field line case, opposite stabilizers share the torus, so $3\nmid 2^j-1$ in the natural case and the field exponent is odd before eliminating field automorphisms. More explicitly, if the field is $2^f$ then the extended point stabilizer over $W$ is $M/R$ by maximality and double transitivity, and $3\nmid 2^f-1$. Thus $f$ is odd, the field $2$-group vanishes, and every offender is the full translation group, giving $j=f$. At $j=1$ use $\mathrm{SL}_2(2)=S_3$.
* **P2.** If $B\triangleleft W$ is elementary of rank three with displacement at most four on a faithful binary $Y$-module, then $Y=\mathrm{SL}_2(8)$, $W=B$, $M=N_X(T)$. Apply [Hyperplane §§1–2](../../HighRank/three/Hyperplane.md). The kernel condition there is automatic. The same common torus calculation makes the exponent odd and $W$ the translations. Every nonzero translation has displacement at least the field exponent by [LinearProduction §1](../../B6/LinearProduction.md). The exponent lies between three and four and is odd, proving the assertion.
* **P3.** If $B\triangleleft W$ is elementary of rank two, with displacement three or four on a faithful binary $Y$-module, then either $W$ is abelian, or $X/C$ is affine with elementary odd translation subgroup and faithful irreducible complement $W$, point stabilizer $M/C$. For the nonabelian case use [ExcessRows §§1–4](../../HighRank/three/ExcessRows.md) with the nonabelian subgroup there taken to be $W$. In the affine case its point-stabilizer assertion already follows from [Primitive §2](../../HighRank/three/Primitive.md). In the other cases the only surviving group would be $\mathrm{PGL}_2(7)$, whose dihedral Sylow group of order 16 has no normal elementary plane. A reflection and its conjugate by an order-eight rotation do not commute.

  For clarity, the input of ExcessRows used here consists of a faithful $Y$-module, the bound $2<d(B)\le4$, a nonabelian $W$, unique overgroup and the above local ranks. The symbol $s$ in that paper is used to reach its inequality (1). No faithful action of an elementary Sylow image of $H/K$ is needed after that inequality. In §1 the abelian minimal normal subgroup gives the affine case. For nonabelian socle the pre-displacement exclusions precede any special choice of module. The Suzuki estimates of §2 and the inner and outer displacement estimates in §§3–4 apply to the entire faithful module. At odd field degree one the groups with abelian Sylow image are already outside the nonabelian case, and at even-field dimension two the strong-embedding torus test does the same. The only use of §5 would be to further restrict the affine prime, which is unnecessary here.

These inherited reductions cover the primitive catalogue calculations. We isolate them so that the new arguments below can also be used with P1–P3 supplied directly.

## 2. Putting a rank-three action on the center

Let $\bar P$ be the $3$-group in the hypothesis. In $N_H(U)$ projection to $D$ is onto by conjugacy of Sylow subgroups in $K$. Choose a Sylow three $P$ in the preimage of $\bar P$ there. It maps isomorphically to $\bar P$. By Sylow conjugacy in this preimage its normalizer in $N_H(U)$ covers $S$, meaning its image contains $S$. Choose a Sylow two in that normalizer over $S$, adjoining $U$. This gives a Sylow two of $H$ projecting to $S$ in $N_H(U)$. We can use this Sylow in place of $T$. Indeed the original one and the new one are Sylow in the preimage of $S$ there and hence conjugate in that preimage. The conjugator preserves $U$ and transports (1) and the nontriviality hypothesis.

In particular $A$ carries an action of $P\rtimes S$ agreeing with the given one on $P$ and $T/U$. To see the quotient description, the product of $P$ with the lifted $2$-group normalizing $P$, modulo its intersection with $U$, injects into $D$ over $\bar P S$. The kernel at two in the preimage of $S$ in $N_H(U)$ lies in $U$ for any $2$-subgroup, by the odd order of $N_K(U)/U$. Write $Q=O_2(H)$. Then $1<Q\le U$ and $A\le \Omega_1 Z(Q)$, since $C_H(Q)\le Q$.

We need three elementary observations for this module. By [Lemma 22.1](Sectional.md), each elementary $B\le S$ has rank at most three and preserves an elementary triple $E\le P$. At rank three we may choose $E$ normal in $P$ with all independent signs of $B$ on it.

1. Any hyperplane of $A$ contains a nonzero vector centralized by an elementary plane in $P$, if $\dim A\ge2$. Indeed decompose $A$ for a triple into the fixed part and the binary spaces of opposite nonzero weights, obtained over $\mathbf F_4$. Each nonzero pair space has dimension at least two and is fixed by a plane. If all weights are trivial any nonzero vector works.
2. For an involution $s\in S$ acting nontrivially on $A$, one has $C_G([A,s])\le H$. Take a triple stable under $s$. On a moved weight $\lambda$ and its opposite, the difference on the corresponding binary space is nonzero and normalized by the plane on which $\lambda$ and $\lambda^s$ coincide. Indeed the scalar action there commutes with the transport, also on opposite weights. If every weight is fixed, take a nonzero difference on an individual pair space or the trivial space, fixed by a plane. In either event the normalizer of the resulting nonzero $2$-subgroup lies in $H$ by local containment.
3. For $B$ as above, if $C_G(C_A(B))\not\le H$, every orbit on occurring individual weights has length at least four. Indeed on an orbit of size at most two and its opposite the fixed vectors of $B$ are nonzero and contain a nonzero subspace normalized by a plane. For an orbit of length one take the plane killing its weight, for two take the plane on which the weights agree. The assertion follows first over $\mathbf F_4$ by identical scalar action and then over the binary field by including the opposite orbit. In particular for rank two the displacement is divisible by three, since each orbit then gives a sum of regular modules of dimension four. At rank three and displacement six there must be exactly two orbits of four, each of multiplicity one. Indeed an eight-orbit costs at least seven, a four-orbit of multiplicity $m$ at least $3m$, and a single four-orbit of multiplicity one costs just three. In the multiplicity-two single-orbit case, equality would force the stabilizer to act trivially, so some involution of $B$ would fix all of $A$. Thus this single-orbit case is excluded **provided $B$ acts faithfully on $A$**, as will always be the case at this use. In the two-orbit case $A$ has dimension eight and $[A,B]$ has dimension six, by regularity on each block.

We retain these facts with the same transported notation at every conjugate, in particular when the conjugating element belongs to $X$.

## 3. Getting inside the escaping $2$-core

Suppose (1) fails for all nonidentity realized $B$. Every largest elementary subgroup of $T$ lies in $U$. Indeed replacing an exception $L$ by $(L\cap U)A$ increases the rank, since $A\cap L\le C_A(\sigma L)$ and $d_A(\sigma L)\ge 2r_2(\sigma L)$. Thus $J(T)=J(U)$, where $J$ is generated by the elementary subgroups of largest order. Its normalizer lies in $H$ by local containment since $P$ normalizes $U$. This gives $N_G(T)\le H$. Take $X$ as in §1.

We claim $A\le R$. Suppose otherwise. Set
$$
  A_0=A\cap R,\quad a=r_2(AR/R)>0,\quad
  D_0=\langle A_0^X\rangle\le R,\qquad V_R=R/\Phi(R).
$$
The action of $Y$ on $V_R$ is faithful, since the automorphism kernel on a Frattini quotient is a $2$-group and $C_X(R)\le R$. Moreover $O_2(Y)=1$, so there is a simple factor with action larger than a $2$-group. Any such factor has kernel in $C$ by §1. As $[R,A]\le A_0$, $A$ acts trivially on $V_R$ modulo the image of $D_0$, so this image contains such a factor. The fixed-codimension estimate P1 applies to it and hence to the image. But $A$ centralizes $U$. Factoring out this part gives
$$
 \begin{aligned}
   a&\le d_{\operatorname{im}(D_0\to V_R)}(A)
                           \le d(\sigma D_0),\\
   a&\le d_{V_R}(A)\le d(\sigma R)\le4 .                         \tag{2}
 \end{aligned}
$$
For the upper bounds the image of a $2$-group modulo the image of its intersection with $U$ is an elementary quotient of its $\sigma$-image. The last bound is Lemma 22.1. P1 rules out $a=4$ by parity. The image of $A$ in $W$ is normal since $A$ is normal in $T$.

Write $A_x=A^x$, $U_x=U^x$, $A_{0x}=A_0^x$, $M_x=M^x$, and use $\sigma_x$ for the transported projection on $T^x$. For $x\in X$, put
$$
                  b=r_2(\sigma A_{0x}),\qquad c=r_2(\sigma_x A_0).
$$
Both projections exist by normality of $R$. The group $A_0\cap U_x$ centralizes $A_{0x}$, and likewise with the roles reversed. Consequently
$$
                   2b\le a+c,\qquad 2c\le a+b,                     \tag{3}
$$
and $b,c\le a$.

If $a=1$, choose $x$ with $A\not\le M_x$, since $T\cap C=R$. If $b=c=0$, then $A$ centralizes $A_{0x}$, a hyperplane of $A_x$, which has dimension at least two by the hypothesis about a nontrivial involution action. Observation 1 gives $A\le H^x$, impossible. The only other possibility by (3) is $b=c=1$. Then $A_{0x}\cap U=C_{A_x}(\sigma_x A_0)$ by equality of codimensions. Again $A$ centralizes this space and the latter has centralizer in $H^x$ by observation 2, impossible.

Next suppose $a=2$. For every $x\in X\setminus M$ we have
$$
                         A\not\le M_x,\qquad A_x\not\le M.           \tag{4}
$$
Indeed P1 excludes displacement two on $V_R$ and P3 applies to the remaining cases. For $W$ abelian, if $A\le M_x$ take a Sylow $T^{xh}$ of $M_x$ containing $A$, $h\in M_x$. Then both $T$ and $T^{xh}$ normalize $AR$ by abelianness modulo $R$. Its normalizer is proper since $AR>R$, hence lies in $M$. Thus $T^{xh}\le M$, which by Sylow conjugacy inside $M$ and $N_X(T)\le M$ implies $xh\in M$, so $x\in M$. For the affine case, the nontrivial normal subgroup $AR/R$ of $W$ has zero fixed space on the translation module, by irreducibility and faithfulness. Thus it fixes only the original point. The reverse assertion follows by taking $x^{-1}$.

Now $b=c=2$ would give $A_0\cap U_x=C_A(\sigma A_{0x})$ and $d_A(\sigma A_{0x})=4$. Observation 3 gives $A_x\le H$, contrary to (4). Thus (3) gives $b,c\le1$. If $A_0,A_{0x}$ do not commute then $b=c=1$ and $A_0\cap U_x=C_{A_0}(\sigma A_{0x})$ by codimension one. But
$$
                 [A,A_{0x}]\le A_0\cap C_A(\sigma A_{0x}),
$$
since $A_{0x}\le R$ induces an involution. Thus $A_x$ centralizes $[A,A_{0x}]$, impossible by observation 2. This proves $[A_0,A_{0x}]=1$ for $x\notin M$. For $x\in M$ they commute because $A\le\Omega_1 Z(Q)$ and $M\le H$. Hence $D_0$ is elementary. Its image is realized and it centralizes $A_0$. Thus
$$
                 2d(\sigma D_0)\le d_A(\sigma D_0)\le a,
$$
contradicting (2).

Finally suppose $a=3$. P2 applies by (2), so $AR=T$, $M=N_X(T)$ and $W$ acts regularly on the other eight points of $M\backslash X$. Now $M$ preserves $U=T\cap K$ and $A_0$. The elements of $A$ act trivially by conjugation on $S$ since $A\le U$. Since $A$ is transitive on the other points, $\sigma A_{0x}$ is constant for $x\notin M$, hence equals $\sigma D_0$. Thus $b=c=3$ by (2)–(3) and reversing. We obtain
$$
      d_A(\sigma A_{0x})=6,\qquad C_A(\sigma A_{0x})=A_0\cap U_x.
$$
This space is centralized by $A_x$, which is outside $M$ by the abelian-$W$ argument in (4). Observation 3 implies $\dim A=8$ and $\dim[A,A_{0x}]=6$, since the realized image acts faithfully by the assumed inequality on lines. Yet $[A,A_{0x}]\le A_0$ has dimension at most five. This proves $A\le R$.

## 4. The displacement comparison

With $a=0$, (3) gives $b=c=0$ for every $x$. Thus
$$
                         V=\langle A^X\rangle
$$
is elementary abelian in $R\cap U$. Choose a largest elementary $L\le T$ outside $R$, possible since otherwise $J(T)=J(R)$ is normal in $X$, whereas $N_G(J(T))\le H$. Then $A\le L\le U$. Put
$$
      B_0=L\cap R,\quad j=r_2(L/B_0)>0,\quad
                     k=r_2(B_0/C_{B_0}(V)).
$$
The comparison of [Twice §3](../../HighRank/three/Twice.md) gives
$$
               2k\le d_V(B_0)\le d_V(L)\le j+k.                    \tag{5}
$$
Indeed successively take the kernel of the current subgroup of $B_0$ on $A_x$, running over all $x\in X$. A kernel drop of rank $b$ increases the current fixed space in $V$ by at least $2b$, since the action image on $A_x$ agrees with the realized projection by the assumption on lines. For the upper bound compare $L$ with $C_L(V)V$, using $L\cap V\le C_V(L)$.

Write $O=O^2(X)$ for the subgroup generated by all odd-order elements. Then $X=OT$, and
$$
                          O\le\langle L^X\rangle.                    \tag{6}
$$
In fact this normal closure is outside $M$, since $L\not\le C$. Its product with $T$ is $X$ by uniqueness and therefore has $2$-group quotient over the normal closure.

It remains to exclude $k=j$. In this case $C_V(B_0)=C_V(L)$ and each $A_x$ can be taken first in the kernel calculation, so
$$
                   d_{A_x}(B_0)=2r_2(\sigma_x B_0).                 \tag{7}
$$
Choose $x$ with $L\not\le M_x$, possible by $L\not\le C$. Now $L$ centralizes $C_{A_x}(B_0)$, so observations 2 and 3, and local containment at rank zero, force $\sigma_x B_0$ to have rank three. At this label $A_x$ is the eight-space in observation 3. Transport its subgroup back and denote the resulting elementary group of rank three in $S$ by $B$. Thus $\sigma_x(B_0)$ identifies with $B$ and acts faithfully on $A_x$.

## 5. The structure at equality

Take an invariant normal elementary triple $E$ of $P$ as in §2 for this $B$. In a sign basis of $E$ an orbit of size four of individual weights has support on two of the three coordinates, since $B$ acts by all signs. The two supports differ, since otherwise the common kernel of their sign actions fixes all of $A$ by the multiplicity-one calculation. Relabel the coordinates so the supports are $\{1,2\}$ and $\{1,3\}$. In particular $E$ acts faithfully. The four pairs of opposite weights give four binary planes, and their four projective directions are
$$
            (1,1,0),\quad(1,-1,0),\quad(1,0,1),\quad(1,0,-1).
                                                                    \tag{8}
$$
Every three are independent.

In fact $E$ is characteristic in $P$. First $P$ acts faithfully on $A$, since a nontrivial kernel would contain an order-three element central in $P$, necessarily in $E$ by rank, which is impossible. Thus $C_P(E)=E$. Indeed on the four planes this centralizer embeds in $C_3^4$ by the distinct eigenlines and their binary descent, so the rank bound gives equality. The kernel of $P$ on the four planes is exactly $E$, since a $3$-group cannot interchange two opposite weights. Thus $P/E$ is trivial or of order three. In the latter case each $x\in P\setminus E$ cycles three planes, and $C_E(x)$ has dimension one. To see this, identify $E$ by evaluation with a hyperplane of $\mathbf F_3^4$. The action of $x$ is a signed three-cycle on three coordinates and fixes the fourth, with product of the three signs positive since the operator has order three. Its ambient fixed space has dimension two. The hyperplane omits the fourth coordinate axis by (8). This gives the claimed dimension, excluding any other elementary triple since it would meet $E$ in at least a plane. Thus $E$ is characteristic in both cases.

Consequently $S$ normalizes $E$ and acts faithfully there. Indeed an involution acting trivially there has differences in $C_P(E)=E$ by normality, and hence is trivial on $P$. The action on the four projective directions in (8) has kernel of order at most two, since a linear map fixing all four is scalar. Thus $|S|$ divides $2^4$ since $S$ is a $2$-group. Further $B$ is precisely the subgroup preserving each of the two blocks of two directions individually. It is contained in that subgroup, and the order there is at most $2\cdot 2^2=8$. Therefore $B$ is normal in $S$. Its two regular modules $A_1,A_2$ of dimension four are interchanged by each member of $S\setminus B$. They are modules for the two rank-two images of $B$ whose dual planes meet in the line spanned by the common first sign $\lambda$.

Any elementary subgroup $B'$ of $S$ outside $B$ has $d_A(B')>2r_2(B')$. In fact a swap implies its fixed vector is determined by the first block, where it is invariant under $B'\cap B$. The latter acts faithfully on that block, since it commutes with the swap and acts faithfully on the sum. Hence the fixed dimension is at most $4,2,1$ at ranks $1,2,3$ respectively. By (7) we conclude that
$$
           \sigma_h(B_0)\le B\quad\text{at every transported label }h,
                                                                    \tag{9}
$$
where all maps $\sigma_h$ have the same target $S$ by transport.

## 6. Two copies from a common coordinate

Put $Z_1=C_A(B)$, spanned by the two independent fixed vectors $z_i\in A_i$, and $W_1=\langle Z_1^X\rangle\le V$. By (9), $B_0$ centralizes $W_1$, so $L$ centralizes it by equality in (5). By (6), $O$ fixes $W_1$ pointwise. Put
$$
                   R_*=C_R(W_1)\triangleleft X.
$$
Then $B_0\le R_*$, and $\sigma(R_*)\le B$ since any swap interchanges the fixed vectors.

In each regular module $A_i$ take the subspace of affine functions on the corresponding binary plane, with the fixed vector representing the constant 1. This binary model follows, for example, by taking a generator of the one-dimensional coinvariant quotient of the regular module over the binary field. Its translates span by the $2$-group fixed-point argument on the dual of the quotient by their span. Regularity over $\mathbf F_4$ therefore gives regularity over $\mathbf F_2$. Let $W_2$ be the span of the $X$-translates of the two affine subspaces. Then $[W_2,R_*]\le W_1$ and $[W_1,R_*]=1$. The commutator defines an $X$-equivariant binary linear map
$$
                  W_2\longrightarrow\operatorname{Hom}(R_*,W_1)
                      \simeq (R_*/\Phi(R_*))^*\otimes W_1 .
$$
For the two coordinate functions coming from the common sign its image contains
$$
                 f\otimes z_1,\quad f\otimes z_2,\qquad
                     f=\lambda\circ\sigma|_{R_*}.
$$
Here $\lambda$ is regarded as a binary linear form. Its line is invariant under $S$ as the intersection of the dual planes, so $T$ fixes $f$. Let $F$ denote the span of its $X$-translates, equally its $O$-translates since $X=TO$. The image contains $F\otimes Z_1$ since $O$ fixes $W_1$ pointwise. This is an $X$-submodule since $T$ preserves $Z_1$.

The action of $X$ on $F$ is larger than a $2$-group. Otherwise $O$ fixes $f$ and hence $X$ fixes $f$. But $f$ vanishes on $B_0\le U$ and is nonzero on $B_0^{x^{-1}}$, which maps onto $B$ by the choice of $x$. This contradiction shows that P1 applies to $F$. Since $Z_1$ has a series of two trivial factors under $X$, the tensor submodule has two factors isomorphic to $F$ in the induced filtration. Thus $d_{W_2}(L)\ge 2j$.

This is impossible. Indeed equality in (5) gives $d_{W_2}(L)=d_{W_2}(B_0)$. But $W_2+C_V(B_0)\ne V$, since all its second differences by $B_0$ vanish, whereas on $A_x$ some do not. In either regular summand at $x$, the coordinate product has nonzero second difference in the two independent coordinate directions and these are induced by $B_0$. Thus $d_{W_2}(B_0)<d_V(B_0)=2j$. This proves $k<j$.

## 7. The last factor

We include the final argument to make clear why noncommutativity of $S$ has no further effect. There is at least one simple factor of $V$ on which $X$ has image larger than a $2$-group. Otherwise $O$ fixes $V$ by triangularity, whereas $C_X(V)\le M$ by the plane normalizing $A$. By P1 and (5), $d_V(L)<2j$ gives just one such factor, say $V_2/V_1$. Thus
$$
 [V,O]\le V_2,\quad [V_2,R]\le V_1,\quad [V_1,O]=1,\quad V=A+V_2,
$$
the last equality by generation from $A$ and $T$-invariance of $A$. Hence $[V,R\cap U]\le V_1$. Since $[R,L]\le R\cap U$, normality and (6) give $[V,[R,O]]\le V_1$. Modulo $V_1$ the operators of $R$ and $O$ commute, so $[V,R,O]\le V_1$ follows from $[V,O,R]\le V_1$. Every odd-order element fixes $V_1$ and therefore fixes $[V,R]$ pointwise by iteration. In particular
$$
                              [V,R,O]=1 .
$$
If $B_0$ acts nontrivially on some $A_h$, a member induces a nontrivial involution there and observation 2 gives $O\le H^h$, contradicting $X=OT^h$. Thus $k=0$ and P1 with (5) gives $LR=T$. Now $\sigma R=S$ since $L\le U$. Lifting the hypothesized involution of $S$ to $R$, its displacement on $A$ again lies in $[V,R]$, and observation 2 puts $O$ in $H$. This is the final contradiction.

## 8. Application and transfer

If $r_3(O_3(D))=3$ and $C_D(O_3(D))$ has odd order, the theorem applies with $\bar P=O_3(D)$ whenever some involution of $S$ acts nontrivially on $A$. In particular, if $P$ acts faithfully on $A$, this last hypothesis follows for nonidentity $S$, since $S$ acts faithfully on $P$. If no such involution on $A$ is known, or no rank-three $3$-group is normalized faithfully, the theorem makes no assertion. Its conclusion is a strict upper bound at some realized subgroup. It does not in general give a transvection.

All constructions for Lemma 22.1 and Theorem 22.2 are bounded in the finite-table interpretation. In particular subgroup masks have length at most $n$ for subgroups of $G$, quotient maps have at most $n$ entries, and $|\operatorname{Aut}(P)|\le n^n$. New spaces are defined on subgroups or quotients of size at most $n$, apart from the linear group bounds, scalar extension, dual spaces, function spaces on a four-set, and the tensors of two such spaces. At $p=3$ all new fields have size at most nine. For variable $p$ in the lemma, quadratic extensions have size at most $n^2$ for an input $p$-group of size at most $n$. Spaces of linear maps, alternating maps and tensors may be enumerated by arrays with length bounded by a fixed polynomial in $n$, with entries from these fields. Closures, filtration and elementary subgroup comparisons use induction over bounded masks, or over dimension, within those carrier bounds. These are primitive recursive enumerations, also for the families of smaller groups in the proofs. The additional bounds for P1–P3 and U2 are those of the referenced proofs and are part of these inputs. No search for a certificate of a nonproper section is involved, and no ambient witness is inferred from the local estimate.
