# Excluding the binary alternating-shear case

## D1. Setup and conclusion

Assume the hypotheses of [Affine, A7](Affine.md), with the B7 bound
on odd ranks of 2-locals. We prove this case impossible. In fact a
section isomorphic to the alternating group on 16 letters would be
forced in $H_t=C_G(t)$, which is incompatible with its 3-rank bound.
No assumption that ranks pass to quotient groups is used.

By A8–A10 we have the elementary group $W=E_t\triangleleft H_t$
containing $B_t$, with $C_W(A)=X_t=\langle t\rangle$. Continue to use
$V=A/X_t$ of binary dimension $d=4$ or 5, and realize $V$ by a
complement in $A$. Thus $L=\mathrm{GL}(V)$ fixes $t$ and is realized
on this complement. Work with conjugation on the left, denoting the
induced linear operations on $W$ by $\rho$. In particular the
translation $T_a$ on $W$ uses a lift of $a\in V$, independently of
the lift since $t$ centralizes $W$. We use (5) and (6) of A7–A8.

## D2. The translation module

Choose a binary functional $\lambda$ on $W$ equal to one at $t$ and
zero on all $h(t,\phi)$ of A7. These form a complement to $X_t$ in
$B_t$. Embed $W$ into the functions on $V$ by
$$
                         w\longmapsto (x\mapsto\lambda(T_x w)).
$$
Indeed the kernel is translation invariant and misses the unique
nonzero common fixed vector $t$. The images of $t$ and $h(t,\phi)$
are the constant one and the function $\phi$, by conjugation in $P$.
Thus $B_t$ is precisely the affine functions in this embedding.

View all functions as the binary group algebra $R$ on the additive
group $V$ with its point indicators $[v]$ as basis elements. Product
is convolution, so $[v]$ acting on functions is translation by $v$.
Write $I$ for the augmentation ideal, the functions with even sum.
For a basis $e_1,\ldots,e_d$ of $V$ put $z_i=1+[e_i]$. The square-free
monomials $z_S=\prod_{i\in S} z_i$ form a basis by triangular expansion,
and $z_i^2=0$. Thus $I^s$ is spanned by monomials of degree at least $s$
and its annihilator is $I^{d-s+1}$, by multiplying against complementary
monomials. In function notation $I^s$ is exactly the polynomials of
degree at most $d-s$ on the binary coordinates. Indeed $z_S$ is the
indicator of the coordinate span of $S$, with polynomial
$\prod_{i\notin S}(1+x_i)$. Here and below polynomial coordinates
are reduced using $x_i^2=x_i$.

The embedded $W$ is an ideal since it is translation invariant.
Every linear map $F:W\to R$ commuting with translations is convolution
by some $c\in R$. Extend the linear functional $w\mapsto F(w)(0)$
to $R$ and write it as evaluation against the coefficient vector $c$.
The other entries then follow by translation. If $F$ fixes the constant
one, $c$ has augmentation one and is a unit, since $c^2=1$.

Write $P_h$ for the ordinary permutation action on functions by
substitution of $h^{-1}$, for any permutation $h$ of $V$. For $h\in L$,
$P_h^{-1}\rho(h)$ commutes with translations and fixes one. Thus
$P_h W=W$ by the unit description. On $I^s/I^{s+1}$ this ordinary
linear group action is the exterior power $\bigwedge^s V$, by
multiplication of the degree-one classes $1+[v]$. These powers are
irreducible by A6. At the least monomial degree $s$ occurring in $W$,
we have $W+I^{s+1}=I^s$. Multiply by $I$ and iterate to get $W=I^s$
since $I^{d+1}=0$. Put $l_0=d-s$. We have $l_0\ge2$, since $F_t$
strictly contains $B_t$ by A8.

## D3. Normalizing the linear group

