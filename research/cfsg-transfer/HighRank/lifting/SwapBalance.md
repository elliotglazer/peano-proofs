# The odd kernel for the first paired case

## 1. Result and the swapping lines

Assume the conclusion of [SwapFusion](SwapFusion.md).
Write $X_i=H_i/O_i$ for $H_i=C_G(i)$ and
$O_i=O_{2'}(H_i)$ at an involution $i$. All involutions
are conjugate. The two factors of
$D_i=A_iB_i$ in $X_i$ are copies of $\mathrm{SL}_2(q)$
with common central involution $iO_i$, where
$$
                  q-\epsilon=4d,\qquad
                  d\ \text{odd},\qquad \epsilon=\pm1 .
$$
The centralizer of $D_i$ in $X_i$ is $\langle iO_i\rangle$.
Distinct commuting involutions form a stable pair
when each belongs to the other's product modulo odd order,
and a swapping pair otherwise.

We prove that every $O_i$ is **cyclic of order dividing
$d$** and both factors lift to actual components of
$H_i$. The exact order is then given by
[20-tori §3](../quaternion/20-tori.md).

For a swapping pair $i,j$ we have
$$
                      C_{O_i}(j)=C_{O_j}(i).              \tag{1}
$$
Indeed in $X_i$ the centralizer of $jO_i$ has normal
simple subgroup the diagonal in $D_i$, by taking the
derived subgroup of the fixed group on the product.
Its odd core centralizes this simple group. Every odd
element of the odd core preserves both factors, and
its action on each simple coordinate must be trivial
by the full projection of the diagonal. It centralizes
the two perfect factors, so is trivial. Thus the common
centralizer $H_i\cap H_j$ has odd core precisely
$C_{O_i}(j)$ by odd lifting. Interchange $i,j$ to get
(1).

## 2. Exactly one sign on the image at a stable pair

Fix a symplectic four-space $U$ of involutions from
SwapFusion §1, with its form $b$ defined by the
interchange sign. Write it multiplicatively. Take
$i,c\in U^\#$ distinct with $b(i,c)=0$. Choose
$x,t\in U$ with
$$
 b(i,x)=b(c,t)=1,\qquad b(i,t)=b(c,x)=b(x,t)=0 .
$$
For instance the linear conditions with $i,c$ have
solutions by nondegeneracy, and multiplication of
one solution by $i$ or $c$ can correct the last
pairing. Thus $xt$ swaps at both $i$ and $c$.

Let $P=C_{O_i}(c)$ and let $\Gamma$ be its image
in $X_c$. Then $\Gamma$ is normal in the centralizer
of $iO_c$ by odd lifting. We have
$$
                C_\Gamma(xt)=1 .                         \tag{2}
$$
Indeed a fixed element lifts to a fixed element of $P$.
By (1) this belongs to $O_{xt}$ and then, by its
commutation with $c$, to $O_c$. An involution acting
on an odd group with trivial fixed group acts by
inversion. The map $g\mapsto g^{-1}g^{xt}$ is
injective, hence onto, and every image is inverted.
In particular $\Gamma$ is abelian.

Identify the two simple coordinates at $c$ by $t$.
The element $i$ gives the same inner involution on
both coordinates, since $t$ commutes with $i$.
The element $x\in D_c$ induces on each side a different
commuting inner involution. Indeed $i,x,ix$ all belong
to $D_c$ and none is the central involution at $c$.
Their projections on each simple side are nontrivial
because the kernel in the product is the other special
linear group, with its unique involution.

The inner part $\Gamma\cap D_c$ projects into the two
cyclic preserving tori for $i$. These tori are inverted
by $x$ and interchanged by $t$. The paired projection
is injective on this odd group, its kernel in $D_c$
having order two. By (2) and inversion by $xt$,
this image lies on the **diagonal** of the two
projective tori. In particular it has no nontrivial
element on only one side.

There is no remaining field projection. Otherwise
commute the given member of $\Gamma$ with a generator
of the preserving special linear torus on just the
affected side. This torus centralizes $iO_c$. The
commutator belongs both to $\Gamma$ by normality and
to that one factor, so is trivial by the preceding
paragraph. But a nontrivial field power of exponent
$0<e<f$ at $q=p_0^f$ centralizing this generator
would require $q-\epsilon\mid p_0^e\pm1$ by its
eigenvalues, impossible since $q/3+1<q-1$. The
interchange and determinant quotients have order at
most two. The remaining paired action kernel has
order two as well. This proves $\Gamma\le D_c$.

Consequently $\Gamma$ is cyclic of order dividing $d$,
and the action of $u\in U$ on it is
$$
                            (-1)^{b(i,u)} .              \tag{3}
$$
Indeed $i,c$ act trivially, $t$ interchanges identical
coordinates, and $x$ inverts. Formula (3) holds for
each stable pair of $U$ in the indicated order.

## 3. A common quotient of the entire odd core

Fix $i\in U^\#$ and put $V=i^\perp\le U$, of order
eight. For every $c\in V-\langle i\rangle$ let
$$
 P_c=C_{O_i}(c),\quad K_c=O_i\cap O_c,\qquad J=C_{O_i}(V).
$$
Then $K_c$ is normal in $P_c$ with cyclic quotient
of order dividing $d$. By (3) the action of $V$ on
that quotient is trivial.

We claim $J\cap K_c$ is independent of $c$. For
$c,e\in V-\langle i\rangle$ with $b(c,e)=1$ an
element of $J$ in $O_c$ lies in $O_e$ by (1), and
conversely. The graph with these edges is connected.
Its image modulo $\langle i\rangle$ is the triangle
of nonidentity elements of the symplectic plane
$V/\langle i\rangle$, and every two different
fibers are joined by all four possible edges.

Write $K$ for the common intersection. In particular
$K_c=K_{ic}$ since $P_c=P_{ic}$ and their quotients
are fixed by $V$. In detail, every coset of either
kernel in $P_c$ has a representative in $J$ by odd
lifting. On identifying each quotient with $J/K$
the two maps agree, by applying the same argument
to the joint homomorphism.

Apply [FixedCharacters](FixedCharacters.md) to the
four $V/\langle i\rangle$ acting on $O_i$. Its three
fixed groups are the $P_c$ just used. We obtain
$L_i(U)\triangleleft O_i$ with cyclic quotient of
order dividing $d$ and
$$
      C_{L_i(U)}(c)=O_i\cap O_c,\qquad
      L_i(U)=(O_i\cap O_c)[O_i,c]\quad
                     (c\in V-\langle i\rangle).          \tag{4}
$$
The formula on the right shows the kernel is
$U$-invariant. Every coset has a representative in
$J$ by odd lifting, so (3) determines the $U$-action
on the entire quotient $O_i/L_i(U)$. It has sign
$(-1)^{b(i,u)}$ for $u\in U$. In particular $L_i(U)$
contains $C_{O_i}(x)$ for every $x\in U$ swapping at
$i$. Hence by (1) and (4)
$$
               C_{L_i(U)}(j)=O_i\cap O_j
                          =C_{L_j(U)}(i)
                    \quad(i\ne j\text{ in }U^\#).         \tag{5}
$$

## 4. Normality in the point centralizer

We show
$$
                           L_i(U)\triangleleft H_i.        \tag{6}
$$
For $q=5$ we have $d=1$, so $L_i(U)=O_i$. For $q>5$
let $M=N_{H_i}(L_i(U))$. It contains $O_i$ and by
(4) it contains $C_{H_i}(c)$ for every
$c\in V-\langle i\rangle$. In $X_i$ take the image
of $M$ and its subgroup preserving both factors.
On either simple coordinate the latter group contains
the full projective linear centralizer of the
involution induced by each such $c$.

Indeed both linear determinant signs are available
simultaneously on the two coordinates by SwapFusion
§4. For an element preserving or interchanging the
eigenlines of the indicated involution, choose on
the other side the same determinant and interchange
signs, possible since a full projective torus has
both determinant signs. The two signs on the
order-four roots then cancel on their product
$cO_i$. Lift through the odd kernel to $C_{H_i}(c)$.
The group induced by $V/\langle i\rangle$ on each
simple side is a four by the kernel argument of §2.
Thus on each side we have at least two distinct
full projective tori of order $q-\epsilon>2$, and
an interchange for each. By the full torus lemma
[IV, Chapter 9, f09:torus](../../FinalRank/09-core.tex)
these generate the full projective linear group.
The interchange excludes the stabilizer of a torus
eigenline, and the normalizer of one torus contains
no second cyclic group of that same order.

The intersection of the image of $M$ with one special
linear factor contains that factor's preserving torus
for $c$, since it centralizes the product of the two
roots. Its projective image is therefore nontrivial
and normal under the full projective linear group.
Simplicity and perfectness give the whole special
linear factor. This holds on both sides. Moreover
$C_{H_i}(c)$ covers $X_i/D_i$, since the noncentral
involutions of $D_i$ are a single $D_i$-class and
one can adjust the resulting conjugation through
$O_i$. This proves (6).

All stable neighbors of $i$ are conjugate in $H_i$.
By (4) and (6) the common kernel is therefore given
by the right side of (4) for **every** stable neighbor.
It has no dependence on $U$, and is transported by
conjugation. We write it as $L_i$.

## 5. Completion and the actual factors

For each two-dimensional subspace $F$ of $U$ put
$W_F=\langle L_h:h\in F^\#\rangle$. All these groups
are equal. Indeed for $i\in U-F$ the odd group $L_i$
is generated by its three centralizers under $F$,
each contained by (5) in the corresponding $L_h$.
Thus $W_F$ contains every value on $U$. The common
group $W$ is odd by [OddSpan](../../B4/OddSpan.md)
applied to any eight in $U$ containing $F$, using
(5), invariance and Part I.

By transport $N_G(W)$ contains $C_G(F)$ for every
line $F$ of $U$. For each $i\in U^\#$ these groups
supply $O_i$ by four generation. We verify that
$H_i\le N_G(W)$, including $q=5$. A swapping partner
$x\in U$ supplies through $C_{H_i}(x)$ the diagonal
simple group on the two factors at $i$, projecting
onto each simple coordinate. A stable partner
$c\in U$ supplies the preserving special linear
torus on each side alone. Its projection is
nontrivial even at five. Thus the normal intersection
argument of §4 gives both factors in the image,
and $C_{H_i}(c)$ again covers the outer quotient.
This proves the inclusion.

The exchanges from the two ends of a stable line
in $U$ give conjugacy of its endpoints inside
$N_G(W)$. Since $H_i$ is transitive on stable
neighbors of $i$, the orbit contains every stable
neighbor of $i$, and by conjugation every stable
neighbor of each orbit member. The stable graph
is connected by SwapFusion §5. Thus $N_G(W)$
contains all involutions and equals $G$. By
simplicity $W=1$. We have $L_i=1$ and
$$
                      O_i\ \text{cyclic},\qquad |O_i|\mid d .
$$

The canonical lifts of the two factors are perfect.
They centralize $O_i$ since its automorphism group
is abelian, so are actual quasisimple components.
By [Quaternion §2](../../B5/Quaternion.md) the odd
central kernels vanish since $q\ne9$. The lifted
components commute by the component lemma and have
common unique involution $i$. Thus the actual-factor
calculation [20-tori §§2–4](../quaternion/20-tori.md)
applies. In particular $|O_i|=d$, and (5) now says
that the odd cores intersect trivially at commuting
distinct involutions.

## 6. Bounds and dependencies

All actions here occur on the specified factors,
their tori and the original finite subgroups.
OddSpan is used only on an elementary eight, after
checking balance of the actual kernels. The extension
of the three quotient maps uses FixedCharacters,
including its soluble-group induction. The small case
$q=5$ needs the diagonal in §5 and uses no full-torus
claim at five. No hypothesis on the action of the
components on the odd kernels is used before the last
paragraph of §5.
