# The odd alternating call under four-point balance

## 1. Domain and cutoff

Use the paths and hypotheses of [T13 §§1,6](../T13.md). Here Z
abbreviates the OS filename prefix `AltStdCycTwo` and Y the prefix
`AltStdCycTwoYOne`. In CC `SolAltLitSCATTwo` 22–29 take the
specified $\theta:L\simeq A_n$ with $n\ge9$ odd, and the cyclic
Sylow two-subgroup of $C=C_G(L)$. For each double transposition
$e$ in these coordinates we have $O(C_G(e))=1$. Prove a contradiction.

Put $t$ equal to the involution of that Sylow subgroup,
$H=C_G(t)$ and $B=O(H)$. By T13 §4 **through the two exceptions
only**, cyclicity gives
$$
 n=11,\qquad H/B=\langle\bar t\rangle\times S_{11},\qquad
 C\cap H=B\times\langle t\rangle,\qquad |C|_2=2 .
$$
Here $L$ maps onto the pure alternating factor, and the action on it
may be read in $\theta$ since every automorphism is a permutation.
Choose an involution $u$ lifting a singleton transposition of that
factor's symmetric overgroup, using a Sylow subgroup of the inverse
image of the order-two subgroup. Thus $u\in H$, $u\notin LC$.
This is exactly Z `Defs` 23–30 and Z `Main` 27–34, with the source
$Q=\langle t\rangle$. It remains to get a bound on $H$ itself.
The following is the specialization of Y 131–243 and Z
`ShapeTwoHolds` 61–65. Because the split quotient is already
available, the odd part of $C\cap H$ is simply $B$.

## 2. The local components

Take $e=(0\,1)(2\,3)$, $X=C_G(e)$ and $D=A_7$ on its spare
letters. Thus $X<G$ has the proper-section catalogue and $O(X)=1$.
We have $B\le X$, $D\triangleleft C_X(t)$, since elements of
$H$ act on $L$ by permutations, and
$$
 (C_X(t)\cap C_X(D))/B
 \ \le\ \langle\bar t\rangle\times C_{S_4}(e).
$$
Indeed the centralizer of $D$ fixes the seven letters pointwise.
The group on the right is a 2-group. In particular odd-order elements
on the left before quotienting have product of odd order.
These are the hypotheses of Y `Local` 409–419, 671–709.

Write $P=O_2(X)$. The subgroup $C_P(t)$ normalizes $B$ and is
normalized by $B$, so the odd and even groups commute. Apply the
automorphism argument in [Components §3.1](../../../B5/Components.md)
to each element of $B$ commuting with the action of $t$ on $P$.
This gives $[B,P]=1$ as in Y 96–129.

Here is the component transfer needed at Y `Alpha` 21–37 and Y
`BetaAux` 404–445. In a group $X$ as above every component $J$
of $C_X(v)$ for an involution $v\in X$ is contained in $E(X)$.
The argument of Components §3.1 applies with the following explicit
change at its maximum step. One has $[J,P]=1$ by the same
automorphism argument on odd-order generators of $J$, since $J$
centralizes the normal 2-group $C_P(v)$ of $C_X(v)$.

If $J$ is outside $E(X)$, it centralizes $C_{E(X)}(v)$ by the
component lemma. The noncentral support argument there now makes
$J$ normalize each component $K$ of $X$. In the fixed-factor
argument $K/Z(K)$ has even order by the proper-section hypothesis
and $Z(K)\le P$ by $O(X)=1$. Apply [T07 §3](../T07.md) to
$K/Z(K)$ to get soluble outer group. Thus $J$ acts by inner
automorphisms on each factor by perfectness. This uses no maximum.
Now $C_X(P E(X))\le P E(X)$ as proved there, so $J\le P E(X)$
and $J\le E(X)$ by perfectness.

