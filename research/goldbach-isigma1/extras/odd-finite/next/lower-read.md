# Independent check of the even companion and the five ranges

17 December 2026. **TG-NF04.** I checked both the separate extension
and the schedule that uses the same lattice and coefficient bounds on
the entire ray. The statement is conditional. For each odd $N\ge 2^{28}$
it uses the unrestricted numerical exclusion
$$
   \forall d\ge1\ \forall w\
       (d^2\le13N\ \longrightarrow\ \neg\operatorname{Bad}_\Phi(d,w))
$$
to give $6R(N)l(N)^3>N^2$ in $I\Sigma_1$.
The [finite proof](README.md) ends at $2^{28}-1$.
For the three-prime assertion there is consequently no gap
between the odd arguments treated. The question of supplying
the exclusion by the proposed ERH proof is outside this check.

| Input | SHA-256 |
| --- | --- |
| [First text](../../lower/drafts/01-lower.tex) | `36133d921406b06d87ee477e97f14db39eea92562d9e1c7308ea64942fe9d008` |
| [Three-page extension D](../../lower/lower.tex) | `4a83f84dcc924fe304c0fc9f317520aee0a8a3d051b8f1f5915af85182192f62` |
| [Integrated estimates D07–09](../../lower/notes/common.md) | `80ab3208f9c5bb29e3a391a87a45de19f9249d69bf923f93584e0c9307efe1a3` |
| [Odd frequencies O](../../odd/short.tex) | `3c433097b1aa675f155b1621e6b577f75de69959adf524ce77251fa9cb39d4cf` |
| [Review of O](../odd-read.md) | `b25534ad5ca1f95e625ce7069bc1b05103013205a1bf79302164dcaf19012927` |
| [Second article B](../../../v2/goldbach-isigma1.tex) | `78f534bbadb3bb3aea710efd33730e977102c9d954cd3280e7d5e6fd2d5db25d` |
| [Gamma proof V](../../window-review/narrow.tex) | `1f506523cc5a18e9f4d8d28c1f3c18c2124cfc0b4b6b2f47b24d2523cd7a4228` |

D differs from the first text only in text height and line spacing.
Line references are to D. For $N\ge 2^{29}$ the separate version
uses the result of O with $d^2\le8N$, which follows at once from
the given premise. The lower endpoint $2^{28}$ and the point
$2^{29}$ are even and neither requires a representation in this
statement.

## TG-NF05. Wave, heights and uniform bounds

Lines 70–110. Write $T=N/2$, $L=\log T$, $A=L^4/\sqrt T$,
$c=.595$, $r=|1-2\pi iT\beta|$, $X=qr$ and
$P=L^2\sqrt{X/T}$. The primitive comparison is O (2.1) with
the new conductor range. I used [TG-OFC06](../odd-read.md)
for its derivation from the proof of B Theorem 6.2 using the
critical-line estimate V Lemma 2.1. The comparison uses
$1\le d,r\le T$ at the principal scale. Indeed $X\le5.06\sqrt T<T$
and $d\mid q$ imply both, as well as $d^2\le X^2<26T$.
At dilations $t=T/(j+2)$, $1\le j\le64$, only $d=r=1$
is used, and $t\ge T/66>1400^2$.
The bound $15c+35/t+(3.5\log t+23)/\sqrt t<10$
already holds at $1400^2$, with the two varying terms
decreasing thereafter. Thus the full frequency-zero masses
used in the square bound are legitimate, even below the
principal scale of the original estimate in B.

For all $L\ge27\log 2$,
$$
 L/\sqrt T<.00162,\quad L^2/\sqrt T<.0303,\quad
 L(L+1)/T<.000004
