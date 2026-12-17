# Checking the two-sieve cover and the parity lattice

17 December 2026. I checked the two numerical tables in the short
cover by an independent prime calculation and a direct examination of
every binary target. I also checked both versions of the shifted
lattice argument, including the narrower hypothesis on the
cyclotomic records, all three counts and the first-order deduction.
The proof concludes the existence implication for every odd integer
at least seven. The stronger quantitative claims are conditional on
the stated exclusions in the specified ranges.

## TG-FC01. Texts and scope

| Input | SHA-256 |
| --- | --- |
| [Two-sieve program](../../v3/finite/checks/cover.py) | `958b2c9551813832493514a985beb52dc126cdf7c589e3a5e69ec010f5f6b99a` |
| [First reviewed lattice proof](../lattice/drafts/02-lattice.tex) | `713198bb1aa8e524d5d95ad2ad6b9f454cf9ab494169b51a952d9b01a0cbd15d` |
| [Y, final lattice proof](../lattice/lattice.tex) | `1f96e5bd848b994c68849aab81bb09c02f7de2ed4e3aba98b6abbdd70ac69609` |
| [V, bounded search](../window-review/narrow.tex) | `1f506523cc5a18e9f4d8d28c1f3c18c2124cfc0b4b6b2f47b24d2523cd7a4228` |
| [P, lower threshold](../windows/threshold.tex) | `82f3e847cdeb7fb569503ddf57061b9d5c217e755c6610ccb591c957a68b5d70` |
| [W, energy near rational points](../windows/windows.tex) | `177e0ff3eeb0e8274f6ea038bc567a5332d049b001e5de7cc4dfc3ac21cce84a` |
| [B, second draft](../../v2/goldbach-isigma1.tex) | `78f534bbadb3bb3aea710efd33730e977102c9d954cd3280e7d5e6fd2d5db25d` |
| [Earlier checks of P and V](../window-review/threshold-review.md) | `5136f3f9ab795d4a2dcaa9ecc055f3ea780aad36895446899d99869417ea29f0` |

I supplied V and the Fourier section and paired gamma estimate
in B. TG-WC01–18 in the [energy review](../window-review/review.md)
and [threshold review](../window-review/threshold-review.md)
detail the checks of the prior analytic bounds. This record assesses
the reduction to a smaller search and a shorter finite calculation.
It gives no proof of the proposed arithmetic ERH assertion.
The changes at Y 94–96, 121 and 230 explicitly fix odd $N$ under
the exclusion, write $\epsilon\in\{0,1\}$ and call $q_0$ the
denominator. I checked these clarifications and their effect on the
hypotheses. They leave the estimates unchanged. All Y lines below
are in the final version.

## TG-FC02. Arithmetic of the two rows

The program in TG-FC01 uses $H=30030$, $X=2^{32}-1$ and $B=10^6$.
Here $B$ denotes an even integer bound. Its use is confined to this
calculation. At lines 4–13 a table has indices
$0\le i\le\lfloor(\text{limit}-1)/h\rfloor$.
The candidate is $1+hi$, including the specified upper endpoint if
the last term equals it. Both $h$ are even. Remove $1$ at index zero.
For any odd $d\ge3$ with $d^2\le\text{limit}$ and $\gcd(h,d)=1$,
the first index to which the divisibility test may apply is
$$
 b=\left\lfloor{d^2-2\over h}\right\rfloor+1
   =\left\lceil{d^2-1\over h}\right\rceil.
$$
The first index at least $b$ divisible in the sense
$d\mid1+hi$ is $b+((-h^{-1}-b)\bmod d)$. Clearing from that
position in steps of $d$ thus clears composites only.
Any common factor of $d$ and $h$ divides no candidate, so
skipping such $d$ is valid even though $H$ has odd prime factors.
Every odd composite has an odd divisor between three and its
square root. This proves exactness for both tables. The slice
length in line 12 counts precisely the nonnegative multiples of
$d$ fitting after the first hit, including that first hit.

Lines 15–27. Reverse the first table when encoding a binary
integer so bit $i$ corresponds to $2i+1$. Its last index is
$499999$. The target for a sum of two odd primes at indices $i,j$
is $2+2u$ with $u=i+j$. The initial word $2^{B/2}-4$ has bits
$2$ through $B/2-1$ set, exactly the even targets from six
through $B$. The even target four uses $2+2$. A left shift
by an index $j$ whose bit is one covers exactly the indices
obtained by adding $j$ to a set bit. The bitwise complement is
used only after taking its intersection with the finite missing
word. Equivalently each missing bit is retained if the shifted
bit is zero. Thus no representation with a negative index is
accepted and no large shifted bit changes the calculation. After
98 such shifts the word is zero. The last prime used is 523.

