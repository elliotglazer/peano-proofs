# Transport of a coordinate fixed modulo its odd kernel

In the setting of [DefectNormalizer §§1–3](DefectNormalizer.md)
assume the maximal odd obstruction is nontrivial and its
centralizer has a four. Use $D_i$ for the conjugates of the
product $D$ and write
$$
 \mathcal A_i=\{\text{its active canonical lifts}\},\qquad
 C_i=C_G(D_i),\qquad N_i=N_G(D_i).
$$
These are the data in [StrongCross §7](../lifting/StrongCross.md).
At every involution $u\in C_i$ the list $\mathcal A_i$ is
the actual list of active selected lifts there. Also $N_i$
permutes that list, $C_G(u)\le N_i$ and $C_i\cap C_j$ has
odd order for $i\ne j$. No restriction on the types, cover
sizes, or ranks of the coordinates is needed.

Suppose $i\ne j$ and
$$
         U\le C_i\cap N_j,\qquad U\simeq C_2^2.
$$
Take $A\in\mathcal A_j$ normalized by $U$, with $U$ acting
trivially on $A/O(A)$. We show there is a **unique**
$L\in\mathcal A_i$ such that
$$
  A\le L,\qquad L=A\,O(L),\qquad
  A=C_L(t)^{(\infty)}
     \quad\text{for every involution }t\in C_j\cap N_i.      \tag{1}
$$
In particular $U$ centralizes $A$ in the group. If $C_j\cap N_i$
has a four, then $A=L$. In particular this holds when $C_j\le N_i$.
The correspondence is injective on all coordinates satisfying
the premise for this $U$.

## 1. The whole lift lies in the other product

Choose a Sylow $2$-subgroup $T$ of $C_j$ invariant under $U$,
possible by parity. Choose an involution $t$ in $Z(T)$ fixed
by $U$, again by parity. We have $t\in N_i$ by transport at
any $u\in U^\#$, and $t\notin U$ by odd intersection. Put
$$
       P_u=C_A(u)^{(\infty)},\qquad P_0=C_A(U)^{(\infty)} .
$$
The perfect subgroup $P_0$ belongs to all three $P_u$ and
maps onto $A/O(A)$, by fixed lifting on odd fibers. By
[FourGeneration §1](FourGeneration.md),
$$
                          A=\langle P_u:u\in U^\#\rangle .  \tag{2}
$$

Apply [Universal §§1–2](../lifting/Universal.md) from $t$ to
$u$. The image of $P_u$ in $X_u=C_G(u)/O(C_G(u))$ is either a
component or the diagonal on a pair interchanged by $t$.
In either case all supporting components are selected, since
they admit an epimorphism to $A/O(A)$. The corresponding
canonical lifts are either all active or all inactive, by
$t$-conjugacy in the pair case. Their product contains $P_u$,
since adjoining the local odd core adds only a soluble quotient,
and $P_u$ is perfect.

An inactive lift at $u$ centralizes $D_i$. Indeed it and each
active lift normalize one another, so the commutator lies in
the intersection and in the local odd core. This intersection
with the odd core is central in the inactive lift, hence the
commutator is trivial by perfectness. In particular the two
support possibilities, active and inactive, cannot occur for
two different members of $U^\#$, since $P_0$ would lie in
$Z(D_i)$.

If all the supports were inactive, each supporting product
would be a central product of quasisimple groups whose
intersection with the local odd core is central. The latter
follows also by taking its image on the simple coordinates,
where every normal odd subgroup vanishes. Now $P_u\cap O(A)$
is precisely the kernel of $P_u\to X_u$ by Universal (3),(5).
It would thus be central in $P_u$. As $P_0$ maps onto
$A/O(A)$, we would have $P_u=P_0$ by perfectness. Then (2)
would give $A=P_0$ with $O(A)$ central, contrary to activity.
Hence all supports are active and (2) gives $A\le D_i$.

## 2. A pair would force too small a Sylow subgroup

Let $b$ be any involution of $C_j\cap N_i$. Choose an
involution $a\in C_i$ fixed by $b$ by parity. The two are
distinct. We now know $a$ centralizes $A$. Apply Universal
from $b$ to $a$ with $C_A(a)^{(\infty)}=A$. Its support is
intrinsic, independently of $a,b$. Indeed $D_i\cap O(C_G(a))$
is precisely $O(D_i)$, since $D_i$ is normal in $C_G(a)$
and the image of $D_i$ is a product of components. The
support is the list of nontrivial simple-coordinate projections
of $A$ in $D_i/O(D_i)$.

If there are two coordinates in this support, every such $b$
interchanges them. The whole $C_j\cap N_i$ preserves the pair
since it centralizes $A$. The kernel of its action on the pair
must be odd, so
$$
                           |C_j\cap N_i|_2=2.               \tag{3}
$$
But $T$ has a four. In the nontrivial $T/\langle t\rangle$
choose a nonidentity coset $x\langle t\rangle$ fixed by $U$.
Some $u\in U^\#$ fixes $x$ itself, by the action on this
two-element coset. Then $x,t\in C_T(u)\le C_j\cap N_i$ and
$x\notin\langle t\rangle$, contradicting (3). This step
does not require a four in $C_T(u)$.

The support is consequently a singleton. Calling its lift $L$,
[Universal (6)](../lifting/Universal.md) gives exactly (1).
Uniqueness follows from the intrinsic projection, and
injectivity follows from (1) by taking the **same** $t$ for
all the coordinates at $j$. This proves all assertions
except the equality under the reverse four.

## 3. The reverse four

Any $V\simeq C_2^2$ in $C_j\cap N_i$ preserves $L$ by its
intrinsic definition and centralizes $A$ pointwise. By (1)
it acts trivially on $L/O(L)$. Applying FourGeneration once
more gives
$$
                 L=\langle C_L(v)^{(\infty)}:v\in V^\#\rangle=A.
$$
More generally, even without such a $V$, (1) gives
$$
      [A,O(A)]\le[L,O(L)],\qquad
      |[A,O(A)]|=|[L,O(L)]|\ \Longrightarrow\ A=L .
$$
Indeed $O(A)=A\cap O(L)$ by (1) and the trivial odd core
of $A/O(A)$, or by the exact kernel assertion at $a$ above.
The image of $A$ in $L/[L,O(L)]$ covers modulo the center
and therefore equals this perfect quotient.

If $U$ acts trivially on the whole $D_j/O(D_j)$, applying
§1 to every coordinate gives $D_j\le D_i$ and hence equality,
which is impossible. Thus a four in the indicated intersection
always has a nontrivial action on at least one coordinate or
permutes coordinates. The argument uses only bounded searches
in the original group, its quotients and the three fixed groups,
with derived series and strict subgroup chains of length at
most the group order.