Write $\rho(h)=c_h P_h$ on $W$, where $c_h$ is a convolution unit
understood modulo $I^{l_0+1}$. Then
$c_{hk}=c_h h(c_k)$, where $h$ permutes the group algebra basis.
We have $c_h=1\bmod I^2$ since the actions agree on all affine
functions. For $r=1+u\alpha$ an elementary transvection of $V$,
extend $\alpha$ by zero on $t$. This $r$ lies in $C_{B_u}(t)$.
By (5) of A7 its action fixes the whole translation fixed space
$W^u$ pointwise. The ordinary permutation $r$ does too since it
preserves each pair $\{x,x+u\}$. Consequently
$$
                          c_r-1\in(1+[u])R+I^{l_0+1}.                \tag{1}
$$
Indeed use $u$ as one basis vector. The fixed functions in $I^s$
are the monomials there containing its factor and their sums. Any
coefficient of degree at most $l_0$ missing the factor would be detected
by multiplying by its complement and reading the top coefficient.

We show that the coordinates on $W$ may be changed by a convolution
unit $1\bmod I^2$ to give $\rho(h)=P_h$ for all $h\in L$.
Suppose inductively $c_h=1\bmod I^j$, with $2\le j\le l_0$.
The degree-$j$ parts $b_h$ form an additive cocycle in
$\bigwedge^j V$. For $r_{ab}=1+e_a e_b^*$ with $a\ne b$, every
term of $b_{ab}:=b_{r_{ab}}$ contains index $a$ by (1).
This restricted cocycle is a coboundary, as follows.

If $j=d$ the module is trivial and each transvection is a commutator
using a third index, so all values are zero. Suppose $2\le j<d$.
Let $D_{ab}=r_{ab}-1$ on the exterior power. Its only terms replace
$b$ by $a$ when $b$ is present and $a$ absent. We use
$$
 \begin{split}
  D_{ch}b_{ab}&=D_{ab}b_{ch}
       &&\text{for four distinct indices},\\
  b_{ab}+r_{ab}b_{bc}
       &= b_{ac}+r_{ac} b_{bc}+r_{ac}r_{bc} b_{ab}
       &&\text{for three distinct indices}.
 \end{split}                                                          \tag{2}
$$
These are the cocycle identities for commuting elementary operations
and for $r_{ab}r_{bc}=r_{ac}r_{bc}r_{ab}$.

No term of $b_{ab}$ contains $b$. For $j\ge3$ any such term also
contains an index $h$ distinct from $a,b$ and misses some $c$.
Its coefficient is read on the left in the first identity at the
monomial replacing $h$ by $c$. The right side has no $b$. For $j=2$
write $b_{ab}=e_a\wedge v_{ab}$ with $(v_{ab})_a=0$. In the second
identity of (2) take the coefficient on $\{a,b\}$. This gives
$$
                       (v_{ac})_b+(v_{bc})_c+(v_{ab})_c=0 .
$$
In addition the coefficient on $\{a,h\}$ for $h$ distinct from
$a,b,c$ gives $(v_{bc})_h=(v_{ac})_h$. Thus for a fixed source
$c$ and coordinate $h\ne c$ that value is independent of the
target outside $c,h$. By the first identity of (2) these values for
$(c,h)$ and $(h,c)$ agree, taking two further distinct targets.
The preceding three-term equation therefore gives $(v_{bc})_c=0$
as required.

Now for any $j$-set $U$, $b\in U$, $a\notin U$, read the coefficient
of $b_{ab}$ on $U-\{b\}+\{a\}$. It depends only on $U$. For a
change of target take $c\in U$ and $a,b\notin U$ in the second
identity of (2) and compare the coefficient on $U-\{c\}+\{a\}$.
Only $D_{ab} b_{bc}$ and $b_{ac}$ remain after cancellation,
giving independence of the target. For a change of source take
$b,c\in U$, $a\notin U$ and the same coefficient. The terms
$b_{bc}$ cancel, the replacement $D_{ab} b_{bc}$ has no $b$, and
$D_{ac} b_{bc}=0$ since $b_{bc}$ misses $c$. Thus the equality
is between $b_{ac}$ and $D_{bc} b_{ab}$ at that monomial, giving
independence of the source. These comparisons are needed only when
two choices exist.

