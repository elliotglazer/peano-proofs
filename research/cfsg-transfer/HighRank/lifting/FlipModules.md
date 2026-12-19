# Large families of even flips in one involution centralizer

## 1. An action test

Let $X$ have trivial odd core, let $t$ be an involution in
$X$, and put $C=C_X(t)$, $J=O(C)$. Thus $J$ has odd order.
Use bars for $C\to C/J$. This note uses no restriction on
the number of components of $X$ or the order of a Sylow
subgroup of $X$ or $C$.

Write $B_n$ for the even subspace of the binary permutation
module on $n$ letters and $R_n=B_n:A_n$. In this note
$n\ge40$ is divisible by four. Write $\omega_n$ for the
all-ones vector. It is central in $R_n$.

Let $C_0\triangleleft C$ contain $J$, of index at most two.
Suppose that in $\bar C_0$ one or two perfect normal subgroups
$\bar D_i$ are given, permuted as a set by $\bar C$. Distinct
ones commute. Each maps onto $R_{n_i}$ with central kernel
of order at most two. For a nontrivial kernel require it to
be the commutator group of the preimage of $B_{n_i}$.
Write $\bar B_i$ for this preimage. If there are two labels,
assume $\max n_i\le 3\min n_i$. Suppose that some element
$z\in Z(X)\cap C_0$ of 2-power order has image
$$
                  \bar z=\prod_i b_i,\qquad
              b_i\in\bar B_i\text{ over }\omega_{n_i}.
                                                               \tag{1}
$$
We also allow perfect normal subgroups $\bar D$ of $\bar C_0$
which are central 2-covers, including trivial covers, of an
$A_r$ for $r\ge40$. For each of these require at most two
$C$-conjugates, with distinct conjugates commuting.

Use the following tests for each simple quotient $S$ of a
component of $X$ and each label degree $h=n_i$ or $r$.

* If $C_S(\alpha)$ has composition factor $A_h$ for an
  automorphism $\alpha$ of order dividing two, including
  the identity, then $S$ is alternating.
* For a flip label only, either $\operatorname{Out}(S)$
  has no section $A_h$ or $S$ has no elementary abelian
  2-section of rank at least $h-2$.

Both follow from the earlier hypothesis that an $A_h$
section of $\operatorname{Aut}(S)$ implies $S$ alternating.
For alternating $S$ this uses its letter automorphisms
in degrees at least eight and the automorphism order
bound $(8!)^{16}$ in smaller degrees when $h$ is large.
For $40\le h$ one can instead count generators in degrees
below eight. The at most five cycles $(1\,2\,i)$ generate
by conjugation on triples and give the bound $(8!)^5<40!/2$.
The weaker tests stated here remove a size comparison
in [PureAlternating](PureAlternating.md).

For any of the given subgroups use $D$ for the terminal
derived group of its full preimage. This maps onto $\bar D$,
with kernel $D\cap J$ of odd order. Our conclusions are as
follows.

1. In every $D_i$ over $R_{n_i}$ the elements of 2-power
   order with image in $\bar B_i$
   **centralize** all those components.
2. A $D$ over $A_r$ lies in $E(X)$, the product of the
   components of $X$. It maps isomorphically onto $\bar D$.
   It acts nontrivially on exactly one $t$-orbit of components.
   On a single component it acts on $r$ fixed letters of the
   permutation representing $t$ in an alternating simple
   quotient $A_d$, $d\ge r$. On a pair the simple groups are
   both $A_r$ and it acts diagonally.
3. Suppose commuting given subgroups over $A_r$ are used
   together, in addition to any of the flip groups. Let $u$
   be an involution of $C_0$ whose image is a product of
   elements of the $\bar B_i$ and elements of the given
   subgroups over $A_r$. Here all subgroups used commute in
   the quotient, and the alternating permutations from the
   last factors have order dividing two and at least four
   fixed letters. Then $O(C_X(u))=1$.

The requirement (1) includes the possibility that a specified
factor alone has no central lift of its own all-ones vector
in $X$.

## 2. The kernel on components

