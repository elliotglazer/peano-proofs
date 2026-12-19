# Sylow structure in the Suzuki line case

## 1. The centralizer on a line

Continue [FixedLines](FixedLines.md) with $f=q^2+1$,
$q=2^n$, $n\ge3$ odd. Put
$$
        F=\mathbf F_q,\qquad m=(n+1)/2,\quad
        \theta=2^m,\quad \phi=2^{m-1}.
$$
Thus $\theta^2$ acts as squaring and $\theta\phi$ acts as
the identity. On a line $L$ the group $K=K_L$ is Suzuki.
Use the point $i$ on it and abbreviate $A=A_i$, $C=C_G(A)$.
The point stabilizer in $K$ is $Q\rtimes T$ as in
[II.2](../../Embedding/02-models.tex). The center and
the set of elements of square one in $Q$ are $A$.
On $X=Q/A$ and $A$, both additive copies of $F$, the torus
$T$ acts by $\lambda$ and $\lambda^{1+\theta}$ for
$\lambda\in F^\times$. The square map $X\to A$ is
$x\mapsto x^{1+\theta}$, a bijection since $\theta^2=2$
modulo $q-1$.

An automorphism of $K$ fixing $A$ pointwise is induced by $Q$.
Indeed the automorphism acts on the attachments, which are
the nontrivial centers of the Sylow subgroups together with
identity. Correct by $Q$ to fix a second point, so the
automorphism preserves $T$. It fixes $T$ pointwise by the
faithful action on $A$, and fixes $Q/A$ pointwise by squaring.
Its displacement on $Q$ is now a $T$-equivariant additive map
$X\to A$, zero since the two scalar characters are not binary
conjugates. Fixing $Q$ and the second point fixes every point,
so the automorphism is trivial by the faithful action.

For $y\in Y$ fixing $i$ with $L=\Delta_y$ this gives
$$
           C_C(y)=Q\times C_{C_G(K)}(y).                     \tag{1}
$$
In fact $C_C(y)$ preserves the line, hence normalizes $K$,
and $Q$ belongs to $C_C(y)$. The second factor is a 2-group
by FixedLines §3. Every 2-subgroup of the pointwise stabilizer
of $L$ centralizes $K$, since it centralizes every attachment
there.

## 2. The pencils through a point

For lines $L$ through $i$ choose one for which the 2-part $r$
of the order of its pointwise stabilizer is largest. Let $R$
be a Sylow subgroup there at two. Put $B=\Omega_1(Z(R))$
and take $y\in B^\#$. Its fixed line is $L$ by the common
size. By (1)
$$
           P_0=C_C(y)=Q\times R,\qquad |P_0|=q^2r.           \tag{2}
$$
The order in (2) bounds $|C_C(u)|$ from above for every
$u\in C\cap Y$. For $a\in A^\#$ the group $R$ acts on
$L_a=\Delta_{ya}$ and on $K_{L_a}$, centralizing $A$.
The action on $L_a$ is faithful since no involution can
fix two lines pointwise. By §1 this embeds $R$ in the Suzuki
root group of $K_{L_a}$ at $i$. Consequently the involutions
of $R$ all belong to $B$, and $R^2\le B$.

Put $E=A\times B$. Its members act on each of the $q$ lines
$L_a$, now including $a=1$, by elements of $A$, since the
involutions of the root group at $i$ are precisely $A^\#$.
These translation labels $\tau_a:E\to A$ restrict to the
identity on $A$. The kernels intersect pairwise trivially,
so their nonidentity members partition $E-A$. Each kernel
centralizes its line group. In particular
$C_G(E)=P_0$ by (2) and $B\le Z(R)$.

Apply the normalizer argument of
[Separated §3](Separated.md) to $M=N_G(E)$. We spell out
why it continues to apply though $A$ is no longer transitive
on a punctured line. The translations by $A$ are faithful,
so $\tau_a+\tau_b$ is injective on $E/A$ for $a\ne b$.
A 2-element of $M$ centralizes $A$, fixes a nonzero coset
of $E/A$ and hence acts by a translation on the lines,
labelled by that coset. It preserves some pair of lines
as a set, so preserves their sum of translation labels,
forcing it to act trivially on $E/A$. In the image on $E$
the 2-elements therefore form a normal elementary Sylow
subgroup of shears. Its action on $yA$ is faithful, since
fixing that coset pointwise fixes every line and hence all
translation labels. Its order is $q$. Indeed the point
stabilizer in each $K_{L_a}$ normalizes $E=A\times\ker\tau_a$,
fixes $ya$, and is transitive on the other members of $yA$.
Together these give transitivity on $yA$. Thus $M$ has a
normal Sylow 2-subgroup $P$ of order $q^3r$, and
$$
           P/P_0\xrightarrow{\ \sim\ }A,\qquad
                         sP_0\longmapsto [y,s].               \tag{3}