$$
by monotonicity. The last expression bounds the adjustment from
deleting powers of two. The nonunit mass is bounded by
$D'=1.5(L/2+1.63)(L+1)$ since $\log(5.06)<1.63$,
$1/\log 2<1.5$ and each prime contributes at most $L+1$
by B Lemma 7.2. On all characters, deleting and then restoring
nonunits in the primitive sums costs at most
$(1+\sqrt q)D'\le2\sqrt q D'$, using
$|c_\psi|\le\sqrt q/\varphi(q)$.
As $2D'+3.5L+23<2.2L^2$ and $2\log q+35<4L$, dividing the
remaining error by $P$ after normalization by $L/T$ gives
at most
$$
 2.2L/\sqrt{Tr}+4r/T
 \le 2.2L/\sqrt T+4X/T<.0054.
$$
Here the first term includes deletion, restoration and the
residue at zero, and the second is from the shifted vertical
integral. For the full character average the pole term in O
is $16cL\sqrt q/(\varphi(q)\sqrt{Tr})$.
Since $r\varphi(q)\ge X^{3/4}/2$, its bound
$32c(L/\sqrt T)X^{-1/4}<.032X^{-1/4}$ applies also in
the smallest row. The stronger $g=2.12$ needs either $q\ge3$
or $r\ge100$. The comparisons below keep this exception.

## TG-NF06. Euler signs and simultaneous conductor savings

Lines 111–142. Let $4\mid q$, $h=1+q/2$ and $u=1/2+.65r$.
Only the half of the unit characters with $\psi(h)=-1$
can occur in the additive expansion. This follows by changing
the unit variable $v$ to $hv$, since $bv$ is odd for the reduced
numerator $b$. This half is closed under conjugation, so the
paired primitive bound applies after the common absolute
coefficient bound. In the nonunit allowance, the direct term
$D'$ still occurs once. Nonetheless
$(1+\sqrt q/2)D'\le\sqrt qD'$ since $q\ge4$.
All the other terms on the selected list have a factor
$1/2$ before the average, so $.0054/2<.0028$ suffices
for this part of the error. There is no principal character
and the only independent adjustment is for the even powers,
already covered by $.000004$.

For $q>4$ the mean of $\psi(-1)$ on this half is the full
mean of $\psi(-1)-\psi(-h)$, hence zero. The two parities
therefore have equal frequencies. This use of orthogonality
is separate from the sign of the Euler term. The parities
pass to the primitive characters. The interlaced digamma
estimate of O Lemma 2.1 gives
$\log(u/(2\pi r))-1/(2u)<-2.12$ on this parity mean.
At $q=4$, $X\ge18500$ implies $r>100$,
so the individual comparison via $(u+1)/r\le.665$ suffices.
Keeping the exact logarithms of the conductors leaves the
saving $\operatorname{avg}\log(q/d)$ in both cases.