Apply this to $v=t$, $J=D$. In the central product $E(X)$, group
the factors by $t$-orbits. The centralizer of $t$ in each orbit
product is normal in $C_{E(X)}(t)$, so contains $D$ or commutes
with it. If the latter held for every orbit, project $D$ onto the
orbit products modulo their centres. A fixed orbit projects into the
image of its actual fixed subgroup because $D$ is perfect. Indeed
the failure of a lift to be fixed lies in the centre, so commutators
of lifts are fixed. Hence every projection would be abelian and
trivial. Thus exactly one orbit supports $D$. If it consists of
$K,K^t$ distinct, then $D=\{kk^t:k\in K\}$ by the diagonal
argument of Components §3.2, stopping before its order comparison.
If fixed, $D\le K$ is a component of $C_K(t)$.
The same reasoning applies to the spare group at any second double.

## 3. Which fixed components can be $A_7$?

The lookup used here is OS `AltStdSecLookupSevenWeakDefs` 12–18,
`AltStdSecLookupSevenWeak` 17–62. If $W$ is a nonabelian simple
catalogue group and $\sigma$ an automorphism of order two with an
**actual component** isomorphic to $A_7$ in $C_W(\sigma)$, then
$W$ is alternating. This suffices for the self-centralizing normal
$W$ formulation there by intersecting a subnormal chain with $W$.

* At odd characteristic use [T14 §7](../T14.md). The quotient by the
  centre of the component is the component itself, so we would have a
  Lie model for $A_7$, including the alternative $\mathrm{PSL}_2(8)$.
* At even characteristic the inner involution centralizer has no
  component by [T15 §5.1](../T15.md). For outer automorphisms use
  T15 §§5.2–5.3 on this 2-component. Its quotient by `fusionZStar`
  is unchanged by simplicity. The possibilities are again Lie models,
  $A_6$ or $\mathrm{PSU}_3(3)$. See OS `AltStdSecLookupSevenLie`
  22–69. The order $360$ already excludes $A_6$.
* In both steps the Lie order test on the **output** is bounded.
  [T30 R6](../T30.md) gives $n\le5041$ and $p,f,q\le2520$ for a model
  of size $2520$. Thus even the ordinary fixed calculations at CC
  `SolMaxPumpOrders` 13–37 suffice. The defining prime part divides
  $2^3 3^2 5\cdot7$, leaving at most $\mathrm{PSL}_2(q)$ with $q\le9$
  or dimension three linear or unitary over parameter two, all too small.

* For sporadics transport the automorphism and marked component
  to the fixed native models of [T29](../T29.md). The ordinary
  fixed assertions are OS `AltStdSecLookupSevenWeakSpor` 23–252,
  including the $J_2$ inner and outer orders, the HS outer
  centralizer and both Held cases at 139–169. The component tests
  from line 199 on use the individual fixed component data.
  A fixed assertion here lists the automorphisms of one finite
  multiplication table, their fixed subgroups, all subgroup masks
  and subnormality tests, and all bijections to $A_7$. Its truth
  transfers by the same finite argument as T13 §5. This step
  makes no assertion about an arbitrary $A_7$ subgroup.

In the fixed orbit $D\le K$ of §2, if $K\ne D$ then $t$ acts
nontrivially on $W=K/Z(K)$, since trivial action would give
$C_K(t)=K$ by perfectness. The image of $D$ in $C_W(t)$ is
isomorphic to $D$. It is a component there. Indeed the image
of $C_K(t)$ is normal in $C_W(t)$, since a lift of a fixed
element differs from its conjugate by a central element and
therefore normalizes $C_K(t)$. Subnormality now follows by mapping
the chain inside $C_K(t)$. This is the fixed-subgroup version of
Y `Alpha` 158–289 and proves $W\simeq A_N$ for some $N\ge7$.
All occurrences use $N!/2\le|X|$, with $X$ a proper subgroup.

## 4. Action on the supporting orbit

Continue in the fixed case $K\ne D$. In the permutation action of
$\operatorname{Aut}(A_N)$ let $t$ induce $\tau$. On its moved
points the centralizer is the group of permutations of the switched
pairs with independent flips. Even flips are a normal 2-subgroup
of $C_{A_N}(\tau)$. The image of $D$ centralizes these flips.
For at least three pairs their two-pair supports distinguish the
individual pairs. For at most two pairs the pair permutation group
is soluble. Thus the perfect group $D$ acts trivially on the moved
points in all cases. Its image on the fixed letters is a component
inside the alternating group there, which is simple since there
are at least seven letters by order. It equals this group. Hence
$\tau$ fixes exactly seven letters, with $D$ acting naturally up
to relabeling by $\operatorname{Aut}(A_7)=S_7$.

