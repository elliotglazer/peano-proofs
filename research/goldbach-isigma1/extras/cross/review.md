# Finite cyclotomic records for ternary Goldbach

Independent mathematical review of the local argument, 17 December 2026.
The reviewer supplied the Fourier sections of the two underlying papers
and their paired gamma lemma. The present review addresses how the new
finite hypothesis supplies those inputs, including the change in the strip.
It uses the papers' proofs of the underlying analytic and Fourier facts.
It does not verify the separate proposal to exclude all records.

## TG-LC01. Versions, predicate and size

For stable line numbers write S for [07-strip.tex](../local/drafts/07-strip.tex),
SHA-256 `d54fb2fcc2a92fe0799702f7325cdc20d9195082ff8a305e7b8a0056b5936974`.
The paired corollary at S 608–665 strengthens
[06-second.tex](../local/drafts/06-second.tex),
`fcb88c5d678fa42fecb8ffaeaea82ec9a7cf35315669429c3d4831e97772c047`.
The single and original paired estimates use the same hypotheses in both.
The revision after S with SHA-256
`e7efc750dba245f7738d1ffaaa38befcb0b279ecdb2f697961c4bc7b92210ee1`
adds an exact polynomial list length to S 77. See the finding below.

* A is [the first assembly](../../article/goldbach-isigma1.tex),
  `10aa75dfe52fe24827e4082ed952fbd07fc75ed042d124e390c6c53d3cad8a43`.
  B is [the second assembly](../../v2/goldbach-isigma1.tex),
  `78f534bbadb3bb3aea710efd33730e977102c9d954cd3280e7d5e6fd2d5db25d`.
  The [primitive review](../../cloud/checks/primitive-review.md) and
  [second assembly ledger](../range/author.md) retain the prior checks,
  including the dependence on the primitive estimates.
* I compared the numerical predicate with
  `research/isigma1/erh-isigma1.tex`, SHA-256
  `f8f6927801819ec9de5a0f25fda1e1634d3356d689fcdc74740567a151627167`,
  2005–2120, especially 2024–2057 and 2076–2093. Only the definition
  is needed. A 924–975 and B 869–920 state the special case verbatim
  at the level of formulas. The polynomial is $\Phi_d$, its degree
  $h=\varphi(d)$, the radius $b$ and the integer cutoff $L_0$.
  The degree in the ideal and nominal tail bounds is $h$.
  The quantities $d,r,L$ of the wave have separate meanings.
  Acceptance concerns the polynomial of degree at most $J$ recentered
  at $a+iT$. The summation omits exactly the selected degree $k$.
  The two real-coordinate norms face opposite directions.

S 68–99 restricts existing input tests. The largest integer parameter is
$2^{n^{25}}$. Its signed code is below $2^{n^{25}+2}$. The rational
coordinates may be reduced or left with their dyadic denominators.
The numerator and denominator bounds apply to the actual input
integers. For the nested pairing of A, combining two numbers below
$2^j$ costs at most $2j+3$ bits by direct substitution. Iterating this
bound through a path of at most $n+64$ pairs gives fewer than
$2^{n+64}(n^{25}+6)$ bits. For $n\ge2^{38}$ this is below $2^{3n}$
using $\log_2 n\le n/1000$. Consequently all restricted searches can
be carried out by number loops with a fixed primitive recursive test.
The number of bits of an evaluation trace can exceed this input bound.

**Finding and resolution.** The statement about every such input in
S 85–97 uses the conventional coefficient list with no redundant leading
zero coefficients. A decoding which strips arbitrary trailing zeros from
a list in increasing degree would give codes of unbounded length for the
same polynomial. The revision indicated above explicitly requires
$h+1$ entries. Each constructed witness has exactly that list. This
resolves the ambiguity independently of any convention in the parent
predicate, and strengthens the hypothesis reduction in both uses.

## TG-LC02. What remains unconditional in the contour

S 165–230, 320–345. A (4.5) and Lemma 4.2 use the ordinary Euler
product, functional equation and edge calculation. In particular all
zeros of the completed $F_\chi$ are in $0<\sigma<1$ even when none
of the numerical exclusions is known. A Lemma 5.1 is unconditional.
It gives a partial fraction expansion on the inner half of any
sufficiently large disk centered at 2. For $u=1/2+R$ with $R>1/2$,
both $u$ and $1-u$ are free of completed zeros. The logarithmic
derivative at $1-u$ is the negative conjugate of that at $u$.
The real part of the difference of two simple fractions is exactly
$$
 Q_R=\frac{R-\delta}{(R-\delta)^2+t^2}
      +\frac{R+\delta}{(R+\delta)^2+t^2},
 \qquad\delta=\sigma-1/2 .