$$
Every $s\in P-P_0$ moves every member of $E-A$, by the same
coset argument.

In fact $P$ is Sylow in $G$. Take a Sylow subgroup through
$P$, which centralizes $A$ by strong closure. A nontrivial
stabilizer there of a second point $j$ gives a line through
$i,j$ by any of its involutions. The stabilizer preserves
the line by uniqueness, induces an action by root elements
at $i$ by §1, and fixes $j$, so fixes the line pointwise.
Its order is at most $r$. Every orbit off $i$ thus has size
divisible by the Sylow order divided by $r$. But
$$
                   |\Omega|-1=q^3(q^2-q+1).
$$
This proves the assertion.

The subgroup $Q\times B$ of $P_0$ consists of the elements
with square in $A$. Hence it and its centralizer $A\times R$
in $P_0$ are normal in $P$. The squares of the latter generate
$R^2\le B$, which must be trivial by the last assertion after
(3). Thus $B=R$ is elementary, $r\le q$, and
$$
            E=Z(P_0)=A\times R,\qquad P_0=Q\times R.         \tag{4}
$$

## 3. The torus and the sections of $P$

The torus $T$ of §1 centralizes $R$, normalizes $E$ and
normalizes $P$ since $P$ is normal in $M$. In addition to
$A,X$, we have the $T$-modules
$$
              D=P/P_0\simeq A,\qquad E/A\simeq R,
$$
with the first identification from (3) and the second
module trivial. Here $X=P_0/E$. It is central in $P/E$,
since the 2-group $P$ has a nonzero fixed space there and
that space is $T$-invariant with $X$ irreducible.

The alternating commutator map $\bigwedge^2D\to X$ is zero
unless $n=3$. For a nonzero map there must be a match between
a binary digit and the residue modulo $2^n-1$ of
$$
                   (1+2^m)(2^j+2^k),\qquad j\ne k\bmod n.
$$
Here and in the sequel the weight comparison follows by
diagonalizing the odd cyclic group over $F$, with Frobenius
conjugates as in [I.3](../../OddOrder/03-characters.tex).
If the four positions are different the sum is not a single
digit. Otherwise take $k=j+m\bmod n$, interchanging the two
if needed. Carrying gives positions $j,j+1,j+m+1$ since
$2m=n+1$. They are distinct for $n\ge5$. This proves the test.

If the commutator map vanishes, the square map $D\to X$ is
linear and is zero by the two different weights. Hence $P/E$
is elementary. For $s\in P-P_0$, $x\in P_0$ we have
$[x,s]\in E$ and $s^2\in E$, so $[x,s^2]=1$ implies $s$
fixes $[x,s]$. Thus $[P_0,P]\le A$ by (3)–(4).
The commutator map $\bigwedge^2D\to E/A$ is now defined
and zero, since no two binary conjugates of the faithful
scalar on $D$ are inverse. The resulting linear square
map $D\to E/A$ is also zero. We have proved
$$
                  V=P/A\quad\text{is elementary abelian}      \tag{5}
$$
unless $q=8$ and the commutator $\bigwedge^2D\to X$
is nonzero. We handle this exception next.

## 4. The exceptional commutator

Let $q=8$ and suppose the commutator is nonzero. It is then
onto $X$, so is an isomorphism of binary three-spaces.
The square $D\to X$ is nonzero by its polarization, and
is bijective by the transitive $T$-actions. For $s\in P-P_0$
its fourth power therefore determines $sP_0$ uniquely and
is nonidentity in $A$. All involutions of $P$ lie in $E$.

Every odd-order member of $N_C(P)$ fixes $E$ setwise,
$P_0=C_P(E)$ setwise, $X$ pointwise by squares, $D$ pointwise
by fourth powers, and $E/A$ pointwise by commutators with a
single $s\in P-P_0$ using (3). Thus it fixes $E$ pointwise
and is trivial by (2). Hence $N_C(P)=P$.