Use these common coefficients on the respective $U$ to define
$z\in\bigwedge^j V$. Then $b_{ab}=D_{ab}z$ for every elementary
transvection, hence $b_h=h(z)+z$ throughout $L$ by elementary
generation and the cocycle equation. Changing coordinates by
$1+\tilde z$ for a degree-$j$ lift removes this degree from every
$c_h-1$. This change preserves translations and affine functions,
and (1) still holds because it is a pointwise fixed-space assertion.
Induction gives the claimed normalization.

## D4. Quadratic permutations occur in the image

Take independent forms $\xi,\eta$ on $V$, extended by zero at $t$.
Write $p=\xi\eta$, with polar form $f$, and
$C=\ker\xi\cap\ker\eta$ in $V$. Take $0\ne u\in C$. In (6) of
[Affine](Affine.md) at $u$, choose $g\in F_u$ corresponding to
the polynomial $p$ on $A/X_u$. Then $g\in C_{R_u}(t)\le H_t$.
Consider the permutation
$$
                            F(x)=x+p(x)u .
$$
It is an involution. Its conjugation on translations is exactly that
of $g$ in the action on $W$, using the normalization of D3.
Indeed at $a\in V$ the conjugate is the affine transformation
$x\mapsto x+a+(p(a)+f(a,x))u$ on both sides. It follows that
$P_F^{-1}\rho(g)$ is convolution by a unit $c$, and $P_F$ preserves
$W$, as in D2. This forces $l_0\ge d-1$. Otherwise take coordinates
in which $\xi,\eta$ are two coordinate forms and $u$ another basis
vector. A monomial of degree $l_0$ using the $u$ coordinate and neither
of the two controls would acquire a term of degree $l_0+1$.
Consequently $W=R$ or $I$.

By (5) of A7, $\rho(g)$ fixes $W^u$ pointwise, as does $P_F$.
As in (1), write
$$
                           c=1+(1+[u])a
$$
modulo the annihilator of $W$. Here $a$ is a group algebra element
on $V/\langle u\rangle$, well defined modulo degree $l_0$ and above
in its augmentation filtration. Multiplication by $1+[u]$ in this
notation means lifting to the sum on each two-element coset.

If $h\in L$ fixes $u$ and preserves $f$, then $p\circ h^{-1}+p$ is
a linear form $\gamma$ annihilating $u$. Equation (6) at $u$ gives
$$
                    hgh^{-1}=g\, h(u,\gamma)\,u^\epsilon
                          \qquad(\epsilon=0\text{ or }1)
$$
since the kernel at $u$ is $X_u$. In this calculation $h$ acts as
the prescribed linear change on the translation coordinates, so the
polynomial transforms by substitution. This also follows by comparing
the commutator of $g$ with each translation in (6). On the permutation
side $h F h^{-1}= F h(u,\gamma)$. The shear $h(u,\gamma)$ leaves
$c$ invariant because it preserves the pairs modulo $u$. Comparing
the two operator identities gives $h(c)=c[u]^\epsilon$ modulo the
annihilator. But in degree one the class of $c-1$ is a multiple of
$u$, fixed by $h$. Hence $\epsilon=0$.

Therefore $a$ is invariant under the full group preserving the
induced alternating form on $V/\langle u\rangle$. All its members
lift to the stabilizer just used by choosing a complement to $u$.
When $l_0=d-1$ this is initially invariance modulo the top degree,
which consists of the sum of all point indicators. The discrepancy
of a permutation of $a$ with $a$ has coefficient zero at the origin,
so even then the invariance is exact. The three orbits are zero, the
nonzero radical and the remaining vectors. Indeed we have the full
linear group on the radical, the determinant-one group on a complementary
plane and all shears from that plane into the radical. Here $d\ge4$.
Thus for suitable binary coefficients
$$
 c=1+\epsilon_0(1+[u])
       +\epsilon_1\sum_{v\in C}[v]+\epsilon_2\sum_{v\in V}[v].
$$
Replace $g$ by $gu$ if necessary to remove the first correction.
The other two sums are unchanged under this multiplication.
Both commute as operators with $P_F$ and with the analogous permutation
for any other direction in $C$. For the first sum use that the
permutations preserve each $C$-coset and for the second use invariance
of the full sum.

