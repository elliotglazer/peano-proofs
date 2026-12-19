# L. Lifting without maximality

## L1. Two bounds

Assume the B5 domain of [PLAN-30](../../PLAN-30.md) and, on the
literal presentation indices of the required proper sections,
the stated numerical premises. In particular all parameter
comparisons here are on **simple** quotients. Keep $H_t,U_t,X_t$ as
in [C1](Completion.md).

**Theorem L.** Suppose $X_t$ has an odd-classical component of natural
dimension $d$. No centralizer rank condition is needed.

* Under N1.1, $d\ge45$ suffices for the following conclusion.
  Every odd-classical component of $X_t$ of dimension at least 19
  has its canonical lift in $H_t$ quasisimple and centralizing $U_t$.
* Under N1.1 and the prime valuation bounds of N1.2, $d\ge37$
  suffices. In this version the same conclusion applies from dimensions
  17 in A, 18 in C, 19 in O. In O it also applies at dimensions
  17 or 18 when $q\ge5$.

Here A, C, O are as in [F1](Frames.md). Both statements use the
bounded classical fixed-block transport in [T14, Blocks](../T14/Blocks.md).
For the second one use also the exceptional-host exclusion
[T07, Exceptional](../T07/Exceptional.md) at dimensions 17 and 18.
An alternative in each case is the exact natural transport hypothesis
of L2. The second proof cuts the required dimension by controlling
the support of the last involution chosen in the odd normalizer.

## L2. The common frame and transport

Call the dimensions and parameters in the respective **conclusion**
eligible. In the first case use row U of F1. In the second case also
permit its four blocks of size four (or doubled size) with residual
dimension at least one in A, at least two in C, and at least one
in O over $q\ge5$. In O at $q=3$ keep the lower bound three
unless **all four** blocks have size eight, in which case a nonzero
remaining summand suffices. This last allowance is needed for a
doubled embedding of dimension 17 or 18. With four enlarged blocks
the positive spaces for $s\le2$ have dimension at least 17. As
soon as one is reduced to size four in F5 the residual dimension
is at least five. Displacement is only used after reduction.
The proof F1–F6 applies with the following further changes.

* In the positive test at $s\le2$, and in the positive displacement
  test, the minimum becomes $9,10,9$ in A,C,O respectively, the
  last only for $q\ge5$. The minimum defining-prime valuations
  are $36,25,16$ respectively. In O with $p=3$ here the field
  degree is at least two, so the valuation is at least 32.
  These suffice by the valuation bounds. For O over three
  the original lower bound eleven holds.
* Negative tests are unchanged. The marks
  of N3 are available. All movement among decompositions uses
  the two-block argument in F5.

Thus at every eligible $X_a$ there is a common odd group $W(a)$
independent of the eligible component and normalized by $H_a$,
with the displacement assertion (F1). Choose the whole set of
components admitting any of the indicated indexed identifications.
If more than one identification is relevant, their resulting groups
agree by the natural block comparisons below with the identity
automorphism. As usual $W$ respects conjugation.

For clarity the natural transport input used here is this. If an
eligible $R$ occurs as the simple quotient of a component of
$C_J(v)/O(C_J(v))$ for a proper simple section $J$ and $v$ of order
dividing two, then $J$ is odd classical. The occurrence is the
natural block of [TypeAFactors §3](../../HighRank/outer/TypeAFactors.md)
in exactly the family, dimension, parameter and form type of $R$,
up to semilinear similarity or linear duality. A block of dimension
$h$ is supported on $h$ or $2h$ coordinates. A presentation host
is excluded already by $v_p(|R|)>20$, since $h\ge17$. For the other
hosts the first version uses [Blocks §§2–6](../T14/Blocks.md), the
second also [Exceptional §§1–6](../T07/Exceptional.md) on the actual
fixed-group lift at the smaller dimensions. That proof requires
$5\mid |R|$, automatic by N3. At this point of use the input is
a component of a fixed group modulo its odd core, not an arbitrary
subquotient of an exceptional group.

An ambient block hosting an eligible $R$ is itself eligible. The
dimension does not decrease. The only restricted family change at
dimensions 17 or 18 could be to O over three. The fixed-group table
shows that an ambient O of those dimensions over three gives only
O over three in those dimensions, and a doubled embedding has ambient
dimension at least 34. The other way to change parameter without
doubling is descent from the ambient parameter to its square root.

It follows that, for distinct commuting involutions $a,b$, if an
eligible $R$ occurs as a component label at
$C_G(a,b)/O(C_G(a,b))$, then

$$ W(a)=W(b),\qquad X_a,\ X_b\ \text{are eligible}. \tag{L1} $$

