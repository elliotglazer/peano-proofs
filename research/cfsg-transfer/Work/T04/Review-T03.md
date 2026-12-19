# Independent reading of the Ree action and exponent

I checked the implication from [the T01 input](../T01/05-law.tex)
through [the field identity](../T03/01-thompson.tex), [the exponent
calculation](../T03/02-exponent.tex) and [conjugacy](../T03/03-conjugacy.tex)
to [the catalogue comparison](02-witness.tex). Baseline
`a353e318d13a88a08780c78c7e65853d8389bec6`, with manuscript and computation
versions in [SHA256SUMS](SHA256SUMS). This is a separate mathematical
reading and finite replay. It uses the cited prior theorems. It gives
no general status for the rest of the classification.

**Finding.** I found no outstanding mathematical or arithmetic gap in
these three implications. In particular, the two finite lists cover
the cases required by the proof, and the conjugacy argument constructs
both bijections in the direction used by the catalogue proof. The matrix
model is independent of this deduction. Its use enters at the comparison.

## 1. Applicability on the marked table

* The [order and column](../T01/03-order.tex) apply to a nonabelian
  simple table with the actual full centralizer a direct product at
  $q>5$, $q\equiv3,5\bmod8$. The [action](../T01/04-action.tex)
  uses the trivial field image, now at $q=3^f$ with odd $f\ge3$.
  This is available for the input after [field elimination](../T02/05-orbit.tex)
  and for the model by the direct centralizer calculation. In the latter
  case the model must already be simple. The proof of `t04:model`
  establishes this from its matrices and permutation action.
* The coset correspondence $gB\mapsto gUg^{-1}$ is bijective by
  $B=N_G(U)$ and intertwines left multiplication with left conjugation.
  The Sylow three-group through $X$ is unique by trivial intersection.
  These facts give the fixed-point condition for every nonidentity
  three-element, including elements of order nine. For $a\in X^\#$
  one needs $C_G(a)=XZ\rtimes\langle t\rangle$ in the whole group.
  This is exactly `t01:translation`.
* I checked the signs in `t01:law-product` against the alternating
  commutator $2(z^\sigma w-zw^\sigma)$ and the commutator $zy$ into
  the center. On lifts, $k_*(z,-z)=0$ and
  $k_*(z,z)=z^{\sigma+2}$. The cocycle difference is
  $z(w^\sigma r-wr^\sigma)$. The residual central extension splits
  since its commutator is negated by $t$ on the output and unchanged
  on its two inputs, and the cube map has a weight absent among the
  Frobenius powers. The averaging is on the abelian elementary
  extension with $3\nmid q-1$. This preserves the supplied scalar
  action and axes. The kernel of the first alternating map at nonzero
  $z$ has size $3$ by the $3q$ centralizer and the surjection
  $K_a\to Z$, hence $(j,f)=1$. The remaining two gcds come from
  the kernels on the middle and central layers.
* The law does not start by fixing the Ree automorphism. Its $j$ is
  the one tested by the argument. Matching projective points by $L$
  transports the auxiliary subgroups together. Projective exchanges
  of the marked pair differ by its square multipliers, which preserve
  the pair in the Sylow action. Replacing $Y$ by $Y^{-1}$ is permitted
  before deciding between the two field actions on eight letters.
  The translations $Y$ with either sign give $(sY)^3=1$ by the
  three-cycle on the nonidentity members of the projective four.
  The output coordinate changes $D_w$ preserve the product, the
  axis labels as sets and the scalar action, and fix $j$.

## 2. Seven, nine and the two product equations

For the use of [III.8.1](../../RankTwo/08-four-recognition.tex),
$q\equiv3\bmod8$ gives the nonsplit torus of order $(q+1)/2$
and dihedral centralizer of an involution of order $q+1$ in
$\mathrm{PSL}_2(q)$. If $7\mid q+1$, the seven-part of $q^3+1$
is all in $q+1$ since $h\equiv3\bmod7$.
Otherwise $7\mid AD$ and $(A,D)=1$. The full seven-part
occurs in just one of $A,D$. In [the signed column](../T01/03-order.tex)
the degrees with that full factor vanish at a seven by
`t01:vanishing`. This includes both $W_1,W_2$ and the two
other families of degrees $q^3+1,(q-1)h$. Then `t01:oddsums`
forces $W_0(c^{-1})=-1$ and *both* surviving signed $J$ values
equal one. With signed denominators the involution product count is