$$
Both summands are positive. The disk can include any prescribed
finite sublist strictly in its interior. The other contributions
can be discarded and the error $5400dR/\sqrt D$ made arbitrarily
small. Even the empty list gives the needed nonnegative slope.
A 1272–1278 assumes unrestricted exclusion for its original proposition.
That proposition for critical zeros is replaced here by the preceding
unconditional comparison.

For $R\ge1$ only, the conductor $d>1$ upper bound of A 1308–1329
gives an additive constant at most $4.2-1/6-2/3<3.5$. For $d=1$
the zeta logarithmic derivative is nonpositive on $u>1$.
Using $\psi(u/2)=\psi((u+2)/2)-2/u$ cancels the other $2/u$ term.
The remaining additive constant is at most $4-10/19<3.5$
by the stated logarithm comparison at $7/12$. At $R=1$
the ratio $Q_1/P_1$ is at least $1-3(.01)^2$ on the low range.
Then $1.5/(.49\cdot .99)<1.6\cdot1.99$ bounds each contribution
to the difference at $0,3/2$ by $1.6Q_1$. At $|t|>20$ one
can bound the same contribution by $1.5/t^2$ and use
$Q_1\ge2/(2.25+t^2)$. Together with A 1346–1352 this gives
$|F_\chi'/F_\chi(0)|\le2.1\log d+15$. In A 1571–1585 the
regular part therefore costs at most $2.6\log d+20$.
The possible double pole has the extra term
$-m_0(\log\tau-\log z-\gamma)$. Its modulus is at most
$L+\pi/2+1$ as $1\le r\le\tau$. The bound $3.5L+23$ holds
since $\log d\le L/2+\log 3.55<.6L$ for $L\ge24$.

The heights of A 1358–1392 avoid both signs of every ordinate
in the auxiliary disk. The signs of $\delta$ never enter that
choice. Conjugation sends the disk to itself and the two
integration rectangles to one another. Each rectangle, with
vertical edges $-1/2,3/2$, is also preserved by the reflection
$\sigma+it\mapsto 1-\sigma+it$. The bounds for horizontal sides,
Mellin inversion, subtraction of the conductor-one pole, and
the left edge in A 1394–1407, 1489–1561 are unconditional.
The critical-line hypothesis at A 1562–1570 is replaced by
TG-LC03. The residue list still follows from the location in the
open strip, the gamma poles and the functional equation.
In particular the absolute left-line contribution remains
$(2\log d+35)r\sqrt{r/\tau}$ before the enlargement used in A.

## TG-LC03. Reflection, conjugation and both ordinate ranges

S 232–318, 320–344, 629–654. For the same character the reflection
preserves the ordinate and changes $\delta$ to $-\delta$.
Conjugating the character also permits changing $t$ to $-t$.
Multiplicities are preserved by A (4.5). Replacing the terms by
their orbit average preserves the total, including when characters
are real, ordinates vanish, or $\delta=0$. Even in the paired
estimate the complex twist $z$ is unchanged.

For $|t|\le crL$, $c\le1.5$, the gamma logarithm has derivative
in $\sigma$ at $1/2$ equal to $\Re\psi(1/2+it)$. A 642–656 gives
the lower bound $-3$ by comparison of the real parts with the series
at $1/2$. Comparing that same series with the integral costs
at most $\int_0^\infty(x+1/2)^{-2}\,dx=2$. Thus
$$
 -3\le U_t=\log(\tau/r)+\Re\psi(1/2+it)
       \le L+\log(1+1.5L)+2\le1.5L .
$$
Here $r\le3.55\sqrt\tau\le\tau$. The differentiated series on the
Taylor segments is bounded by $20$ using the term at zero and
the integral from zero with real part at least $1/4$.
The average at $\pm\delta$ therefore incurs only
$\exp((10+9L^2/8)\delta^2)$, by the elementary bound for $\cosh$.