Indeed the natural identification above and
[LocalTransfer §§1–3](../../HighRank/outer/LocalTransfer.md) give
actual components over $R$ in the corresponding fixed groups on the
two sides of (F2), on a single supporting component or on a pair
of full diagonal type. In $R$ choose the same four disjoint 4-space
signs. Use a quaternion with central sign on each, taking the diagonal
plane action in A,C and one determinant-space action in O. Transport
the commutators from the common quotient. On each supporting simple
coordinate their actions are the stated signs on four or eight
dimensions, with a common complement of the required size. For a
dual pair take the chosen space plus its dual. For restriction of
scalars the trace pairing is nondegenerate there, and a totally
isotropic half-space stays one of half the doubled dimension.
Subfield and form-fixed cases use the same coordinates. In particular
quadratic summands in the target are split. These are the coordinate
checks of [NaturalSections §4](../../HighRank/lifting/NaturalSections.md).
The quaternion in the ordinary block embeds projectively by the
spare space. In any covering component its commutator is the required
lift by F2. To see that the *same* quaternion is used across the
ordinary scalar kernel within a fixed block, lift the two generators
to the ordinary special group and compare their commutator. One
may take the specified supported matrices, and any central alteration
has no effect on the commutator. The supported matrices map to the
corresponding supported elements on each natural ambient coordinate.
The perfect preimages of these groups have central kernel over the
ordinary projective block. Thus over the common simple quotient
the commutator signs agree in (F2), including the diagonal case.
Their rank-four group lifts simultaneously in $C_G(a,b)$ through
its odd core. Since the remaining odd kernels centralize the actual
fixed components, the lifted involutions have exactly the prescribed
images on both sides. Apply C1 and F4 to the common four-dimensional
space of signs, proving (L1). If the two involutions coincide,
we simply keep the same value.

## L3. Entering the normalizer

Suppose $W=W(t)\ne1$, and put $N=N_G(W)$, $Q=O(N)$, $Y=N/Q$.
As in T3 this is a proper subgroup and, whenever $W(a)=W$,

$$H_a\le N,\qquad X_a\cong C_Y(\bar a)/O(C_Y(\bar a)). \tag{L2}$$

A bar denotes reduction modulo $Q$. The property $W(a)=W$ is
invariant under $N$, hence independent of the lift through $Q$.
By L2's natural transport there is a component $L$ of $Y$ receiving
the initial label of dimension $d$. Its natural dimension $s$ is
at least $d$. The received canonical lift in $C_Y(\bar t)$ is
quasisimple, either on $L$ alone or diagonal on its interchanged pair.

Take on the initial block a four-space quaternion sign as above.
In $Y$ its lift $\bar v$ lies in that received component, with
projective action on $L$ a sign of support $u=4$ or $8$. If $u=8$
then $s\ge2d$. In the paired case $\bar v$ is the product on the pair.
Lift $\bar v$ to $v$ commuting with $t$ inside $N$. In $X_t$ the
complementary space of dimension $d-4$ supplies a component in the
centralizer of $v$ by F2. Hence (L1) gives $W(v)=W$.

Let $b$ be an arbitrary involution of $N$. We shall reach $b$ via
involutions $\bar w,\bar z$ of $Y$ satisfying

$$
 [\bar v,\bar w]=[\bar w,\bar z]=[\bar z,\bar b]=1,
 \qquad \bar w\in L. \tag{L3}
$$

The action of $\bar z$ on $L$ is a sign on at most eight dimensions,
and $\bar z$ lies either in $L$ or in $L L^{\bar b}$ as a product of
matched signs if $\bar b$ moves $L$. In addition the induced action of
$\bar b$ on the **complementary block** of $L$ at $\bar z$ must
supply an eligible component, allowing the full diagonal when
$\bar b$ interchanges the blocks.

## L4. The last sign

If $\bar b$ moves $L$, take a supported four-space sign in $L$ times
its conjugate by $\bar b$. The product is an involution since the two
components commute and the simple projections are nontrivial. The
complementary spaces are interchanged, giving a diagonal on dimension
$s-4$. If $\bar b$ stabilizes $L$, the fixed-group table on its simple
quotient gives these cases.

1. For a nondegenerate split pair write the two dimensions $h_1\ge h_2$.
   Then $h_1\ge\lceil s/2\rceil\ge19$. If $h_1\ge23$, take a supported
   four-space sign in the first, leaving dimension at least 19 there.
   Otherwise $h_2\ge s-22\ge15$, so choose the sign in the second and
   use the untouched first block. An identity action is treated by
   using the whole space.
2. For a preserved form or field descent on the original coordinates
   choose the supported four-space sign in the fixed natural block,
   leaving dimension $s-4$. The form and field action restrict to
   that complement.
