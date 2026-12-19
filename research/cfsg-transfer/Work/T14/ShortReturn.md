# A second block in the return argument

## 1. Statement and two smaller classical tests

The conclusions of [Return](Return.md) hold at

$$
             n\ge17,\quad n\ge18,\quad n\ge25                 \tag{1}
$$

in linear or Hermitian, alternating and quadratic type respectively, assuming (5)–(7) of [Assembly](Assembly.md). Here for the literal tag-3 inputs use

$$
                 v_p(|F_*|)\le20                              \tag{2}
$$

at the supporting simple quotient in $X_y$, at the odd prime $p$ of the original label. See [Checks](Checks.md) for the literal dependencies. No maximum at $y$ is needed in this note.

We will use [Blocks §§2–4](Blocks.md) also for sources of natural dimension eight in linear, unitary or symplectic type, and seven in **linear** type over a square field. In dimension eight the four quaternion planes and the section $\mathrm{PSL}_2(v^4)$ there still fit, where $v$ denotes the new parameter. For the seven-space use $\mathrm{PSL}_2(v^3)$ by restriction from the two-dimensional space over the cubic extension. The resulting lower bound in different characteristic is at least $(9^3-1)/2=364$. For the sectional 2-rank take quaternion groups on three planes. Include on each a scalar of order four, correcting its determinant by the sign on the unused line. These three scalars exist since $v$ is an odd square. Together with the quaternion elements they generate a 2-group with an elementary quotient of rank nine. Indeed kill the central sign on each plane. On each plane the scalar of order four and the two quaternion generators give three independent directions modulo the sign, since only the two signs in the quaternion group are scalar. The determinant corrections are then determined, and the whole group injects projectively since the scalar divisor in dimension seven is odd.

For the alternating comparison replace the bound $v_p(|S|)\ge f h(h-2)/4$ by the exact valuation at these small dimensions. For a putative alternating group of degree $j$ the inequalities are

$$
     j\le 3h+3,\qquad j\ge(p-1)v_p(|S|).
$$

At $h=7,8$ the second lower bound is at least $42,32$ respectively, exceeding $24,27$. The remaining classical proof uses only the degree lower bound 40 across characteristics, sectional 2-rank at least eight, the centralizer table and order comparisons of Blocks. The surviving source is never a quadratic eight-space, so no non-natural change of coordinates survives. This proves the required extension of that test.

## 2. Preparing the two possibilities

Use $G,N,Q,Y,T,J,y,y_0$, the notation for projections and the block $A$ of [Return §1](Return.md). The letters $B,B_0$ and $R$ are again the terminal derived preimage in $H_y\cap T$, the corresponding actual component in $C_J(y_0)$ and its simple quotient $S(A)$. Here $d=\dim A$ is at least nine in linear and unitary type, at least ten in symplectic type, and at least thirteen for quadratic spaces. A quadratic block from a linear or unitary polarity has the full ambient dimension. The parameter $v$ of $A$ is odd and has the original characteristic.

The signs of Return §1, the argument proving $U_y\le T$ in its §2, and the containment

$$
                         \bar B\le F\le E(X_y)                  \tag{3}
$$

for a component $F$ in its §3 apply without change. In fact the complementary groups used for that containment need only be perfect and simple modulo scalars. A residual space of dimension $d-k$ has dimension at least five in type A, six in alternating type and nine in quadratic type. This suffices by [TypeAFactors §2](../../HighRank/outer/TypeAFactors.md). No natural comparison is needed to deduce (3). Write $F_*=F/Z(F)$. The subgroup of $F_*$ induced by $\bar B$ is perfect and modulo its odd core quasisimple over $R$ by the quotient observation of Return §4. In particular (2) excludes any literal index, since the least defining valuation of $R$ is 25 in symplectic type and at least 36 in the others.

We use two cases.

* Apply §3 if $e=2$, if $d=m$, or if $d\ge13$ in the first three families or $d\ge19$ in quadratic type. In the full-degree case a quadratic space from a polarity can have degree eighteen, giving residual degree fourteen.
* In the remaining case $e=1$ and the action is an ordinary split action, since field descent and polarity retain dimension $m$. Use §4, which relies on an entire second block.

## 3. The direct cases

For $e=1$ in the first case the residual $A_r$ in Return §3 has dimension at least nine, ten and fifteen respectively, with the additional quadratic degree fourteen just specified. Use Blocks for alternating and classical indices. In exceptional or half types apply [T07, Fixed D1](../T07/Fixed.md) to the **residual fixed component**. The possible split sixteen-space would require whole quadratic dimension twenty. This is impossible in an exceptional host by the sectional rank bound of Blocks §5 on the whole section. This proves the necessary exclusions.

