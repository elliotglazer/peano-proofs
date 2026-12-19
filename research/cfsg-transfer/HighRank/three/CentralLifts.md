# Involutions over cyclic central factors

We complete [Six](Six.md). The following local restrictions are useful even when $U$ has class two but exponent greater than four.

**Theorem.** Under the strong hypotheses of [Frattini](Frattini.md) for the elementary complement case, a Sylow 2-subgroup $U$ of $K$ cannot have class two and $|U:\Phi(U)|=64$.

We suppose otherwise. By Six, $U=K=O_2(H)$, $P=C_3^3$, and $H/U=P\rtimes\Sigma$ with $P$ lifted as before. The three individual axes $P_i$ act on the three binary planes of $U/\Phi(U)$, and $\Sigma$ acts diagonally on $P$ with signs $\alpha_i$. Each is nontrivial, and they span the dual of $\Sigma$. At rank two the three signs cannot all be different by [ThreeSigns](ThreeSigns.md). Thus at rank two exactly two coincide; at rank three all three are independent.

## 1. The abelian layers and the centre

Use additive notation on abelian sections where convenient. Set
$$
       M=U/U',\qquad N=U',\qquad C=C_N(P),\qquad W=[N,P].
$$
By class two $N$ is central in $U$. We have $C_U(P)=C$, since $M$ has zero fixed subgroup under $P$ by its top and coprime action. This is nontrivial by [Lifts, §2](Lifts.md). In fact if the Sylow lift $T_1$ normalized $P$ with trivial kernel over $\Sigma$, then all the mixed types would have involutory lifts in $N_H(P)$, impossible. We may and shall take $T_1$ containing $C$, with $T_1/C=\Sigma$. The nontrivial abelian 2-group $C$ has a nonzero involution fixed by $T_1$, and this is central in $H=UPT_1$. Hence the hypothesis $\Gamma=\Omega_1 Z(H)\ne1$ of [CentralPlane](CentralPlane.md) is met. In particular
$$
        Z(U)=N=C\times W .
$$
Write $A=\Omega_1 Z(U)$ as there.

The abelian group $M$ is the direct product of $M_i=[M,P_i]$. Indeed the other axes centralize $M_i$ since they do on the top and by the odd automorphism test on an abelian 2-group. More explicitly the coprime idempotents onto the $P_i$-fixed subgroups commute, and the decomposition into simultaneous images and kernels has just the indicated three terms on the top, hence on $M$. Each $M_i$ has type $(2^{a_i},2^{a_i})$ with $a_i\ge1$. Any nonzero power layer has dimension two since it is an image of the irreducible top plane. A lift of a top basis is a basis over the residue ring of exponent $2^{a_i}$ by the order count.

The commutator is an alternating biadditive map on $M$ with values in $N$. On $M_i\times M_i$ its image generates a cyclic group $C_i=\langle z_i\rangle$ of order $2^{e_i}$, $0\le e_i\le a_i$, where $z_i$ is the commutator of lifts of a basis. The action of $P_i$ on this cyclic group is trivial since it has odd order and the automorphism group is a 2-group. Thus $C_i\le C$. On $M_i\times M_j$ for $i\ne j$ write $W_{ij}$ for the generated image. It is centralized by the remaining axis and has zero fixed subgroup for $P_i$ or $P_j$ separately, by biadditivity and $M_i=[M_i,P_i]$, $M_j=[M_j,P_j]$. Consequently
$$
                       C=\prod_i C_i,\qquad
                       W=\prod_{i<j} W_{ij}.                         \tag{1}
$$
The second product is direct by the distinct pairs of acting axes. The first need not be. These assertions follow since all the commutators generate $N$ and the odd fixed-part projections split off the indicated terms. Every individual weight on an elementary layer of $W_{ij}$ has both coordinates $i,j$ nonzero and no others. In the moving-centre case $W\ne1$, $W_{ij}=1$ whenever $\alpha_i=\alpha_j$ by CentralPlane, §3.

An element $t\in T_1$ projecting to $s\in\Sigma$ acts on $C_i$ by the sign $\alpha_i(s)$. Here are details to include higher powers. Choose $p_i$ generating $P_i$ and identify $M_i$ with the additive group of the ring
$$
             \mathcal R_i=(\mathbb Z/2^{a_i})[u]/(u^2+u+1)