Put $P=O_2(X)$. Every member of $J$ centralizes $P$ and
normalizes each component of $X$. Here is the argument to
keep track of the odd corrections. The odd group $J$
centralizes the normal 2-subgroup $C_P(t)$ of $C$. An odd
automorphism commuting with $t$ on $P$ and fixing $C_P(t)$
pointwise fixes $P$, by the fixed-coset argument of
[outer/Toral §1](../outer/Toral.md). For a component moved
in a pair by $t$, its diagonal with its partner is obtained
by $x\mapsto xx^t$. A member of $J$ moving the pair would
give a commutator of such a diagonal element with a
nonidentity involution projection at the original component
in the product modulo the center. This is impossible for
an odd commutator in $J$. An odd element preserving the
pair fixes both members. On a $t$-fixed component $L$,
choose $x\in L$ projecting to an involution fixed by $t$,
using parity on the odd-sized set of involutions. Write
$x^t=xc$ with $c\in Z(L)\le P$. If $j\in J$ moves $L$,
its orbit has at least three members. The element
$x(x^j)^{-1}$ is fixed by $t$ since $j$ fixes $c$.
Its commutator with $j$ again has a nonidentity involution
projection. This proves the assertions, as in
[Universal §2](Universal.md).

We use the same argument for any involution in place of
$t$ when applying conclusion 3. Component centers are
2-groups since they are subnormal and $O(X)=1$. We use
that distinct components commute and their product modulo
its center is the direct product of their simple quotients,
as in [B5 Components](../../B5/Components.md).

Fix $D$ over one of our labels. Write $h$ for its degree
and $\bar B$ for the kernel of the map $\bar D\to A_h$,
either the lifted even flips or a central 2-group. If a
normal subgroup of $\bar D$ surjects onto $A_h$, it equals
$\bar D$ since the residual quotient is solvable and perfect.
Any normal subgroup in $\bar B$ in the flip case either
maps onto $B_h$ or has image in $\langle\omega_h\rangle$.
Indeed if a vector has both kinds of entries, a three-cycle
with two of one kind and one of the other gives a difference
supported on two letters. Those differences span $B_h$.
The preimage of $\langle\omega_h\rangle$ is central in
$\bar D$, since a displacement there by $\bar D$ is a
homomorphism of a perfect group into the central kernel.
If a subgroup maps onto $B_h$ it contains the whole
central kernel by the stipulated commutator property.

The image of $D\cap P$ in $\bar C$ is either central in
$\bar D$ or in the flip case is all of $\bar B$. In the
latter case $D$ centralizes all components on the flip
subgroup in the sense of conclusion 1. Indeed every
2-element above that subgroup is in $P$ by lifting
through $J$, and $P$ centralizes the components. We do
not need the full $D$ to preserve the individual components
in this case.

If $C_P(t)$ had a member outside
$C_0$ interchanging the two labels of the orbit of $\bar D$,
normality of its 2-group in $C$ would put the commutators
with $\bar D$ in a normal 2-group. Projectively on the
two distinct simple labels this gives all of $A_h$ on
the first one, impossible. For an invariant label we can
use the full $C$ as $C_0$ for this purpose.

In general the same reasoning gives $[C_P(t),D]\le D\cap P$.
When the image of $D\cap P$ is central there, the intersection
itself is centralized by $D$, by injection through the odd
kernel. Then each displacement map from $D$ at a member of
$C_P(t)$ is a homomorphism to this central 2-subgroup, hence
trivial. By the odd automorphism argument above,
$$
          [D,P]=1 \quad\text{unless }\ \bar B
               \text{ is the full image of }D\cap P
               \text{ in the flip case}.                       \tag{2}
$$
Here $D$ is generated by odd-order elements since the quotient
by their normal closure is a 2-group and perfect.

## 3. A moved orbit

In this section suppose $D$ moves some component. If a member
of $C_{E(X)}(t)$ interchanges the labels of $\bar D$ and a
distinct conjugate, its commutators with $D$ are in $E(X)$.
On the product of the two simple labels their projections
reach the full first coordinate. More explicitly, writing
$d$ for an element of $\bar D$ and $g$ for the interchange,
the element $d^{-1}d^g$ lies in the image of $C_{E(X)}(t)$.
Commuting with $\bar D$ again puts $\bar D$ itself there by
perfectness. Since $J$ fixes all components individually,
this would make $D$ fix each as well. Thus
$C_{E(X)}(t)$ normalizes $D$ in the moved case, using that
$D$ is defined from its image by the terminal derived
operation.

Consequently $[D,C_{E(X)}(t)]\le D\cap E(X)$. Its image
in $\bar D$ is in $\bar B$, since otherwise the whole
$\bar D$ is represented in $E(X)$, impossible.