A direct common denominator gives S 205–210. In particular
$Q_R/P_R\ge1-3w$ for $w=\delta^2/(R^2+t^2)$.
It would be incorrect to substitute $P_R$ unconditionally for $Q_R$
in the sublist inequality. At $R=1,\delta=1/4,t=2$ the ratio is
strictly below one. Here $R\ge.65$ and $|\delta|<.01$ on the low
range imply $3w<.001$ and $3w\le8\delta^2$. The additional loss
is at most $\exp(16\delta^2)$, as used in the manuscript.
The remaining critical gamma input is A 1420–1472 for one character,
or B 1368–1463 and [TG-X01](../range/gamma.md) for the two signs.
The paired constant $.62$ is essential as an estimate of the mean.

In the original two rows the exponent of the combined loss satisfies
$$
 (26+9L^2/8)\frac{36}{25\ell^3}
 \le\frac74 X,\qquad X=L^2/\ell^3<.343/L\le.343/24 .
$$
The exponential is at most $1+2X$ by a geometric series.
In the single case $\log(dr)+3.5\le 2L/3$ since
$\log3.55<4/3$ and $L\ge31$. The addition costs at most
$4(.343)/3<.5$. The paired case uses
$.62(1+2(.343)/24)<.64$, without any individual slope bound
below radius one. In the narrower search S 631–650,
$\eta_*=9/(40\ell)$ gives the exponent at most
$(26/24^2+9/8)(.7)^2(9/40)^2<.03$.
Here $.62/.97<.64$ replaces the earlier loss computation.

For the other zeros $y=|t|/r>cL>20$, rotate the gamma integral
through the angle with modulus $\pi/2-1/|t|$ toward the sign of $t$.
In A 682–698 use $v^\sigma\le1+v$ since $0<\sigma<1$. With
$\cos\alpha\ge5/(6|t|)$ and division by $|\sigma+it|\ge |t|$,
the coefficient in front of $|t|\exp(-\pi|t|/2)$ is at most
$2.71829(6/100+36/25)<5$. For $G$ this gives $5\tau y e^{-y}$,
since $\pi/2-|\arg z|\ge1/r$ and $(\tau/r)^\sigma\le\tau/r$.
The lower bound $Q_R\ge r/t^2$ follows from
$2(.65)>1+1.5^2/400$. The normalized cost is therefore at most
$10(cL)^3\exp(-(c-3/4)L)$, decreasing in $L$ on every row.
At $(c,L)=(6/5,31),(3/2,24),(13/10,24)$ the endpoint is below
$.62$. The last of these is tight enough to merit separate
verification. The manuscript's exponential lower bound at 13.2
suffices. Using $c=1.29$ instead would make this particular
envelope exceed $.62$ at $L=24$. This check limits how far the
ordinate argument can be shortened without a new estimate.

## TG-LC04. Quantitative location away from one

S 347–455. A (4.8) identifies the full ideal Dirichlet series.
Its last product times $s-1$ defines $H$ on $\Re s>0$.
Every primitive character at $d$ occurs as a factor in that product.
The identity is used for a single zero and the other factors need
only be regular there. No equality of multiplicities is assumed.
Conjugation and reflection allow $\sigma>1/2+\eta$, $t\ge0$.
The original rows give $dt\le2.982\ell\sqrt n$. In particular
$t+9<n^2$ and $2t+2<n^3$ for $n\ge2^{38}$.

On the stated rectangle, partial summation and the periodic
partial-sum bound give $|L(s,\chi)|\le32n^6$ for each nonprincipal
character. The cleared principal bound is at most
$2^d(n^4+32n^9)$. These formulas follow on $\Re s>1$ and continue
by the locally uniform tails from S 386–387. Missing-prime
factors at the principal character cost at most 2 each.
There are at most $d^2$ extra ideal factors, each of cost
$1+32d/\log2\le n^2$. Thus $M=2^{n^4}$ suffices.
At $2+it$ the reciprocal Euler product bound is valid by
$|1-x|\le1+|x|\le(1-|x|)^{-1}$ and A 1118–1126.
The extra factor $|1+it|$ is at least one.

There is an important order of operations in the lower bound for
$|B|=|H(1)|$. Near $u=0$, $H(2-u)/(1-u)$ has Taylor coefficients
$c_j\ge0$ by the ideal series. Subtract $B/(1-u)$ locally.
The resulting regular part has boundary norm at most $4M$
on the circle of radius $2-1/(4d)$ about zero, because there
$|1-u|\ge3/4$. Its truncated sum at $v=2-1/(2d)$ costs at most
$4M/(1-v/(2-1/(4d)))\le32dM$. The subtracted part costs at most
$2^{m_0+1}|B|$ through $m_0=n^8$. Only polynomials have been
evaluated beyond the pole.

