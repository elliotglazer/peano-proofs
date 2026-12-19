# Simultaneous transport of the radical labels and the exact integral word quotient

## Claim, scope and texts

For every internal $k\ge0$, the weight and length choices of
[Z](../Z.tex) 181–191, and any top width $q\ge3$, check the passage
from the regular two-letter cover to the conjugated permutations on
the **whole** radical fiber. Check the two rational frames, reduction
at enough extra digits, and the arithmetic row on every grade.
The theory at the comparison step is the auxiliary two-sorted theory
of Z 87–106. The arguments below use finite integer and algebraic
tables there. This note does not reprove conservation, the construction
of the general comparison, the analytic disk and sampling estimates,
or the final transcendence claim.

The following digests are SHA-256 on the reading copies. S and O
are linked project proofs at the pinned public tree
6edd00c8bd8b5f804e899241593ad09293353378.

| Text | SHA-256 |
|---|---|
| [Z](../Z.tex) | C811C1391708B5C1D1A11843F54CBA673D106D79132D442B0D5B63CCBB35F407 |
| [Outer article](../odd-zeta.tex) | 45B2298F26FDDC4C9448A939A5DDFB749D1E37C91563754919E33A6B2A4F7213 |
| [Application register](../Z-record.md), Z03–05, Z08–10, ZF03 | 7871D520F6FA70038FC99C83709C46BB079A85E01F8F646DD2C754B7362E72F9 |
| [Working arguments](../Z-notes.md), II and V | A329424ABBFB9044985CAEEB02952211DEBAC95D71FB74DA6D183F015421CF39 |
| [Earlier proposal](../FEASIBILITY.md) | 82D2134F0FF303E4FAB799BBF1FFDB6128A40DF8563E6921FB7DF602AF2A3EB3 |
| [S, Schanuel with restricted induction](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/schanuel-isigma1.tex) | ACD258CEBCF4A4400BDA0E33648B5D07ADE1E758849C26128E5218DA2A998BE9 |
| [O, odd zeta in PA](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/oddzeta.tex) | 92AEA5F052D06EF755D2476C663355F444A9ED86308D078D4B9264FEE2138A2F |
| [Optional replacement proof](markings.tex) | 0A4C3FEA20ED9A0B69096346A50308A510FF3BAA0D174C48A729D9CAF3C21D5F |

## 1. Why the characteristic-two calculation suffices

At Z 305–338 the cover is over the characteristic-zero line missing
$0,1$. Its second right side is invertible by the geometric sum and
the first is invertible by construction. Monic powers give rank
$N^2$, $N=2^q$. Differentiating the two equations successively gives
units, since $N,r,t$ are units. In particular the separability and
marking assertions here occur before any reduction of coefficients.
The roots at $-1$ use $2N$th roots of unity, and the rays selecting
the principal roots can use $4N$th roots. Each $1-\xi_j$ has strictly
positive real part. The negative-axis stem and a sufficiently small
circle around zero keep $1-r$ in the right half-plane. On the upper
stem to one the argument of $z$ decreases by $\pi$ and the sheet $j$
tends to $\zeta_N^j$. At $j=0$ the expansion of $1-r$ starts with
$-(z-1)/N$. This gives one **positive** turn. The other sheets give
zero turns. For example, for radius $\epsilon<1/2$ the terms after
the linear one have absolute sum at most $2\epsilon^2$, so one can
also require $\epsilon<1/(4N)$ and
$2\epsilon<\min_{j\ne0}|1-\zeta_N^j|$. These are simultaneous finite
algebraic tests. The base change $z\mapsto-z$ preserves orientation
and takes the decreasing argument stem to the lower half-plane stem
in Z 1247–1253.

Use $P=B\rtimes C_N$, $B=(\mathbb Z/N)^N$, with the indicated cyclic
shift and coordinate additions. All generators follow from the shift
and the addition at zero. In the **group algebra** $\mathbb F_2[P]$,
let $I_B$ denote the augmentation ideal of $\mathbb F_2[B]$ and put
$J_B=\sum_{a=0}^{N-1}I_B x^a$. This is a two-sided ideal.
Conjugation by $x$ permutes the commuting generators $y_j-1$ of
$I_B$, so $J_B^l=\sum_a I_B^l x^a$. Repeated squaring gives
$(y_j-1)^N=0$. The pigeonhole bound kills $J_B^{N(N-1)+1}$.
The quotient by $J_B$ has as basis the $N$ shift cosets, with their
cyclic multiplication, so its augmentation ideal has power $N$ zero.
Thus the full augmentation ideal has power
$D=N(N(N-1)+1)$ zero. This proves the exponent in Z 357–368,
without assuming that an element of the semidirect product has
order dividing $N$.

