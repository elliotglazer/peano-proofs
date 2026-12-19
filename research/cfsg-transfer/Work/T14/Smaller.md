# Recognition from support-four signs at smaller dimensions

## 1. Result

Take the common domain and hypotheses (1) and (2) of [Local §1](Local.md). Suppose that the natural dimension of the odd classical simple quotient is in the following ranges.

| Space | Dimension |
|---|---:|
| Linear or Hermitian | $n\ge17$ |
| Alternating | even $n\ge18$ |
| Quadratic, either sign | $n\ge25$ |

Use the literal tests [T06, N1.1–2](../T06/Numerical.md) and in alternating type at three [T06, P1](../T06/Three.md), with the evidence in [Checks](Checks.md). We can restrict the valuation tests to the relevant defining prime, except where the other primes in P4 there are needed. A maximum among component quotient orders at all involutions suffices for (2). The result requires only (2) on the signs at the chosen $t$.

Then

$$
              G\simeq S(V\oplus D),\qquad 1\le\dim D\le2,
$$

with $\dim D=2$ for alternating forms. The parameter is unchanged, the space is a perpendicular sum for forms and $t$ acts by the projective sign on $D$. The output includes the accepting list of [Indices](Indices.md). As in Local, we begin with a component of the **odd-core quotient** $X_t$. No actual perfect lift centralizing the odd core is assumed.

## 2. The first two involutions

Use the actual prescribed support-four signs of [Signs §1](Signs.md). The containing groups for the comparisons have dimension at least thirteen in linear and unitary type, fourteen in alternating type and twenty-one in quadratic type. The prescriptions on smaller planes and perfect containing blocks are unchanged.

The common-sign argument of Signs §3 holds at the dimensions here. A largest fixed block has degree at least nine in type A, at least ten if formed symplectically, and at least thirteen in quadratic type. Indeed the paired or quadratic extension in a symplectic group of dimension eighteen can have dimension nine only in type A. A quadratic block from a polarity has the full degree. Thus [Blocks §§3–4](Blocks.md) compares the two descriptions. All these simple blocks have an actual quaternion eight and a four by the disjoint pairs with unused complement. The multiplicity-one argument uses two disjoint planes, or four equal-norm lines in a split four-space. The multiplicity-two argument needs a hyperbolic pair or ordinary plane, or another such four-space. At a quadratic ambient end the surrounding split eight-space with nonzero complement is available in every case. The final restriction of the action to the old complement has degree at least thirteen. In the split case both eigenspaces survive, and in the other cases the field, dual or quadratic algebra action is still nontrivial. This proves the common-sign assertion including the conjugating element in $H_r$.

For the comparison at an arbitrary prescribed sign $r$, put $b=n-4$ as in Local §2. Here $b\ge13,14,21$ in the three cases of the table. In a singleton supporting orbit use [T07, Exceptional](../T07/Exceptional.md) at the fixed component of degree $b$, and Blocks for the other indexed matrices and alternating groups. The valuation at $p$ is greater than 20 on every such source, excluding the literal rows. Thus the supported fixed lift is an actual quasisimple subgroup in the quotient $X_r$. In a paired orbit take the actual diagonal in that quotient.

The comparison of orders in Local §2 still forces the singleton to be an ordinary split block or the whole host. Indeed for $b\ge13$ the first exponent difference $b^2-9b-18$ is at least 34, and for $b\ge14$ the second $(b^2-11b-24)/2$ is at least nine. In each case the power of three exceeds $64b$ at the endpoint and increases faster thereafter. The order increase at the next dimension beyond $n$ also holds with the same bounds since $3^n>64(n+1)$ already at $17$. We therefore obtain a host on $P\oplus D$, $P=V_R$, and $0\le\dim D\le4$.

For the intrinsic-label argument, another orbit of the same label would again give a component in the double centralizer. The possible least degrees and lower bounds on its simple order are as follows.

* From a linear or Hermitian host of dimension at least thirteen, a linear or unitary split or doubled factor has degree at least seven at parameter at least $q$. A polarity has full dimension at least thirteen. On field descent use degree at least thirteen at parameter at least $\sqrt q$.
* From an alternating host of dimension at least fourteen, a split symplectic or extended symplectic factor has even dimension at least eight at parameter at least $q$, giving order at least $q^{36}/16$. Paired or skew-adjoint factors are type A of degree at least seven over parameter at least $q$. A field descent gives degree at least fourteen at parameter at least $\sqrt q$.
* From a quadratic host of dimension at least twenty-one a formed split or doubled block has dimension at least eleven at parameter at least $q$, and a paired linear or unitary block also has degree at least eleven. In a descent the degree is at least twenty-one.

An interchanged pair or identity action has the full factor. Every lower bound exceeds $q^{32}$ by the products of Local §2, including $q^{36}/16$ since $q^4>16$. All these groups have a four and quaternion eight by using two disjoint planes, or two split four-spaces in quadratic type. Thus the old four-space and the centralizer in (1) of Local cannot supply the second factor. This proves the intrinsic label assertion.