$$
with $p_i$ acting as multiplication by $u$. The action has $1+p_i+p_i^2=0$ since its fixed subgroup is zero. A vector nonzero on the top and its translate form a basis, giving the identification. A commuting automorphism is multiplication by a unit, and one inverting $p_i$ is multiplication by a unit followed by the involution $u\mapsto u^2$ of this ring. Let a bar denote the latter involution. The determinant of multiplication by $c$ is $c\bar c$ and the bar has determinant $-1$, directly in the basis $1,u$. Since $t^2\in C\le Z(U)$, its square acts trivially on $M_i$.

For the negative sign this gives determinant $-1$. For the positive sign choose $r\in T_1$ of negative sign on $P_i$, which exists since $\alpha_i$ is nontrivial. The two operators on $M_i$ commute since $T_1/C$ is abelian. Thus $c=\bar c$, so $c$ is an ordinary scalar, as seen from the coefficient of $u$ in the basis. Hence $c\bar c=c^2=1$. This proves
$$
                  x^t=x^{\alpha_i(s)}\quad (x\in C_i).               \tag{2}
$$

We record two consequences.
* If $W=1$, the order of $z_i$ is exactly $2^{a_i}$ for every $i$. Otherwise a nonzero multiple of a basis vector in $M_i$ is in the radical of the full commutator form, impossible since the radical is zero by $Z(U)=N$.
* If $W\ne1$, all nontrivial $C_i$ have the same terminal involution by (3) of CentralPlane, since every such involution is central in $H$. Also $\dim\Omega_1 C\le2$ by that note. In particular any subgroup generated by $C_i$ for axes of the same sign is cyclic, since $\Sigma$ acts on that whole subgroup by simultaneous inversion or identity, and its elements killed by two belong to $\Gamma$.

## 2. The order-two equations

Fix a nonzero $s$ occurring as the projection of an involution of $T$ and choose $t\in T_1$ over it. Positive and negative indices below refer to $\alpha_i(s)$. Put
$$
        C_+=\prod_{i\ \mathrm{positive}} C_i,\qquad
        C_-=\prod_{i\ \mathrm{negative}} C_i .
$$
Then $C=C_+C_-$, with $s$ acting as identity and inversion on the two respective factors.

For an abelian 2-group $B$ with an operator $s$ squaring to one put
$$
                H^1_s(B)=\ker(1+s)/(1-s)B .
$$
It is killed by two. The notation will be used only for this explicit quotient. If a binary section splits into pairs of individual weight spaces exchanged by $s$, its fixed and displacement spaces agree, so this quotient vanishes. The same holds on an abelian group admitting an invariant series of such sections, by solving for a displacement on the first quotient, subtracting it and continuing in the subgroup.

For the moment consider $s$ with the property
$$
                W_{ij}=1\quad\text{if both }i,j
                               \text{ are positive}.                \tag{3}
$$
This holds automatically if $W=1$ or if there is at most one positive axis. Then $H^1_s(W)=0$ since every individual weight of each nontrivial $W_{ij}$ is moved. Here we use additive ternary coordinates, so even inverting both indices moves the individual weight. Also $H^1_s(M_i)=0$ at negative indices. At a positive index $s$ centralizes $P_i$, so $H^1_s(M_i)$ is either zero or a single binary plane with $P_i$ transitive on the three nonzero members. Indeed it is a section of a rank-two abelian group and its nonzero composition factors under $P_i$ must have binary dimension two.

Every involution $y$ projecting to $s$ in $H$ can be brought into $U t$ by conjugacy in $H$. In fact its projection to $P\rtimes\Sigma$ has order two and removing the odd factor by conjugation in $P$ gives $s$. For $y=u t$ the image $m$ of $u$ in $M$ belongs to $\ker(1+s)$ since $t^2\in C$. Conjugation by $U$ changes $m$ by any member of $(1-s)M$. We can therefore suppose $m$ has only positive coordinates. For $y$ with $3'$-centralizer in $H$ the class in every positive $H^1_s(M_i)$ must be nonzero. To see this, first choose the representative with that coordinate zero. Modulo $W$, a member with that coordinate zero commutes with $P_i$. Indeed its displacement in $C$ is central in $U/W$, fixed by $P_i$, and so gives a trivial map from the odd group to the 2-group. The same holds for the factor $t$, which centralizes $P_i$. In $H$ itself the involutions over that element of $H/W$ form a single $W$-conjugacy class by $H^1_s(W)=0$, since the action on $W$ is just $s$. This class has 2-power size and is invariant under $P_i$. It therefore contains an involution centralized by $P_i$, contrary to the $3'$-centralizer assumption.

To adjust $m$ we only need conjugation by the subgroup generated by the positive $P_i$. It centralizes $t$ and acts transitively on each nonzero coordinate class independently. Thus all the involutions with $3'$-centralizer over $s$ can be conjugated to have **the same** $m$.

