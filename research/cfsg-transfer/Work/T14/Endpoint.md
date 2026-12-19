# Plane charts at degrees nine and ten

## 1. The starting groups

Use the **maximum** hypotheses of [Maximum](Maximum.md), now for $S(V)$ of linear or unitary degree $n=9,10$ or symplectic degree $n=10$, parameter $q=p^f$ odd. In the notation of [Local](Local.md) use [T07, Maximum P1–P8](../T07/Maximum.md) at each occurrence of the chosen simple type. This gives the actual lift to $H_t$ at all occurrences. Use [T30, Blocks D2–D3](../T30/Blocks.md) for the selection. Thus we have
$$
 M_t\lhd X_t,\qquad r_2(C_{X_t}(M_t))=1,\qquad
 K\lhd H_t,\quad K/Z(K)\cong S(V),\quad [K,U_t]=1 .
$$
Here $K$ is the terminal derived preimage of $M_t$. We also have
$$
 D(A)=\bigcap_{a\in A^\#}U_a=1
 \quad\text{for every hyperplane } A\le\langle u,v,w,z\rangle ,       \tag{1}
$$
where $u,v,w,z$ are the prescribed signs in $K$ of any four disjoint planes. Indeed the completion $W(t)$ in P1 is trivial by P1–P7 and [T06, Corollary](../T06/Corollary.md). The four signs determine it by [T07, FirstSign A1–A2](../T07/FirstSign.md), including the pure subgroup in C over three. The signs are independent by the spare, and the simultaneous choices here are the ones in $K$ by odd kernels. The literal inputs include [Checks V3–V5](Checks.md), [T11, Orders O2](../T11/Orders.md) for both exact large orders and [T10, Perfect](../T10/Perfect.md) at 19 and 20.

At each plane sign $u$ of $K$ on $U$, the old perfect group on $V_U$ transfers to $X_u$ as in [T07, FirstSign A2](../T07/FirstSign.md). We have either a singleton on
$$
                         V_U\oplus D,\qquad 0\le c=\dim D\le2,
$$
or two components interchanged by $t$, each on $V_U$, with the old block diagonal. These alternatives follow from [T07, EndpointBlocks M1](../T07/EndpointBlocks.md) applied to the label of degree $n-2$. The identification on that block is natural up to the allowed semilinear and dual changes and the lifted plane signs agree by [Signs §1](Signs.md). All prescribed plane signs are $K$-conjugate, so the alternative and the dimension are constant.

These components are intrinsic as a set in $X_u$ by the comparison in [Planes §2](Planes.md). For precision, an extra orbit of this label has a perfect fixed block with simple quotient containing a four and a quaternion, of order greater than that on the old plane. Indeed in the split row the greatest fixed degree is at least four, in a halved row at least four as well, and descent or polarity uses full degree at least seven. In degree four of type A one can use the even line signs modulo scalars. In C use products of corresponding quaternion generators on two planes, whose squares and commutator are the full central sign. A quaternion on a single plane survives by the other plane. For the quadratic polarity in dimension at least seven see [Twelve §5](Twelve.md). The order bounds follow from the defining valuations, also on field descent. Such a factor cannot come from the rank-one centralizer or the old plane in $C_{X_t}(u)$ by [Signs §3](Signs.md).

## 2. Separating two old blocks

Consider $x$ the product of two or three of the prescribed plane signs. Put $R$ equal to its negative block, $P$ its complement. The two old perfect special groups in $C_{X_t}(x)$ transfer to canonical lifts in $C_{X_x}(t)$ as in [Twelve §4](Twelve.md). In particular the individual plane signs on either side belong on that side in the product of its supporting components of $X_x$, by the terminal derived and odd-index argument of [Local §2](Local.md). The simultaneous fixed labels, without specifying which is negative, are
$$
\begin{array}{c|c}
\text{ambient}& \text{two fixed degrees}\\ \hline
 A_9 & 5,4\ \text{or }6,3\\
 A_{10}& 6,4\\
 C_{10}& 6,4 .
\end{array}                                                     \tag{2}
$$
The subscripts in this display count natural coordinates. The signs of the two type A labels are the same.

**Separation.** The two orbits of supporting components in $X_x$ are disjoint.

Indeed two lifts in the same orbit give a singleton with simple quotient $F_*$ and two fixed components modulo the odd core of the fixed group of the action of $t$, by [LocalTransfer (3)](../../HighRank/outer/LocalTransfer.md). In particular the product of the two simple labels is a section of $F_*$. At a literal index in A the total defining valuation is at least sixteen. At three the larger label also has a divisor $11^2$ or 61 from the index five term, so [Checks V5](Checks.md) leaves only 25. But the order maximum is less than $2\cdot3^{99}<N_{25}$. In C the total is at least thirteen, exceeding all bounds except possibly at three. There only 19 and 20 have sufficient valuation below the maximum, since $|\operatorname{PSp}_{10}(3)|<N_{24}$. Both have trivial perfect central 2-kernel. But $x$ itself belongs to the negative lift, hence to the singleton, and is central in $X_x$, impossible.

Exceptional and half hosts are impossible by [T07, Diagram G4](../T07/Diagram.md), with its exact order hypothesis at C over three. Alternating and even-characteristic hosts are excluded by [MarkedAction §2](../../HighRank/outer/MarkedAction.md), using the larger label for the inner element as in [T06, Numerical N3](../T06/Numerical.md). For odd classical hosts the product has sectional 2-rank at least eight by taking the quotients of disjoint quaternion planes by their centers in each factor. Thus the ambient degree is at least six, or eight if quadratic, by [Blocks §3](Blocks.md). The natural automorphism and fixed-group descriptions there apply, with an identification chosen for the one operator in triality degree. A quadratic block of degree at most five is handled by [NarrowReturn §4](NarrowReturn.md), one of degree six by [ThinReturn §1](ThinReturn.md).

In a different characteristic a degree-six label in (2) is impossible by the cubic section and degree-thirteen test of [PlaneReturn §1](PlaneReturn.md), applied to the whole host and the contributing block. For degree five at $q\ge5$ the section $\operatorname{PSL}_2(q^2)$ in four positions gives the degree bound twelve by [T07, TwoStep R6](../T07/TwoStep.md). Its characteristic rank bound ten on the contributing block exceeds the general linear bound seven on the label. At three the order of either five-dimensional label has valuation at most two at every prime other than two and three by R6. Every classical simple block of the new odd characteristic except a projective line has valuation at least three at that prime. A projective line is excluded by the two quaternion planes on the label, as in NarrowReturn §4.

In the same characteristic apply NarrowReturn §4 for type A degree five and PlaneReturn §1 for both families in degree six. This identifies the larger block exactly in family, parameter and degree. Two factors then require the ordinary split decomposition. The ambient degree is at most $n$ by the order comparison and the remaining simple label needs at least its listed degree by the defining valuation. Thus the other block has precisely its listed degree too. The canonical lifts are the two ordinary special lifts up to central kernels. Now $x$ on its negative block is the product of the prescribed two or three plane signs there. Computing the quaternion commutators in this block as in [Planes §4](Planes.md) makes its image the ordinary sign on the same block in $F_*$. That action is noncentral since the other block is nonempty. This contradicts $x\in Z(X_x)$ and proves separation.

At the product $x=uv wz$ of **all four** plane signs the negative block on eight dimensions supplies an actual ordinary fixed lift in $X_x$, or a diagonal on two equal components, by EndpointBlocks M1 at degree ten. In A at degree nine we may use the larger degree-ten order bound at the same parameter, since orders increase in degrees nine to ten by the order formulas. The literal and exceptional tests are thus still valid. In particular the four plane signs act as ordinary signs in the supporting components.

## 3. Three transfers of an odd displacement

Suppose $a,b$ are distinct members of the list $u,v,w,z$. Let $x$ be a nonempty product of members of this list. For $d\in U_a$ commuting with $x$ and inverted by $b$ we have
$$
                           d\in U_x                                  \tag{3}
$$
in each of the following situations.

1. $x$ is a single sign different from $a,b$.
2. $x$ has weight two or three and $a,b$ lie on opposite sides of its decomposition.
3. $x$ has weight four.

Indeed the image of $d$ in $X_x$ belongs to $O(C_{X_x}(a))$ by the onto homomorphism from the double centralizer, since $C_{U_a}(x)$ is odd normal there. In case 2 the image of $b$ belongs to the product of components centralized by $a$, by separation. Those components are still subnormal in $C_{X_x}(a)$ and commute with its odd core. In cases 1 and 3 the images of $a,b$ in the supports of §1 or the end of §2 are disjoint plane signs. In each such coordinate the special group on the complement of the plane of $a$ has degree at least five, is perfect and gives an actual component in $C_{X_x}(a)$ by the ordinary split description and central displacement. The image of $b$ belongs to this group or the product of the two such groups by the plane commutator prescription. Thus again $b$ centralizes the image of $d$. Inversion and odd order prove (3).

## 4. Lifting the components at a plane

Let $E=\langle v,w,z\rangle$ and take $y\in U_u$ fixed by the kernel of a nonzero binary character $\beta$ on $E$. First let $\beta$ have weight one, say supported on $z$. Then
$$
                       d=y^{-1}y^z
$$
lies in $U_u$, is inverted by $z$ and is fixed by $v,w$. By (3), case 1, it belongs to $U_v\cap U_w$. For any product of two or three of $u,v,w$ take one of the factors for $a$ in case 2 of (3) and $b=z$. Thus $d\in D(\langle u,v,w\rangle)=1$ by (1).

Next let the weight be two, say supported on $v,w$. Use $d=y^{-1}y^v$. This time $d$ belongs to $U_u$, is inverted by $v$ and is fixed by $z,vw$. It belongs to $U_z$ by case 1. In the hyperplane $\langle u,z,vw\rangle$ consider the four products
$$
                          uz,\quad vw,\quad uvw,\quad zvw .
$$
Use $b=v$ in case 2, choosing $a=u,u,z,u$ respectively. The full product is covered by case 3. Thus again $d=1$ by (1).

Take a chief series inside $U_u$ invariant under $U_u K_{V_U}$, where $K_{V_U}$ is the old perfect lift on the complement of $U$ in $K$. Its factors are elementary abelian of odd characteristic. As in [T06, Ten X6](../T06/Ten.md), no weight one or two can occur on a factor for the action of $E$. A vector of that weight lifts in its odd fiber to an element fixed by the kernel of the weight, and the preceding displacement calculation contradicts the specified inversion on the vector. If weight three occurs, the negative eigenspace of $z$ consists just of this weight space. The old perfect four-space lift on the planes of $v,w$ centralizes $z$, so preserves the space. But $v$ acts there by a scalar. The kernel of this action thus contains all commutators of $v$ with the four-space lift. Their normal closure is the whole lift since $v$ is noncentral in its simple quotient, the kernel to that quotient is central, and the group is perfect. This contradicts the action of $v$ as minus identity.

Consequently the signs act trivially on each chief factor. The old $K_{V_U}$ is normally generated by such a sign by the same perfectness argument. Its action on $U_u$ is therefore trivial, since automorphisms acting trivially on an invariant series with abelian factors form a solvable group. Finally the perfect lifts in $H_u$ of the supporting components of §1 **centralize $U_u$**. Indeed $C_{H_u}(U_u)$ is normal in $H_u$ and its image in $X_u$ contains the old block with noncentral projection on each of those components. Taking commutators separately with each component gives the entire component there. Its preimage modulo the centralizer is then solvable, so its terminal derived subgroup is in the centralizer. This makes each lift quasisimple.

Thus [Local §5](Local.md) applies with $W=1$, $N=Y=G$, $Q=1$ for the charts at planes. In particular the old perfect groups lie in the indicated actual charts. To verify the last assertion directly, their images lie in the supporting product in $X_u$, and any perfect group in its full preimage lies in its terminal derived subgroup. That subgroup is the product of the actual lifts since they centralize the odd kernel.

Only the four simultaneous plane signs and chief sections of the indicated normal odd subgroup have been added to the tests of [Twelve](Twelve.md). The series is obtained by subgroup masks, its lengths bounded by the group order. The weights are the eight elementary characters on the fixed triple, tested by equality or inversion. The normal closures, actions and group comparisons are the finite tests of Local §6.