For $e=2$ the residual dimension is $d-2$. In parameters giving dimension below nine in the first two families or below ten in symplectic type, the only possibilities are linear degree seven over $q^2$, linear or unitary degree eight, and symplectic degree eight. Indeed a seven-dimensional residual comes from $d=9$, $m=18$. An alternating ambient group has $m\ge20$ since $c$ must be even, and the paired or extension row in a linear or unitary ambient group gives a linear space over the quadratic coefficient field. Thus §1 and Blocks give all classical and alternating comparisons. For exceptional and half indices the action of $\bar r$ on $F_*$ is **inner and nontrivial**. It belongs to $F$ by (3), and its image cannot be central because its image in $R$ is noncentral. More explicitly the kernel from $B$ to $F_*$ is solvable, hence projects trivially on the unique simple quotient $R$, which is centerless. Apply [T07, SmallFixed S1–S4](../T07/SmallFixed.md) at degrees seven or eight and at every quadratic residual of degree at least eleven, with the whole odd-by-central section given after (3). For the other degrees use Fixed D1. These tests concern a fixed component and a section of the **same** table $F_*$.

Now $\bar B_r$ for each small sign is an actual quasisimple lift of its ordinary fixed block as in Return §4. In all these cases $d-k>2k$, including $d=9,k=2$. Thus the two-sign calculation in Return §5 applies, including the two-line commutator over a square field in the quadratic case. This gives

$$
                                \bar B=F.                     \tag{4}
$$

## 4. Small split cases and a four on the opposite block

Assume an ordinary split action with $d\le12$ in the first three families or $d\le18$ in quadratic type. Let $A'$ be the opposite block of dimension $d'=m-d$. We have $d'\ge6$ for type A, $d'\ge8$ in symplectic type and $d'\ge8$ in quadratic type by (1). In the last case even a nonsplit eight-space has three hyperbolic pairs. Define $D_0,D$ at $A'$ by the same terminal derived procedure used at $A$ for $B_0,B$. Thus $B_0,D_0$ commute. In particular $D$ normalizes $B$, since it normalizes the preimage defining it. We also have

$$
                              \bar D\le E(X_y).                \tag{5}
$$

To prove this take one good sign $r$ on $A$ as in §2. Its projection centralizes $D_0$. The latter is the lift of the **whole** opposite special group in the fixed group of $y_0$ on the complement of $r_0$. It is therefore a component of $C_Y(y_0,r_0)$ by the argument of Return §3. Its terminal derived preimage under that simultaneous projection lies in $D$. The image of this preimage in $X_y$ is in $E(X_y)$ by LocalTransfer (2). Since it is nonsolvable and $\bar D$ has only solvable proper normal subgroups, its normal closure in $\bar D$ gives (5). This step does not require a host test in degree $d'$.

On $A'$ take three disjoint two-spaces, hyperbolic if formed. Negating any two of them gives the three nonidentity members of a four of good signs. The matrices are ordinary special elements, in the quadratic case by square spinor sign of the union of two pairs. They lift to a four $P\le D$ by the odd center of $J$ and the odd kernel of $D\to D_0$. For $a\in P^\#$ the whole $B_0$ is a component of $C_Y(y_0,a_0)$ by the same argument used for $D_0$. Put

$$
 B_a=\text{terminal derived preimage of }B_0
                      \text{ in }H_y\cap H_a\text{ under }N\to Y.
$$

The maps in (3) of Return apply to $y,a$. Hence $B_a\le B$ and $\bar B_a$ is a canonical lift in $C_{X_y}(\bar a)$, supported on $F$ by (3). The support is a singleton also by (5), and $\bar a$ acts by an inner operation on $F_*$. We claim each $\bar B_a$ is quasisimple. Its fixed component has the whole quotient $R$, so use Blocks for alternating and classical hosts, and Fixed D1 in the exceptional test. For the remaining split sixteen-space in $E_8$, [MarkedAction §§4–5](../../HighRank/outer/MarkedAction.md) gives a quasisimple fixed lift because five divides $|R|$. This is also the input in Fixed D1. A fixed lift through the central 2-kernel in LocalTransfer (3) stays quasisimple by perfectness. The identity action on $F_*$ gives the whole supporting component directly.

In fact the three $\bar B_a$ are the same group $M$. The terminal derived preimage of $B_0$ over the simultaneous centralizer $C_G(y,P)$ is contained in every $B_a$ and still maps onto $B_0$. Indeed the projection is onto that fixed block by correcting over $Q$ on the elementary group $\langle y,P\rangle$ as in Return §3. Its barred image is a perfect subgroup retaining the simple factor $R$, and in each $\bar B_a$ it therefore fills the simple quotient by order, and fills the lift by perfectness.