We separate carefully the two possibilities for (2).
We first prove conclusion 1 on the **actions of the flips**.
In the exceptional case of (2) this is already done, whether
or not the whole $D$ permutes components. For the rest of
the moved-orbit argument suppose $[D,P]=1$.

An interchanged pair under $t$ cannot be moved by $D$.
Otherwise diagonal elements on one pair and their translates
give commutators in $D\cap E(X)$ projecting onto a whole
nonabelian simple coordinate, impossible since $D\cap E(X)$
has solvable image and odd kernel. An interchange inside
an invariant pair is impossible by perfectness.

Thus a moved orbit $\mathcal P$ of $D$ consists of $t$-fixed
components. Put $k=|\mathcal P|$. The permutation image
of $D$ is nontrivial and perfect, so has $A_h$ as a section,
whence $k\ge h$ by order. Put
$$
         Y=D\cap\prod_{L\in\mathcal P} L .
$$
Take $x$ in one factor $L$ as in §2, projecting to an
involution fixed by $t$. For $d\in D$ taking $L$ to
another member put $w=x(x^d)^{-1}$. Since $D$ centralizes
$P$, this element is fixed by $t$ and squares to one. Both
assertions use that $x^{-1}x^t$ and $x^2$ lie in $Z(L)$.
For every $e\in D$,
$$
                  [w,e]\in Y .                               \tag{3}
$$
There is an $e$ moving the two-member support of $w$ off
itself. The average intersection size is $4/k<1$ by
transitivity. For that $e$, (3) projects to nonidentity
involutions at exactly four members.

Moreover the image of (3) in $\bar D$ can be chosen
noncentral. In fact the disjoint-support choice already
does this. If (3) were central modulo $J$, conjugating it
by a member of $D$ moving its support off itself would give
a difference in $J$ projecting to a nonidentity involution.
Such a member exists since $16/k<1$. This proves that the
label is a flip label and $\bar Y=\bar B$, by the normal
subgroup observation in §2. In particular this case is
impossible for a label $A_r$ alone.

## 4. A sparse binary vector

For each $L\in\mathcal P$ project $Y$ into $L/Z(L)$,
obtaining $Y_L$, and write $Q_L=Y_L/O(Y_L)$. This is a
2-group since the kernel $Y\cap J$ of $Y\to\bar B$ is odd
and its image in $Y_L$ is normal and odd. In particular
passing to $Q_L$ kills every such correction. We
obtain compatible epimorphisms
$$
             B_h\ \longrightarrow\ Q_L/\Phi(Q_L).
$$
Indeed $Q_L$ is an image of $\bar B$ and any extra central
kernel on $\bar B$ is generated by commutators. At least
one $Q_L$ is nontrivial by (3) and the odd kernel, and
therefore all are nontrivial by transitivity. The image
$b\in B_h$ of the disjoint-support element (3) has nonzero
projections to at most four of the displayed targets.
It is a nonconstant vector by noncentrality in $\bar D$.

Let $U_L$ be the nonzero subspace in the dual of $B_h$
obtained from the displayed map. Dual vectors are subsets
of the $h$ letters modulo complementation. Fix one vector
of $U_L$ with representative size $a$, where
$1\le a\le h/2$. For a uniform element $d\in D$, write
$p$ for the probability that this functional is one on
$b^d$. The conjugates of $b$ are uniform on its weight
class since $A_h$ is transitive on subsets of each size.
Now change one occupied position of $b$ to an unoccupied
one, obtaining $b'$. The two conjugated vectors have
the same distribution and their difference is uniform on
the two-element subsets. Therefore
$$
       2p\ \ge\ \frac{2a(h-a)}{h(h-1)},\qquad
       p\ \ge\ \frac{a}{2h}.                                 \tag{4}
$$
On the other hand $p\le4/k$, by the support bound and
transitivity on the components. Hence $k\le8h$ and
$a\le8h/k\le8$.

Every vector of $U_L$ thus has a unique representative of
size at most eight. These form a linear subspace of the
whole permutation module since the sum of two has size
at most sixteen and $h>24$. The union of their supports
has size at most sixteen, by averaging the weight over
this subspace. It is preserved by the image of the
stabilizer of $L$ in $A_h$. The latter has index at most
$k\le 8h$, whereas every support size from 2 to 16
would give index at least $\binom h2>8h$. Consequently
$U_L$ is the line of evaluation on one coordinate.

