# The window of eight through eleven spare letters

## 1. Single support at a regular four

**Theorem RW.** Under the hypotheses of
[RP](Planes.md) with (M) and $K_C(G)$ the single
case of RP §5 is impossible also for $8\le\ell\le11$.
Thus by [TT](TwinTransfer.md), [LSg](LargeSingleton.md)
and RP, no $X_t=\langle\bar t\rangle\times T_m$
occurs for **any** $m\ge12$ under (M) and $K_C(G)$.

Keep $i,K,Y,A$ from RP §5, write $D$ for the single
supporting component of $Y$, $J=D/Z(D)$ for its
simple quotient and $\tau$ for the action of $t$ on
$J$. In particular $J$ is a section of the proper
subgroup $K=C_G(R_i)$, so $K_C(G)$ supplies the
indexed witness. The projection $A\to J$ is injective.
Write $F=C_J(\tau)$. By (3) of RP,
$$
             |A|\le |F|\le |A_{\ell+4}|/I(\ell).
$$
We give the relevant values. The last column divides
the upper bound by $|A_\ell|$ and takes the floor.

| $\ell$ | $|A_\ell|$ | $I(\ell)$ | $|A_{\ell+4}|$ | $\lfloor |F|/|A_\ell|\rfloor$ at most |
|---:|---:|---:|---:|---:|
|8|20160|316|239500800|37|
|9|181440|1324|3113510400|12|
|10|1814400|5356|43589145600|4|
|11|19958400|18316|653837184000|1|

It follows that $A=A_\ell$ is actual. Use
[SC §2](Singleton.md) with $|O(A)|\le37$ instead
of $110$. The elementary odd chief factors admit no
nontrivial action by $A$ by the indicated order tests.
Thus the kernel is central, and
[V.2](../../Double/02-covers.tex) removes it.
The argument of [LSg §1](LargeSingleton.md)
proves $\tau\ne1$ and
$$
                \tau a\in\tau^J\quad
             (a\in A,\ a^2=1) .                               \tag{1}
$$
Here $a$ acts on $J$ by its inner automorphism.

For $\ell=11$ let $\mathcal D$ consist of those
$18316$ conjugates in (1). All centralize $\tau$.
Choose a double $a\in A$ and conjugate $\mathcal D$
inside $J$ by a conjugator taking $\tau$ to $\tau a$.
The intersection of these two sets has size at most
$8\cdot232$, since a member $\tau b$ of the first
centralizing $\tau a$ has $b$ in the double centralizer.
In the symmetric group this is $D_8\times S_7$, and
$S_7$ has $1+21+105+105=232$ elements of order at
most two. Thus
$$
       |\tau^J|\ge 2\cdot18316-8\cdot232=34776
           >32760=|A_{15}|/|A_{11}|,
$$
a contradiction. No indexed test is needed here.

## 2. Two bounds for the remaining window

For $\ell=8,9,10$ we have
$$
          F^{(\infty)}=A,\qquad
          |F|_2\le512,\qquad |O_2(F)|\le4.                     \tag{2}
$$
Indeed the image in $J$ of $C_D(t)$ has abelian
cokernel in $F$ of order at most $|C_{Z(D)}(t)|$,
by displacement in $Z(D)/[Z(D),t]$. It loses that
same order on projection. This applies also to the
centralizer of $A$, since a central displacement on
a perfect group is trivial. By RP §5 the image of
$C_Y(t)$ modulo its odd core has a normal $T_\ell$
with abelian quotient of order at most four. Thus
$C_Y(t)^{(\infty)}=A$, by odd solvability. The
centralizer of $A$ there has 2-part at most four,
and $|T_\ell|_2\le128$ in this window, since
$\ell=10$ here requires $T=A$. This proves (2),
using the normality of $A$ in $F$ and consequently
$[O_2(F),A]=1$.

We also need
$$
                         |J|_2\ge1024.                           \tag{3}
