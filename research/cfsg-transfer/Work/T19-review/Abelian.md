# The abelian orbit and a nonsolvable minimal section

Assume the [T19 hypotheses](../T19/PROJECT.md) and use [the local notation](../T19/01-four.md). In particular $Z=\langle z\rangle$, $V=\langle z,v\rangle$, $C=C_G(z)$, $M=N_G(V)$, $D=C_G(V)$, $S=O_2(M)$, $Q=O_2(C)$, $N=T\cap D$. Choose $c$ as in (4) there. Conjugation acts on the right.

Suppose $U_C=\langle V^C\rangle$ is **abelian**. Let $H$ be minimal among $T\le H\le C$ outside $M$, and write
$$
 U=\langle V^H\rangle,\quad P=O_2(H),\quad F=U/Z,\quad u=vZ,\quad
 D_0=H/P,\quad W_0=T/P,\quad B_0=(H\cap M)/P .
$$
Then $U$ is elementary abelian. By (2), (5), $[P,U]=Z$, $U\le Q\le P$ and $F$ is a faithful binary $D_0$-module spanned by the orbit of $u$, whose stabilizer is $B_0$.

**Reduction.** If $D_0$ is nonsolvable, its unique minimal normal subgroup consists of one or two factors $\mathrm{PSL}_2(7)$, and the stabilizer of each factor in $D_0$ induces $\mathrm{PGL}_2(7)$ on that factor. The proof uses the pair at minimum distance in [T19/03](../T19/03-distance.md). In particular it does not assume normality of that pair's elementary image or a bound by its rank on the common fixed codimension.

## 1. Constraints from the neighboring groups

At the endpoints of the chosen path write $U,U'$ for the two labels and $P,P'$ for the two cores, as in (12). Put
$$
 U_0=U\cap P',\quad U'_0=U'\cap P,\quad
 J=U'P/P,\quad r=\dim J,\quad r'=\dim U/U_0 .
$$
As there, take $r\ge r'$, arrange the first edge to have stabilizer $T$, and use $d(j)=\operatorname{rank}(j-1\mid F)$. Then
$$
  r>0,\qquad [F,J,J]=0,\qquad d(j)\le r'+1\le r+1 .
  \tag{A1}
$$
More precisely, on $R=U_0 Z/Z$ of codimension at most $r'$, all the displacements lie in a single subspace of dimension at most one, the image of $Z'\cap U$. If $d(j)=r'+1$ then $C_F(j)\le R$ and has codimension one there, by comparing dimensions of $R\cap C_F(j)$ and $C_F(j)$.

Put
$$
  K=C_H(U)=C_P(U),\qquad J_0=K^cP/P .
$$
We can choose between $c,c^{-1}$ so the next $H$-vertex is labeled by $H^c$. Then
$$
                    J\le J_0\le O_2(B_0).
                    \tag{A2}
$$
Indeed $K\triangleleft H$ and $K\le N$. Reverse propagation in [T19/03 §1](../T19/03-distance.md) puts $U'$ in $H^c$ commuting with $U^c$, including when $U'=U^c$. Thus $U'\le K^c\le N$. The group $H\cap D$ is normalized by $c$, since $[D,c]\le L\le N$ by (4). So $H\cap D$ normalizes $K^c$. It covers $B_0$ since $Q$ induces the full action on $V$ of $H\cap M$ by $[Q,V]=Z$. This proves (A2).

Here is a second observation useful even without nonsolvability. Suppose $r=r'=1$ and the nonidentity operators at both ends have displacement rank two. Then $E=[U,U']$ has order eight and contains $Z,Z'$. Indeed $[U_0,U']\le Z'$ is nontrivial by rank two, and similarly $[U,U'_0]=Z$. Modulo $Z$ this gives all of $[F,J]$ and similarly at the other end. Both $P$ and $P'$ normalize $E$ by (2). Suppose also that $P'$ moves $z$ and that after conjugation in $H$ the image $J$ is central in $W_0$. Apply this conjugation to the pair. As $E$ is the full inverse image of its displacement space in $U$, it is now $T$-invariant. The full normalizer of $E$ contains $T$ and moves $z$, so is in $M$ by (1). Its image in
$$
                       M/S=(D/S)\times S_3
