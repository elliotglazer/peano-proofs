# Tightness for the product of components failing to lift

## 1. A maximum over involution centralizers

For an involution $t$ of a finite group $G$ let $H_t=C_G(t)$,
$O_t=O_{2'}(H_t)$ and $X_t=H_t/O_t$. Use odd-order
solvability and [FixedAction §8](../outer/FixedAction.md)
through Universal. Suppose some $X_t$ has a component,
and let $m$ be the maximum simple quotient order of such
components over all $t$.

Select any class of components of simple quotient order $m$
which is closed under isomorphism and passage to larger
quasisimple covers **among these components**. That is, if
$M$ occurs in the class and a component $L$ of any $X_u$
admits an epimorphism onto $M$, include $L$ too. Examples are
all components at the maximum, those with one chosen simple
quotient of order $m$, and those isomorphic to a given component
of maximum order among all with its simple quotient. This last
choice is available for the selected type in
[Universal](Universal.md).

At $t$ and for a component in this class, let $K$ be its
canonical lift, the terminal derived subgroup of its preimage.
Write $I_K=O_{2'}(K)$, and put
$$
              B(K)=[K,I_K].
$$
Call the lift active when $B(K)\ne1$. A lift is inactive
exactly when it is quasisimple, by the central extension
argument of [Components §2](../../B5/Components.md).
Define
$$
 \begin{split}
      \mathcal A_t&=\{K:K\text{ an active lift at }t
                                \text{ of a selected component}\},\\
      B_t&=\prod_{K\in\mathcal A_t} B(K),\qquad
      D_t=\prod_{K\in\mathcal A_t} K.
 \end{split}                                                \tag{1}
$$
Empty products are trivial. Here $B_t$ is an odd subgroup
and both products are normal in $H_t$.

**Theorem.** Choose $t$ maximizing $|B_t|$ and suppose this
maximum exceeds one. Write $B=B_t,\ D=D_t$. Then

1. Every involution $u\in C_G(B)$ has $B_u=B$. If $u$ and
   $t$ commute, $\mathcal A_u=\mathcal A_t$ as sets of
   actual subgroups of $G$.
2. Every involution $u\in C_G(D)$ has
   $\mathcal A_u=\mathcal A_t$. In particular **each**
   $K\in\mathcal A_t$ is a canonical lift at every such
   $u$, and $H_u$ permutes $\mathcal A_t$.
3. For $Y=B,D$ the centralizer $C_G(Y)$ is even,
   $N_G(C_G(Y))=N_G(Y)$, and
   $C_G(Y)\cap C_G(Y)^g$ has odd order for $g\notin N_G(Y)$.
   Also $N_G(D)$ stabilizes $\mathcal A_t$ and normalizes
   $B$. If $G$ is nonabelian simple both normalizers are
   proper.

This gives tightness for a single active component if
$|\mathcal A_t|=1$, and for the full product otherwise.
It applies **before** assuming centrality of a single
odd kernel. The maximum in this theorem is taken separately
from the last two entries of the maximum in Universal.

## 2. The intrinsic odd subgroup

Every element of $O_t$ and every other canonical lift at $t$
normalizes $K$, since it normalizes the image component and
preserves the definition of the lift. Distinct lifts have
commutator in their intersection and in $O_t$. Their
characteristic subgroups $B(K)$ thus normalize one another.
The claims about the products in (1) follow by transport.

We have the identities
$$
        [K,O_t]=B(K)=[K,B(K)],\qquad
        B_t=[D_t,O_{2'}(D_t)]=[D_t,O_t].                    \tag{2}
$$
In fact $I_K=K\cap O_t$. Modulo $B(K)$, the image of
$I_K$ is central in the image of $K$. Every member of
$O_t$ induces the identity modulo $I_K$ on $K$. It
therefore induces the identity on $K/B(K)$, since the
central displacement of an automorphism of a perfect
group is trivial. This gives the first equality.
Applying the same argument modulo $[K,B(K)]$ with
displacements of $K$ by $I_K$ gives the next one.
The product equalities follow since the image of $D_t$
modulo $O_t$ is a product of components and $D_t$
is normal in $H_t$. Equivalently the upper bound follows
from $[D_t,O_t]\le B_t$, and the lower bound uses
$B_t\le O_{2'}(D_t)$ and $[K,B(K)]=B(K)$.

In particular every active $K$ gives a nontrivial
perfect group of automorphisms of $B_t$. The following
observation is useful also for smaller odd groups.

**Action test.** Suppose $U\le O_t$ is normalized by a
canonical lift $K$ at $t$, with $[K,U]\ne1$.
Every element $g\in C_{H_t}(U)$ normalizes $K$ and
induces the identity on $K/I_K$. If $B(K)\le U$,
every such $g$ of 2-power order centralizes $K$.

Indeed $K$ and $K^g$ have the same action image on $U$.
If they were different their odd commutator would induce
the derived subgroup of that nontrivial perfect image,
impossible by odd-order solvability. Thus $K^g=K$.
Write $J$ for the action image. The map
$$
                         K/I_K\longrightarrow J/O_{2'}(J)
$$
is surjective with central kernel, since $J$ is nontrivial
perfect and $K/I_K$ is quasisimple. The action of $g$
on the right group is trivial, so the central displacement
argument gives trivial action on the left. As in (2),
$g$ also acts trivially on $K/B(K)$. If $B(K)\le U$,
then $g$ fixes every displacement $k^{-1}k^g$ for
$k\in K$. That displacement is of odd order. Iteration
through a power of two now forces it to be trivial
when $g$ has 2-power order.

## 3. Exact movement along edges

Let $u$ be an involution distinct from $t$ commuting with
$t$ and centralizing $B_t$. The action test gives
$[u,D_t]=1$. We first prove, without maximality of $|B_t|$,
$$
                             B_t\le B_u.                   \tag{3}
$$

Take $K\in\mathcal A_t$. By
[Universal §§1–2](Universal.md), applied with $u$
centralizing $K$, the image of $K$ in $X_u$ is isomorphic
to $K/I_K$. It is a single component or the diagonal
of two components interchanged by $t$. All supporting
components belong to the selected class, since each maps
onto $K/I_K$ by identity or the diagonal map. In
particular $I_K\le O_u$.

Let $P$ be the product of the canonical lifts of the
supporting components at $u$. Then $K\le P O_u$ by
the image assertion, and $K\le P$ by perfectness
and solubility of the quotient. The normality needed
here follows from normalization of each lift by the
other lifts and $O_u$. Thus
$$
                    B(K)=[K,I_K]\le[P,O_u]\le B_u
$$
by (2). This proves (3).

Now suppose $|B_t|$ is maximal. Equality holds in (3),
so $t$ centralizes $B_u$ and the action test at the
other end gives $[t,D_u]=1$. At least one supporting
lift in $P$ is active since $B(K)\ne1$. A pair
interchanged by $t$ is therefore impossible. In the
single case $P$ is the active canonical lift at $u$
and is centralized by $t$. By
[Universal §3, (6)](Universal.md) the exact common
perfect subgroup is both $C_K(u)^{(\infty)}=K$
and $C_P(t)^{(\infty)}=P$. Hence $K=P$. Interchanging
the two endpoints proves
$$
                        \mathcal A_t=\mathcal A_u.         \tag{4}
$$
There is no size comparison between the two full lifts
in this last step.

## 4. All involutions of the two centralizers

Take a Sylow 2-subgroup of $C_G(B)$ through $t$. Its
central involution, and then every involution of this
Sylow subgroup, satisfy $B_u=B$ and (4), by §3. By
conjugacy inside $C_G(B)$ the equality $B_u=B$ holds
for every involution there. For $C_G(D)$ start the
same way with a Sylow subgroup through $t$, since
$B\le D$. Conjugacy within $C_G(D)$ preserves the
whole set $\mathcal A_t$ pointwise, so now (4) holds
for every involution in that centralizer as well.

Let $Y=B$ or $D$. In either case $Y$ is recovered from
each involution $u$ in its centralizer by the corresponding
construction in (1). This construction commutes with
conjugation in $G$. Thus an involution centralizing both
$Y$ and $Y^g$ forces $Y=Y^g$, giving the intersection
claim and the equality of normalizers. The same argument
using (4) shows that $N_G(D)$ preserves the family
$\mathcal A_t$. It normalizes $B$ also by (2). In a
nonabelian simple ambient group $B$ is nontrivial
and odd, and $D$ is nontrivial and centralizes $t$,
so neither is normal in $G$.

For precision, $C_G(D)$ is normal in $N_G(D)$ but
need not a priori be normal in $C_G(B)$. What follows
from the theorem is
$$
                N_G(D)\cap C_G(B)\text{ contains }
                C_{C_G(B)}(u)\quad(u\in C_G(D),\ |u|=2).
$$
Indeed $H_u$ preserves $\mathcal A_t$. In particular
the two centralizers have the same Sylow 2-subgroup
order. In a Sylow subgroup of $C_G(B)$ containing $t$,
every involution belongs to $C_G(D)$ as above. A central
involution $z$ in this Sylow subgroup belongs to $C_G(D)$,
so the whole Sylow subgroup centralizes $D$ by the
action test at $z$. We have not assumed that arbitrary
odd elements centralizing $B$ centralize $D$.

## 5. Scope

Only the maximal simple quotient order and the transfer
in Universal §§1–3 are needed. In particular no noncentral
involution test is needed for this conclusion. The argument
permits a single selected isomorphism type of maximal
cover order, or all covers of that simple type at once.
Selection can be made entirely on the supplied table
by subgroup and homomorphism tests on its sections,
with at most $|G|$ terms in any strict subgroup chain.
The noncentral odd part is measured by its actual order
in $G$, and (3) is a subgroup inclusion before any
maximization.

The theorem does not by itself rule out $B\ne1$.
In particular tightness of a product does not assert
that one chosen member has tight centralizer, and a
tight normalizer of an odd subgroup need not be strongly
embedded merely because it contains centralizers of the
involutions centralizing that odd subgroup.