For each $1\le k\le Y=2^{n^6}$ the integral ideal $k\mathcal O_K$
has index $k^h$, and different $k$ give different indices.
The summands it supplies are nonnegative. At $u=v\log(k^h)$
the discarded exponential terms sum to at most
$u e^u/(m_0+1)\le e^u/2$. Thus the polynomial is at least
$\frac12\sum_{k\le Y}k^{-h/(2d)}\ge\sqrt Y/2$, since $h\le d$.
This proves $|B|>2^{-n^8}$ via the previous upper bound.

At $\epsilon=2^{-n^{10}}$ use the three points in S 431–454.
For $t\le2^{-n^9}$ the Cauchy derivative bound $4M$ applies to
both segments from 1. Otherwise, finite Euler products first give
the three-factor cosine inequality for $Z=H/(s-1)$ at real part
$1+\epsilon$. For fixed positive rational $\epsilon$ the Euler tails
in A 1121–1125 suffice, without a lower bound independent of $n$.
We have $|Z(1+\epsilon)|\le M/\epsilon$ and
$|Z(1+\epsilon+2it)|\le M/(2t)$. Taking a fourth root and
multiplying by $|\epsilon+it|\ge t$ gives the stated lower bound,
even discarding the factor $2^{1/4}$. In both cases it exceeds
$8M\epsilon$. The reverse weak bound would follow from
$H(\rho)=0$ if $1-\sigma\le\epsilon$ by the same Cauchy estimate
on the horizontal segment. Its radius $1/4$ remains within the
growth rectangle. The argument includes $t=0$ explicitly.

## TG-LC05. A disk without a zero-separation input

S 457–532. Write $A_j$ for the Taylor coefficients at $\rho$.
The image of $|v|\le4/5$ under $it+\sigma(1+v)/(1-v)$ has real
part between $\sigma/9>1/18$ and 9 and imaginary part of modulus
at most $t+9$. Its value at $(2-\sigma)/(2+\sigma)\in[0,3/5]$
is $2+it$. Truncation after $m=n^6$ costs at most
$4M(3/4)^{m+1}<2^{-d-1}$. Since $A_0=0$, some transformed
coefficient of index 1 through $m$ has modulus at least $2^{-d-1}/m$.
The substitution $2\sigma v/(1-v)$ gives the stated finite coefficient
formula by binomial expansion of $(1-v)^{-k}$ near zero.
Its multipliers have absolute sum at most $2\cdot3^{j-1}$.
Thus some original coefficient has modulus at least $2^{-n^7}$.
Composition here needs only the finite jet identity. For example,
on $|v|\le1/16$ the displacement has modulus at most $2/15<1/4$.
Truncating the original Taylor series after degree $j$ makes an
error of order $v^{j+1}$ there, so no continuation of that series
out to $4/5$ is assumed.

Any two nonzero terms compared at two different trials have
their ratio changed in one direction by at least $2^n>(64m)^2$.
Even a weak tie band $[1/(64m),64m]$ can therefore exclude at most
one trial. Ignore zero terms. Among $m^2+1$ trials one avoids
all bands, by counting pairs on this prescribed finite array.
The maximum of the first $m$ terms has size
$V_0\ge2^{-n^7}b^m\ge2^{-n^{21}}$. The selected radius has
$2^{-n^{14}}\le b\le2^{-n^{11}}$ since the largest trial
exponent is $n^{11}+n^{13}$. The other terms through degree $m$
cost at most $V_0/64$ in modulus. Beyond $m$, the Cauchy bound
$|A_j|\le M4^j$ gives a cost at most $2M4^{m+1}b^{m+1}$.
For comparison to $V_0$ use $V_0\ge2^{-n^7}b^m$ before canceling
$b^m$. The resulting ratio is at most $1/64$.
In particular the selected index need not be the actual order
of the zero.

Put $\mu=2^{-n^{22}}$. A nearest grid point with positive
imaginary coordinate is within $2\mu$ even when $t=0$.
The total displacement allowance $2\mu+2b$ is below both
$\epsilon/4$ and $1/(80n^2)$, enough for all center and doubled
radius restrictions in S 509–514 and 633–640. The height error
is multiplied by $d\le n$. The Cauchy bound between the two
centers on a circle of radius $2b$ gives at most $8M\mu$,
including on the segment joining the translated points.
Hence the sum of the coefficient errors in the sum norm with
weights $b^j$ is at most $16\sqrt2M\mu<V_0/64$. The combined
dominance margin is at least $(1/2-2/32-1/64)V_0>\mu$.
This treats both losses in the chosen term and gains in the
other terms by one and the same sum of errors.