3. For a doubled block of natural dimension $h=s/2$ the first version
   of the theorem has $s\ge46$, $h\ge23$. The four-space sign of
   the fixed block gives ambient support eight and retains $h-4\ge19$.
   In the second version $s\ge38$, $h\ge19$. Use instead a two-space
   sign of the fixed block, giving support four in the ambient space.
   For A and C fixed blocks this is the plane quaternion itself,
   giving an involution in the component cover by its commutator.
   In a unitary block take the plane hyperbolic. The remaining dimension
   $h-2$ is at least 17, even and hence at least 18 in C.

In cases 1–3 the fixed quaternion generators on the simple coordinate
suffice: the displacement of either lift by $\bar b$ is central in $L$,
so the commutator is fixed. The form constructions use four-space
hyperbolic summands. The ordinary odd-characteristic unipotent
operations put the supported plane groups inside the required
special or derived isometry group, including at three. In the doubled
cases the residual restriction of scalars or paired dual remains
the indicated natural block.

There is one more doubled case in the second version, the self-adjoint
quadratic scalar algebra on an orthogonal space. Here the smaller
orthogonal parameter is $q^2\ge9$. On a hyperbolic pair of the fixed
quadratic space over $\mathbf F_{q^2}$ the underlying four-space is
split over $\mathbf F_q$. Its two isotropic lines become mutually
dual planes. Use $\mathrm{SL}_2(q)$ on the first plane and the
inverse transpose on its partner, in dual bases over $\mathbf F_q$.
The simple image is faithful by the unused ambient complement.
A representative of the action of $\bar b$ there is
$\operatorname{diag}(A,A^{\mathsf T})$, since it is self-adjoint
for the trace pairing and preserves each of the two lines.
Here $A^2=\delta I$ for some nonsquare $\delta$.
Consequently it normalizes the displayed special linear group:
conjugation by $A^{\mathsf T}$ on the inverse transpose is conjugation
by $A^{-{\mathsf T}}$ since these matrices are proportional.
The group generated by the unique $p$-lifts of this plane group in
$L$ maps isomorphically onto it by
[FourAxes §1](../../HighRank/outer/FourAxes.md#1-a-bound-on-the-actual-cover).
That argument only needs a faithful $\mathrm{SL}_2$ on the simple
coordinate, a central 2-kernel, and generation by $p$-elements.
The lift group is normalized by $\bar b$, so its central involution
is fixed. This involution is the desired sign on the pair. Its
complementary fixed block has parameter $q^2$ and dimension $h-2\ge17$.
This accounts for the possible reversal of the two sign lifts through
an even central kernel without assuming that all fixed projectivities
lift fixed.

## L5. Returning to the graph

Choose $\bar w$ supported on a four-space disjoint from both the
supports of $\bar v,\bar z$ on $L$, inside both positive spaces.
Indeed the sum $B$ of the supports has dimension at most 16. In a
formed space $B^\perp$ has a nonsingular subspace of dimension at
least $s-32$. In the first version this is at least 13. In the
second version $u=8$ requires $s\ge74$, and otherwise both supports
are at most four, so at least $s-16\ge21$ dimensions are available.
In a linear space take the intersection of the two chosen positive
spaces and choose a four-space there disjoint from $B$ by the same
dimension bound, then choose its complement containing $B$.
A supported quaternion commutator on this four-space commutes with
both signs because their projected actions fix the quaternion.
This gives (L3).

Lift the consecutive elements of (L3) inside $N$, starting with
$v$, each time through the onto fixed-group map with odd kernel.
At $v$ the complementary block on $L$ of dimension $s-u$ occurs
in $X_v$ by (L2). The action of $w$ on it is a sign of support four,
so there is a fixed component on dimension $s-u-4\ge19$.
Apply (L1), yielding $W(w)=W$. At $w$ the same check with $z$
uses the complementary block dimension at least $s-4-8\ge19$.
Thus $W(z)=W$. At $z$ use exactly the complementary block and
$\bar b$-action of L4, which is legitimate by (L2). To see the
action after passing through the odd core, observe that the
special block maps onto a component by a central quotient,
and the induced action on its simple coordinate is unchanged.
For the pair of complementary blocks use the diagonal in their
central product. Applying (L1) to the lift of $\bar b$ now proves
$W(b)=W$ by conjugacy of lifts through $Q$.

Therefore $H_b\le N$ for every involution of $N$. Connectedness
and simplicity contradict properness of $N$. We conclude $W(t)=1$.
The displacement assertion F6 applies to every eligible component
at $t$, and the conclusion and witness map follow as in T7.

All searches in this proof use the input centralizers and one proper
normalizer, finite Sylow lists, field and subspace data of the models,
and the fixed-length path (L3). The arithmetic bounds of C4 and F7 and
the explicit finite-field extension bounds in Blocks and Exceptional
apply. The second version uses the smaller section thresholds
throughout. No maximum on component orders is needed.