Take $v\in C$ independent of $u$ and a linear change preserving
$\xi,\eta$ and carrying $u$ to $u+v$. Conjugating $\rho(g)$ by this
change leaves its correction $c$ unchanged. Multiplying the two group
elements cancels $c$ since the unit squares to one. This realizes
exactly the permutation $x\mapsto x+p(x)v$ on $W$. Varying the
coordinates gives all quadratic substitutions adding the product
of two different coordinates to a third.

## D5. The resulting section violates the local rank bound

For $d=4$ the substitution just found interchanges the two pairs
in an affine plane and fixes everything else. For $d=5$ first
commute the substitutions adding $x_jx_k$ to $x_i$ and $x_l x_m$
to $x_j$, with five distinct indices. Direct substitution gives
addition of $x_k x_l x_m$ to $x_i$, again two interchanges on a plane.
Conjugation by affine operations gives these permutations on any affine
plane. Choose two planes through zero intersecting only at zero.
The commutator of the two permutations is a single three-cycle,
since all exchanges except the two through zero have disjoint supports
from the other permutation. The affine group is transitive on ordered
triples of distinct binary points, by independence of the two differences.
The resulting three-cycles generate the alternating group by decomposing
even products of transpositions. Its action on $W$ is faithful since
affine functions already separate points. In particular $H_t$ has a
section isomorphic to the alternating group on 16 letters.

Here is a direct lifting check, using the small-rank argument from
[T21, Commutator §1](../T21/Commutator.md). Suppose a group of 3-rank
at most three has such a section. Replace the preimage by a minimal
subgroup mapping onto that alternating group. Every Sylow subgroup of
its kernel is normal, since its normalizer maps onto the same quotient
by Sylow conjugacy in the kernel. Factor out the normal part of order
prime to three in the kernel, retaining the bound by Sylow lifting.
Write $K$ for the resulting group and $N$ for its normal 3-group kernel.

An element of order 11 in $K$ centralizes $N$. Otherwise take a
minimal invariant $J\le N$ on which it acts nontrivially. Then $J$
is generated by its commutators with this element, for otherwise
those commutators would be fixed and iterating the action 11 times
gives the identity on $J$. The Frattini subgroup is fixed pointwise,
so the commutators centralize it. Consequently $J$ has class at most
two, and exponent three. Indeed its cubes are central and fixed, and
the cube map is multiplicative since the commutators have cube one.
For the latter, commuting an element with a central cube gives the
cube of its commutator. Thus all the generating differences have
cube one. If $J$ is abelian it has dimension at most three. Otherwise
let $s=\dim Z(J)$ and take a maximal isotropic space of dimension
$i$ for its commutator on $J/Z(J)$. Its preimage has rank $s+i\le3$,
and its perpendicular equals itself, giving
$\dim J/Z(J)\le(s+1)i\le4$. A nontrivial action must occur on this
quotient since the center is fixed and the element has order 11.
This is impossible because no $3^j-1$ for $1\le j\le4$ is divisible
by 11, by the linear group order formula.

The normal subgroup $C_K(N)$ therefore maps onto the alternating
group. Indeed it has in the image an 11-cycle by Cauchy's theorem.
Commuting that cycle with a three-cycle on one moved and two fixed
letters gives a three-cycle by direct multiplication, and conjugacy
gives all three-cycles. Its kernel is central. In this central
extension take lifts of five disjoint three-cycles. Each can be
inverted modulo the kernel by an even permutation also inverting
one other cycle. For any pair choose that other cycle outside the
pair, so the commutator of the lifted pair is equal to its inverse.
It belongs to a central 3-group and is therefore trivial. Each cube
of a lift belongs to the kernel, and the inversion comparison makes
it a cube in that kernel. Indeed its square is such a cube and
squaring is invertible on the kernel. Adjust the lifts centrally
to order three. This gives an elementary subgroup of rank five,
contradicting the bound.

This proves the exclusion in D1. All new computations are in groups
and quotients of order at most $|G|$, with binary modules on at most
32 points. The only alternating group required for the lifting step
has degree 16. All coefficient, monomial, complement and conjugation
choices use bounded finite lists. In particular this application of
the odd local rank hypothesis is uniform over $I\Sigma_1$.