$$
contains the pure transposition induced by $Q$ and a conjugate inducing a different transposition. They generate the pure $S_3$, and $S\le T$. Consequently
$$
          V\le E,\qquad E^c=E,\qquad [E,K^c]=1 .
          \tag{A3}
$$
The last equality uses $E\le U$ and $[K,U]=1$. The group $K$ has not changed in this conjugation. We only use (A2) on the original pair.

For later use, in the nonsolvable case let $\Pi$ be the unique minimal normal subgroup of $D_0$ as in [T19/04 §1](../T19/04-primitive.md). Then
$$
     \Pi \text{ fixes the image of } C_U(P) \text{ in } F .
     \tag{A4}
$$
Indeed $P$ acts trivially on $\Omega_1 Z(P)$. If the kernel of the $D_0$-action there is trivial then the image has trivial 2-core, so [(439)](../../HighRank/quasithin/Empty-soluble.md) at $H$ makes it solvable. Otherwise the kernel contains $\Pi$. This proves (A4), since $C_U(P)\le\Omega_1 Z(P)$.

## 2. Catalogue tests and doubly transitive actions

Write $\Pi=A_1\times\cdots\times A_m$, $m=1$ or $2$. As in [T19/07 §§1–2 and 6](../T19/07-socle.md), $D_0=\Pi W_0$, $C_{D_0}(\Pi)=1$, and the factors are permuted transitively by $W_0$. For the induced Sylow group $W_i$ on $A_i$, two proper overgroups of $W_i$ in $A_iW_i$ cannot generate $A_iW_i$ (Test 1). This and the odd elementary ranks give exactly the exclusions of §§2 and 6 there which require only those tests. The two remaining sporadic factors are eliminated as follows. By [SmallActors §§2–3](../../B6/SmallActors.md) for $M_{11}$ we have $m=1,r\le2$ and involution displacement rank at least four. For $J_1$, $r\le6$ even with two factors, and every involution acting on a factor nontrivially while preserving it has displacement rank at least nine. In the latter estimate, to apply the product-of-involutions bound on one factor when the other entry may also be nonidentity, conjugate only in the first factor, keeping the other entry unchanged. The other entry cancels in the product. An exchange $j$ inverts $a^{-1}a^j$ of order nineteen, taking $a$ of that order in one factor. The doubling orbit of size eighteen then gives rank at least nine as well. These estimates contradict (A1).

Consider $A_i=\mathrm{SL}_2(q)$ with $q=2^n$, $n\ge2$, or Suzuki at $q=2^n$, $n\ge3$ odd. Use [T19/07 §5](../T19/07-socle.md) with $b=q$ or $q^2$, respectively. There are $b+1$ points per coordinate and $B_0$ is the tuple stabilizer. The module $F$ is a quotient of the tuple permutation module. For each coordinate the simple augmentation module $L_i$ of dimension $b$ restricts to the regular module on the inner Sylow. For one factor $F$ contains $L_1$, for two either $L_1\otimes L_2$ or both single factors.

The group $O_2(B_0)$ is contained in the product of the inner Sylow groups. Indeed modulo that product it must centralize the product of the odd point stabilizer quotients in $\Pi$, by normality and coprimality. These quotients are nontrivial in both models, excluding an exchange. In the line case no nonidentity field part acts trivially on the full multiplicative scalars. In the Suzuki case the outer group is odd. Thus (A2) puts $J$ inside the product. On a regular module two independent commuting involutions $s,t$ have nonzero second displacement, since $(1+s)(1+t)$ applied to the identity basis vector is the sum of four distinct basis vectors. The tensor case gives the regular module for the product, so $r=1$ and $d(j)\ge b^2/2>2$ for $1\ne j\in J$. In the remaining cases each projection has rank at most one. If both occur choose $j$ nontrivial in both. Then $d(j)\ge b>3$, again impossible. Just one nonzero projection gives $r=1$, $b/2\le2$, hence $b=4$. A pair at four is excluded independently since both inner point stabilizers supply independent groups of order three in $B_0$. They lift to $H\cap D$ by Sylow lifting over the 2-group kernel, contradicting (3).