For every nontrivial $U\le P$, the group of automorphisms
induced on $U$ by $N_C(U)$ is a 2-group. Suppose otherwise
and choose a counterexample of largest order, conjugated so
$N_P(U)$ is Sylow in $N_C(U)$. Then $J=C_P(U)$ is Sylow
in $C_C(U)$. If $J\not\le U$, the factorization
$N_C(U)=C_C(U)N_{N_C(U)}(J)$ reduces to the larger subgroup
$UJ$ by maximality, impossible. Hence $J\le U$.
If $U\le P_0$, we have $E\le U$ and $E$ is characteristic
in $U$ as its set of elements of square one. Thus $N_C(U)$
normalizes $E$, hence $P$ and gives no counterexample. If
$U\not\le P_0$, each odd-order member of $N_C(U)$ preserves
$U\cap P_0$ by fourth powers and $U\cap E$ by squares.
It fixes $U/(U\cap P_0)$ and $(U\cap P_0)/(U\cap E)$ by
these powers and fixes $(U\cap E)/(U\cap A)$ by the
commutator with any element of $U-P_0$. Here changing the
latter element by a member of $P_0$ does not change that
commutator. Since $U\cap A$ is fixed pointwise, the action
is trivial by the 2-group property of automorphisms trivial
on every section of such a chain. Directly, on each successive
coset these automorphisms, once trivial on its subgroup, act
by translations of 2-power order. This is a contradiction.

It follows that $C$ has a normal odd complement $W$.
For clarity, the proof of the normalizer test in
[II.7](../../Embedding/07-root.tex) uses exactly
$N_C(U)=C_C(U)N_P(U)$ for representatives with Sylow
normalizer, which we just proved. It gives fusion control
by descending on the subgroup order, then a proper normal
subgroup of 2-power index by transfer. The assertion on
induced automorphisms passes to that subgroup, so the same
induction gives the complement.

We claim $W=1$. Every member of $E-A$ has trivial centralizer
in $W$ by (1), and therefore inverts $W$, which if nontrivial
is abelian by the fixed-point-free involution argument of I.2.
This would give $r=2$, since a product of two inverting
involutions cannot invert $W$. Furthermore
$$
                  |W|\le(q^2-q+1)^2=57^2.                    \tag{6}
$$
To prove this, the $q$ lines $L_a$ lie in different $W$-orbits.
Indeed if $(ya)^w$ and $yb$ define the same line, they belong
to its pointwise stabilizer, of 2-part at most two. They are
conjugate there by Sylow conjugacy. That conjugacy can be
taken inside $C$, since both are involutions in the subgroup
of the pointwise stabilizer centralizing $A$. In $C/W=P$
this only gives $P$-conjugacy, so one must additionally check
the image of that subgroup. Its 2-part is at most two,
so its image is cyclic of order at most two, giving equality
of the images and $a=b$.

An odd-order member of $C$ preserving a line through $i$
acts trivially there and centralizes the corresponding
Suzuki group by §1. Thus the stabilizers in $W$ of distinct
lines through $i$ have trivial intersection by FixedLines §3.
The $q$ stabilizers at $L_a$ have equal order $u$, by the
transitive action of $P$ on those lines and normality of
$W$ in $C$. Hence $u^2\le |W|$. There are at least
$q|W|/u$ lines through $i$, and at most
$(|\Omega|-1)/q^2=q(q^2-q+1)$, giving (6).

On the other hand the commutator $X\times D\to E/A=R$
is nonzero. It is defined because $[P_0,P]\le E$ and
$[E,P]\le A$. If it vanished, then for $x\in P_0$,
$[x,P]\le A\le Z(P)$, so $[x,P']=1$. As $P'$ maps
onto $X$ in $P_0/E$, this would make $Q$ abelian.
The pairing is therefore perfect by $T$-irreducibility
of the two three-spaces and $r=2$.

Take a prime $\ell\mid |W|$ and the nonzero space of
elements killed by $\ell$ in $W$. The action of $P$ on
this space kills $A$ and $y$ acts as minus identity.
Restrict to $P_0/A=X\times R$. Every occurring binary-sign
weight has the nontrivial sign on $R$, so its orbit under
$D$ consists of eight distinct weights by the perfect
pairing. The dimension is at least eight, giving
$|W|\ge3^8>57^2$, a contradiction. This finishes the
exceptional commutator case with
$$
                    C=P,\qquad \Omega_1(P)=E.                 \tag{7}
$$

The case (5) and the common final counting argument are in
[SuzukiForms](SuzukiForms.md).