$$
Let $V'$ be the image in $J$ of the two other planes
of RP. It is the product of two regular fours in $A$.
Each member $v$ of $V'$ is the displacement of
$\tau$ by some member of $C_J(V')$. Indeed take
$y$ in the image in $Y$ of the other two $R_j$
with $t^y=t w$, $w\in V'$. Use the coordinates of
the actual $A$ to identify these planes across the
projection, as in RP. Take $g\in A$ simultaneously
rotating the two planes and choose $w$ so that
$(w w^g)^{g^{-1}}=v$, possible by the invertible
difference on each plane. Then $y$ centralizes $V'$
and (1) of LSg gives
$$
        t^{y^{-1}g y g^{-1}}=t v,\qquad
        y^{-1}g y g^{-1}\in D\cap C_Y(V').
$$
For nonidentity $v$ the containment in $D$ is exactly
the support argument of LSg §1. Project to $J$.
In $C_J(V')$ the elements whose displacements lie
in $V'$ form a group and displacement is a
homomorphism as they centralize $V'$. Its kernel
contains $V'$. Thus $|C_J(V')|_2\ge16^2$.
The normalizer of $V'$ in $A$ alone induces the
two rotations, the interchange and simultaneous
internal transvections, of 2-part at least four.
This proves (3).

## 3. The indexed rows

* For alternating $J$ use [SC §3](Singleton.md),
  with (1) and $A\triangleleft F$. The perfect $A$
  centralizes the normal 2-group of even flips and
  hence acts trivially on the letters moved by $\tau$.
  Equal cycle types in (1) are impossible.
* For classical $J$ apply
  [TenKernel §6](../../HighRank/standard/TenKernel.md)
  with precisely (2). We detail the degree changes.
  In odd characteristic the projective dimension at
  least seven follows by restriction to $A_8$ and
  [NineClassical §1](../../HighRank/standard/NineClassical.md).
  The odd prime parts of $|A|$ are at most $p^4$
  for all three degrees, so the perfect fixed block
  test there in §§2–4 is unchanged. In characteristic
  two all lower bounds on dimensions of projective
  actions in [EightClassical §§1–2](../../HighRank/standard/EightClassical.md)
  hold by the same restriction, including the
  symplectic and unitary seventh-root tests.
  The obstruction of a perfect symplectic section
  of 2-part $512$ still applies since $|A|_2\le128$,
  and the orthogonal, unipotent and other enlarged
  bounds of TenKernel §6 use exactly (2).
  The only linear field case left by the size test,
  $\operatorname{PSL}_4(4)$, requires $\ell=8$
  by the characteristic-two projective dimension
  at least six for $A_9$ in NineClassical §1.
  But its order by counting bases and the trivial
  scalar center is
  $4^6(4^2-1)(4^3-1)(4^4-1)=987033600>|A_{12}|$.
* Use [FixedCells §§1–6](../../HighRank/outer/FixedCells.md)
  as in SC §3. In ordinary $F,E$ and twisted $E_6$
  the lower bound $2^{48}$ suffices. In triality
  and half $F_4$ at $q\ge3$ use $3^{24}$.
  At two their full orders lack five and seven
  respectively as calculated in SC §3. The two
  rank-one half rows lack three or five there.
  For ordinary $G_2$ the full order is
  $q^6(q^6-1)(q^2-1)$ by the six relative steps,
  with two words of each intermediate length.
  At $q=2,3$ it lacks five. At $q\ge8$ even
  $q^{12}>|A_{14}|$. At $q=4,5,7$ the displayed
  full order applies to $J$ itself. Indeed FixedCells
  §4 has both the unipotent groups and the whole
  torus in the derived group and puts its center
  in the torus. The two simple-root characters
  are faithful together since the Cartan determinant
  is $4-3=1$. At $q=4$ the order is $251596800$,
  exceeding $|A_{12}|$ and lacking $3^4$ for
  $\ell\ge9$. At $q=5$ the order $5859000000$
  lacks $3^4$ and exceeds $|A_{12}|$ too. At
  $q=7$ the order is $664376138496>|A_{14}|$.
* For tag 3, intersect the literal input orders in
  [Table L](../T29/Catalogue.md) with the elementary
  requirements
  $$
    |A_\ell|\mid |J|,\qquad |A_\ell| I(\ell)\le |J|\le|A_{\ell+4}|.
  $$
  At the four very large indices $19,20,24,25$
  use just the common diagram subgroup lower bound
  as in [LS §2](LiteralFive.md), or the stronger T11
  comparisons in Table L. The surviving positions
  at $\ell=8$ are $3,9$ with 2-parts $128,512$.
  At $\ell=9$ only $10$ survives with 2-part $128$.
  At $\ell=10$ the intersection is empty. Thus
  (3) rules out all these inputs without a test on
  their outer involutions.

This proves RW. All bounds in §§1–2 are explicit
integers or the mask and group-table operations of
RP §7. The proper-section tests in §3 use the
indexed arguments on their given tables, preserving
the original witness, with the transfer on literal
models of [Table L, L1](../T29/Catalogue.md).
The numerical intersections and double counts have
a finite arithmetic replay recorded in the
[work guide](README.md). This is a uniform
$I\Sigma_1$ implication with (M) and $K_C(G)$.