We also need a necessity when $s$ is nonexceptional, meaning that every involution over $s$ has $3'$-centralizer in $H$. Here we temporarily **drop (3)**. The preceding necessity of nonzero classes in the positive coordinates still holds. A zero class again gives, after conjugation, an element modulo $W$ fixed by $P_i$. Its involutory lifts, if nonempty, form a coset of the subgroup of the abelian $W$ inverted by $s$. Hence $P_i$ has a fixed point on this set of 2-power size. Here that fixed involution need not be conjugate to the one we started with, which is why we impose nonexceptionality.

In $(U/W)\langle t\rangle$ the equation for the square of a lift, with $m$ as above, has target $C/2C_+$ and is
$$
                    t^2+\sum_{i\ \mathrm{positive}} q_i(m_i)=0
                                  \pmod{2 C_+}.                    \tag{4}
$$
For a positive coordinate take a lift $u_i\in[U,P_i]$ centralizing the product of the other two axes. This exists by coprime lifting since $[U,P_i]$ is $P$-stable and maps onto $M_i$. Take $q_i(m_i)$ to be the central contribution $(u_i t)^2 t^{-2}$ modulo $2C_+$. Before reduction this contribution belongs to $C_i$. Indeed it lies in $N$ by the condition $(1+s)m_i=0$, and it is fixed by the other axes since $t$ normalizes their product. Hence it belongs to $C$ by the description of $W$, which has no weights supported on a single axis. Moreover it belongs to $[U,P_i]$, which is normalized by $t$. Since $[U,P_i]'=C_i$ by the commutator formula and $[U,P_i]/C_i$ has no nontrivial $P_i$-fixed points by coprime action, the assertion follows.

Different positive coordinates commute modulo $W$, and changing a lift by a member of $C$ changes its square by an arbitrary norm in $2C_+$. Conjugacy under the positive $P_i$ and by lifts from $M$ shows $q_i$ is constant on each $P_i$-orbit in $H^1_s(M_i)$ modulo $2C_+$. For the latter conjugations, an element with square in $C$ has that same square after conjugation by $U$.

For a nonzero $s$ there are at most two positive indices since the three signs span the dual of $\Sigma$. If at most one positive coordinate is used, (4) is sufficient for an actual involution by the exact lifts just constructed, as no cross commutator remains. Thus for a nonexceptional occurring $s$ the values $q_i$ at the nonzero classes of the positive coordinates are independent in $C_+/2C_+$. Indeed omitting any nonempty subset with sum zero leaves at most one positive coordinate in use, giving an involution with a vanishing positive coordinate, impossible. In particular every such $C_i$ is nontrivial.

## 3. The ambiguity of the central lift

Return to (3). We count the possible $H$-conjugacy classes over $s$ having $3'$-centralizer in $H$. After fixing $m$ as in §2, the remaining choices of a lift, when one exists, differ by an element of $\ker(1+s)$ in $N$. Conjugacy by $N$ accounts for $(1-s)N$, and $H^1_s(W)=0$. On the other factor the group of remaining differences is
$$
                       H^1_s(C)=
                  \frac{(\Omega_1 C_+)C_-}{2C_-} .                  \tag{5}
$$
Indeed each member of $C$ is the product of positive and negative factors, and its norm is twice its positive factor. Formula (5) allows an intersection between $C_+$ and $C_-$.

All of $C_-$ is accounted for by further conjugation. Take a negative index $i$. Choose $v\in M_i$ so $v,v^t$ are a basis, possible by the interchange on the top plane. For a lift $x$ of $v$ put $w=x x^t$. Its projection in $M$ is fixed by $s$. Since $t^2\in N$, we have
$$
                 w^{-1}w^t=(x x^t)^{-1}(x^t x),
$$
a generator of $C_i$ by the chosen basis. The element over $s$ under consideration has form $u t$ with only positive coordinates in $uN$. Consequently $[w,u]\in W$, so replacing $t$ by $u t$ in the displacement of $w$ does not change its $C$ component. Conjugation by $w$ therefore realizes this central difference up to inversion and $W$. The $W$ part can be removed as above. These changes do not depend on which central lift we begin with since $U$ centralizes $N$. This proves the assertion for every negative index.

It follows that the number of classes in question is at most $|\Omega_1 C_+|$. In particular it is at most two when there is a single positive axis, and at most one if there is no positive axis or if $\Omega_1 C_+\le C_-$.

### The additional correction when $W=1$

In this case each $a_i=e_i$, as shown in §1. For a positive axis we can also remove the terminal involution of $C_i$ by conjugation. We detail the calculation since independent cyclic factors cannot be presumed.