Lines 28–37. Prefix the prime $3$ to the primes of the second
table through $X-4$. The prefix is below the first prime of the progression
$120121$. Each resulting $p$ covers every odd number on the closed
interval $[p+4,p+B]$. The next prime $q$ leaves no uncovered
odd number exactly when
$$
                         q-p+2\le B.
$$
The initial left endpoint is seven, the maximum consecutive gap
is $990990$ and the last prime is $4294950661$. The last
remainder $X-4294950661=16634$ belongs to the binary interval.
The covered odds therefore go through $2^{32}-1$ inclusive.
There is no odd case between that endpoint and the new analytic
range. The two runs store $500000$ and $143023$ flags and have
$78497$ and $35252$ set bits respectively.

The arithmetic implementation needs only number induction.
The sequence of remaining bits, the primality flags and the list
of progression hits admit bounded numerical encodings, with
multiplication by powers of two and remainder tests giving a
bit-level interpretation in $I\Sigma_1$. All fixed loops can be
expanded on their numerals as in B 249–257. The mathematical
content of this use is the stated closed evaluation of the two
finite tables and the cover argument, independently of any
formal soundness property of a programming language.

## TG-FC03. Independent replay and boundary tests

I reran the [two-sieve program](../../v3/finite/checks/cover.py)
with no arguments, obtaining [these two lines](primary.txt).
I used [a different calculation](cross_primes.py) for the check.
For a limit $Y$ compute all small primes through $\lfloor\sqrt
Y\rfloor$ by trial division. Test candidates at most that root
directly, and every larger candidate by the gcd against the product
of all the small primes. A larger prime is coprime to the product
and a composite has a small divisor. No progression sieve,
modular inverse or word shift is used in this replay.

For every one of the $499998$ even integers in $[6,10^6]$ the
direct check searches smaller odd prime addends in order until
it finds a prime complement. It also checks the overlap of the
two prime lists in the smaller range and advances the covered
right endpoint along the full second list. The independent
[results](cross_primes.txt) agree on both bit populations,
endpoints, shifts and maximum gap. Additional tests gave the
following exact cases.

* The only even integer needing the 98th shift on this schedule
  is $503222$. Its smallest possible odd prime summand is $523$.
  Stopping after the first 97 odd primes fails.
* The unique maximum gap is between $3440717281$ and $3441708271$.
  If the even interval had upper endpoint $990990$, exactly the
  gap, the odd integer $3441708273$ would lie beyond the first
  endpoint and before the next left endpoint. The program
  correctly uses the extra two.
* Without the prefixed prime 3, the first left endpoint exceeds
  seven. Dropping the highest bit in the first word would only
  reach $B-2$ in the binary calculation.

The 98 shifts are for increasing primes. Optimality is open
for the alternatives examined here. [Optional alternatives](alternate_rows.py) reproduce a
few shorter schedules by a third method, a full ordinary sieve
and direct binary checks. The first 50 odd primes through 233
leave 236 positions. The following thirteen extra primes suffice,
for 63 shifts in total.
$$
 4561,\ 1951,\ 21179,\ 457,\ 14771,\ 15497,\ 2503,\ 2707,\
 12539,\ 13009,\ 8543,\ 3061,\ 263 .
$$
Among the other trials, all odd primes through 397 plus 829
give 78 shifts with a single exception. The [credit table](alternate_rows.txt)
checks each extra prime and the number of new hits in its own
order. No such sparse schedule is needed for the reviewed proof.

## TG-FC04. The parity lattice

Y 107–189. For finite sums the half-shift negates every odd term.
The only remaining terms of the von Mangoldt function are at powers
of two. The geometric summation by parts of B 1766–1781 for a
single prime gives total weight through any cutoff at most $L+1$,
since the unweighted mass through $m$ is at most $\log m$.
Taking the uniform limit gives
$|S(\alpha)+S(\alpha+1/2)|\le2(L+1)$ at all rational samples.
No change of the integration partition is involved.

Let $B=3.142T$ in the lattice argument. For rational $0\le\alpha\le1$
the map from integer pairs to $(k,B(2k\alpha-a))$ has absolute
determinant $B$. The vector $(0,B)$ gives the finite search
window $|k|\le B,\ |a|\le2B+1$, with boundary ties permitted.
The winning pair is primitive by division. Complete it to an
integer basis, and subtract a nearest integral multiple to reduce
the scalar projection of the companion. If $s=|v|^2$, the
perpendicular component of the new companion has length
$B/\sqrt s$ and the parallel component at most $\sqrt s/2$.
Consequently
$$
          s\le |w|^2\le B^2/s+s/4,\qquad s\le2B/\sqrt3 .