For the next step we require the comparison on **planes** in the old $P$ in the first two rows of the table. Use the proof at the end of Local §2 with an individual quaternion commutator on each of any four disjoint planes. Its two projections on the common perfect lift are the corresponding prescribed plane signs or their matched diagonal products. The argument only needs its involution images, obtained as there by the quaternion commutator and taking the 2-part. The simultaneous lift is by Sylow over the odd kernel, holding the originally specified $r$ fixed by conjugacy. In the quadratic row use three disjoint further four-space signs exactly as before.

## 3. The common odd normalizer in the smaller spaces

We describe all points of application of the rank-five results of T06. As there write $D(A)=\bigcap_{a\in A^\#} U_a$ for a three-space $A$ of actual involutions. The completion for a rank-five system $E$ is generated by the $D(A)$ within it, and any four-space in $E$ determines that same completion. This is [T06, C1](../T06/Completion.md) with $k=3$. We use the independence, normalization and displacement conclusions in [T06, F1–F6](../T06/Frames.md), [D1–D4](../T06/Low.md) and [P1–P5](../T06/Three.md). In particular the group attached to a matched pair is the one attached to either coordinate, so an invariant unordered pair suffices. At the opposite end the available dimension is $h=b+\dim D$ or $b$ in each of two coordinates.

* In linear and Hermitian type at all odd parameters, and in symplectic type above three, take six disjoint planes at $t$, with prescribed plane signs $e_1,\ldots,e_6$ and $r=e_1e_2$. There are unused dimensions. The rank-five even subspace on these six planes determines $W_t$ by D4. It contains the rank-four subgroup consisting of $r$ together with all even products on the last four planes. At $r$ those four plane positions are ordinary or matched as just proved. There is room for a fifth disjoint plane and a nonzero spare since $h\ge13$ or $h\ge14$ respectively. The system of $r$ and the even products on five positions determines $W_r$ by D1–D3. This holds also where D1 first used four positions, by D3. Thus the actual common four-space gives $W_t=W_r$. No reduction of an individual plane sign to a support-four prescription is needed here.
* For the alternating form at $q=3$ take five disjoint planes with spare of dimension at least four in both coordinates, possible since $n\ge18$ and $h\ge14$. At $t$ use the pure five signs with $r=e_1e_2$. The subgroup $\langle r,e_3,e_4,e_5\rangle$ is a four-space in that pure system. At $r$ it consists of the point and three positions, which determine the completion by P5. Use P3 for matched positions. This proves the same equality, including the case $n=18$ in which the new system at $r$ may have exactly fourteen dimensions.
* For the quadratic form use four split four-spaces and the point at both ends, requiring the three common positions other than $r$ at the first end and one further one at the second. Here $n\ge25$ and $h\ge21$ leave at least five spare dimensions at either end. D1–D3 apply even at three. The common group is generated by $r$ and those three additional positions.

In these comparisons all displayed plane or four-space signs have the same chosen commutators as in F2. Each specified system lifts simultaneously since the projection kernel is odd. To retain the common four-space, first lift the full system and conjugate over the odd kernel on the inverse image of the common group. In the first two cases where the old support is initially prescribed as a single lift of a product, use the conjugacy on that cyclic group first. The comparison in §2 is then made on these very lifts.

Thus the shared group $W$ is odd, normalized by all $H_t,H_r$, and contains the commutators of the selected canonical lifts with their respective odd cores. It is independent of the sign by the independence at $t$. Use [Local §5](Local.md) from the definition of $N,Q,Y$ onward. This gives actual quasisimple components in $Y$, equality (7) there, and $\dim D>0$ in the singleton case by the common sign of §2. This step lifts through a **single** odd subgroup in the normalizer. It does not assert equality of the independently chosen original odd cores.

## 4. Completion

Apply [Transport §§1–4](Transport.md) to eliminate the pair. Apply its §5 and Assembly §4 to obtain the assembled group $J$, the preimage $T$ of its normalizer in $Y$ and the whole centralizers and fusion assertions (7) of Assembly. By [ShortReturn](ShortReturn.md), $H_y\le T$ for every involution $y$ of $T$. Connectedness and simplicity in the common domain give $T=N=G$, $Q=W=1$, $J=G$. The bound on $\dim D$ follows from (1) of Local by [Return §7](Return.md), and Indices gives tag, index and list.

The only new simultaneous choices in §3 use six plane positions, or five pure positions and the point, or four quadratic positions and the point, with two matched copies if necessary. Their elementary subgroups, hyperplanes and the finite-table constructions in C1 and F7 are bounded in the original group. All uses of proper-section witnesses are in actual involution centralizers. In particular recognition has not been invoked at a new proper subgroup without verifying the upper term.