Write $s$ on $M_i$ as the ordinary scalar $c$ from §1. The nonzero group $H^1_s(M_i)$ is required for any lift counted here. This forces $c=1$ or $-1$ modulo $2^{a_i}$. Indeed for $a_i\le2$ these are all square roots of one among the units. For $a_i\ge3$, if neither factor $c-1,c+1$ vanishes modulo $2^{a_i}$, their valuations are one and $a_i-1$ since the even factors differ by two and their product is zero. Hence $\ker(1+c)=(1-c)M_i$, excluded.

For $c=1$, the chosen $m_i$ is a nonzero member of $M_i[2]$. Choose $v\in M_i$ pairing with it under the commutator to the terminal involution of $C_i$, possible by $e_i=a_i$. For $c=-1$ and $a_i>1$, the chosen $m_i$ is nonzero modulo $2M_i$. Choose $v\in M_i[2]$ with the same pairing, again using $e_i=a_i$. In either case $v$ is fixed by $s$. We can choose a lift $w$ of $v$ centralized by $t$. Indeed in the first case on the preimage of $M_i$ in $U$, the displacement by $t$ is a homomorphism into $C=N$ trivial on $C_i$ but not necessarily on the other $C_j$. Restrict it to $[U,P_i]$. This group is preserved by $t$, the displacement is central, and the homomorphism is constant on $P_i$-orbits since $t$ commutes with $P_i$ and $P_i$ fixes $N$. As $[[U,P_i],P_i]=[U,P_i]$, the displacement is trivial. In the second case apply the same argument to the subgroup
$$
             D_i=\{x\in[U,P_i]:xN\in M_i[2]\}.
$$
The displacement there is again a central homomorphism constant on $P_i$-orbits, hence zero on $[D_i,P_i]$. The latter still maps onto $M_i[2]$. Conjugation by this $w$ has the required effect on $u t$ since the other coordinates pair trivially with $v$. This proves the additional correction.

Consequently when $W=1$ there are at most **two** $H$-classes with $3'$-centralizer over any given nonzero $s$, and at most **one** if at most one axis is positive. Indeed $C_+$ is generated by at most two cyclic groups, so $\Omega_1 C_+$ has rank at most two and a nonempty set of positive indices supplies at least one terminal involution. The bound allows the product of two cyclic groups sharing an involution, whose full subgroup of elements killed by two may exceed the span of their two terminal involutions.

## 4. Excluding $W=1$

Here $\dim\Omega_1 C\ge1$, and some $a_i\ge2$. Otherwise all squares are central since $M$ has exponent two, and $P$ centralizes the centre, contrary to [Frattini](Frattini.md). An axis with $a_i\ge2$ gives an involution in $U$ with nonzero projection to that axis alone. Indeed for the elements of $M_i[2]$ squaring arbitrary lifts defines a map into $C/2C$, with polarization the commutator modulo $2C$. This polarization vanishes since $M_i[2]\le2M_i$. Hence the map is linear and $P_i$-invariant, so zero. Correct by a member of $C$ to make the square trivial. The resulting involution centralizes the other two axes. For example the preliminary lift can be taken in $[U,P_i]$ centralized by the other axes as in §2.

There are at least three distinct $H$-classes in $U$ with 3-divisible centralizer in $H$. If $\dim\Omega_1 C\ge2$, use the noncentral-in-$U$ involution just obtained and two $H$-classes in $\Omega_1 C$, since one nonzero member there is central in $H$. If $\dim\Omega_1 C=1$, then $C$ is cyclic of order at least four, and the same squaring argument works for all three axes. For $a_i=1$ the polar values lie in the unique subgroup of order two, contained in $2C$. The three classes from the individual axes are distinct since conjugation by $H$ preserves the decomposition on $M$. These three or more classes in $U$ give distinct $G$-classes by [CentralPlane, §1](CentralPlane.md). Every representative of one of these classes in $H$ with nonzero projection to $\Sigma$ must have $3'$-centralizer in $H$, by that same fusion observation.

When $\Sigma$ has rank two, the two mixed projections are individually required in each class by Both. This contradicts the upper bound of two in §3 at either projection. When $\Sigma$ has rank three, call a projection single, double or triple according as it is negative on one, two or three axes. If the triple occurs, at most one of the three chosen classes can use it by §3. For any fixed pair of coordinates the count of two reflections there is positive in every class by [Ratios](Ratios.md), since it occurs on the triple. Thus at least two of the three chosen classes must use the very same double, impossible by §3. If the triple is absent, the occurrence of any double likewise requires that exact double in every class. If both doubles and triple are absent, each single is required in every class by [Dihedral](Dihedral.md), again exceeding the upper bound of two. This excludes $W=1$.

