# Where component selection needs lifting

Work in a finite group $G$. Write $H_t=C_G(t)$ for an involution,
$O_t=O_{2'}(H_t)$, $X_t=H_t/O_t$, and use bars relative to the
centralizer under consideration. A component is a subnormal
quasisimple subgroup. We use [the elementary component
calculations](../../B5/Components.md#1-component-calculations)
and odd-order solvability from I. Every nonabelian simple section
has even order and contains a four by I and II. In applications $G$
is nonabelian simple, so all the $H_t$ are proper. Catalogue
hypotheses apply to simple sections of $X_t$ by taking preimages
twice. No hypothesis on the catalogue membership of $G$ is used.

Suppose there is a component of at least one $X_t$. Define
$$
 m=\max \{|M/Z(M)|: M\text{ a component of some }X_t\}.
$$
Call a group of the form $M$ in this maximum a maximal component
of the quotient if it attains $m$. Only the local lifting question
below is left open in this note.

* **B at the maximum.** For every maximal component $M$ of the
  quotient, its canonical lift, the last derived subgroup of its
  full preimage, centralizes its own odd core.

Earlier versions used **A**, exclusion of simple sections of
order at least $m$ in automorphism groups modulo inner
automorphisms. [FixedAction §§7–8](../outer/FixedAction.md)
removes this input from selection and universality. The results
below reduce the scope of B further in some cases.

## 1. The exact obstruction for a commuting pair

Let $a,b$ be distinct commuting involutions, and let $J$ be a
component of $H_a\cap H_b$ with $|J/Z(J)|=m$. Write $H=H_b$,
$O=O_b$, $X=X_b$. The image $\bar J$ is either

1. a maximal component of $X$ fixed pointwise by $\bar a$, or
2. the full image of the diagonal $k\mapsto kk^{\bar a}$ for a
   pair of maximal components interchanged by $\bar a$.

Indeed $C_H(a)\to C_X(\bar a)$ is onto by odd fiber counting.
The kernel on $J$ is central since $J$ has even simple quotient.
The image $\bar J$ is a component of $C_X(\bar a)$ and
remains a component after removing that centralizer's odd core,
which it centralizes. Therefore [FixedAction §8](../outer/FixedAction.md)
gives $\bar J\le E(X)$. Maximality is needed in the next
paragraph to determine the projections.

For completeness, group the components into $\bar a$-orbits, writing
$D_i$ for the product in one orbit. The commutator subgroup of
$C_{E(X)}(\bar a)$ is contained in $\prod_i C_{D_i}(\bar a)$.
In a fixed product of coordinates each coordinate is fixed up to
a central element, so corresponding commutators are fixed exactly.
The factors $C_{D_i}(\bar a)$ are normal in the fixed subgroup.
A component there which lies in none centralizes all, impossible
for $\bar J$. In a single component $M$ a proper perfect subgroup
projects to a proper subgroup of $M/Z(M)$, contradicting $m$.
In a pair, modulo the centre the fixed elements are diagonal.
The displayed diagonal covers them, and is perfect, so is the
derived group of the fixed group in the pair. A nontrivial perfect
subnormal subgroup of it is the whole group. Thus its simple
quotient also has order $m$.

Let $\mathcal D$ be this set of one or two components. It is
intrinsic, consisting of all components of $X$ not commuting with
$\bar J$. The following three statements are equivalent.

* $[J,O]=1$.
* The canonical lifts of all members of $\mathcal D$ are components
  of $H$.
* $J\le E(H)$.

For the first implication, $C_H(O)$ is normal in $H$. Its image
contains $\bar J$ and therefore every $M\in\mathcal D$ by
commutators with $M$. If $U$ is the preimage of $M$, then
$U=(U\cap C_H(O))O$. The quotient by $U\cap C_H(O)$ is solvable,
so the canonical lift lies in $C_H(O)$ and is quasisimple by
[Components §2](../../B5/Components.md#2-the-obstruction-to-lifting).
It is subnormal by construction. Conversely, if these lifts are
components, $J$ lies in the product of the lifts and $O$, hence
in the product of the lifts by perfectness and solvability of $O$.
Every component of $H$ centralizes the normal odd subgroup $O$,
proving the last implication.

This equivalence uses the whole preimage, so odd central kernels
in actual components cause no ambiguity. In particular, an actual
component of $H$ maps to a component of $X$ and is the canonical
lift of that component. The full preimage is its product with $O$,
and taking the last derived subgroup recovers it.

## 2. Consequences for selection and commuting blocks

Under B at the maximum the two exits of
[Components §§3–5](../../B5/Components.md#3-how-a-component-moves-between-two-centralizers)
follow with exactly the same second coordinate $|J|$ as there.
Indeed there is at least one actual component at the maximum.
No actual component can have a larger simple quotient. For an
actual component of $H_a$ centralized by $b$, restriction makes it
a component of the intersection. Section 1 gives $J\le E(H_b)$
using only maximal lifts. Decomposing in the actual layer now
gives the single or paired conclusion there. In the pair, the
second coordinate gives injectivity of the diagonal and odd
intersection, exactly as before. The second application in the
quaternion case remains at order $m$. Every application in the
rank comparison or the propagation of goodness is at the same
order. In fact one may choose a single simple isomorphism type
of order $m$ occurring in the quotients and require B only for
that type. In §1 all supporting factors have that very type.

The use of transfer in [Blocks §2](../../B5/Blocks.md#2-a-factor-involution-cannot-swap-factors-in-another-block)
admits an additional saving. Suppose already given a universal
actual $J$ of this maximal simple order. Let $x$ be a factor
involution of $A$ in block $i$ interchanging two factors of a
second block $j$ of size $k\ge3$, and $u$ the fixed involution
constructed there. The diagonal $L$ is an actual component of
$H_x\cap H_u$ with simple quotient order $m$. In $H_x$ the other
$k-1$ factors of $i$ are actual components. Their images in $X_x$
are distinct components by the uniqueness of the canonical lift.
Each must belong to the support of $\bar L$. Otherwise for the
missing factor $B$ one has $[L,B]\le O_x$. The image of $B$ is
fixed pointwise, so $L$ normalizes $B$ by uniqueness. It acts
trivially on $B$ since an automorphism inducing the identity
modulo $B\cap O_x\le Z(B)$ gives a homomorphism from $B$ into
its centre. An involution of $L$ would attach to both blocks.
Thus $k-1\le2$. When $k=3$ both coordinates are already lifted,
so §1 puts $L$ in the product of just those two actual factors.
It centralizes $A$, the same impossible attachment. This use
needs no further hypothesis once the universal $J$ is available.

## 3. Propagation without any lifting premise

Fix an actual quasisimple $J$ of simple quotient order $m$. Call an
involution in $C_G(J)$ good if $J$ is a component of its centralizer.
The following rule holds.

> If $b\in C_G(J)$ is an involution commuting with all members of a
> four $U\le C_G(J)$ whose three involutions are good, then $b$ is
> good.

If $b\notin U$, for every $a\in U^\#$ the component $J$ of
$C_{H_b}(a)$ centralizes $C_{O_b}(a)$ by normality and oddness.
These three subgroups generate $O_b$ by coprime four generation
(I, Chapter 2, or [OddCores §1](../../B4/OddCores.md#1-local-facts)).
Apply §1. In the paired alternative all three elements would
interchange the same supporting pair, which is impossible since
the product of two interchanges fixes the pair pointwise as a
set of two coordinates. A single coordinate gives $J$ equal to
its actual lift by subnormality in the fixed subgroup or by the
single-factor order argument. When $b\in U$ there is nothing to
prove.

Here is a stronger statement about a failure of the centralization
test, requiring only the elementary odd-core calculation. Let
$b\in C_G(J)$ be an involution and $U\le C_{H_b}(J)$ elementary
abelian. If $[J,O_b]\ne1$, all good elements of $U$ lie in a
single coset of a hyperplane of $U$ avoiding the identity,
provided at least one good element exists. In particular whenever
an odd number of good elements in $U$ multiply to $1$, the test
succeeds.

Take a series of $O_b$ invariant under $U,J,O_b$ with minimal
factors, and choose a factor $V$ on which $J$ acts nontrivially.
Such a factor exists because a perfect group acting trivially on
all factors centralizes the whole group. Induct from the bottom,
using the homomorphism $j\mapsto y^{-1}y^j$ into the preceding
fixed subgroup for an element $y$ of the next term. The factors
are elementary abelian of odd characteristic since $O_b$ is
solvable. On $V$ split the action of the commuting involutions
of $U$ into sign spaces, all $J$-invariant. Choose a sign
character $\lambda$ with nontrivial $J$-action on its space.
For a good $a$ we have $[J,C_{O_b}(a)]=1$ as above, so $J$
centralizes $C_V(a)$ by fixed representatives in odd fibers.
Thus $\lambda(a)=-1$ for every good $a$. Moreover
$\lambda(b)=1$ if $b\in U$. This yields the assertion.

If $b$ is bad but $[J,O_b]=1$ and $U$ has a good element, §1
gives the same coset condition from permutation of the
supporting pair, since $U$ preserves that pair and each good
element interchanges it. Here again $b$ belongs to the kernel
of the sign if $b\in U$, since $b$ is central in $H_b$.

Consequently in **any** elementary abelian
$U\le C_G(J)$ the good elements are empty, all of $U^\#$,
or exactly an affine subspace avoiding $1$. Indeed if there is
a bad element $b$ in $U$, then for this $b$ the sign just proved
excludes $1$ from the set of odd products of good elements. For
each bad $c\in U$ the corresponding sign excludes $c$ from that
set as well. Hence every odd product of good elements is good.
With one good element $a$ fixed, the odd products form the coset
of the subgroup generated by the $ax$ for $x$ good, as claimed.
This sharpens the rule for a four even when the elementary
abelian group contains no good four.

## 4. A local sharpness check

Let $D=A_5$ and let $V$ be the sum-zero space in the five-letter
permutation module over $\mathbf F_7$. The action is faithful
since the constant summand splits off. Take an elementary abelian
group $U$ of rank at least two acting through a nontrivial sign
character $\lambda$ on $V$ and centralizing $D$, and put
$Y=V\rtimes(D\times U)$. For $\lambda(a)=-1$ one has
$C_Y(a)=D\times U$, so the displayed copy of $D$ is an actual
component. For $1\ne b\in\ker\lambda$ one has $C_Y(b)=Y$ with
odd core precisely $V$, since $D\times U$ has trivial odd core.
The copy of $D$ cannot be a component there since it acts on $V$.
Thus the coset obstruction occurs for arbitrary ranks in finite
local groups. This example does not satisfy ambient simplicity.
It shows why an argument using those local actions alone cannot
settle selection.

## 5. Additional choices at a simple rank-one centralizer

After choosing a simple isomorphism type of order $m$, restrict
to that type throughout [Universal](Universal.md). This is
permitted since even the paired transfer has the same simple
type on both supports. Use its lexicographic maximum
$$
             (|M/Z(M)|,\ |M|,\ |K|,\ d(t,M)),
$$
with $K$ the canonical lift and $d(t,M)$ the largest rank
through $t$ of an elementary abelian subgroup of $C_G(K)$.
After these four entries one may maximize $|C_G(K)|_2$.
No earlier entry is changed.

Suppose the selected $K$ is simple and $r_2(C_G(K))=1$.
Then **every** component of an $X_c$ with this same simple
quotient has a simple canonical lift $J$ of the same order.
Indeed a larger central cover in the quotient would increase
the second entry, and any nontrivial odd kernel would increase
the third. For each such $J$ we have
$$
       r_2(C_G(J))=1,\qquad
       |C_{X_c}(\bar J)|_2=|C_G(J)|_2\le |C_G(K)|_2 .
$$
If a Sylow subgroup of $C_G(J)$ through $c$ contains a
four, there is one through $c$. Take a central involution
different from $c$, or use any other involution if $c$ is
central. This would increase the fourth entry. Thus the
Sylow subgroup has unique involution $c$, so $C_{H_c}(J)$
has its full 2-part. Moreover the preimage of
$C_{X_c}(\bar J)$ is $C_{H_c}(J)$ by canonicity and
injectivity on $J$. The last comparison follows by the
added choice. In particular, if the selected centralizer
has 2-part two, all the tied ones do too. This conclusion
requires retaining the indicated maxima when passing to
the standard subgroup under study.

## 6. Bounds

All maxima, series, intersections and component orbits above use
the fixed table and its sections. In a table of order $n$ one
may search $2^n$ subgroup masks, with at most $n$ strict steps
in subgroup series. A sign decomposition uses at most $n$
commuting projections and at most $2^n$ putative characters.
No catalogue test is needed here. Maximization uses integer
orders and comparison of bounded multiplication tables, without
induction on the catalogue predicate.