At most two pairs are switched. Otherwise let $r$ cycle three pairs
by two parallel 3-cycles and $s$ flip just the first pair. Both
$r$ and $r^s$ are even, centralize $\tau$ and have order three,
but $r^{-1}r^s$ is a nontrivial double flip. Each has an odd-order
lift in $C_K(t)\cap C_K(D)$. Indeed take a lift $x$ of its square.
Then $x^t$ differs from $x$ by a central element, and $x$ commutes
with $D$ by perfectness and central displacement. Thus $xx^t$ is a
$t$-fixed lift of the desired element. Raise it to an even power
of two congruent to one modulo three and divisible by the 2-part
of its order. The quotient of the two odd-order lifts must have
odd order by §2, a contradiction. This is Y `Alpha` 390–668.

Since $B$ centralizes $D,t$, it preserves the supporting orbit
and by odd order normalizes each member. In the fixed case just
analyzed its action on $K/Z(K)$ centralizes both $D$ and $\tau$.
It fixes the seven letters pointwise and belongs on the other
letters to a group of order at most eight and of 2-power order.
It is therefore trivial. In the fixed case $K=D$ this is immediate.
In the exchanged case $D$ projects onto each simple factor, so
again both actions are trivial. Lift through the centres by
perfectness in each instance. Thus $B$ centralizes each component
of $X$ not centralizing $D$, as in Y `Alpha` 693–859.

## 5. Components commuting with the spare group

Suppose instead $K$ is a component of $X$ centralizing $D$.
Take $e'=(4\,5)(6\,7)$ in $D$, with $X'=C_G(e')$ and $D'$ on
the seven letters spare to $e'$. Now $O(X')=1$ by the other
four-point hypothesis. Also $K\le X'$, so $K$ is a component
of $X\cap X'=C_{X'}(e)$ by restriction of subnormal chains.
Section 2 at $X',v=e$ puts $K\le E(X')$.

Apply §§2–4 at $X',t,D'$. If $D'$ has two supporting factors,
its projections on both simple quotients are isomorphisms with
$A_7$. If it has one, that projection acts naturally on seven
letters with at most four extra fixed letters. In either case
$K$ centralizes $e\in D'$ and the common three-cycle on
$8,9,10$. In each supporting simple quotient the image of $K$
thus preserves blocks of sizes four, three and at most four
by the two supports. It is perfect in a soluble group, hence
trivial. Central displacement or projection from the central
product gives $[K,D']=1$.

The overlapping sets of seven letters generate $A_{11}$ by
three-cycles. Thus $K\le C$, impossible for a quasisimple group
with a cyclic Sylow 2-subgroup, by odd-order solubility and cyclic
Sylow transfer. This is Y `Beta` 10–130 with Y `BetaAux`
222–445. We have proved $[B,E(X)]=1$. Together with $[B,P]=1$
and $C_X(P E(X))\le P E(X)$, this puts $B$ in the centre of
$P E(X)$, a 2-group since $O(X)=1$. Hence $B=1$.

## 6. The fixed conclusion

Now $|H|=2\cdot11!$ gives the absolute bound of T13 §5. Apply
the fixed-domain argument there to Z `ShapeTwoHolds` 72–112,
Z `TwoExElevenMain` 112–166, 177–192, retaining just
$C\cap H=\langle t\rangle$ and four-point balance. The ordinary
proof again uses a three-set inside a four-set. The central
alternative is ruled out by `false_of_caseI_w`, and the
double case uses precisely the four-point input at line 163.
The wreath alternative at seven gives the divisor $49$ in the
eight-letter section, forcing the central or wreath alternative
there. In Z `TwoExElevenClose` 96–129 the two `CaseII` outputs
with $u$ or $ut$ are excluded, and uniqueness in the wreath case
gives an overgroup of $H$ controlling the indicated fusion of $t$
with a binary character nontrivial on $t$, contradicting transfer.
No balance at arbitrary involutions has been substituted here.