$$
\frac{qh}{q^2-1}\left(1-\frac1q+\frac{2n^2}{\beta_{\rm surviving}}\right).
$$

For $7\mid A$ this is $h(1-3q_0/D)/(q+1)=A$.
For $7\mid D$ it is $h(1+3q_0/A)/(q+1)=D$.
The product count uses [I.3.15](../../OddOrder/03-characters.tex)
on the whole table. Separately, $7\nmid |B|$ and the unique
fixed point of a commuting three-element show $3\nmid |C_G(c)|$.

I checked the two orbit counts and the subgroup construction.

* $C_L(P_L)=P_L$ by the dihedral centralizer and $N_L(P_L)$
  has order twelve by its odd quotient acting on three members
  and the four in the prime-field subgroup. Fusion in the abelian
  Sylow eight gives $|N_G(P)|=168$. The number of its Sylow sevens
  is $1$ or $8$. This only picks a $Y$-stable subgroup $J$ of
  order seven. Its inverter coset is itself $Y$-stable of size
  prime to three, so has a $Y$-fixed member. Taking the odd part
  of the order as an exponent preserves inversion and leaves an
  involution $v$ because the Sylow eights have exponent two.
* $N_P(J)=1$ since $P$ and $J$ have coprime orders and the
  regular action fixes no nonzero label. Thus $v\ne t$ and
  $vt\in M^\#$ has order three, giving $vtv=tvt$.
  An element of $N_G(P)$ normalizing $J$ lies in a subgroup of
  odd order by its trivial intersection with $P$. Consequently
  $P\cap vPv=1$ by $J$-invariance, and $PJ\cap vPJv=J$.
  Conjugating $vtv=tvt$ through $J$ gives closure of the two
  cosets in the double coset calculation, with order $504$.
* The kernel on nine points lies in $J$ and has trivial
  commutator with $P$ since $P$ is regular off the first point.
  Thus this action is faithful. The element $v$ has form $b_0/x$
  by inversion of all multipliers. The resulting projective group
  has the full order $504$. The permutation of $Y$ fixing $0,1,\infty$
  is a nontrivial field automorphism, so neither of its nontrivial
  powers belongs to this projective group. This checks faithfulness
  also for adjoining $Y$.
* I inspected and reran [the nine-letter computation](../T03/local_checks.py).
  The polynomial $c^3=c+1$ in characteristic two gives squaring
  `01456723` on the finite letters. With $s$ translation by $c$,
  $t$ translation by one and the given $\eta$, the two Frobenius
  choices give $\eta^{-2},\eta^4$ on conjugation. The group
  $\langle\eta,Y\rangle$ of order $27$ is contained in the unique
  Sylow three-subgroup through $Y$. For $\eta=(b,0,a)$ the
  conjugation difference is $-a$ in the first coordinate. The
  fourth-power case would make $a^{\sigma+1}=-1$. The surviving
  case gives $a=\pm1$ and $D_{-1}$ changes its sign while fixing $Y$.
  Both sides of the four further products give `418265073`,
  `658207413`, `736052184` and `845120367` in order.

For $sas=\omega(a)s\,p(a)\pi(a)$ inversion uses $p^{-1}s=sp$.
The replacement by $D_r a$ acts on both outer terms by $D_{1/r}$
and multiplies $p$ by $[r]^2$. The congruence defining $e$ and
its even lift work for both square classes in `t03:root`.
The rightmost factor for $m(x)$ gives
$R(x)=D_{d^{-e}}R(\zeta(x))Y(-1/d)$. Inversion places the
translation on the left in the relation for $F(-x)$, affecting
only the second coordinate. For the other product, $r=-z/y$
and $D_y$ convert the arguments to $m(-u)$ and $m(u)$ and the
scalar on the second image becomes $D_{-ry}=D_z$. This checks
the sign of the vector equation.