In the single case at four, $F$ is the deleted module or its sum with the constant line, by [T19/05 §1](../T19/05-line.md). Every nonidentity element of $J$ has rank two, forcing $r'=1$. At the reverse end exactly the same argument using (A2) puts the image in the translation group, so its rank on the corresponding module is two too. On either side all displacements lie in the deleted summand with no nonzero $\Pi$-fixed vector. Thus $P'$ moves $z$ by (A4) at that end. Inner involutions are conjugate, and some inner involution is central in $W_0$, since the inner Sylow is a nontrivial normal 2-subgroup there. Apply (A3). But $J_0$ contains the full translation four by (A2) and transitivity of the scalars on nonzero translations. It cannot centralize the two-dimensional $E/Z$ inside the deleted summand, where its fixed space has dimension one by regularity. This excludes four.

For $\mathrm{PSU}_3(2^n)$, $n\ge2$, only one factor occurs. The point action, with the inner Sylow regular off its point, has $q^3+1$ points by [EvenThree §§1 and 4](../../B6/EvenThree.md). The same point stabilizer and augmentation argument applies with $b=q^3$. The diagonal group in the simple factor acts on the first parameter by a scalar group spanning $\mathbf F_{q^2}$ over the binary field, as proved there. Again $O_2(B_0)$ must centralize this group modulo the inner Sylow. A nontrivial field part cannot fix its span pointwise, and the similitude quotient has odd order. Hence $J$ is inner, so $r=1$ and $q^3/2\le2$, impossible.

## 3. The remaining three-dimensional and symplectic factors

In the even linear three-space and symplectic four-space take $q=2^n$, $n\ge2$. Both have just one factor, with a graph component forced by Test 1. We use the coordinates, automorphism descriptions and binary displacement bounds of [EvenThree §2](../../B6/EvenThree.md), [ThreeModules](../../B6/ThreeModules.md) and [EvenFour §§1–4](../../B6/EvenFour.md), as in [T19/07 §4](../T19/07-socle.md). Thus in the standard Sylow group $W_0$ the inner part is the upper unipotent group $I$, with the outer part represented by field and diagram operations. For inner involutions the respective lower bounds are $2n,3n$. These bounds use only faithfulness, the binary ground field and the presence of the graph component. In the small parameters $q=2$ use the identifications in the cited catalogue tests.

We detail the effect of quadraticity because $J$ need not be normal in $W_0$. Let $H_1,H_2$ denote the two standard $\mathrm{SL}_2(q)$ subgroups on simple roots. Their upper groups correspond in the linear case to positions $12,23$, and in [EvenFour (46)](../../B6/EvenFour.md) to the pure $a,c$ groups. The inner upper triangular group fixes $u$, since $W_0$ normalizes it and together they still form a proper subgroup, contained in $B_0$. In particular $u$ is fixed by the Borel subgroup in each $H_i$. Neither $H_i$ fixes $u$. A diagram operation in $W_0$ interchanges them, and they generate the simple group. For generation, the upper groups and their conjugates by the two simple interchanges give the remaining positive root groups and their opposites. In the symplectic matrix these interchanges are $(2,3)$ and $(1,2)(3,4)$, and take the two simple groups of upper parameters into the central $b,d$ groups by conjugating the $a$ group by the first interchange and the $c$ group by the second. In the linear case use the two adjacent interchanges.

