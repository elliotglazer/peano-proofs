# The crossing case and the fixed Frattini exclusion

**Theorem.** Under the strong hypotheses of [Cyclic](Cyclic.md) suppose
$$
 K=O_{3'}(H),\qquad H/K=P\rtimes\Sigma,\qquad
               P\in\operatorname{Syl}_3(H/K),\quad
                     \Sigma=C_2^s,\quad s=2\text{ or }3.
$$
Let $U$ be Sylow at two in $K$ and lift $P$ in $N_H(U)$. Then
$$
         [P,\Phi(U)]\ne1\qquad\text{or}\qquad
                               [P,\Omega_1 Z(U)]\ne1 .             \tag{1}
$$
Thus the action on the entire 2-kernel is not accounted for by the direct product of quaternion factors of [MinimalLift](MinimalLift.md) with a centralizing subgroup if both the Frattini subgroup and central involutions would be fixed.

The proof uses [Strict](Strict.md) to force a central subgroup through the quotient onto a nonzero sign. We supply the remaining small primitive check as part of the argument.

## 1. A rank-two primitive test

Take $X,T,R,M,C,Y,W$ as in [Primitive, §1](Primitive.md), without an offender hypothesis, from the escaping situation of its §4 with $H$ strongly 3-embedded. In particular $R=O_2(X)$, $M=X\cap H$, $C=\operatorname{core}_X M$, $Y=X/R$ and $W=T/R$. If $V$ is a binary $Y$-module with kernel in $C/R$, there is no four-group $B$ normal in $W$ such that
$$
          d_V(B)\le3,\qquad d_V(b)\le2\quad(b\in B^\#).              \tag{2}
$$
Here the two bounds are separate hypotheses.

For a solvable primitive quotient $X/C$ the proof in Primitive, §2, before the offender test, gives $Y$ an extension of a group of odd prime-power order by $W$, which acts faithfully on its Frattini quotient. The prime cannot be three, since the Sylow 3-subgroups are cyclic and a four-group cannot act faithfully on a cyclic 3-group. We give a direct argument here so no descent of elementary rank to an arbitrary quotient of the odd group is required.

Here is the direct solvable argument. The elementary four-group acts on the two-dimensional Frattini quotient by the two independent signs. Take the element negative on both. It inverts a lift of any given nonzero coordinate, by taking a difference and using invertibility of $-2$ at this odd prime $p$. The order of each such lift on the module is divisible by $p$, since the module kernel lies in the Frattini subgroup and the vector projects nontrivially. By the inverse-pair bound of [OddLinear, §2](../../B6/OddLinear.md) displacement at most two forces $p=5$, since $p<8$ and seven costs three. Rather than using elementary rank in a section, on the image of the odd group use just the following observation. A nontrivial absolutely irreducible constituent of a 5-group is either linear or has degree at least five, by abelian weights and induction as in [Square, §1](Square.md). The element negative on the top has displacement at most two and its commutators generate the odd group by the Frattini test. If such an irreducible is nonlinear, its central character on the centre of its image is faithful there, so its Frobenius orbit contains at least four inequivalent constituents by the primitive fifth root. If the involution permutes any of these in pairs, a pair alone costs at least five. Otherwise it preserves each isotypic summand and acts nontrivially on each, by generation of the odd group by differences, costing at least four. Thus all constituents are linear. The representation of the odd image is faithful, so this image is abelian and has at least two independent characters on its top in the sense that the occurring characters generate its full dual. One Frobenius orbit generates only a cyclic subgroup. Each orbit has length at least four, and the involution inverts the entire abelian group. Thus two orbits cost at least four dimensions. This excludes (2).

For nonabelian socle use exactly the rank and two-overgroup tests of Hyperplane, §2, before any estimate requiring rank three for $B$. The simple factors prime to three and the odd kernel over them were handled there by Binary and [ThreePrime](ThreePrime.md). For clarity on the rank hypothesis, in this case the order-five Sylows in the perfect cover project onto those of the image with cyclic odd-order kernel on each factor removed by [Socle, §3](../../B6/Socle.md), since the Suzuki groups have cyclic odd Sylows. Thus the bound descends. In the cases divisible by three there is just one factor by the cyclic Sylow-three condition. The remaining checks are as follows.

* The first Mathieu row has a plane at three by [SmallActors, §2](../../B6/SmallActors.md). At the first Janko row the automorphisms are inner and involution displacement is at least nine by §§2–3 there.
* In degree two over an odd field of order $q=p^f$, the field degree is at most two, by [OddLinear, §1](../../B6/OddLinear.md). A four-group meets the projective linear part nontrivially. The odd number among $(q\pm1)/2$ is less than eight by (43) there. This and the bound three for inversion of seven leave $q=5,7,9,11$. At nine the Sylow-three condition fails. At five use the even degree-two model over the field of four as in OddLinear, §3. For the inner group at seven and both groups at eleven the two explicit overgroups of OddLinear, §4 contradict uniqueness. In the projective linear extension at seven the Sylow group is dihedral of order sixteen, with no normal elementary four-group. Indeed a normal subgroup containing a reflection contains the square of the rotation of order eight.
* In dimension three over an odd field only prime fields remain by [Classical, §3](../../B6/Classical.md). At three the Sylow condition fails. At larger primes the outer 2-rank is at most one, since the diagonal part is odd and only the graph involution or the quadratic field involution remains by [OddThree](../../B6/OddThree.md). Thus an inner involution occurs in $B$. Its displacement is at least $(p^2-1)/2$ or $(p-1)^2/2$ by the estimates used in Hyperplane.
* In dimension three over the even field of order $2^n$ the linear case has $n$ odd and the unitary case $n$ even by the three-plane test of Hyperplane. Thus the outer 2-part has rank at most one in either case by [EvenThree, §§1–4](../../B6/EvenThree.md), and an inner involution has displacement at least $2n$ by (44) there and [ThreeModules, §4](../../B6/ThreeModules.md). The linear case at two uses the degree-two model at seven.
* In even dimension two, $Y=\operatorname{SL}_2(2^n)\rtimes\Gamma$ with $\Gamma$ a 2-group of field automorphisms by Primitive, §3. The two opposite point stabilizers have a common torus of order $2^n-1$. Their preimages are distinct conjugates of $M$ by double transitivity and uniqueness. Hence $n$ is odd by strong embedding and $\Gamma=1$. For $n\ge3$ any involution costs at least $n$ by [LinearProduction, §1](../../B6/LinearProduction.md). At $n=1$ there is no four-group.

This proves the test.

## 2. Choosing an inverted weight

Suppose both subgroups in (1) were centralized. Take the groups $T,T_1,A,Z,X,R,M,E$ of [Interlock](Interlock.md) and [Strict](Strict.md). In particular
$$
          Z=\Omega_1 Z(T),\qquad E=\langle Z^X\rangle\le\Omega_1 Z(R),
          \qquad C_T(E)=R,\qquad E\not\le U .
$$
The action of $X/R$ on $E$ has kernel contained in $C/R$. The map $E\to\Sigma$ from the quotient of $H$ is nonzero and fixed by $M$, because $M$ lies in $H$ and $\Sigma$ is abelian. It vanishes on $Z\le U$. Therefore some binary coordinate of this map is **moved by $X$**, since $Z$ generates $E$ under $X$.

Take $e\in E\setminus U$. The image of $e$ in $\Sigma$ acts nontrivially on $P$. Choose a normal abelian subgroup of $P$ invariant under $\Sigma$ and self-centralizing as in [Elementary, §1](Elementary.md). Its subgroup of elements killed by three is faithful for $\Sigma$. Thus there exists an order-three element $a$ spanning a simultaneous sign line of $\Sigma$, with sign negative at the image of $e$. We use the action of $\Sigma$ on the lifted $P$ via $T_1$. We do **not** need $e$ itself to normalize $\langle a\rangle$.

Let
$$
                         L=[U,a],\qquad V=L/Z(L).
$$
As in Interlock, §1, for this single coprime actor $U=L C_U(a)$ with commuting factors, $Z(L)=L'=\Phi(L)$ is elementary and lies in $A$, and $a$ has zero fixed space on $V$. The group $L$ is nontrivial by $C_G(U)\le U$. Both $L$ and $Z(L)$ are normal in $T$ since $T_1$ normalizes $\langle a\rangle$. The action of $T$ on $V$ factors through $\Sigma$, so $e$ inverts the action of $a$ there. Writing
$$
                D=[V,e]=C_V(e),\qquad d=\dim D ,
$$
we have $\dim V=2d$ by the inverse weight interchange over $\mathbf F_4$. Moreover $D$ is totally singular for the square map $Q:V\to Z(L)$ since $[L,e]\le L\cap E$. Write $\beta$ for the polar commutator form.

## 3. The hyperplane estimate

Every member $x$ of $E$ having negative sign on $a$ fixes $Z(L)$ pointwise. Indeed its fixed space on $V$ is $[V,x]$, totally singular by the argument for $e$. Extend scalars for the bilinear form to $\mathbf F_4$. It pairs only the two opposite nontrivial $a$-weights, since $a$ fixes $Z(L)$. For inputs $v,w$ of opposite weights we have
$$
                0=\beta(v+v^x,w+w^x)
                    =\beta(v,w)+\beta(v,w)^x .
$$
The cross terms vanish by equal weights. The values span $Z(L)$ by $L'=Z(L)$. This proves the assertion. Since the negative elements generate $E$, the whole of $E$ fixes $Z(L)$. Thus $Z(L)\le C_T(E)=R$.

The spaces $D$ and $D^a$ span $V$ directly. Indeed on the two nontrivial weight spaces $D$ is the graph of the interchange by $e$, and the two different scalar factors for $a$ make the translated graph disjoint. The same conclusion follows from $e$ inverting $a$ on $V$ and the zero fixed space of $a$. Both summands are totally singular. Since $\beta$ has zero radical, the orthogonal complement of $D$ is exactly $D$. To see this, a vector with a component in $D^a$ perpendicular to $D$ would have that component perpendicular also to $D^a$, hence zero.

Let $E^+$ denote the sign kernel on $a$ in $E$. Its elements centralize $[L,e]\le E$, so fix $D$. They commute with the action of $a$ on $V$, hence fix $D^a$ as well. For $x\in E^+$ write $x=u t$ with $u\in U$ and $t\in T_1$. Then $t$ centralizes $a$ and acts trivially on $V$. It centralizes $L$, since $l\mapsto[l,t]$ is a homomorphism from $L$ to $Z(L)$ constant on $a$-orbits, and $[L,a]=L$. The action of $x$ on $L$ is therefore induced by an element of $L$ using $U=L C_U(a)$. The vector of this element on $V$ is orthogonal to $D$, by centralization of $[L,e]$. Hence it lies in $D$. This bounds the order of the image of $E^+$ on $L$ by $2^d$.

On the other hand the image of $L\cap R$ on $V$ is precisely $D$. It is contained there by centralization of $e$ and contains $D$ by $[L,e]\le E\le R$. Therefore
$$
          B=LR/R\triangleleft T/R,\qquad B\text{ elementary of rank }d,
             \qquad d_E(B)\le d+1 .                                \tag{3}
$$
The last bound is the index of $C_E(L)$ using $E^+$ and its index two. By [Hyperplane](Hyperplane.md) the noninvariant $M$-fixed coordinate of §2 rules out $d\ge3$.

## 4. The two remaining dimensions

The form $(v,w)\mapsto\beta(v,w^a)$ on $D$ is alternating with values in $Z(L)$. Indeed $v+v^a=v^{a^2}$ by absence of fixed points of $a$ on $V$, and each of these three vectors is singular. Its values span $Z(L)$ since $V=D\oplus D^a$ and both summands are totally singular. This rules out $d=1$, since a nontrivial finite 2-group $L$ has nontrivial centre. At $d=2$ the space of alternating pairs is one-dimensional, so $|Z(L)|=2$. Each member of $L$ has displacement at most one on $E^+$ because $[E^+,L]\le Z(L)$, by the inner action proved above. Thus it has displacement at most two on $E$. Together with (3) this is exactly (2), impossible by §1. The case $d=0$ was excluded by $L\ne1$, $C_V(a)=0$ and the Frattini test. This completes the proof of (1).