The two equations of `t03:linear` at $x$ and $-1/x$ with
$-\zeta(x)=\zeta(1/x)$ give the stated matrix with determinant
$((x^2-1)^a-x^a)/x^a$. A zero would give $x^2-1=\pm x$
with discriminant $5=-1$ in characteristic three, a nonsquare.
At $1,0,-1$ direct substitution gives $-\lambda,-\lambda,0$.
The resulting third-coordinate equation
$yQ_e(-u)=-1+zQ_e(u)$ clears to `t03:T` with the coefficient
$y-z-1$ on $u^e$. Neither $u=0$ nor $u=\pm1$ was divided out.
The two omitted pairs $(1,0),(0,-1)$ satisfy it directly.

## 3. Bounding the field failure

I checked the following steps independently of the computer tests.

1. The row identities $H_iD_i=0$ are the field identity times
   $B_i$. On the locus $u\notin\mathbf F_3$, entrywise
   $D_iD_{i+1}=V_i^{\rm T}/A_i^4$ and $V_iR_i$ has all entries
   $p_iq_is_it_i$. Thus $E$ annihilates $D_1$ and $O$ its
   entrywise reciprocal. Multiplication of the matching two
   minor equations gives the two quadratics with $w=d_2/d_3$.
   This handles vanishing minors and zero leading coefficients.
   At a common root, $ak-cd=-(ah-bd)w$ and
   $bk-ch=(ah-bd)w^2$. Each excluded value of $u$ annihilates
   a factor $N_i(N_i-A_i)(N_i+A_i)$.
2. The four row bounds are $1,3,7,15$. The minor bounds are
   $3+15+36+20=74$ and $1+12+7+20=40$, hence the overall
   degree bound $4(74+40)+3(3+5+9)=507$. Four shifts give
   $y_4=C_3C_1^4y^{16}/(C_2^2 C_0^8)$, permitting removal
   of the common $Y$-power for $z\ne-1$. In the specialization
   $Z_4=-1/Z_3^2$ the second polynomial drops to a nonzero
   constant because the shifted constant coefficient is a
   polynomial only of $Z_4,Z_5,Z_6,Z_7$. Its monomials remain
   distinct after clearing powers of $Z_3$. The first leading
   coefficient is unchanged. The coefficient determinant of
   declared degrees $d,16d$ still gives a nonzero product, by
   triangularity. For $d=0$ no determinant is needed.
3. With the missing point restored the degree is at most
   $47\cdot507^2+1=12081304<3^{15}$. The digit lemma uses
   degree $\le3^f-1$ after disjoint substitution, strictly
   less than the size of the field. A block cannot wrap past
   $f-1$ since a block also begins at zero. For $7<f<15$
   the first two positions suffice. Distinctness for $f>7$
   uses $(j,f)=1$.
4. For the negative relation the substitution uses
   $z=w^{c^\lambda}$, giving $y_\ell^c=y$ and exponent
   $1-c(-2)^\ell$. For the positive relation the exponent is
   $c-(-2)^\ell$. Neither is zero. Reversing a negative exponent
   inverts the coefficient, valid where all relevant $C_i$
   are nonzero. The column count uses $507$ coefficient columns
   from the binomial and at most $2^\ell c+1$ from $P$.
   This verifies the bound $B(\ell,A)$ including $W_0+1$.
   The two maximal widths are $64,40$.
5. There are $196-1-14=181$ required signed relations.
   A discarded even numerator at length two gives length one
   because $f$ is odd. A zero cross-difference would give a
   shorter numerator $A'=m'A/\ell<A$ and hence another relation
   in the initial range, contradicting minimality even after the
   length-two division. Otherwise $f\le7\cdot39+6\cdot14=357$.
   The case $f<b$ already satisfies the bound. The smaller-field
   restriction of $e$ stays positive after reduction since
   $3^d-1>2$ for $d>1$. All pairs and gcd hypotheses restrict.
   A least failing degree has the required proper divisor
   conditions. Testing each admitted nearest distance imposes
   only necessary conditions. A nearest even numerator at length
   two always supplies a length-one test.