Therefore $F_i=\langle u^{H_i}\rangle$ contains the $q$-dimensional augmentation module for the projective line, by the regular calculation of [T19/05 §1](../T19/05-line.md). On this subspace $I$ acts through projection to its $i$th simple parameter. Indeed the kernel of that projection is normalized by $H_i$ and fixes $u$. In the linear case this kernel is a row or column group and the assertion follows by block multiplication. In the symplectic case the kernel for $a$ acts trivially on the first coordinate plane and the quotient by that plane, both preserved by the simultaneous action of $H_1$ on the two coordinate pairs. The kernel for $c$ acts trivially on the three successive sections through the first coordinate line and its perpendicular, both preserved by $H_2$. In each case the indicated kernel is the entire symplectic group acting trivially on those sections, by the displayed matrix in EvenFour §1. In particular the other simple positive group fixes $F_i$.

By the regular-module test of §2 the projection of $J\cap I$ to each simple parameter has binary dimension at most one. The same bound holds on every conjugate of a subgroup of $J$ that lies in $I$, since the quadratic condition is invariant under conjugation. In the linear case the inner intersection lies in one of the two row or column groups by the involution shape. If it contained two binary independent vectors, we could change coordinates by the complementary $\mathrm{SL}_2(q)$, preserving the group, to make the simple parameter binary independent on them. For independent vectors over $\mathbf F_q$ prescribe values $1,\lambda$ with $\lambda\ne0,1$ for a linear functional. For dependent vectors use any functional nonzero on the first, since their ratio is outside the binary field. Complete the functional to determinant one. Thus $\dim(J\cap I)\le1$.

The quotient by $I$ of the inner upper triangular group is an odd diagonal torus, centralized modulo $I$ by $O_2(B_0)$. Indeed both are normal modulo $I$ in the normalizer of $I$ intersected with $B_0$, with the first assertion for $O_2(B_0)$ following by normality in $B_0$. Here $O_2(B_0)\le W_0$ normalizes $I$. In the linear case a nontrivial pure field part cannot centralize this torus, as witnessed by $\operatorname{diag}(a,a^{-1},1)$ with $a$ primitive. Hence $J$ adds at most one rank outside $I$ by (A2). In particular an inner member would give $2n\le r+1\le3$. With trivial inner intersection $r=1$, and an outside involution $j$ has a diagram part. It takes $F_1$ onto $F_2$, since the positive group $I$ preserves each. Their intersection is fixed by the first positive simple group, of fixed codimension at least $q-1$ on $F_1$ by regularity. Thus $d(j)\ge q-1>2$, impossible.

In the symplectic case the involution shape $ac=0$ forces the projection to the pair of simple parameters to have rank at most one. In the common kernel $a=c=0$, the interchange of positions two and three takes $(b,d)$ into the $a,d$ group. Hence the projection to $b$ has rank at most one there. With $b=0$ too, the simultaneous interchange of the first pair and the last pair takes $d$ to $c$, giving rank at most one more. Thus $\dim(J\cap I)\le3$ and $r\le4$ by the cyclic outer group. An inner involution would give $3n\le5$, impossible. Otherwise $r=1$ and $j$ acts nontrivially on $I$ by the diagram interchange or field action in (46). For $a_0\in I$ moved by $j$, the product $jj^{a_0}$ is a nontrivial member of $I$, so some power is an involution. Then $3n\le2d(j)\le4$, again impossible.

In odd characteristic use [OddThree](../../B6/OddThree.md). There is one factor over a prime field, the inner elementary rank is at most two and $r\le3$. For $p\ge5$ inner involution displacement rank is at least eight, and an outside involution has at least half that rank by the product argument there. An elementary subgroup with no nontrivial inner member has rank one. This excludes these fields, and the unitary group at three fails Test 1. For $\mathrm{PSL}_3(3)$, the central involution of the inner Sylow is unique by the description in [T19/07 §4](../T19/07-socle.md), hence fixed by $W_0$. Its centralizer in the simple factor is the block $\mathrm{GL}_2(3)$ by determinant adjustment. Adjoining $W_0$ still gives a proper subgroup, contained in $B_0$. By (A2) the inner part of $J$ belongs to the 2-core of this block, whose only involution is scalar on the two-space. Indeed the action on its four lines is onto $S_4$ with scalar kernel, and a nonscalar involution acts by a transposition, outside the normal four. Thus $r\le2$ and the inner bound four is impossible. An outside involution is conjugate to inverse transpose with respect to the trace form on $\mathbf F_{27}$ by OddThree §1. This form is nondegenerate since $\operatorname{Tr}(x)=x+x^3+x^9$ is a nonzero polynomial of degree less than 27. Multiplications by norm-one elements are self-adjoint for the form and have determinant one. The involution inverts this cyclic group of order thirteen, requiring displacement rank at least six by the doubling orbit, impossible.