$$
A minimizing pair with odd first coordinate can be used directly.
For an even first coordinate its second coordinate must be odd.
The determinant condition modulo two then forces the companion's
first coordinate odd. The shorter of $2v,w$ has squared length
at most $8B/\sqrt{15}$. Indeed the two compared functions of $s$
intersect at $s=2B/\sqrt{15}$ and $B^2/s+s/4$ decreases on
$0<s\le2B$. This is below $6.5T$ by squaring, and no vertical
vector can have that length. The integer search can break ties
either way and orient the first coordinate positively.

For a primitive selected $(q,a)$ with $q$ odd put
$\epsilon=a\bmod2$ and $b=(a+\epsilon q)/2$.
Then $(b,q)=1$ and $2q\beta=2q\alpha-a$ for
$\beta=\alpha+\epsilon/2-b/q$. For $2v$ from a primitive
even $k$ use $q=2k$, $b=a$ and $\epsilon=0$.
Reduction is valid because $a$ is odd and $(k,a)=1$.
In both cases replacing $3.142$ by $\pi$ only decreases
the squared norm. When $\epsilon=1$ the actual original center
has denominator $q_0=2q$, since $2b-q$ is odd and coprime to
$q$. Hence $\varphi(q_0)=\varphi(q)$ also in that case.
The original frequency is required to be minor. It is enough
to use the radius there if $q_0\le Q$, or
$\varphi(q_0)\ge q_0^{.9}/3$ if $q_0>Q$. The radius argument
holds even at a lift of the zero center, since the absolute offset
is at least the circular distance to the corresponding center.
The large-$X$ bound $3L/X^{.9}$ uses $q$, never $q_0$.

## TG-FC05. Near-sharpness and failed shortcuts

The [rational challenge](parity.py) minimizes the reduced basis
bound first and independently minimizes the surrogate shifted
fraction norm over its possible denominators. For fixed denominator
a nearest numerator suffices. A nonreduced fraction with minimal
value could be reduced with strictly smaller value. The script uses
the integer-scaled norm, so all tied comparisons are exact. It checks
2420 small cases, covering the five possible branch and shift pairs.
The two large special inputs follow from stronger universal bounds
over all denominators.

Take $N=5294873857$, $T=N/2$, $k=65536$, $a=k/2-1$ and
$\alpha=a/(2k)$. For any $q\ge1$, integer $b$ and
$\epsilon\in\{0,1\}$ put $j=2b-\epsilon q$ and
$\Delta=qa-kj$. Then
$$
    X^2=q^2+(\pi T\Delta/k)^2 .
$$
If $\Delta=0$, coprimality gives $q$ divisible by $k$. As $q$
is then even, $j$ is even. Since $a$ is odd, $q\ge2k$.
If $|\Delta|=1$, the congruence $a^2\equiv1\bmod k$ gives
$q\equiv\pm a\bmod k$, hence $q\ge k/2-1$. Otherwise the vertical
square alone suffices. Substituting $\pi>3.14159$ into these three
bounds gives $X^2/T>6.4892$ for every shifted or unshifted fraction.
This leaves little room to reduce the coefficient $6.5$ by this
method.

For an unshifted counterexample let $N=4735879151$, $k=131072$,
$a=k/2-1$ and $\alpha=a/k$. With $\Delta=qa-kb$, the vertical
coordinate is now $2\pi T\Delta/k$. The same cases with $q\ge k$
at $\Delta=0$ give $X^2/T>7.2551$ for every unshifted choice.
The shifted construction succeeds by the companion with
$\epsilon=1$. Both large test frequencies are minor. Their common
reduced denominator is $131072>690$ and the distance to a
denominator $q\le690$ is at least $1/(131072q)$.
Since $q/\varphi(q)\le5$, $K<27$ and $T>54(5)(131072)$,
this is strictly larger than the radius of every major arc.

The first version of this diagnostic used a sufficient test
$T>54(690)(131072)$, which failed for these two inputs. That
test dropped the totient from the radius and was unnecessarily
strong. [The correction](parity.py) checks the totient ratio
directly before making the comparison. The [original diagnostic](drafts/01-parity.py)
is preserved. The change affects only the diagnostic.
Two basic additional cases are $\alpha=1/4$ and $1/2$.
The raw shortest pair at $1/4$ is $(2,1)$, for which both
parity choices fail to give an integer $b$ if used as a primitive
odd pair. The doubling branch is required here. At $1/2$ the
primitive shortest pair has odd first coordinate and uses the
shift. See the [full replay](parity.txt).