## 4. Independent replay

From this directory run

~~~text
python -B -X utf8 compare_replays.py
python -B -X utf8 ../T03/replay.py
~~~

The first uses only the standard library. It runs
[review_exponent.py](review_exponent.py), then
[compares the coefficients](compare_replays.py) with the
[baseline integer implementation](../../HighRank/projective/ree/independent.py).
The independent computation can also be run alone with
`python -B -X utf8 review_exponent.py`. The only shared mathematical
input is [the specialization and modulus list](../../HighRank/projective/ree/witnesses.json).
The recorded runs used CPython 3.12.16. The second command uses
the [T03 driver](../T03/replay.py) with NumPy for the other baseline
implementation. I read the two baseline implementations, including
their reduction bounds, and reran the action checks and both finite
tests there. See [the T03 record](../T03/COMPUTATIONS.md) and
[the additional comparison log](compare_replays.txt).

**First check.** In my implementation each small field is represented
by exponents of $X$ with a separate zero code. The defining quotient
is tested by cycling through every nonzero residue. Addition uses
the log of $1+X^j$ and multiplication uses the sum of exponents.
The two quadratics are recovered by interpolation at $-1,0,1$.
The $4\times4$ Sylvester determinant is expanded by minors and the
extra factors use $N_i^3-N_i A_i^2$. Modular powering uses successive
cubes and multiplication by $1,Y,Y^2$ for the ternary digits of the
exponent, followed by the Euclidean algorithm. The test uses every
required triple exactly once and checks each binomial leading term
by the conditions on $C_i$. All 181 pass, with degrees $194$ to
$205$ after specialization. Every coefficient matches the negative
of the symmetric Bézout determinant implementation, including the
nine factors. The excluded target triple at labels $3,4$ in degree
three fails as expected. A zero label and a vanishing $C_0$ are also
rejected.

**Second check.** I enumerated each pair using all proper divisors,
computing the distances by minimizing $|\ell j-if|$ over
$0\le i\le\ell$ and the width by ternary digit count. For $e$ I used
the alternating sum $\sum_{i=0}^{f-1}(-1)^i3^{ij\bmod f}$
modulo $3^f-1$, adjusting by $(3^f-1)/2$ to give the even lift.
Multiplying by $1+3^j$ gives $2$ modulo $3^f-1$. The code checks
this equality, the inverse for $y$ and the pair equation. It computes
$z(l-m)+y(m-r)+lr-m$ with $l,m,r$ the $e$ powers at $u-1,u,u+1$.
All 71 moduli divide $X^{3^f}-X$. This is enough for the distinct
root argument even for a reducible modulus. Every one of the 1,153
candidate residues is nonzero. Every prescribed exponent gave zero
on its degree's modulus. The repeated-root modulus $X^3-1$ fails
the splitting test. At degree three, $j=1$, the explicit calculation
at $X^3=X+1$ returns $2X^2+1$.

The second check stores one byte per trit. Integer convolution uses
two bytes per coefficient since $4f\le1428<65536$. Reduction of
the low and high bytes separately and addition are valid since
$256\equiv1\bmod3$. Each whole-tail substitution of $X^f$ by the
sparse polynomial adds at most ten times the former digit bound
to that bound. Two passes from trits therefore give coefficients
at most $2\cdot11^2=242<256$. Each pass drops high degrees by
at least $\lceil f/2\rceil$, so two passes suffice from $2f-2$.
Cubing is implemented by spacing the powers three apart, followed
by four passes with digit reduction between pairs. The initial
degree is at most $3f-3$. Thus there is no cross-digit carry.
The comparison uses the ascending coefficients of each polynomial
including trailing zeros to length $f$ for residues. The residue
digest concatenates these trit bytes in lexicographic pair order.