It follows that $Q_L$ is cyclic, by the Frattini theorem
for 2-groups. It is in fact of order two, since the
commutator kernel on $\bar B$ is then killed. In particular
every lift in $Y$ of the all-ones vector acts nontrivially
on each member of $\mathcal P$, and any lift in $Y$ acts
trivially off this orbit. An involution in $D$ with the
same image in $\bar B$ as one of its members can be moved
into $Y$ by an odd correction, since $Y$ supplies every
element of that image. The same holds for any 2-element.
The correction normalizes every component by §2.

## 5. Fixed components

### Entry into the layer

For a component label over $A_r$ apply
[FixedAction §8](../outer/FixedAction.md) to obtain $D\le E(X)$
immediately. For a flip label suppose we are outside the
case of §2 in which all flips are already in
$P$. Thus $[D,P]=1$. The moved case was handled in §§3–4,
so here assume $D$ fixes all components. We prove
$$
                             D\le E(X).                      \tag{5}
$$
This proof also works for the arbitrarily many commuting
conjugates and arbitrary parity of $h$ in §9, taking the
constant subspace of $B_h$ to be zero if $h$ is odd.

Write $E=E(X)$, $V=C_E(t)$ and $Z=D\cap E$. Suppose
$D\not\le E$. If some member of $V$ moves the label
$\bar D$, the double commutator in §3 puts $\bar D$ in
$\bar V$. This gives $D\le EJ$, hence $D\le E$ by
perfectness and odd solvability. Thus $V$ normalizes
$D$ and $[V,D]\le Z$. Similarly $\bar Z$ is proper in
$\bar D$. If $\bar Z$ is central, the displacements of
any member of $\bar V$ by $\bar D$ give a homomorphism to
the central subgroup $\bar Z$, hence vanish. This gives
$[V,D]\le V\cap J\le O(V)$. Apply
[FixedAction §7](../outer/FixedAction.md) on $E$ with
involution induced by $t$. Since $O(E)=1$, we get
$[E,D]=1$. Together with $[P,D]=1$ this puts $D$ in
the 2-group $C_X(PE)$, impossible.

Consequently $\bar Z=\bar B$ by §2. Some projection of
$Z$ to a simple coordinate $S=L/Z(L)$ has even order.
Otherwise a Sylow 2-subgroup of $Z$ lies in $Z(E)$ and
is centralized by $D$ since $Z(E)\le P$, which would
make $\bar B$ central in $\bar D$. For such a projection
$Z_S$, the group $Q=Z_S/O(Z_S)$ is a nontrivial 2-group
and a quotient of $\bar B$. Indeed the projection of
$Z\cap J$ is normal and odd in $Z_S$. Its removal gives
a quotient map $\bar B\to Q$ with kernel normal in
$\bar D$, since $D$ normalizes $L$. This kernel projects
at most to the constant vectors on the $h$ positions
by §2. Thus $Q$ has an elementary abelian quotient of
rank at least $h-2$.

By the second test, $\operatorname{Out}(S)$ therefore
has no section $A_h$. Every nontrivial image of $D$
has such a section, as the other composition factors
are abelian and the image is perfect. Hence the action
on $S$ is inner. The inner representatives give a
nontrivial perfect image of $D$ in $S$ because $Z_S$
has even order. If $t$ fixes $L$, that image lies in
$C_S(t)^{(\infty)}$ and thus in the projection of $V$
by central displacement on $L$. If $t$ interchanges
$L,L^t$, the projection of $V$ already contains $S$
by the diagonal formula. In either case $[D,V]$ acts
on $S$ by a group containing the whole perfect image,
by commuting its members with their representatives
from $V$. But $[D,V]\le Z$ is soluble, a contradiction.
This proves (5).

### The fixed factors

Suppose now $D\le E(X)$ and let $L$ be a component.
Its simple quotient $S$ is acted upon by $D$, and this
action determines the action on $L$ by perfectness.
If nontrivial, the inner image is perfect with a composition
factor $A_h$. It is subnormal in $C_S(t)$ when $L$ is
$t$-fixed, and in $S$ on a paired orbit. Indeed intersect
a subnormal chain from $C$ to $D$ with $C_{E(X)}(t)$ and
project. In the first case the projected upper term
contains $C_S(t)'$ by central displacement and in the
second it contains $S$ by the diagonal formula. Hence the
first test gives $S=A_d$, $d\ge h$.