Let $U=C_Q(y)$. For each $a\in P^\#$, the image of $C_U(a)$ is normal odd in $C_{X_y}(\bar a)$ by the projection in (3) of Return and normality in $H_y\cap H_a\le T$. It centralizes the actual component $M$. Since the odd group $U$ is generated by its three fixed groups, $\bar U$ centralizes $M$. On the other hand $B_a$ maps onto $B_0$ and $B\le B_a U$. Thus $\bar B\le M\bar U$, with $M\le\bar B$. The quotient over $M$ is solvable and perfect, so

$$
                             \bar B=M.
$$

Moreover $[\bar B,\bar D]=1$. The commutator lies in $\bar B\cap\bar U$ since $D$ normalizes $B$ and the images modulo $Q$ commute. This intersection is central in $\bar B$, so perfectness finishes the assertion.

If any $a\in P^\#$ acts trivially on $F_*$ then $M=F$ by LocalTransfer (5), proving (4). Otherwise the projection of $\bar D$ on $F_*$ is nontrivial, perfect and commutes with the image of $M$. The exceptional $E_8$ case is impossible. The image of $M$ has a section of sectional 2-rank at least sixteen by four determinant four-spaces in the split sixteen-space, killing all quaternion centers. The commuting image of $\bar D$ retains a nonabelian simple section over $A'$ even after removing its center. The product modulo the two centers gives a direct product, hence sectional 2-rank at least seventeen, contrary to Blocks §5.

In a classical $F_*$ each of the three induced actions is a nontrivial inner involution with fixed component the same natural block of quotient $R$. A doubled block has solvable projective centralizer, impossible since the image of $\bar D$ is perfect and nontrivial. Here are details of that assertion. A projective centralizer of a perfect special group centralizes its ordinary matrices, by scalar displacement. On paired spaces the two natural and dual modules are inequivalent, by the elementary additions with common image and varying kernel, so the centralizer is block scalar. In a quadratic restriction of scalars the centralizer consists of the scalars of the quadratic algebra. Indeed a linear map over the base field is the sum of a linear map over the quadratic field and a conjugate-linear map by the two field embeddings, obtained by evaluating on a vector and on its multiple by a nonbase scalar. Both parts intertwine if the original map does. The linear part is scalar by the elementary generators. A nonzero conjugate-linear part would be invertible by irreducibility and would induce a semilinear centralizer on the natural module, impossible since the lines of a totally singular plane already detect the field action. This applies also to the Hermitian group over that quadratic field and to linear groups on using ordinary lines. A paired unitary realization can equivalently be treated as paired natural and inverse-adjoint modules, inequivalent by the same elementary test. Thus only scalar or block scalar groups occur.

It follows that each of the three actions is an ordinary split sign. Its eigenspace carrying the image of $M$ is determined by that image, as is the complementary space. More explicitly lift the perfect image to the ordinary special group by its perfect preimage. Its moved space is the given block and its common fixed space the other, by the elementary generators. Thus there is just **one** nontrivial projective sign with these two spaces. All three images of a four cannot be this same nonidentity element. This proves (4) also in the small split cases.

## 5. Finishing

The canonical-lift and conjugation argument of Return §6 uses only (4), (2) of Return, odd projection and the choice of largest block. For the smaller degrees replace its order comparison for $d'<d$ by the defining prime part. In an ordinary split action the parameter and family are the same. The powers in Blocks §4 strictly increase with dimension in these ranges. More precisely $j(j-1)/2$ increases in type A, $(j/2)^2$ increases on even symplectic dimensions, and $r(r-1),r^2,r(r+1)$ at quadratic degrees $2r,2r+1,2r+2$ increase for $r>0$. These give the prime parts of the ordinary groups as well, by the same basis counts, including for the small opposite groups. Thus a smaller block cannot supply the factor $R$. At equal dimensions use the simple order comparison of Return §6. The sign of $B$ used at the end of that section is still the **original** small sign on $A$. Its comparison uses its common simple quotient, independent of the route to (4).

This proves (1) of Return and hence its recognition and index conclusion at (1) here. In §4 the simultaneous lifting and fixed-group argument uses the elementary group of order eight $\langle y,P\rangle$ in the original table and projections on the indicated subgroup masks. Sectional ranks of the two commuting images add as lower bounds by taking preimages of elementary sections after the central quotients. This requires no effective construction of extensions of an unknown group. All other bounds are those of Blocks, Return and the cited T07 fixed-group results.