All determinants before specialization have bounds independent of
the input table. The variable-degree digit substitution and least
divisor search are bounded by the given $f$ and $3^f$.
The finite tests require exact coefficient arithmetic, division
and bounded recursion as in [I.1.4](../../OddOrder/01-arithmetic.tex).
The argument invokes no arithmetic statement that arbitrary
successful program executions imply mathematical truth.

## 5. From the restriction to the entire permutation

At the forced exponent, $e=\sigma-1$ is the even lift and
$e(\sigma+2)\equiv\sigma+1\bmod q-1$. For the difference of
second coordinates of the exchanges all mixed terms cancel
using the common third coordinate. The factor
$((x-1)(1+1/x))^2-1$ is nonzero by the same discriminant as
before. For the first coordinate the only inhomogeneous term
left in the first recurrence is $-\delta$. The initial value at
zero has the same difference since
$\eta^8Y^2=(1-b,-1,-1)$. Thus the difference is
$\delta Q_{\sigma+1}$.

If $\delta\ne0$, the vector equation and cancellation of
$u^{\sigma+1}$ give `t03:obstruction`. At $yz\ne0$ the equality
$y=V_0^{2-\sigma}$ follows from $(2-\sigma)(2+\sigma)\equiv1$.
This gives $u=(z^{\sigma+1}-1)/V_0$. In the cleared polynomial
the coefficient of $wz^2$ equals one because both plus factors
are divisible by $w$ and each minus factor has constant one.
For $f\ge5$, $8\sigma+12<q-2$ even at $q=243$, and the
$z$-degree $12$ is below $\sigma$, preventing collisions.
At $q=27$ the cubic gives the nonzero value $X^2+1$.
The [small-action replay](../T03/small_action.py) additionally
reconstructs the recurrences at all 27 constants in this field.
Each wrong constant failed 18 vector tests.

The two exchanges agree on $M$ by the first-coordinate power
permutation, then on $\Omega_1$ by the root equation. The two
copies of $H$ need not first be identified globally. Each has
the given orbit by its own projective double coset decomposition.
An odd stabilizer prime off $\Omega_0$ would have to be three
or divide $q-1$. The first contradicts the unique fixed point
and the second gives a conjugate inside $H$ of a member of
$V^\#$ whose fixed points are on $\Omega_0$. The two-part is
at most two by $|B|$. The point $\eta^5Y=Y\eta^2$ is fixed by
$s$ by the third nine-letter product, giving the exact orbit
length and then the whole line of $s$ by $|C_H(s)|=2(q+1)$.
For the line of $ts$ the fourth product gives
$ts\,w\,s=w\,s\,t\eta^6$. On $m(x)^{-1}$, translation by
$\eta^6$ followed by $t$ is the identity, determining the other
$q$ distinct points of this line.

The $B$-orbits of involutions are distinct since any conjugation
in $B$ between $s$ and $ts$ would lie in $T$ and make $t$ a
square there. Their total length $q^2+|B|$ equals $[G:H]$,
so both actions give the same lines. At a remaining point at
most $(|\Omega_2|-1)/(q-1)<q(q+1)/2$ of the $q^2$ lines
through it can have fewer than two known points. The common
images of known pairs on two distinct lines determine its
image uniquely. This argument makes no transitivity assumption
on $\Omega_2$. The groups generated by $B,s$ are now equal in
common coordinates. Faithful left actions give exactly one
second-table label with permutation $\lambda\rho_1(x)\lambda^{-1}$
for each first-table label, as used by `t04:ree`.

I also checked the supplementary `t03:explicit` without using
the matrix model. In $\Phi$ coordinates the mixed term in the
last component is $-ph'+hp'-p^{\sigma+1}p'$. At $b=0$ the
left $\eta^2$ action gives $1+r-h+p$ there. Substitution of
the proposed fractions into the two recurrences gives the
displayed numerators with signs $1+x,W,-1$ and $1-x,-W,-1$.
The two vector equalities follow from
$c u^\sigma=z(1+u)-1$ and its transform under
$(y,z)\mapsto(-z,-y)$. This verifies the trial solution relative
to the uniqueness established before the geometric argument.
The separate matrix calculation in `t04:coordinates` gives the
same restriction directly.
