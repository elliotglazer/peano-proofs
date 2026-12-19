# The two-factor case with an arbitrary abelian odd core

## 1. The result

In the setting of [Lines §1](Lines.md), suppose that $O_i$
is abelian. There is no requirement that either component
lift. Then $O_i=1$.

We use right conjugation for groups and linear actions on
elementary abelian sections. For an odd prime $p$ take
$P_i=O_p(O_i)$, transported at all points. In $X_i$ both
special linear factors act on $P_i$, since $O_i$ is abelian,
and their common central involution acts trivially. Thus
their actions factor through the two projective groups,
which commute in this action.

Take an ordered inner pair $i,j$, write $E=\langle i,j\rangle$
and $D=C_G(E)$. Put $R_i=C_{P_i}(j)$ and similarly at the
other two points of $E$. Then $R_i$ is a normal $p$-subgroup
of $D$. Its image in $X_j$ has no field projection by
[InnerSocle §2](InnerSocle.md), whose proof here only uses
normality of the $p$-subgroup. The determinant projection
is trivial by oddness. Thus its paired projective image
$T_{ij}$ lies in the product of the two cyclic preserving
tori. In fact an odd element of the inner product centralizing
$i$ can only act by preserving the eigenlines in both
coordinates. This projection on the odd group has kernel
$R_i\cap P_j=R_i\cap R_j$. All the $T_{ij}$ on ordered
inner pairs are transported copies by the single inner
orbit. Each has generator rank at most two.

## 2. The commutator at the line

If $T_{ij}$ is noncyclic then projection to either cyclic
coordinate has nontrivial kernel. Thus a nontrivial element
supported on the other side occurs, and both preserving
tori have odd part greater than one. In particular $q,r>5$.
These are pure elements also in $X_j$. An odd element of
the inner product trivial on one projective factor belongs
to the other special linear factor, since the central
involution is common. By [Lines §4](Lines.md),
$$
                  \langle P_h:h\in E^\#\rangle=G .
$$
But $[R_i,R_j]\le P_i\cap P_j$ by normality in $D$, and
its paired image at the third point $k=ij$ is trivial
since both groups project into the same pair of preserving
tori there. The commutator subgroup is a $p$-group and the
remaining projective kernel in $X_k$ has order two.
Consequently $[R_i,R_j]\le P_k$ as well. Each $P_h$ is
abelian, so this commutator centralizes $G$ and is trivial.

If $T_{ij}$ is cyclic, for each $t\in R_i$ the commutator
map $a\mapsto[a,t]$ on $R_j$ is a homomorphism since $R_j$
is abelian and normal in $D$. It kills $R_j\cap R_i$ by
abelianness of $R_i$. The quotient is cyclic, so the
image is cyclic. We conclude **in both cases** that for
$V=P_j/pP_j$ in additive notation,
$$
             \dim_{\mathbb F_p}[C_V(i),t]\le 1
                          \qquad(t\in R_i),              \tag{1}
$$
using fixed representative lifting through the odd kernel.

## 3. Isolating a single action

Suppose $t\in R_i$ projects nontrivially at $j$ to a side
of size $s$. Necessarily $s\ge5$ because the inner torus
at three has no odd part. Use this side first and write
the paired actions at $j$ as
$$
                      i=(a,b),\qquad t=(c,d).
$$
Here $a,b$ are inner involutions in their respective
projective groups, $c$ is a nontrivial $p$-element of
$L=\mathrm{PSL}_2(s)$ centralizing $a$, and $d$ is a
$p$-element on the other side centralizing $b$. The four
operators commute with each other.

Take the $L$-invariant space $U=C_V(b)$. On it $i$ acts
as $a$. The successive kernels of $(d-1)^l$ give an
exhaustive filtration of $U$ by $L$-invariant subspaces.
On each quotient the action of $t$ is that of $c$. On
the positive space of $a$ the rank of $c-1$ is at most
one there, by (1) and lifting positive vectors by the
projector $(1+a)/2$. Thus [SimpleAxis §3](SimpleAxis.md)
implies that $L$ acts trivially on every quotient, hence
on $U$ itself by perfectness. All involutions in the
other projective group are conjugate there, also the
three doubles at size three. Conjugation by that commuting
group therefore makes $L$ trivial on each of the three
fixed spaces of a four on the other side. They span $V$
by four generation. Hence $L$ acts trivially on $V$ and
on $P_j$, by the Frattini kernel lemma of Part I and
perfectness.

In particular any side receiving a nontrivial coordinate
of $T_{ij}$ acts trivially on the entire primary subgroup
at its point. This conclusion is transported to every point.

## 4. Balance

If both sides receive nontrivial coordinates, each inner
neighbor acts trivially on $P_i$ at every point $i$.
For an all-inner eight $A$ through $E$ and $v\in A\setminus E$
the projective involution from $v$ at $j$ is distinct
from the one from $i$ on each side. It therefore interchanges
the eigenlines of the latter and inverts the preserving
torus there. But $v$ centralizes $P_i$, hence also the
image of $R_i=P_i$. An odd torus element fixed by inversion
is trivial, a contradiction.

If just one side receives nontrivial coordinates then a
pure projection occurs. By Lines §4, for any all-inner
eight $A$ through $E$,
$$
               A\le W_E=\langle P_h:h\in E^\#\rangle .
$$
In this use of the proposition there is no restriction
on the size of the other side. Now $R_i$ centralizes
$P_i$ by abelianness and each of the other two $P_h$ by
§3. Thus $R_i$ centralizes $A$, and the same inverter
argument is a contradiction.

We have proved $T_{ij}=1$ for every $p$. Multiplying the
primary groups gives $C_{O_i}(j)\le O_j$ on every inner
line. [Lines §§5–6](Lines.md) now yields $O_i=1$.

The proof works separately for prime-power subgroups of
the odd core, with all p-parts included, and does not
replace them by elementary abelian subgroups in the
generation argument. The restriction to abelian odd
cores enters in the actions in §1 and the cyclic-image
and centrality arguments in §§2 and 4.
