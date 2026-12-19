# Selecting a connected family before lifting

## 1. The selection

Use [Defect §1](Defect.md) with a finite nonabelian simple
group $G$. Thus $H_t=C_G(t)$ at an involution, $U_t=O(H_t)$
is its odd core and $X_t=H_t/U_t$. Let $m>1$ be the maximum
simple quotient order of a component of any $X_t$. Fix an
isomorphism invariant selection of such components closed
under passage to larger covers as in Defect. A useful choice
is **all** covers occurring above one simple group of order
$m$. We use that particular choice in
[ConnectedBlocks](ConnectedBlocks.md).

In $H_t$ take the graph on the active selected canonical
lifts, joining two when they do not commute. Thus a vertex
$A$ is a perfect lift with $M_A=A/O(A)$ a selected
quasisimple group and $[A,O(A)]\ne1$. Take the product $D$
of the vertices in any one connected component of the graph.
We call these products the connected products at $t$.
They commute pairwise, including on their odd kernels.
Each is perfect and subnormal in $H_t$ since each lift is
normal in the normal product of all the selected lifts.
Further,
$$
         O(D)=D\cap U_t,\qquad D/O(D)=\prod_{A\text{ in }D} M_A,
                                                               \tag{1}
$$
with the product on the right taken in $X_t$. Indeed the
kernel is odd and the image has only a 2-group center
and no odd core. Its factors recover the actual vertices
of $D$ intrinsically by taking the terminal derived groups
of their preimages. In particular the meaning of two equal
connected products is independent of $t$.

Assume a selected active lift exists, and choose a connected
product by maximizing
$$
                    (|D|,d(t,D)),\qquad
    d(t,D)=\max\{r_2(F):t\in F\le C_G(D),\
                              F\text{ elementary abelian at two}\}.
                                                               \tag{2}
$$
Write $s=r_2(D)$. The first comparison here allows competing
products with different numbers of vertices and different
orders of the central covers. A connected product need not
have its center disjoint from another such product.

**Theorem.** If $s\ge2$, then $D$ itself is a connected
product at **every** involution of $C_G(D)$. In particular
two distinct conjugates of $D$ centralized by a common
involution commute elementwise.

## 2. Passage across a commuting pair

For now use only maximality of $|D|$. Suppose an involution
$b\ne t$ centralizes $D$ and commutes with $t$. Each vertex
$A$ of $D$ is a selected canonical lift at $\langle t,b\rangle$
by intersection of subnormal chains, or directly by
[Universal §§1–2](Universal.md) with $C_A(b)^{(\infty)}=A$.
The latter proof uses only maximality of the simple quotient
order to give the support in $X_b$. It is a singleton or
a pair interchanged by $t$. Each supporting component maps
onto $M_A$, and is therefore selected. We have
$$
                A\le\prod_{L\in\operatorname{supp}_b(A)}K_L,   \tag{3}
$$
where $K_L$ denotes its canonical lift at $b$. This is the
product assertion of [LocalTransfer §4](../outer/LocalTransfer.md).
All these lifts are active. Indeed the support is a single
$t$-orbit. If all were inactive they would be commuting
quasisimple groups, and their product would meet $U_b$
centrally. Since $O(A)\le U_b$ this would contradict
activity. Here and below distinct canonical lifts, one of
which is inactive, commute by [Defect §2](Defect.md) or by
central displacement in the inactive lift.