## 4. Odd projective lines

Let $A_i=\mathrm{PSL}_2(q)$ with $q=p^f$ odd. The elementary translation groups give $f\le2$, with $f=1$ for two factors. Use [OddLinear §§1–2](../../B6/OddLinear.md) for the automorphisms, torus descriptions, elementary ranks and inverted cyclic estimates. In particular the elementary rank in $\mathrm{PGL}_2(q)$ is at most two and for $f=2$ the field part adds at most one. In two factors $r\le4$, since if there is an exchange the preserving part of $J$ injects into either projection by commutativity. Write $k$ for the odd one of $(q-1)/2,(q+1)/2$. A preserving involution $j$ acting nontrivially and projectively linearly on one factor inverts a cyclic subgroup of order $k$ of that factor. If acting thus on two, it inverts their product. By the two estimates of OddLinear §2 on this faithful binary space we have respectively
$$
         k<2^{d(j)+1},\qquad k^2<2^{d(j)+2}.
         \tag{A5}
$$
No extension kernel is required. We use the elementary orbit estimate of [Line §3](Line.md) as well. For a cyclic group inverted by an operator of displacement rank at most two, the order is at most five.

### 4.1. Prime fields

Three is nonsimple, five is treated at four, and eleven violates Test 1 by [OddLinear §§3–4](../../B6/OddLinear.md). If $J$ consists just of the identity and an exchange, the exchange inverts $a^{-1}a^j$ of order $p$ for a translation $a$ in one factor. Hence $p\le5$. Otherwise take the nontrivial preserving part. If it acts on just one coordinate no exchange is possible and $r\le2$. Hence $k<16$, $p\le31$. If it acts on both coordinates there is a member nontrivial on both, since two proper subgroups cannot cover a group. Then $k^2<128$ and $p\le23$.

Let $m_0$ be the odd part of the even one of $(p\pm1)/2$. If $m_0>1$, a cyclic group of order $m_0$ in the corresponding torus in each factor is normalized by $W_i$, by placing $W_i$ in the dihedral torus normalizer. This placement follows from its order giving the full 2-part and the torus inversion inside the simple group. In two factors choose the second torus by transport. The product $A$ of these cyclic groups satisfies $AW_0<D_0$, by its intersection with each factor, whence $A\le B_0$. Thus $[J,A]\le O_2(B_0)\cap A=1$ by (A2) and normalization of $A$ by $W_0$. This excludes exchange and puts each projection into the cyclic rotations, of elementary rank one. With both projections nontrivial (A5) gives $k^2<32$, and with just one projection $d(j)\le2$ gives $k\le5$. This leaves no such prime above eleven.

For $m_0=1$ and $11<p\le31$ the possibilities are $17,31$. At seventeen, simultaneous nonidentity projections invert $C_9\times C_9$. At least two distinct orbits of order-nine characters under squaring and inversion occur, by restriction to the elementary subgroup of order nine. Indeed a single orbit has just one kernel there, and smaller characters vanish there. Each orbit has six members, giving displacement rank at least six, impossible. With a single projection an inner involution inverts a translation of order seventeen since $-1$ is square, requiring rank at least four by doubling, again impossible. Without inner involutions $r=1$, excluding $k=9$.

At thirty-one (A5) has already excluded simultaneous projections. In the simple factor take $h$ of order sixteen in the nonsplit torus. Then $h$ is a product of two inner involutions by the inverting reflection. They are conjugate to $h^8$, since all inner involutions are conjugate. If $a=d(h^8)$ this gives $d(h)\le2a$. But some unipotent block of $h$ has size at least nine by faithfulness. On that block $h-1$ has rank seven more than $(h-1)^8$, giving $d(h)\ge a+7$. This excludes inner involutions. Once more $r=1$ cannot suffice for $k=15$.