For $M=\max(m,D)$ the two differences define the substitution
from the length-$M$ word ring modulo $N$ to this group algebra after
reduction modulo two. Indeed the defining positive words of length
$M+1$ die. For an inverse letter the finite geometric series maps to
the inverse of the corresponding group element. Hence the word
group $H$ maps onto $P$ as a group, including the full increments
modulo $N$. Reducing the coefficient ring to two has preserved all
group labels as independent basis vectors. Reducing the increments
to two instead would lose the result.

## 2. Pointing, passage to all conjugates, and linearization

S Proposition 20.2, 15182–15286, takes internally finite permutations
and algebraic punctures. Its map assertion covers an analytic map
commuting with transport. S 15289–15335 supplies the regular cover
and the pointed comparison. Here the ordinary base is algebraic and
the size bound is $|H|\le2^{q(2^{M+1}-2)}$, obtained from the
coefficient list of the positive ideal. At this step neither $M$ nor
the number of labels must lie in the outer cut. Construction of the
permutation group, its component and a shortest path uses finite
tables, with fewer than $|H|$ edges needed from the identity to any
vertex.

To see exactly what these assertions compare, identify the chosen
point of the regular fiber with $1$ and use **left** translation for
loop transport, so $\gamma\delta$ traverses $\delta$ first. The deck
maps are right translations. For $\pi:H\to P$ and each label $b$
the map $h\mapsto\pi(h)b$ commutes with the two transports. This
specifies a map of covers, by lifting paths and using the kernel
containment. The same holds for every projection to a shorter
length and smaller width. The algebraicity assertion in S applies to
the entire finite list.

For clarity, the conjugated cover is connected since a disconnection
would give an algebraic component idempotent by S 15282–15286.
Transporting its coefficients back would disconnect the original.
The conjugated regular deck group commutes with monodromy, which is
transitive, hence the latter fills its opposite regular group. Its
kernel contains the universal word kernel. Indeed one may identify
the opposite regular group with $H$ by inversion, and every map
from the two-generator free group to the positive units comes from
substitution in the truncation. Equality of indices gives equality of
kernels. This supplies the unique pointed isomorphism back to the
original cover. The same proof works at each short level.

S Lemma 3.1, 819–837, gives the common normal fields and conjugate
tables for finite families. Include all pointing, fiber, deck and
map data, then all the pointed isomorphisms of conjugates and take
the second normal closure as in S 15310–15317. Each conjugate of the
original pointed table was already in the first list. The composite
of the pointed isomorphism for $\sigma$ with the $\sigma$-conjugate
of that for $\sigma'$ agrees with the one for $\sigma\sigma'$ by
uniqueness. Likewise both maps to any short level agree since their
values agree on the base point. This proves simultaneous coherence,
even after further field extension.

Let $a_\sigma$ be conjugation followed by this pointed identification
on the regular fiber. It fixes $1$ and normalizes the right regular
group. Hence $a_\sigma(hk)=a_\sigma(h)a_\sigma(k)$, by conjugating
right translation by $k$ and evaluating at $1$. Applied to each
conjugated map with starting label $\sigma b$, uniqueness from the
base point now gives
$$
             \pi(a_\sigma h)(\sigma b)=\sigma(\pi(h)b)
             \quad\text{for every }b.
$$
The loop found by the one shortest path to $a_\sigma h$ realizes
all the required transports. It realizes the short word transports
as well. In S's left deck convention take the opposite multiplication
of the deck coordinates as there specified.

Finally for any short length $m$ and width $j$, the group ring of
the corresponding short word group modulo $2^j$ and augmentation
power $m+1$ is isomorphic to the truncated word algebra. Evaluation
gives one map and substitution of the generator differences the
other. The composites fix the letters and the generating group
elements respectively, including inverses. Thus the regular action
on loop transports descends by linearity to precisely the word
module in Z 417–423. Pointed automorphisms preserve augmentation
and its powers. No algebraicity of the comparison periods is used.

## 3. Signs, actions and the rational period