## TG-FC06. The new search at both scales

Y 70–104, 192–259. In this paragraph $B$ again denotes the
second article. The numerical hypothesis of Y excludes the
records of V §1 at $4d^2\le13N$ with
$16d^2(H+2b_0)^2<49N\ell^2$ and $w<2^{2^{3N}}$.
The last bound already follows from the form of the inputs and
$d\le N$ by V 98–101. Positivity of $H+2b_0$ and $\ell$
makes the squared inequality equivalent to the positive-root
condition in V Proposition 3.2. The latter gives coefficient
$.607$ at this single conductor when both
$dr\le2.7\sqrt t$ and $4(dr)^2\le13N$.
Its low-zero test uses $1.4(.6932)\sqrt{13/4}<1.7496$
and leaves $.0004\ell\sqrt N$ for rounding the height.
This inequality would fail with $.7$ instead of $.6932$.
The printed proof uses the needed sharper bound.

The estimate applies in the following exhaustive positions.

* At $t=T/2$, the mass is used only at $q=r=1$.
* At $t=T$, a shifted or unshifted lattice choice on the global
  minor part has $X^2<6.5T=13N/4$. Every slot descends to some
  $d\mid q$ and $dr\le X$. The original denominator $q_0$
  need not satisfy the conductor bound. No primitive wave at
  $q_0$ is asserted.
* At the original major centers and throughout their prescribed
  offsets use $X<4L^2$ in P's range and $X<7L^2$ in W's range.
  These extent estimates follow in P 255–261 and B 2159–2166
  from the geometric formulas alone. They are available before
  using any wave bound. The upper bounds $.01$ and $.00189$
  for $L^2/\sqrt T$ in the two ranges are sufficient.
* The additional local intervals use $X\le6.4(16384)$ or
  $6.4(65536)$, respectively. Both are below $2.5\sqrt T$
  in their own ranges and cover also the modulus-one comparison.
  The lower bounds on the local energy do not involve shifted
  frequencies.

In the upper range the shifted wave incurs
$2L(L+1)/T$. Adding it to $20.48 L/\sqrt T$ still gives
less than $.0016$ by $L/\sqrt T<.000076$ and
$\sqrt T>350000$. No extra term is needed at the model or
the common-offset energy calculations. In W's large-$X$
estimate the parity average uses only the actual denominator
$q$ of the shifted choice. When $q=1,2$ the condition
$X\ge2\sqrt T$ implies $r\ge\sqrt T$. Thus W's proof gives
the asserted count in Y 233–259 under just the bounded premise.

## TG-FC07. The short range

Y 261–415. The primitive coefficient $.607$ can be retained
in the average over all characters. Pole terms are normalized by
$L/T$ and satisfy
$$
 {.607(16)L\sqrt X\over\sqrt T\,r\varphi(q)}
 \le .607(32)(.000465)X^{-1/4}<.0091X^{-1/4}
$$
using $r\varphi(q)\ge X^{3/4}/2$.
At $x=X/\sqrt T\le.2$ we can use
$\log X-1\le L/2$ and the same minor principal bound as in
TG-FC04. The normalized shift is less than $10^{-6}$.
For $.2\le x\le2.55$ one has $X>9268$ and $r>4634$
when $q\le2$, so $g=2.12$ throughout this range. The
positive coefficient is at most
$h=.3048-.607(1.18)/U$ by $\log2.55<.94$.
The pole and shift sum is below $.0011$ since
$.0091/9+10^{-6}<.0011$. Taking $y=\sqrt x$, a convex
upper bound is a positive multiple of $y^{-1.8}$ plus a
linear function. Its maximum is at an endpoint.
In order the exact margins at the second endpoint, after
using the rounded $P_0$, are
$$
 {11319\over3100000},\qquad
 {529921\over1125000000},\qquad {205579\over32500000}.
$$
The second row cannot be rounded down to $.909$ using this
estimate. Both other cases pass with the printed $D$ in each
row. Also $D>4.5(.078)$, so the major bound from P still works.

The smaller proper-power cost in Y 333–361 uses
$\prod_{p\le m}p\le4^m$. For even $m=2k$ the new primes
between $k$ and $2k$ divide the central binomial coefficient.
For odd $m=2k+1\ge3$ take the earlier product through $k+1$.
The new primes divide $\binom{2k+1}{k}$ and the two equal
central coefficients together are bounded by $2^{2k+1}$.
Thus the new factor is at most $4^k$ in either case.
Induction starts directly at zero and one. This gives the
square weights even if the bases in the higher-power estimate
overlap the square bases. The total amount per base charged to
the remaining powers is at most $\log N$. Since
$32(.6932)<40(.6)$ and $2^{32}>40^6$, monotonicity of
$v e^{-v/6}$ gives the required bound, hence total proper-power
mass below $2\sqrt N$. The convolution argument uses the partial
square sum bound $CTL$ without choosing a variable truncation
witness. The total after allowing all three positions is below
$.002T^2$.