For a $t$-fixed component write $\tau$ for the permutation
of the $d$ letters inducing $t$. In a $t$-interchanged
pair fixed memberwise by $D$, identify the two quotients
by $t$ and replace $C_S(\tau)$ in the following calculation
by $S$. The image of $C_L(t)$, or of the diagonal on the
pair, contains the terminal derived group of $C_S(\tau)$,
or $S$, by the central-displacement argument of
[Frames §3](Frames.md). The same remains true on intersecting
the fixed subgroup with $C_0$, of index at most two.
The image $U$ of $D$ therefore is a perfect normal subgroup
of that terminal derived group. Indeed $D$ commutes with
$t$, is perfect and is normalized by this intersection.
In the single case $U$ is a product of a selection among
$R_a$ and $A_b$ for the $a$ pairs and $b$ spare letters
of $\tau$, using only factors with at least five labels,
as proved in Frames §3. In the paired case $U=S$.

Since all these images have trivial odd core, $D\cap J$
acts trivially here. There is just one nonabelian simple
factor in $\bar D$. A label over $A_r$ can only give a
simple output on $r$ letters. A flip label can give that
same type of simple output on $h=n_i$ letters, or the
full $R_h$ on the pairs of $\tau$. In the latter case
the action on $B_h$ modulo its constant line is the natural
one, up to relabeling. More precisely the central kernel
above $R_h$ is killed by the map to $R_h$: the full flip
preimage has commutator group that kernel and maps into
the abelian even flips. The induced automorphism of $R_h$
fixes $\omega_h$ by [Frames §2](Frames.md).

One label acts nontrivially on at most one such $t$-orbit.
In fact the commutator of $D$ with the fixed subgroup
of the orbit intersected with $C_0$ maps onto $U$ by
perfectness and normality in the preceding comparison.
It lies in $D$ and in the product of the components of
the orbit. Hence it projects onto the simple factor
of $\bar D$, while acting trivially at every other
orbit. Distinct labels cannot supply the same nonabelian
output since their commutators lie in $J$ and the images
of their odd kernels are trivial on a component they
both fix. In particular two different flip labels cannot
both act nontrivially by their flips on a single component.

For a label over $A_r$, the argument of §3 excludes moved
components and (2) gives centralization of $P$. Thus $D$
acts by inner automorphisms on all components and centralizes
$P$. Removing those inner automorphisms by a product from
$E(X)$ leaves the centralizer of $P E(X)$, a 2-group by
[Frames §4](Frames.md). Thus $D\le E(X)$ by perfectness.
Its kernel in $J$ is trivial because it projects trivially
on all the simple factors and their central kernels are
2-groups. It must act nontrivially on some component,
since otherwise it lies in a 2-group. This proves
conclusion 2.

## 6. Centrality of the total flip

In the exceptional alternative of (2) the all-ones vector
of the label acts trivially on all components when lifted
to a 2-element. In all other cases the argument of §§3–5
shows that its nontrivial action, if present, is supported
on just one of the following sets.

* A single component with the output $R_h$ of §5.
* A moved orbit $\mathcal P$ as in §4, of size between
  $h$ and $8h$.

For the second assertion $\bar Y$ supplies the whole
$\bar B$ and thus no member outside that orbit can see
any of the flips, by the lifting observation of §4.
The same observation shows that every 2-element over
$\bar B$ fixes each individual component, since it can
be represented in their product. A label fixing all
components already has this property.

When comparing two labels in (1) we may lift their chosen
elements together in a 2-subgroup of $C$ through $z$.
In fact the image elements are commuting 2-elements, and
the full preimage of the group they generate modulo $J$
has Sylow groups mapping isomorphically. The central
2-element $z$ belongs to each of these Sylow groups,
and the lifted product is exactly $z$. Each lifted
element belongs to its corresponding $D$ since that
subgroup times $J$ has odd quotient by $D$. Thus their
actions on every component are inverse. A single label
has trivial action by (1). For two labels the nonempty
supports would have to agree. Two singleton supports
are impossible by the last observation of §5.