Compare Z 195–303, 426–488 with O 218–349, 360–441 and 485–535.
S 15992–16012 gives ordinary word transport with the triangular
inverse bound at the chosen base. In the matrices of Z, the upper
entry of a product on loops is
$B_{12}(\delta)+e^{t_\delta s}B_{12}(\gamma)$. Integer moments
can also be read directly on differences. The only possibly
nonzero words for $b_n$ are $(y-1)(x-1)^r$, with value
$$
 \sum_{a=0}^r(-1)^{r-a}\binom ra(2a-1)^n .
$$
This is a finite difference of a polynomial of degree $n$, zero
for $r>n$. In particular $b_n(y-1)=(-1)^n$ and the top value is
$2^n n!$. The winding rows only see the pure words in $x-1$.
There is no division by a factorial in the finite ring.

Put $p_j=-2j-1$. The shift of the earlier path in the increment
formula contributes $p_{j-t_\delta}=p_j+2t_\delta$ modulo $N$.
Thus the binomial rule for $\sum_j p_j^n B_\gamma(j)$ agrees
with that of $b_n(\gamma)$, and generator and inverse values agree.
As a sign check, $yx$ has its increment at $-1$ and moment $1$,
whereas $xy$ has increment at $0$ and moment $-1$ for odd $n$.
The arriving index $j'$ satisfies $p_{j'}=u p_j$ modulo $2N$.
Subtracting the new initial coordinate from the new terminal one
gives $u B_\gamma(j)+c_\sigma(j'+u t_\gamma)-c_\sigma(j')$.
Consequently the correction on a loop is
$$
  \sum_j\big((p_j+2ut_\gamma)^n-p_j^n\big)c_\sigma(j).
$$
It has positive linear term and no constant term. Linearization
replaces $t_\gamma^l$ with $\omega_l$. For $n<m$ restricting to $U$
leaves precisely $u v_n\omega_1$ with the $2n$ factor in Z 443.
Composition multiplies the earlier increment by $u$ and its weight
by $u^{n-1}$. This gives the action law on the full group of
embeddings before imposing a packet condition.

On the ordinary side the bottom entry integrates to the exponential
of the continued integral of $s\,dz/z$. On $x$ the two radial
contributions to the top entry tend to $-A(s)$ and
$e^{\tau s}A(s)$. With radius $e^{-a}$, $a\ge8$, the circle and
both omitted tails in degree $j\le m$ cost at most
$(16+2(m+1))2^m e^{-a}a^m$ by bounding the angular displacement by $2\pi$ and integrating
the radial tails by parts, as in Z 275–286. The next exponential-series term
$a^{m+1}/(m+1)!$ suffices for a simultaneous cutoff. On $y$ the
branch at one has integral $-\tau/2$ and the residue contributes
$\tau e^{-\tau s/2}$. These two identities extend by multiplication
since the diagonal difference $d_{22}-d_{11}$ obeys the same
product rule as the upper entry. On $U$ this difference is
$\tau s\omega_1$. The sign in degree $n-1$ of $A(s)$ is positive
and the geometric remainder through $l$ terms is bounded by
$(l+1)^{-n}$. Thus $2^n n![s^{n-1}]A(s)=(2^n-2)n!\zeta(n)$.
The second row of the comparison is
$(\tau G_n,\tau^{n+1})$. In the rational frames the first lifts are
$\log x,X_0$. The second lifts can be taken as $(-1)^n(y-1)$ and
$X_1X_0^n/(2^n n!)$. The logarithmic second lift in Z 302 is also
valid since $B(\log y)_{12}=1$ and $B(\log x)_{22}=s$.

The omitted winding indices are $0$ and **every** $2\le j\le m$.
To preclude an even-only reading at Z 245, use
$$
     U=\{v:\omega_j(v)=0\ \text{for }j=0\text{ or }2\le j\le m\}.
$$
If $k\ge2$ and only even positive indices were omitted, $(\log x)^3$ would
survive with neither first nor second Betti coordinate for $n=5$,
yet contribute a nonzero de Rham upper term through $[s^2]A(s)$.
This is a notation clarification. The proof uses all the indices.

## 4. Exact integral action and its consumers