I recomputed the cumulative bounds from the eleven coefficients
of P Lemma 3.2 by taking positive parts and first differences.
For $D=.91$ the last outer weight is exactly zero. For $D=.82$
the last outer coefficient exceeds $D$, so clipping adds back
$(.91-D)(10.72-10.02)$ relative to the linear formula.
This yields precisely $7.9968,7.6752,6.7104$ on the inside
and $6.9540,6.6324,5.7306$ on the outside. With the energy
constants of V, P's model calculation and the new cost of
proper powers I obtain the strict normalized lower comparisons
$$
 {20712879\over542500000}>.038,\qquad
 {3842473\over93750000}>.040,\qquad
 {12652117\over260000000}>.048 .
$$
Using the logarithmic ratios in TG-WC14, each $a(2.71828)^2$
is strictly above $v^3$. The first row does not yield coefficient
three with the stated rounded data. The factor four follows
from $T^2=N^2/4$.

Every new lattice choice is a finite calculation on rational
data, including the tie decisions and Euclidean reductions.
The use of the shift is local to a sample. It changes neither
the contour hypothesis for any other sample nor the real names
being integrated. The three branches give the same weak upper
bound in each range. The proof on names and partial sums in
TG-WC10–13 applies unchanged. The additional prime-product proof
uses strong number induction on a primitive recursive integer
inequality and integer divisibility. The two new assertions,
including all restrictions on accepted codes, have only numerical
parameters. B Lemma 8.1 therefore applies. The lower cover through
$2^{32}-1$ and the analytic implication of Y together suffice for
all odd integers greater than five under the indicated exclusions.
I found no remaining defect in these uses of either version of Y.

## TG-FC08. Reproduction

The first four commands use Python 3.8 or later and run from this
directory without package installation. The final command replays
the two-sieve program at the relative publication path.

```sh
python3 -I -B cross_primes.py
python3 -I -B alternate_rows.py
python3 -I -B parity.py
python3 -I -B costs.py
python3 -I -B ../../v3/finite/checks/cover.py
```

Compare each output to the linked text. I used Python 3.9.6.
Each auxiliary program here uses integer or rational arithmetic
only. [The endpoint program](costs.py) checks the displayed
numerical estimates with independently transcribed inputs and
includes a finite test of the binomial divisibility through
$512$ as a diagnostic. The use of the binomial inequality for
variable inputs is the foregoing induction proof. The direct
prime-pair search, alternative rows and parity samples are
additional checks. No language soundness assumption enters
the first-order implications.

| File | SHA-256 |
| --- | --- |
| [Output of the reviewed program](primary.txt) | `2cd974ce245cc1cc7ca4a749f526346db939a530004a838d338cd9b2860a2779` |
| [Independent prime and cover test](cross_primes.py) | `e87ff5aeec79d4d3352dd46aee724204b02eaa4bbd16893d02ceb9ef98f13078` |
| [Its output](cross_primes.txt) | `34970cfbc58c98dd4649705d2b71e98de8fd3ddfdde01dd84de6382a44655146` |
| [Alternate schedules](alternate_rows.py) | `c32929491337d57df62c6735ffe94f56013e9aae34ce23318a62b2b1eef195c4` |
| [Their output](alternate_rows.txt) | `6ee19cc7de6c18cf0f71fc6a083329a07b40fbc2eb6d73ac273268a5020e7aa8` |
| [Diagnostic with overly weak radius estimate](drafts/01-parity.py) | `5a209e7d8fd096ef40de485e056e98d6b20d514f33acc45e46062ee6dcbf9633` |
| [Corrected parity diagnostic](parity.py) | `4347fd5b9d3d479b52bb1402314445d384fdf67b22ead157a65cc313f1b83e10` |
| [Its output](parity.txt) | `425e05d315c64c7f329a9bfd3cb71c83b1a993b87b09c45027a60d16764ed05d` |
| [Endpoint checks](costs.py) | `1b5771d8f9245390e71a6842ef9daefa5d1e2a5e81dadca542caff6824862ade` |
| [Their output](costs.txt) | `d28873a519be57620b1fb4c176f1543b90cf57f22c375beee12fb9cfcf30652d` |