Two coincident moved supports are also impossible. The
permutation actions of the two perfect groups commute
on the set of all components, since their commutators are
in $J$. On the common orbit both would be transitive.
A permutation group centralizing a transitive one is
semiregular, since a single fixed point forces every
point fixed. Its order here would be at most $8n_1$.
But the second transitive image has $A_{n_2}$ as a section,
of order larger than $8n_1$ by the degree assumptions.
This contradiction proves that each total flip has trivial
action, ruling out both kinds of nonempty support. The
preceding calculations now prove the action assertion
of conclusion 1.

## 7. The individual odd-core test

Every component of $X$ sees the involution $u$ in conclusion
3 either trivially or by a permutation in a large alternating
simple quotient, fixing at least four letters. To verify this,
use a Sylow lift of the commuting image factors as in §6,
containing $u$. The flip factors act trivially. Each spare
label is as in conclusion 2 and its action on its simple
output is the indicated letter permutation up to relabeling.
Different spare labels cannot act on the same component by
§5, and all their 2-central kernel elements act trivially.

Now $O(C_X(u))$ centralizes $P$ and fixes each component
individually by §2 with $u$ in place of $t$. A component
centralized by $u$ is centralized by that odd group,
since their commutator is odd and in the component, and
the component has trivial odd core. For the other
components, their odd automorphism images are inner in
the alternating group and normalized by the image of the
fixed subgroup. That image has 2-power index and is
normal in the alternating centralizer by the displacement
calculation in Frames §3. Thus the odd image is in the
odd core of the alternating centralizer. The latter is
trivial since there are at least four fixed letters
by Frames §4. This proves conclusion 3 by the same
self-centralizer argument.

All component comparisons use subgroups of the given
tables and automorphisms on at most the table order in
letters. In (4) the probabilities are ratios of finite
counts over $D$ and the binary subspaces. No irreducible
representation of a large alternating group or
classification of small-index subgroups is used.

## 8. Arbitrary components on the spare letters

Conclusion 2 and the use of these factors in conclusion 3
hold also if a group $\bar D$ over $A_r$ is merely a
component of $\bar C$, without any bound on the number
of its conjugates. Distinct such components supply distinct
orbits. This permits, for instance, another alternating
component outside the support of the element defining
the centralizer.

Indeed [FixedAction §8](../outer/FixedAction.md) gives
$D\le E(X)$ directly. Projection of a subnormal chain
as in §5 gives the alternating simple quotients at each
nontrivial output by the first test alone.

Its image on any nontrivial simple coordinate is a perfect
group contained in the terminal derived group of $C_S(\tau)$,
or $S$ in the paired case, in the notation of §5. The
odd group $D\cap J$ is subnormal in $C$ and in
$C_{E(X)}(t)$. Its projection to each such coordinate is
subnormal in the projected fixed group, which contains
the terminal derived group just specified. To check the
last inclusion use $C_L(t)$ or the diagonal. The projected
odd group lies in that terminal derived group by containment
of the whole image of $D$, and so is trivial by its subnormality
there and the trivial odd core. Here subnormality of $D$
follows by lifting a chain for $\bar D$ and using the
characteristic terminal derived subgroup at its lower end.
Consequently $D\cap J$ has all simple projections trivial
and lies in a 2-group. Thus $D\cong\bar D$ and $D$ is a
component of $C_{E(X)}(t)$.

For each orbit on which it acts nontrivially it must lie
in $C_L(t)$ or the diagonal, respectively. These groups are
normal in $C_{E(X)}(t)$ and if $D$ centralized the indicated
subgroup, its projected perfect image would centralize
itself and be trivial. Thus just one orbit occurs. On the
terminal derived group of the projected fixed group the
image is a component, by the same subnormal-chain argument.
The group $R_a$ has no component. Any component would
centralize the normal abelian 2-subgroup $B_a$, whose
centralizer in $R_a$ is $B_a$. Hence the projected image
is exactly the spare alternating group or the whole simple
group in the paired case, proving the assertion.

## 9. Partial matchings without the total-flip condition

Here we use one perfect **subnormal** subgroup $\bar D$ of
$\bar C$, projecting onto $R_n$ with the kernel condition
of §1. Require distinct $\bar C$-conjugates of $\bar D$ to
commute, with no restriction on their number. Take any
$n\ge40$, without a divisibility condition, and retain the
two tests of §1 for $A_n$. We impose no condition
(1). For a 2-element $v$ of $C$ over $\bar B\le\bar D$
write $I(v)$ for its set of occupied flip positions in
$B_n$. The following list covers all such $v$, with the
choice of case independent of $v$.