For each $A$ the connected products at $b$ meeting its
support form a single $t$-orbit of size one or two. If two
vertices $A,A'$ of $D$ are joined then their orbits agree,
since otherwise (3) would give $[A,A']=1$. Connectedness
gives just one orbit for the whole $D$.

If that orbit consists of one product $Y$, then $D\le Y$
by (3). Thus $D=Y$ by order. In the other case
$$
                       D\le Y Y^t,\qquad [Y,Y^t]=1 .           \tag{4}
$$
Modulo $Z=Y\cap Y^t$ the product is direct and $t$
interchanges the factors. The fixed group is diagonal there,
covered by $\Delta=\{y y^t:y\in Y\}$. Hence $D\le\Delta Z$,
and $D\le\Delta$ by perfectness since $Z$ is central.
Now $|D|\le|\Delta|\le|Y|\le |D|$. Consequently
$$
                 D=\Delta,\qquad
                 Y\xrightarrow{\sim}D,\quad y\mapsto y y^t,
                 \qquad |Y\cap Y^t|\ \text{odd}.             \tag{5}
$$
For the last assertion an even central intersection would
give an involution fixed by $t$ by parity, in the kernel.
The order comparison at (4) has not assumed that the
constituents of $Y$ and of $D$ have matching cover orders.

The unordered pair in (5) is intrinsic in $H_b$ given $D$.
It consists of the connected products meeting the simple
coordinate support of $D$ in $X_b$. Thus $N_{H_b}(D)$
preserves the pair, and every element of $C_{H_b}(D)$
preserving both individually centralizes both. For the
latter, projecting the diagonal modulo $Z$ first gives
trivial action on $Y/Z$ and $Y^t/Z$ and then central
displacement gives exact centralization.

## 3. The rank comparison

We spell out why [Universal §4](Universal.md) now applies
with $D$ in place of a single lift. An involution of
$C=C_G(D)$ is good if $D$ is a connected product there.
Choose a maximizing elementary group $F$ in (2), of rank
$d$. If $b\in F^\#$ is bad, (5) holds. The kernel $F_0$
on the pair has rank $d-1$, contains $b$, and centralizes
both products. It meets $Y^t$ trivially since $t$ centralizes
$F$ and $Y\cap Y^t$ is odd. Thus $C_G(Y)$ contains an
elementary group of rank $d-1+s>d$ through $b$ by adjoining
a rank $s$ elementary subgroup of $Y^t$. This contradicts
(2) by (5). All involutions of $F$ are therefore good.

For $d\le s$ the same contradiction holds at every bad $b$
commuting with a good involution. Indeed $b$ centralizes
the two products and belongs to neither, by odd intersection
and interchange by the good involution. This gives rank
$1+s>d$ at $b$. A central involution of a Sylow subgroup
of $C$ through $t$ is therefore good, then all involutions
in that Sylow subgroup are good, and conjugacy gives the
claim.

For $d>s$, every involution of $C$ commuting with a four
of good involutions is good. Otherwise all three would
interchange the same intrinsic pair, impossible. Take a
Sylow subgroup $P$ of $C$ at two containing $F$. Since
$d\ge3$ there is a normal four $V$ in $P$, by the elementary
argument used in Universal §4. Put $T=C_P(V)$. The
intersection $T\cap F$ contains a good four because
$[P:T]\le2$, so all involutions of $V$ and then of $T$
are good.

If $b\in P-T$ is an involution, it fixes exactly one
involution $z$ of $V$. We have $T>V$, for otherwise
$T\cap F=V$ would force $F\le T$. A nonidentity coset
of $V$ in $T$ fixed by $b$ exists by parity. The displacement
of a representative lies in $C_V(b)=\langle z\rangle$,
so it can be removed by a member of $V$. Thus $C_T(b)$
has order at least four. A second involution there would
give a good four through $z$, proving $b$ good. Otherwise
$z$ is a square there. A bad $b$ would force $z$ to
interchange the intrinsic pair of (5), although $C_T(b)$
preserves it. A square cannot do this. This proves the
theorem by Sylow conjugacy in $C$.

## 4. Consequences

The relation of equality or commutation on the conjugates
of $D$ is an equivalence relation. Indeed if two conjugates
commute with a third, then both are connected products at
any involution of that third, hence equal or commuting.
Call the equivalence classes blocks. Every involution
centralizing one factor of a block determines that block
uniquely by the theorem, so its centralizer in $G$ stabilizes
the block. Every element of $G$ normalizing one factor
stabilizes its block as well.

If the block size is one we have the situation of
[StrongCross §1](StrongCross.md). In fact the centralizers
of distinct conjugates of $D$ have odd intersection,
$H_t\le N_G(D)$ whenever $t$ centralizes $D$, and $D$
is then a connected product in $H_t$. In particular its
subnormality there needs no further assumption. With a
four in $C_G(D)$, StrongCross gives a four in $C_G(D)$
normalizing another conjugate.

All the components, edges and supports are computed on
subgroup masks in the original table and its sections.
The lengths of the lists of distinct vertices in a local
product are bounded by $|G|$ by projection on their distinct
simple factors. Equality of products is equality of
subgroup masks. A conjugacy class of any product has at
most $|G|$ members. These bounds suffice for the choices,
component searches and inductions in the argument.
