# The maximum with quaternion Sylow groups or a projective line

## R1. Joined statement

Let $G$ be a finite nonabelian simple group of two-rank at
least three. For each involution $t$ put
$$
          H_t=C_G(t),\qquad B_t=O_{2'}(H_t),\qquad X_t=H_t/B_t .
$$
Assume there is a component of at least one $X_t$.
Let $m$ be the largest order of a simple quotient of
such a component, over all $t$. Fix **any one** simple
type $S$ of this order occurring in these quotients.
Suppose at least one of the following holds.

1. A component of largest order among all those with
   simple quotient $S$ has two-rank one.
2. $S\simeq\operatorname{PSL}_2(q)$ for a prime power $q\ge4$.

Use $K_C(G)$ of [IV.22](../../FinalRank/22-catalogue.tex)
in the single-support step specified below. Thus for every
nonabelian simple section $U/D$ with $U<G$ one has the indexed
answer $C(U/D)$.

**Conclusion.** Under these hypotheses $C(G)$ follows in
$I\Sigma_1$. The following proof uses the internal theorems
named below, including the inputs from T04, T05, T08–T11 and
T29. There is no prior normality assumption on an occurrence,
no hypothesis that a perfect preimage is already quasisimple,
and no bound on the odd kernels. The second maximum in 1
ranges over the one chosen simple type. Other types of order
$m$ are permitted.

## R2. Rank one on the component or on its projected centralizer

For 1 apply [04 Q](04-Quaternion.md). Its five indices are
recorded in R4. In case 2 choose a largest-order component
over $S$. Its center is a two-group by subnormality in
the odd-core-free group $X_t$. By [05 P1](05-Projective.md)
a nontrivial such center gives rank one on the component
and hence case 1. Thus we may suppose **all** components
over $S$ are simple. The identification of a quotient with
the parameter $q$ can be transported by any isomorphism.
In particular use $\operatorname{PSL}_2(5)$ at four, and
identify $A_6$ with the line at nine by
[III.15](../../RankTwo/15-indices.tex).

By [T08 J++](../T08/10-ThirdPoint.md) each $X_t$ contains
at most one occurrence $M_t$ of this type. At a support $t$
it is normal by uniqueness. Write $Q_t=C_{X_t}(M_t)$.
Its two-rank is at least one since it contains $tB_t$.
If **some** support has $r_2(Q_t)=1$, take that support.
Apply [05 P1–P4](05-Projective.md). For odd $q$ and
$|Q_t|_2\ge4$ the actual-lift input is proved by
[01](01-SparseSignalizer.md), [02](02-RedKernels.md) and
[03](03-PairedTransport.md). For $|Q_t|_2=2$ transfer gives
$Q_t=\langle tB_t\rangle$. In the odd outer case with
elementary Sylow eight, [T04 VI.1.2](../T04/02-witness.tex)
takes the actual nonsoluble group $H_t$ with that Sylow order
and structure. No conclusion about $B_t$ is required in advance.

The additional assumptions in [T09 F1](../T09/Fusion.md)
are met in P4, with even field image and $(q-1)_2/2\ge8$.
For the component $J$ of $X_c$ in F3, let $U,D$ be inverse
images in $H_c$ of $J,Z(J)$ respectively. Then
$$
 U/D\simeq J/Z(J),\qquad U\le H_c<G,\qquad |U/D|\le m=|M_t|.
$$
This supplies the section witness and the bound. In F4
the signed index 23 uses its section and divisibility test
in [T11 O](../T11/Orders.md). The indices $19,20,24,25$
use [T09 P](../T09/Parity.md), [T10 C](../T10/Covers.md)
and [T11 D](../T11/Diagrams.md) on the actual central
extension. The rank comparison is $11>9$. No section
induction on $G$ itself is involved. P4 at the smaller
two-part uses the two separate determinant cases. This
proves the rank-one conclusions.

## R3. Projected centralizer rank at least two everywhere

It remains that every support has $r_2(Q_t)\ge2$.
Use the full nonempty label set $\Delta$ of these supports.
Its equivariant normality and matching hypotheses are
[T08 C §§1–2](../T08/04-Singleton.md) with J++ above.
When restricting the labels, use C's restriction clause.
The group called $K_t$ in [07 §1](07-ReciprocalGrid.md)
and in T09 K is the full preimage, while T08 uses the
terminal derived subgroup of that preimage. Their
two-elements coincide by normality and odd index.

* At $q=2^f\ge8$ use [T08 L](../T08/12-EvenLine.md)
  with [its conclusion](../T08/13-Axes.md) to exclude
  membership in a component lift by any label. Then
  [T08 L+](../T08/14-EvenShears.md) gives the contradiction.
  In particular the argument with a common translation
  group uses the matched comparison at each point before
  entering EvenSylow. Its strong closure exclusion uses
  [T05 S](../T05/01-statements.tex) on $G$.
* For odd $q$ write $\eta=\pm1$, $q\equiv\eta\bmod4$ and
  $n=(q-\eta)_2/2$. If $n\ge4$ and $q\ne9$,
  [10 L1–L6](10-LargeCrossing.md) gives a contradiction.
  In particular the generation test at seven uses both
  fours of a Sylow eight. For the mixed centralizer use
  [08](08-Swaps.md), [T09 G](../T09/Grid.md),
  [T09 H](../T09/FourGrid.md) and [09](09-GridCompletion.md)
  with the stated parameter divisions.
* At nine [11](11-NineGrid.md) supplies the field involution
  test in place of nonsolubility, and
  [12](12-NineRecovery.md) proves actual standardness of
  the recovered six-letter group. [S6](../../HighRank/standard/Six.md)
  then gives $A_{10}$.
* If $n=2$, $q\ge11$, [T09 M](../T09/TwoTori.md) rules out
  the shared-plane case of [K3](../T09/TwoCrossing.md).
  This leaves K2, a reciprocal internal grid.
  [T09 J](../T09/TwoGrid.md) gives (1a) of 09 there.
  Completion, the fixed-group generation of
  [LineFour §2](../../HighRank/standard/LineFour.md)
  and [T08 G](../T08/05-Reciprocal.md),
  [H](../T08/06-Pairs.md) give the contradiction.
* At five either every component preimage contains
  a label or some does not. In the former case K2 gives
  the grid, and [13](13-FiveGrid.md) gives $A_9$.
  In the latter case the conjugation-invariant subset
  of K1 is closed under matching. Apply K3–K10 and
  [T09 L](../T09/TwoCentralizer.md), with
  [14](14-SharedFive.md), to obtain $J_2$. Each argument
  first recovers standardness. The conclusions use
  [S5](../../HighRank/standard/PureFive.md) and
  [JG](../../HighRank/standard/SharedGlue.md) on the
  respective actual subgroups.

These are all cases. The recognition at four is included
via the identification in R2.

## R4. Ambient indices and arithmetic

Each entry is on $G$. Write $u=p^e$ in the first table.
There the type in the first column is the ambient answer.
Use the larger plane first in the preserved case.

| Case 1 | Parameter | Tag 2 index |
| --- | --- | --- |
| $G_2(u)$ | preserved, both sizes $u\ge5$ | $(10,0,p,e)$ |
| $\,{}^3D_4(u)$ | preserved, sizes $u^3,u$, $u\ge3$ | $(12,0,p,e)$ |
| $\operatorname{PSL}_4(u)$ | first interchange fusion, $u\equiv5\bmod8$ | $(0,3,p,e)$ |
| $\operatorname{PSU}_4(u)$ | first interchange fusion, $u\ge11$, $u\equiv3\bmod8$ | $(1,3,p,e)$ |
| $\operatorname{PSp}_4(u)$ | second interchange fusion, $u\ge5$ | $(2,2,p,e)$ |

All these $u$ are odd. For case 2 after excluding case 1
the complete list is as follows.

| Section of proof | Ambient answer | Tag | Index |
| --- | --- | --- | --- |
| P2 at $q=r^2$, $r=p^e\equiv3\bmod4$ | $\operatorname{PSL}_4(r)$ | 2 | $(0,3,p,e)$ |
| P2 at $q=r^2$, $r=p^e\equiv1\bmod4$ | $\operatorname{PSU}_4(r)$ | 2 | $(1,3,p,e)$ |
| P3 at $q=5$, odd outer image | $J_1$ | 3 | $5$ |
| P3 at $q=3^f$, $f\ge3$ odd, odd outer image | $\,{}^2G_2(q)$ | 2 | $(14,0,3,f)$ |
| P3 at $q=5$, even outer image | $M_{12}$ | 3 | $1$ |
| P4 at $q=9$ | $\mathrm{HS}$ | 3 | $9$ |
| R3 at $q=9$ | $A_{10}$ | 1 | $10$ |
| R3 at $q=5$ with internal labels | $A_9$ | 1 | $9$ |
| R3 at $q=5$ with a shared four | $J_2$ | 3 | $6$ |

Take the identification in [04 §6](04-Quaternion.md) for
the first table and [06 W1–W4](06-Witness.md) for both.
The maps for tags 1 and 2 are lists out of $G$, into the
letter table or the fixed derived quotient. At tag 3
transport both generator values, the word at every element
and the derivation for every right signed-generator
transition, with the fixed comparisons of
[T29 Table L](../T29/Catalogue.md). These fixed comparisons
are needed for the direction from the presented group
to the tested finite image to be an isomorphism.

The selection tests are finite maxima over subgroup masks
and quotient tables of size at most $|G|$. Different
presentations of an isomorphic simple type are compared
by finite bijection lists. A line parameter is bounded by
$m$, and the indicated smaller fields are obtained by
bounded arithmetic. No hypothesis is transferred from an
ambient component to a proper section without constructing
the quotient. The only variable proper-section witnesses
needed by the large-field step are the ones specified in
R2. With the listed finite proofs and their coding bounds
this gives R1. The recorded calculations and the scope of
their verification are in [Checks](Checks.md).