The average of the primitive characters at a prime power
can have the wrong sign for the upper bound on $2\Re(L'/L)$.
For example at $q=12$, $p=3$ and exponent one this character
average is $-1/2$. The following accounting handles all
odd ramified primes at once. For each odd $p^a\Vert q$
put $m=q/p^a$. Then $4\mid m$ and $h$ reduces to $1+m/2$.
The fraction descending to $m$ within the selected half is
$\varphi(m)/\varphi(q)=1/\varphi(p^a)$ by the decomposition
into prime-power components. Exactly these characters can
have nonzero primitive values at powers of $p$.
For each individual slot of conductor $d$ one has
$$
  \log(q/d)\ \ge\
       \sum_{\substack{p^a\Vert q,\ p\text{ odd}\\p\nmid d}}
                 a\log p.
$$
Thus simultaneous descents use distinct prime-power factors
of $q/d$. For example, a slot at modulus 60 of conductor 4
can be used at both 3 and 5, costing at most $\log(15)$.
For any contributing slot the whole increase from powers of $p$ is
at most $2\log p/(p^u-1)\le a\log p$, since $p\ge3$ and
$u\ge1.15$. This proves the cancellation even before averaging.
All selected conductors are even because $h$ is one on the odd
components. There is no contribution from powers of two.

For unramified arguments $n$, orthogonality with weight
$1-\psi(h)$ leaves only $n\equiv1+q/2\bmod q$ capable of
increasing the mean. The example $q=4,n=3$ attains the sign
$-1$. Every argument in this progression is at least three.
With $x=r-1\ge0$, the discriminant of
$.1-.23x+.2695x^2$ is negative, giving
$1+x<1.1(1+.7x+.245x^2)\le1.1 n^{.65x}$. The integral
estimate in [TG-OFC07](../odd-read.md) gives
$$
  2\sum_{n=1+q/2+kq,\ k\ge0}\frac{\log n}{n^u}
  \le \frac{2.2(9\log q+45)}{qr}
  \le \frac{2.2(9\log X+45)}{X}<.02.
$$
The last function decreases beyond 18500, and $\log18500<10$.
Combining with the conductor and gamma comparison gives
$\log X-2.10$ for the selected mean. The finite-character
sums and the common absolute Euler tail in O allow this
argument on uniform names before passing to the limit.

## TG-NF07. The companion, signs and denominator

Lines 144–196. For the lattice $(k,B(2k\alpha-a))$ with
$B=3.142T$, take a shortest nonzero vector $v$ of squared
length $s$. At a rational sample the vertical vector bounds
the needed integer search by $|k|\le B$, $|a|\le2B+1$
when $0\le\alpha\le1$. Primitivity gives a determinant-one
completion in integer coordinates. Reduce the companion $w$
modulo $v$ by nearest integer subtraction, so
$|v\cdot w|\le s/2$. The lattice determinant in absolute
value is $B$, so
$$
 B^2=s|w|^2-(v\cdot w)^2\ge 3s^2/4.
$$
When the first coordinate of $v$ is odd and $s>1.62^2T$,
use $w$ if its first coordinate is even. Otherwise use
$w+v$ or $w-v$, taking the smaller absolute dot product.
This gives a vector $w'$ with first coordinate even and
$|v\cdot w'|\le s$, still a determinant-one companion.
Hence $|w'|^2\le B^2/s+s$. For $\rho=3.142$ the two
endpoint bounds on $4|w'|^2/T$ are
$$
 4\left(\frac{\rho^2}{1.62^2}+1.62^2\right),
 \qquad \frac{14\rho}{\sqrt3}.
$$
Both are less than $5.06^2$. Convexity gives the bound
everywhere between. If $v$ itself is even in first
coordinate, $4s/T\le8\rho/\sqrt3$ suffices. These bounds
exclude verticality, so the selected vector can be oriented
with positive first coordinate.

Writing $(k,a)$ for that oriented integer pair, odd $k$
gives $q=k$, $b=(a+\epsilon q)/2$ integral for
$\epsilon\in\{0,1\}$. The shift by $\epsilon/2$ replaces
$S$ by $(-1)^\epsilon S$, and
$2q\beta=2k\alpha-a$. Thus $X^2\le s\le1.62^2T$ in the odd
case and $b/q$ is reduced. The unshifted center was one of
the two centers at denominator $q$ modulo one. Hence a
minor sample using $q\le Q$ is still subject to the
omitted-radius bound. For even $k$ one takes $q=2k,b=a$
without a shift. This is reduced since $a$ is odd, and
$4\mid q$. The bound is now four times the selected
squared length, giving $X^2\le5.06^2T<13N$. In particular
the half-list slope bound is available on the entire
range $X>1.62\sqrt T>18500$.

A stress test distinguishes the two signs. Put
$N=2^{28}+1$, $\alpha=8160/(2\cdot20399)$, and take the
two integer pairs
$$
 (20399,8160),\qquad (10197,4079).
$$
Their determinant is one. Writing $k=20399$,
the first vector is horizontal with
$1.62^2T<k^2<B$. For any vector independent of it the
vertical component has magnitude at least $B/k>k$, proving
shortest length. The second pair is reduced since
$2\cdot10197<k$. This sample is minor. Indeed every distinct
center at odd $q\le215$ or its translate is at distance
at least $1/(2kq)$ on the circle, and
$48kq/\varphi(q)\le48k(35/16)<T$. The sample itself has
denominator $k$. Subtracting the first vector and reorienting
gives $q=20404$, whereas adding gives $q=61192$ with
$q^2>13N$. Thus either sign would produce the required parity,
but only the nearest choice has the stated denominator bound
in this example.

## TG-NF08. Integral and local comparisons

Lines 165–270 and D07–08. I checked the four endpoint
comparisons of each row. For $X\le.2\sqrt T$ one has
$\log X-1\le L/2$, principal term at most $.29$ and
pole plus parity allowance below $.0321$.
For $.2\sqrt T\le X\le1.62\sqrt T$ the condition for
$g=2.12$ holds since $X>2317$.
Here $.032X^{-1/4}+.000004<.0048$. The log coefficient is
bounded using $\log(1.62)<.49$ and
$1.63/L\ge1.63/U$ when $L\le U$.
The other term in $y=\sqrt{X/\sqrt T}$ is a positive
multiple of $y^{-1.8}$, giving convexity. For the case
$X>1.62\sqrt T$, $\log(5.06)<1.63$ leaves the subtraction
$.47/U$ in the half-list coefficient. In the last row
of D08 use zero for both subtractions. Then
$Le^{-.45L}$ decreases from 24 and $e^{12}>160000$,
justifying the smaller principal term with numerator 36.
For $q>Q$ there the global principal bound $.29$ follows
from $q>3L^2/8$ and $36/216^{.9}<.29$ by monotonicity.

The full zero-frequency masses are at most $1.0013t$
at $t=T,T/2$, and at least $.992t$ at the 64 negative
dilations, since $10/\sqrt{T/2}<.0013$ and $10/1400<.008$.
Using [TG-OFC08](../odd-read.md), this gives
$$
 \frac{1.0013(L+.347)-.992(1.469)}{2L}.
$$
It increases to $1.0013/2$. Each stated energy bound is
above the corresponding endpoint or limiting value.

In the constant-$Q$ rows, $Q=215,K=24$. On the major arcs
$X^2=q^2+(2\pi Tq\beta)^2\le215^2+(48\pi\cdot35/16)^2<400^2$.
At $q=1$ use the retained pole $16cL/\sqrt{Tr}$.
The bound $.019$ holds on $r\le6.4$, and $.053$ on
$6.4<r<100$ using $g=1$ there. For odd $3\le q\le5800$
or for $q=1,r\ge100$, $16c(.00162)(2.41)<.0375$
gives the pole bound $.0375/\sqrt X$.
The function $f(y)$ of D is convex because it is a sum
of an affine function, a positive multiple of $1/y$, and
a positive multiple of $\max(0,2y\log y-2.12y)$.
The tests at $\sqrt3$ and $20$ give bounds $.022$ and
$.0799$. The difference from the periodic model adds
less than $.000001$, since $2L/T<.000001$. Hence
$|S-M|\le.08T/L$. The final row in the integrated version
uses $Q=\lceil3K^2/8\rceil$, $L\le K\le L+1/16$ as in O.
In that row $X<3L^2<1.62\sqrt T$ on the major arcs.
The claimed $.08$ follows from
$.3029\sqrt3\,24^3 e^{-12}+.0321<.08$ and monotonicity.
The normalized cubic remainder is bounded by
$2.5(.08)^3(10368)/18.7^3<.0021$ in the first four rows
and by $2.5(.08)^3(.77)<.0021$ in the last row.

The extra intervals use $s=j\sqrt q\le76$,
$j=1,2$. Their separation at *different* centers uses
$4\cdot76^4=133448704<T$ and
$2(1+24)(215)76^2<T$. Their offset sizes give
$X\le2s^2$ and, for $j=2$, $X\le1.6s^2$.
The signed Cauchy estimate of O, verified at
[TG-OFC09](../odd-read.md), uses the new modulus-one
bound $.019$. I used the larger loss
$.019/18.7+5800\cdot25/2^{27}$ for every row where
these intervals occur. The parenthesis stays positive
through $r=6.4$. Squaring at $r=2,6.4$ and multiplying
by $.319,.129$ respectively still gives $.316,.125$ as
valid lower coefficients.

I compared the pointwise charge with the residual cubic
error as follows.

* For $q=1$ both pieces are major and $4.5(.019+.000001)<.10$.
  For $q\ge3$ and $s\le14$ the comparison with $.08+.02s$
  starts at $\sqrt3$, using both the constant $.022$
  and $f(\sqrt2s)$ after the periodic allowance.
  The upper endpoint is 14. For larger $s$ the major
  estimate $4.5(.08)=.36$ suffices.
* On the minor parts with $q\le215$ one has
  $9.7<s<14.7j$ by the omitted radius. For $s\le14$,
  $X\le392$ gives the same upper bound $.08$ on $E$,
  and the principal term costs at most $.16$.
  This is below the charge at $9.7$. For the remaining
  interval, $14\le s\le14.7j$, use $f$ at both endpoints
  together with the constant $.022$. In D one may use
  $X\le2s^2$ and principal $.129$ through $s=29.4$.
  In the integrated version keep $X\le1.6s^2$ on the
  outer piece so the principal allowance $.16$ works there.
* For $q>215$ the principal constants multiplying $1/s^2$
  are $47,101$ in D and $58,125$ in D07. In both cases
  use the maximum of the two convex bounds from $.022$
  and $f$. Test at $14.65j,34,76$, since
  $14.65^2<215$. All twelve printed upward comparisons
  hold. The respective functions $d(s)$ are affine on
  each intervening piece.

For the integration, $D>d(76)$ in each row using the
two local intervals. The derivative $d'$ is nonnegative,
and on $j\le y\le2j$ the retained mass is at least 2
from $q=1$. This contributes at least $.02(2j)$ in
addition to the integrals of $F_j'$ starting at $2j$.
The remaining estimate on the mass follows from
[TG-OFC09](../odd-read.md). The endpoint coefficient of
$\log(76/j)$ after collecting the integrals is $2D$.
I checked the resulting lower bounds $G_j$ for all rows.

## TG-NF09. Model and count at the new endpoints

Lines 272–294 and D09. By the prime-entry replacement argument
of [TG-OFC10](../odd-read.md), after setting the entries at
$3,5,7$ to their negative values one can drop the positive
entries at larger primes. Up through $U=19.41$ we have
$$
  N\le 2e^{19.41}\le 2(2.71829)^{19}/.59
  <11\cdot13\cdot17\cdot19\cdot23\cdot29\cdot31
$$
by $e^{-.41}\ge1-.41$. There are at most six remaining
negative entries. The coefficients from 11 through 43 are at
most $.705$ multiplying $(p-1)^{-2}$, since
$\lfloor215/43\rfloor=5$. A later prime costs at most
$1/46^2<.705/28^2$, less than the sixth allowance.
The product at the first three primes is $.68359375$.
Subtracting the six largest allowances gives more than
$.664$. Subtracting a seventh would fail that particular
comparison. The next two rows use the eight-factor comparison
from O and the final row uses its bound with no restriction
on prime factors of $N$.

Translation by $1/2$ negates both the cubic model and the
exponential factor at odd $N$. Thus the contributions of
the two centers add. The periodic extension and tail in
[TG-OFC10](../odd-read.md) remain valid. The normalized total
tail cost is at most $1/24^2+64(216)/2^{54}<.0018$
in the constant-$Q$ rows and at most
$.381/216+64(.381)(24/2^{27})^2<.0018$ in the last row.
For this latter bound use decreasing $L/T$ from $L=24$.
The model lower bounds including tails are therefore
$.3576,.357,.350$ from the three comparisons respectively.

After division by $\sqrt N$, the higher-power allowance beyond
squares is at most
$\log N(1/(2N^{1/6})+1/\sqrt N)<.4$
by monotonicity from $2^{28}$, $2^{28/6}>25$ and
$2^{14}>16000$. The squares cost at most $\log 4$ in those
units by the binomial argument of O. Hence the cost after
convolution and normalization by $T^2$ is below
$3C(1.8)\sqrt2\,L/\sqrt T<.006$, using $C\le.478$ in the
first four rows and $L/\sqrt T\le24 e^{-12}$ in the last.
These comparisons give the following lower scores from the
rounded constants $J-.0021-DC-.006+(.316G_1+.125G_2)/U$.
The last row omits the final term.

| $U$ | Exact lower comparison |
| --- | ---: |
| $18.9$ | $10928/421875$ |
| $19.41$ | $12928381/485250000$ |
| $20.5$ | $1679/51250$ |
| $24$ | $35303/800000$ |
| Unbounded | $413/10000$ |

For the separate extension $2^{28}<N<2^{29}$ one has
$l(N)=29$, so $\log(N/3)<.656\,l(N)$. In the common proof
the first two rows reach slightly above $2^{29}$. They
require $l(N)\le30$ and $\log(N/3)<.657\,l(N)$ there.
In both cases $.0258$ suffices since
$6(2.71828)^2(.0258)>4(.657)^3$. For the three higher
ranges use $.031$ and $.6932$ in place of $.0258$ and
$.657$. In passing to the count use the logarithmic
arithmetic-geometric mean estimate of O on each ordered
prime triple, $T^2=N^2/4$ and $R(N)$ at least the number
of ordered triples of odd primes.

The inequalities on individual grid samples or character
slots have uniform names. The added lattice branch compares
rational quantities and the choice of a row is at the single
value of $L$ for the proof at a given $N$. At shared row
endpoints either row supplies the numerical conclusion.
Finite harmonic breakpoints are ordered by squaring. The
comparison of the integrals on the resulting intervals and
the $\Pi^0_1$ induction on prefix inequalities are as in
O and B. In particular the additional mean conductor bound
is pointwise in the slot before summation, and the proof
needs no simultaneous choice of primitive contours over
all conductors. The same numerical transfer in B Lemma 8.1
applies. I found no unresolved issue in these deductions.

## TG-NF10. Arithmetic replay

[lower-check.py](lower-check.py) uses the interval helpers of
[the earlier independent calculation](../margins.py).
It brackets logarithms by inverting the positive exponential
series through degree 48 with a geometric remainder. The
comparisons with a negative power $-.9$ use positive tenth
powers. Every inequality is checked on rational numbers.
This includes the printed roundings of the common table,
the sign example in TG-NF07 and the insufficient seventh
allowance in TG-NF09. The direct tests support the mathematical
argument. No sampled grid of lattice inputs or characters
is required by the proof.

I also ran the two checks supplied with D. The conductor check
uses the character computation of O. It finds 18 overlapping
slots for the tested moduli, illustrating the reason to keep
all factors of $q/d$ in the cancellation. The adverse
frequency $1/37538$ at $N=2^{28}+1$ tests the size of the
chosen constants. The commands below use Python 3.9.6 and
the standard library. All outputs reproduced byte for byte.

```sh
python3 -I -B lower-check.py | cmp - lower-check.txt
python3 -I -B ../../lower/checks/lower.py | cmp - ../../lower/checks/lower.out
python3 -I -B ../../lower/checks/conductors.py ../../odd/checks/slots.py | cmp - ../../lower/checks/conductors.out
```

| File | SHA-256 |
| --- | --- |
| [Independent checks](lower-check.py) | `2967dd323d116e93fc1c8b68e327467895f71875bca5af947f404173d9e3cc47` |
| [Output](lower-check.txt) | `14f45e02daefb64dd3275a266611e6cfd744a15f0bfa112929c38f702ca53deb` |
| [Bounds](../../lower/checks/lower.py) | `b9b5d9b453a15721919184c6e22518dcd50df9961e437933d1c35153f36b985a` |
| [Output](../../lower/checks/lower.out) | `ec1e2a52a4af0451d1908c6b397b059d974c8fb3119aa30b41901d0a32337d7a` |
| [Conductors](../../lower/checks/conductors.py) | `ea1c944a3e1eb3c6056f29be9191fc389ba41415622016f881d0137307f61e7f` |
| [Output](../../lower/checks/conductors.out) | `6026817bf3afb7829ac310b48227edfd2988a61112c3270d61f44cf6ad738b91` |
| [Character helper](../../odd/checks/slots.py) | `116a81a985854648e5fafcba5090074c0700eeeefe01daa182a63d51a41320d8` |