## TG-LC06. The fixed numerical precision

S 534–588. The Vandermonde determinant in the power basis has
modulus at most $h!$ by the determinant expansion on roots of
modulus one. The field discriminant is the discriminant of that
basis divided by the square of its integral index. Thus
$D\le(h!)^2$. Since $T\le n^2$, the nominal tail constant is
at most $n^{2n}2^{2n}(2n^2)^{n+1}<M$.
In the actual Taylor expansion centered at $c=2+iT$ the radius
$7/4$ is allowed, and $|s-c|\le2-a+2b<3/2$ on the test disk.
The resulting geometric ratio is at most $6/7$. Both nominal
and actual tails are below $\mu/10$ using $(8/9)^6<1/2$.
They are bounded separately.

For every $1\le j\le L_0^4$ one has
$1-x_j^2=4j/(j+1)^2\ge 1/j$ and $b_j\le L_0^4/U\le L_0^{-90}$.
Here $U=V=2^{n^{25}}$ and $L_0=2^{n^{24}}$. Also
$0\le u_j\le\log j\le4n^{24}$. The phase error estimate uses
the real Taylor remainder of the imaginary exponential, without
a factor $\exp(|Tu_j|)$. The term $n^2 b_j$ is at most
$L_0^{-40}/2$, and $V$ is even with $V!\ge (V/2)^{V/2}$.
Since $4n^{26}\sqrt{2/V}\le1/2$, the other term is at most
$2^{-V}\le L_0^{-40}/2$.

For $0\le i\le J=n^{23}$, $(n^{25})^i\le L_0$.
The difference of powers is bounded by $i b_j L_0$ by telescoping,
also at $i=0$. In the coefficient sum first change the log power
while keeping the true phase, then the phase with the new power.
The three error terms are therefore bounded by
$$
 4^J3^d/L_0,\qquad
 2^dJ L_0^{-89},\qquad
 2^d L_0^{-39}.
$$
The first follows from the ideal-tail bound of A 1166–1174 using
the ideal sum at $3/2$. The other two use the sum at $2$.
Each is below $L_0^{-1/2}/4$. Multiplication by $s-1$ contributes
the two coefficient errors of A 955–957, with $d_{-1}=0$.
The total on the test disk is at most
$2^{J+1}(2+n^2)L_0^{-1/2}<\mu/10$. This proves $E<\mu/5$
and $\max|H-P|<\mu/5$ there. Cauchy's estimate on the doubled
disk bounds the sum of coefficient errors at radius $b$ by
$2\sqrt2\mu/5$. This and $E$ together are strictly smaller
than the margin $\mu$ in TG-LC05. The recentered polynomial
therefore passes the strict test A (4.7). Its degree need only
be at most $J$, with all later coefficients set to zero.

## TG-LC07. Scale, induction and first-order conclusions

S 590–665. The single case requires A 1610–1622, with $n\ge
132\cdot10^{12}$, $\tau=n,n/2$, rational twists, $d^2\le4n$,
$dr\le3.55\sqrt\tau$. The log threshold $31$ holds even at the
smaller scale, as checked in A §7. No assumption on other
conductors is made when continuing the factors of the ideal series.
S §3 gives the forbidden witness at the specific conductor of
a violating zero. Therefore absence of the restricted records
supplies exactly the required primitive estimates. The proof of
A 2301–2314 gives $21R(n)\ell^3>n^2$ and uses no small-target
enumeration. In the separate implication about failures of
$\mathrm{Good}$, A Lemma 2.1 covers all odd $n>5$ below the
transition, with overlap. The finite cover is an input from A,
not rerun for this review.

The paired formula is B 1476–1480 with its final allowance
$3.6L+23$ enlarged from the local bound $3.5L+23$.
B 1627–1639 requires only $\tau=n/2,n/4$ and $dr\le2.7\sqrt\tau$,
whence $200d^2\le729n$ already. The smaller scale still has
$L\ge36\log 2>24$. In this application the forbidden displacement
is $9/(40\ell)$ and the allowed doubled-disk boundary must be
more than $1/(5\ell)$ to the right of $1/2$. This leaves
$1/(40\ell)$ slack. The latter boundary restriction implies
the original one as $\ell>25$. The height bound at $c_*=1.3$
is $dt\le2.457\ell\sqrt n$ even discarding a factor $1/\sqrt2$,
against a limit $2.5\ell\sqrt n$. The inequalities are strict
after perturbation by TG-LC05. B 2386–2399 converts the surviving
weight $>.0305(n/2)^2$ to the claimed count with coefficient six.
A failed positive representation for an odd $n\ge2^{38}$ would
in particular contradict this count. B Lemma 2.1 covers smaller
odd $n>5$ for that application.