## 5. Excluding $W\ne1$

There are at least two $G$-classes of involutions. Indeed a nonzero member of $\Gamma$ and a nonzero vector on a binary weight-pair space of the moving summand of $A$ both centralize a plane of $P$. They are not conjugate in $H$ since the first is central there, hence are not conjugate in $G$ by CentralPlane, §1.

Call an occurring nonzero $s$ exceptional if an involution over it has 3-divisible centralizer in $H$. By Ratios, §3 there is at most one exceptional value. For a nonexceptional $s$ with just one positive axis and $C_-\ne1$, §3 gives a single $H$-class over $s$. Indeed $C_+$ is cyclic and its terminal involution, if present, belongs to $C_-$ since all the nontrivial $C_i$ have the same terminal involution. Thus such an $s$ cannot be required in every $G$-class.

First let the signs be independent. At most one single projection can be both occurring and nonexceptional. In fact for such a single the two positive axes have independent contributions in $C_+/2C_+$ by §2. Both their cyclic groups therefore have order at least four, since an order-two subgroup would be contained in the other positive cyclic group by their common terminal involution, or one subgroup would be trivial. Two different such singles would imply this order bound on all three $C_i$. Any relation among their generators then has even coefficients. Indeed apply the sign inverting just coordinate $i$ to a relation and subtract, showing that twice the $i$-th term vanishes. Thus $\dim C/2C=3$, contrary to $\dim\Omega_1 C\le2$.

There are at most two occurring singles in all. If the single at coordinate $i$ is absent, every $G$-class must have both doubles containing $i$. To see this, apply Both at $i$ and a second coordinate, requiring the reflection at $i$ alone among those two. With the single at $i$ absent this prescribes the double using the third coordinate. Vary the second coordinate. If there are two missing singles this argument requires all three doubles, of which at least two are nonexceptional. If just one single is missing, the two occurring singles already use up the possible exception, so both prescribed doubles are nonexceptional. Thus in all cases two different doubles are nonexceptional and required in every class. For either one, the other has a nonzero positive cyclic factor by §2, giving $C_-\ne1$ at the first one. This contradicts the single-class bound just proved.

Finally suppose $\alpha_1=\alpha_2\ne\alpha_3$. Denote by $s$ the value negative on the first two axes only, by $r$ the one negative just on the third. Both are required in every class by Both. The element $r$ is exceptional since otherwise the two positive contributions of §2 would be independent, impossible for the cyclic $C_1 C_2$ by §1. Thus $s$ is nonexceptional. We already have the contradiction unless $C_1=C_2=1$.

In this last case an involution over $r$ has positive coordinates $1,2$, with $W_{12}=1$ by the equal signs. Thus (3) holds. Take an involution in the $G$-class of the nonzero central member of $\Gamma$ over $r$; this involution has $3'$-centralizer in $H$ by CentralPlane, §1. Its two classes in the positive $H^1_r(M_i)$ are nonzero. Both $q_i$ vanish since $C_i=1$, so the chosen lift of $r$ squares to one by (4), as $C_+=1$ for $r$. Retaining neither coordinate or just one of the two nonzero coordinates gives three involutions over $r$ by the single-coordinate sufficiency in §2. Each has a conjugate centralizing an omitted $P_i$ by the zero-coordinate argument there.

These three involutions are in distinct $H$-classes. In general the pattern of zero and nonzero coordinate classes over a fixed projection is preserved under conjugation between members of $U t$. Indeed the conjugator projects to $C_P(s)\Sigma$ in $P\rtimes\Sigma$ when the projection is $s$, and likewise for $r$. Lifts in $U$ change the coordinates by displacements, lifts in $C_P(s)$ preserve the axes, and lifts in $T_1$ preserve the axes and change $t$ only by a member of $C$. Thus the three classes over $r$ give three different $G$-classes by CentralPlane. All three must meet $s$, whereas at $s$ all involutions have $3'$-centralizer and there are at most two $H$-classes by (5), since $C_+=C_3$ for this projection. This final contradiction proves the theorem.

## 6. Scope

The projection hypotheses concern actual involutions, not arbitrary lifts of the same element of $\Sigma$. In §2 the need for a nonzero coordinate of a specific involution uses (3) to preserve its conjugacy class. In contrast, for a nonexceptional projection it is enough to produce any involution over the projection centralizing a three. This distinction permits the independent-contribution test even when two positive axes have a nonzero cross commutator. The conclusion leaves larger top dimensions and higher nilpotency classes open.