Z 490–563 and O 556–625 use the full image lattice. The accompanying
[replacement text](markings.tex) gives an optional proof for Z
532–562 preserving the later interfaces. Its key point is that
every column needed to generate a monomial separately exists.
In the pure part substitution $x=e^s$ has inverse $s=\log x$
on truncations. The primitive pure vector is $L_m\log x$,
$L_m=\operatorname{lcm}(1,\ldots,m)$. All other basis vectors
for the intersection are words containing $y-1$. Thus the first
image is $L_m\mathbb Z$ independently of the second, which is
$\mathbb Z$. The resulting exact exponent of $L_m$ on the
monomial $T^\beta Z^{b'}$ is
$$
 e_\beta=\min_{\sum n r_n\le\beta,\ r\in\mathbb N^J}
                 (d+\beta-\sum (n+1)r_n).
$$
Indeed take summand $\alpha=\beta-\sum n r_n$, $b=b'+r$ and
choose $r_n$ specified pair factors of type $n$ to contribute
their second coordinate alone. This incurs no binomial multiplicity.
The other pair and Tate factors can each contribute exactly $L_m$.
Every term arises this way, and its divisibility follows from the
same count. For $k=0$ the sole choice is $r=0$.

In a pair the two output vectors are $Z_n,T^n$. The matrix acts
as $u\rho(g)$ on this span. The $\alpha+d-b_+$ Tate factors
contribute the corresponding power of $u$ and the $d-\alpha$ units
contribute one. Inserting $T^\alpha$ absorbs $u^\alpha$, giving
$u^d\rho(g)$ on the entire sum. The analytic computation with
$\tau,c$ is identical. Reference length starts at $d+\alpha$
and each second choice raises it by exactly $n$. The de Rham
lifts of monomials from the originating summands use just $X_0$
and the empty word. These are the integral lifts needed for
$\widetilde Q$ in Z 565–579.

Let $D_\Lambda$ have diagonal $L_m^{e_\beta}$. The inequality
$e_{\beta+n}\le e_\beta-1$ where defined proves integrality of
$D_\Lambda^{-1}u^d\rho(g)D_\Lambda$ as a matrix of polynomials.
To identify it with actual transport on the quotient at $j$ digits
it suffices to budget $\operatorname{ord}_2(m!)$ extra digits
for the restriction and $2d\lfloor\log_2m\rfloor$ more for
reading the quotient in this basis. The Stirling triangular minor
and the cancellation proof are in the replacement text. This
implements S 15358–15367. The moment rows extend integrally to
the full input, so replacing a restricted lift by any congruent
integral representative at the intermediate width preserves the
needed congruences. Both extra allowances and the log index
$\log I_0=\sum_{\beta,b'}e_\beta\log L_m$ lie in $I$ by Z 181–189.
The ordinary norm distortion of the diagonal basis and inverse is
at most $L_m^{2d}$, also in $I$.

At Z 581–589, 1229–1245 and 1260–1286 the long algebraic cover
only enters the finite coefficient field. The original analytic
covers keep their lengths in $I$ and the lifts can be projected
from the common level. Fixing $E$ and prescribing $g_\sigma$ modulo
$2^w$ constrains only a finite image of order at most $2^{wh}$.
Taking all prolongations preserves mass since extending through a
separable generator gives the same number of choices at each
embedding. Reducing the one action at top width works even for a
final grade of one digit. Independent lower radical root choices
are unnecessary.

For the actual grade in Z 1530–1544 let $p_l$ be the reduction
of $D_\Lambda$, and $A_\sigma$ the action in lattice coordinates
with the twist restored. Then
$$
  p_l A_\sigma=u^{d+M_0}\rho(g_\sigma)p_l,\qquad
  u^{d+M_0} e_i p_l A_\sigma^{-1}=e_*p_l
$$
in packet $i$. The second equality uses the action on the scalar
target too. The inverse transpose belongs to the dual label
convention. The wire map itself has the displayed direction. In
the identity packet the transported row is $e_i p_l$.
At Z 1562–1586 and 1608–1619 the two-copy determinant cost is
computed from the **integer** matrix of rows times $D_\Lambda$.
For $l$ at most the least valuation on the diagonal,
$p_l$ is zero. Even then the sum of the truncated Smith valuations
per copy is bounded by $v_*+\operatorname{ord}_2 I_0$, exactly as
charged there.

**Disposition.** The common-cover argument survives arbitrary
internal truncation and all conjugate markings at these uses.
The integral calculation strengthens the earlier index estimate
and disambiguates the omitted winding indices. I found no further
unresolved premise in this passage given the stated S comparison
inputs. The checks are symbolic identities and uniform finite
constructions. No numerical replay or expansion of the large covers
is used.