For each given $n,d$ and twist the contour comparison uses the
finite zero tuple for one outer disk. The Poisson comparison on
that tuple can choose a still larger disk for any prescribed
accuracy. No tuple at varying heights is being selected by
induction. The true values on each finite tuple are names, so
one can use the finite comparison rule of A 343–353 for the
cutoff, the trial radii and all strict/equality cases. All these
rules are finite relative to the given names. Large output
precisions or list lengths, including $m^2+1$ and $L_0^4$,
do not raise the induction complexity. Power series tails,
integration, composition near zero, and explicit positive rational
Euler gaps give the uniform approximation rules of A 354–374,
402–446. The final primitive inequalities compare names with
no remaining choice of zeros or disks. In particular the slopes
in B 1611–1621 and 1890–1896 use $u\ge1.15$ and the common
Euler tail there. Weak inequalities of the partial sums are
$\Pi^0_1$ on the already given names. Those are the induction
predicates needed for arbitrary character lists.

After clearing denominators, the additional input restrictions are
primitive recursive, and one can bound the relevant $w$ by the
explicit integer of TG-LC01. The universal closures involve numbers
alone. A 2202–2277 therefore applies to pass from $\mathsf{WKL}_0$
to first-order $\mathsf I\Sigma_1$. This proves implications and
count estimates under their respective exclusions. No absence
of records, complexity bound on their calculation, or unconditional
proof from the separate ERH proposal is inferred here.

## TG-LC08. Reproduction and verdict

I checked the [assembled supplement](../local/local.tex) at
`e7efc750dba245f7738d1ffaaa38befcb0b279ecdb2f697961c4bc7b92210ee1`.
Its only change from S is the list-length clarification in TG-LC01.
Before S line 77 the locations agree, and all lines after S 77
move forward by two. The theorem, corollary and applications have
been checked with that clarification. I find no unresolved mathematical
objection in the finite reduction or the paired application at these
versions. The stronger optional [count and height observation](count.md)
is outside the claims of that file.

[Exact margins](margins.py) and [output](margins.out) have SHA-256
`5f257c5dbc6b94f7a11682f3b728b7a93527a5e4367f1bafe1814533c13d104b`
and `8de57d351deb56c0e9c659a2b3f45019e5c955e2781468e633faad9225727e35`.
I ran the following in this directory with CPython 3.9.6 and standard
library arithmetic only.

```sh
python3 -I -B margins.py | diff -u margins.out -
```

These are supplementary diagnostics. For the comparisons in large
powers of two, the program compares their exponents after the
substitutions $d,\ell\le n$ and $\log_2 n\le n/1000$. The latter
bound starts at $2^{38}$ and the derivative of the logarithm is
at most $2/n$ thereafter. Each resulting polynomial is tested
by the binomial formula at $n=2^{38}+x$, requiring all coefficients
nonnegative and the constant strictly positive. The program includes
the following checks.

* The code-path bound uses $n+65+25\log_2 n<3n$.
  The rectangle exponent is $n+(10+7n+2n^2)\log_2 n$.
* Comparing the two ordinate ranges near one uses
  $n^9>n^8+n^4+4$ and $n^{10}>5n^9+8n^4+12$.
* The trial depth uses $n^{11}+n^{13}<n^{14}$.
  The Taylor tail relative to the dominant term uses
  $n^{11}>n^7+2n^6+n^4+9$. Perturbing the center uses
  $n^{22}>n^{21}+n^4+11$.
* Both tails centered at $2+iT$ use
  $n^{23}/6>n^{22}+n^4+7$. The final weighted coefficient
  bound uses $n^{24}/2>n^{23}+n^{22}+2\log_2 n+6$.

For the high-ordinate endpoints the program uses positive exponential
series terms and a geometric upper tail for the negative control.
The checker rejects a polynomial with a negative value just beyond
the first point. A constructed sequence of Taylor coefficients
with exact ties at several trials and vanishing entries also
checks the pairwise tie and dominant term rules on one example.
The proof for arbitrary arrays is in TG-LC05. None of these checks
evaluates the family of arithmetic exclusions.