### 4.2. Square fields

If a nontrivial projective linear member occurs, then $r\le3$ gives $k<32$, so $q\le49$. At $25,49$ we have $k=13,25$ requiring ranks at least six and ten by the doubling orbits of lengths twelve and twenty on a character of full prime-power order. If no such member occurs, $r=1$ and its involution is conjugate to Frobenius by [OddLinear §3](../../B6/OddLinear.md). There are at least $(q-1)/2$ distinct nonzero translation weights by the square scalars. Of these at most $p-1$ can be fixed, by identifying the dual with the field by trace. Thus the displacement rank is at least $(p-1)^2/4>2$ for $p\ge5$.

At nine, Test 1 excludes the inner and the pure-field extensions, and all eight nonzero translation weights occur by [T19/07 §3](../T19/07-socle.md). Each inner involution has rank at least four since $x\mapsto -x$ interchanges the four inverse pairs. Any field involution has rank at least three since only two nonzero weights can be fixed. In the projective linear group write $\rho$ for a split rotation of order eight, $h=\rho^2$ and $t=\rho^4$. An outside projective linear involution can be represented by an anti-diagonal reflection $e$ inverting $\rho$. The other reflection $eh$ is conjugate to it by $\rho$ or $\rho^{-1}$. As $d(h)>d(t)\ge4$ by the power ranks, $d(e)\ge3$. The remaining outer class, diagonal times field, contains no involution by [OddLinear §§3,6](../../B6/OddLinear.md).

It follows that $J$ has a nontrivial inner part, which forces $r=r'=3$ and all inner involutions to have displacement rank exactly four. The group $J$ maps to at most a line in the outer four by the missing class. Thus its inner part is a four in the dihedral eight. After conjugating take this four to be $\langle t,s\rangle$ with $s$ an inner reflection. We may use $\rho$ on $F$ here. Indeed a purely diagonal extension has elementary rank at most two, and the extension by just diagonal times field has only inner involutions. Hence this is the full extension.

By (A1), $C_F(t),C_F(s)$ are both hyperplanes in $R$. Consequently $s$ has displacement rank at most one on $C_F(t)$, and the same holds for $s^\rho$ by conjugation since $\rho$ centralizes $t$. Also both fix $[F,t]$ pointwise by quadraticity and conjugation. Their product is $h$ or $h^{-1}$. Therefore $h$ fixes $[F,t]$ pointwise and has rank at most two on $C_F(t)$. Set $B=\rho-1$ on $F$. Then $B^6=0$ by $(t-1)(h-1)=0$, whereas $B^4$ has rank four. There must be at least two blocks of length five or six, each giving rank two for $B^2$ on $\ker B^4$. This contradicts the bound two.

This proves the reduction. At seven it is Test 1 and [OddLinear §4](../../B6/OddLinear.md) that require the projective linear extension on each coordinate.

## 5. Finite scope of the reduction

The inputs are the T19 local, distance and primitive arguments, the specified parts of the catalogue comparisons under the supplied $K_C$ witnesses, and (439) on an actual elementary abelian normal subgroup. All uses of the pair in §§1–4 involve subgroups in the finite graph of T19/03, so the number of vertices is bounded by twice the original table order. Closures under products, conjugacy on the given group, and images and kernels on elementary quotients use the masks and ordered bases of [T19/01 §6](../T19/01-four.md). The rank arguments use elimination over finite fields or ranks of powers of a nilpotent operator. In particular the block calculation can use chain bases obtained by extending bases along successive kernels up to the dimension. For the joint odd cyclic weights one may take a common field of degree at most the odd exponent, by the multiplicative order of two modulo that exponent. The product estimate (A5) uses the finite orbit product of OddLinear §2. The only prime ranges after those bounds are through thirty-one, and the square fields through forty-nine. These are bounded finite arguments over $I\Sigma_1$. No general offender inequality or catalogue recognition of the original simple group enters this reduction.