1. All $v$ lie in $P=O_2(X)$.
2. All $v$ lie in $E(X)$ and their images modulo its
   center are supported in a single component over
   $A_d$ with $d\ge2n$. There are $n$ disjoint pairs
   there, indexed by the flip positions, and $v$ acts as
   the product of the pairs indexed by $I(v)$.
3. All $v$ lie in $E(X)$ and their images modulo its
   center are supported in a common set $\mathcal P$ of
   $k$ components, $n\le k\le 8n$. There is a map
   $\mathcal P\to\{1,\ldots,n\}$ with constant fiber
   size $k/n$. The support of $v$ is the inverse image
   of $I(v)$.

Here $D$ is again the terminal derived preimage.
Every $v$ in question belongs to $D$ since the preimage
of $\bar D$ modulo $D$ has odd order. The argument of §2
applies, reading the subspace of constant vectors as zero
if $n$ is odd. For any member of $C_P(t)$ moving the label,
commuting with $\bar D$ twice would put the perfect
$\bar D$ in the image of $C_P(t)$, by commutation of
distinct labels. Thus $C_P(t)$ normalizes $D$ irrespective
of the number of labels. This proves case 1 when the image
of $D\cap P$ is $\bar B$, and $[D,P]=1$ otherwise.

In this latter situation, if $D$ moves a component the
proof of §3 uses only commutation of distinct labels,
so applies unchanged. It gives a single moved orbit
$\mathcal P$ with $Y=D\cap\prod_{L\in\mathcal P}L$
surjecting onto $\bar B$. In particular the preimage of
$\bar B$ in $D$ modulo $Y$ has odd order, since $Y$
is normal in $D$. Thus every $v$ already lies in $Y$.
The calculation of §4 down to $|Q_L|=2$ does not use
the all-ones vector. It gives a single coordinate at
each $L$. If that coordinate is zero, the projection
of $v$ lies in the odd group $O(Y_L)$ and is trivial.
The assignment of coordinates is equivariant for $D$
with its action through $A_n$ on the positions, by
construction of the dual lines $U_L$. This proves
case 3 including the constant fiber size.

Suppose finally that $D$ fixes every component. Equation
(5) of §5 and its proof apply with any number of commuting
conjugates. Thus $D\le E(X)$, and its nontrivial actions
are inner on alternating simple quotients.
On every $t$-orbit of components the image of $D$ on
one simple coordinate is perfect and subnormal in
the terminal derived group of the projected fixed
group. Indeed the proof of this assertion in §8 uses
only subnormality. It also shows that $D\cap J$ has
trivial projection there, using the trivial odd core
of the terminal derived group. Hence $D\cap J=1$,
since component centers are 2-groups.

Each nontrivial output in a single coordinate is a whole
$R_a$ or $A_b$ in the notation of §5, or the whole simple
group on a paired orbit. For clarity, a subnormal subgroup
projecting onto $A_a$ in $R_a$ projects onto all of
$R_a$ by descending a subnormal chain, since any normal
subgroup surjecting onto $A_a$ is the whole group.
The same descending argument in a direct product retains
any perfect factor onto which it projects, by taking
commutators with that factor. Only one factor can occur
in the given coordinate since $\bar D$ has just one
nonabelian simple composition factor.

Nor can two different $t$-orbits have nontrivial outputs.
For one such orbit take the fixed subgroup in its
component product, normal in $C_{E(X)}(t)$. Its projection
contains the indicated output. Descending the subnormal
chain from $C_{E(X)}(t)$ to $D$, the intersection of
each term with this fixed subgroup still projects onto
at least the output, by taking commutators with $D$
and using perfectness of the output. Thus $D$ has a
normal subgroup supported on this orbit with a nonsolvable
image. It must be the whole $D$, by the observation of §2
and $D\cap J=1$. This proves uniqueness.

The unique output cannot be simple, because that would
put the entire flip kernel of $D\to A_n$ in the center
of $E(X)$, whereas its quotient $B_n$ has nontrivial
$A_n$-action. Thus the output is $R_n$ on $n$ pairs.
As in §5, the central kernel over $R_n$ is killed on
this output since it is generated by commutators in
the flip preimage. The automorphism calculation of
[Frames §2](Frames.md) now gives exactly the coordinate
assertion of case 2. For odd $n$ the same proof is even
shorter, since complements of pair vectors are not even.
