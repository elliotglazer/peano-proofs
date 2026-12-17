# Tighter height window and ordered counts

Supplementary derivation, 17 December 2026. Use B, the
[second article](../../v2/goldbach-isigma1.tex) at SHA-256
`78f534bbadb3bb3aea710efd33730e977102c9d954cd3280e7d5e6fd2d5db25d`,
and the [local supplement](../local/local.tex) at
`e7efc750dba245f7738d1ffaaa38befcb0b279ecdb2f697961c4bc7b92210ee1`.
[The accompanying review](review.md) fixes the underlying assumptions
and the proof in weak arithmetic. These are additional consequences.
Neither parent manuscript has been modified.

Let $n$ be odd, $n\ge2^{38}$, and let $\ell$ be the least integer
$j$ with $2^j\ge n$. As in B let $R(n)$ count ordered prime triples
with repetitions allowed. Suppose that no $d\ge1,w$ satisfy
$$
  200d^2\le729n,\qquad
  \operatorname{Local}_*(n,d,w),\qquad
  16d^2(T_{\rm rec}+2b_{\rm rec})^2<49n\ell^2.
$$
Here $T_{\rm rec}$ and $b_{\rm rec}$ are the ordinate and radius
specified by the record. Under this hypothesis $\mathsf I\Sigma_1$
proves
$$
  2R(n)\ell^3>n^2\quad(n\ge 2^{38}),\qquad
   R(n)\ell^3>n^2\quad(n\ge 2^{41}).
$$
The first uses the argument for the coefficient two in TG-L19.
The second also uses an elementary estimate for $\varphi$ and
the integer value of the bit length. The results remain conditional
on the stated exclusions.

## TG-LC09. The extra height restriction

Repeat the paired argument of the local supplement, Corollary 4.1.
At both scales $\tau=n/2,n/4$, the relevant waves have
$dr\le2.7\sqrt\tau$. In particular $\tau\le n/2$.
Every zero violating the required strip for $|t|\le1.3r\log\tau$
can be reflected and conjugated as in TG-LC04, with
$$
  0\le dt\le2.457\ell\sqrt{n/2}<1.74\ell\sqrt n
$$
by $2.457^2<2(1.74)^2$. The construction at TG-LC05 changes the
ordinate and then adds twice the radius. This costs at most
$d(2\mu+2b_{\rm rec})<1/(80n)<.01\ell\sqrt n$.
The selected record thus satisfies the extra displayed restriction
as well as all original restrictions. The assumed absence of these
records therefore supplies the same paired estimates used in B.
This reasoning uses the proof of the paired implication, since
exclusion of a smaller search does not by itself imply exclusion
of the larger search.

## TG-LC10. Verification of the coefficient two

I used [TG-L08](../local/notes/four.md),
`d7dbba9c9ebcc3b00440cb26b71a7ac9c1661d87b8e2f69f9e353e22b42ac792`,
for its estimate of the signed sum, and
[TG-L19](../local/notes/two.md),
`6be8603f6265136535076e9811815580c5f41b5fe978934b96f5d933105be627`,
for the remaining refinements. The following details record the
checks and give the inputs needed below.

Write $N=n$, $T=n/2$, $L=\log T$, $X=qr$ and $P=L^2\sqrt{X/T}$
as in B §7. Normalized wave bounds are for $L|S_T|/T$.
The upper bound on $X$ in the minor-arc selection is $2.7\sqrt T$.
No comparison by cases on $X$ is needed in the algorithm selecting
the rational sample or its lattice vector.

**Signed sum.** In B 2060–2139 the two odd cutoffs are at least
312 since $Q\ge L^2>625$. At the all-negative choice the smaller
cutoff sum in each step of the recurrence is nonnegative. Adding
more primes therefore can only decrease the sum for the *same*
cutoff. For $11\le p\le43$ that smaller cutoff is at least 7.
Retaining only $3,5,7$ in its prime set, all negative singletons
occur. The full three-prime value is $.68359375$, and omission
of the negative triple could add at most $1/(4\cdot16\cdot36)$.
Thus $.685$ is a valid upper bound on each of these coefficients.
The remaining tail starts with $j\ge23$ in $p=2j+1$ and costs
at most $1/88$ by telescoping. The two sums together exceed
$2(.68359375-.685\cdot .031-1/88)>1.30$, using TG-L08's
explicit ten primes. This uses no monotonicity when varying
the cutoff of a signed sum.

**Primitive slopes.** For $X\ge2\sqrt T$ the real slope estimate
B (7.7) improves from $\log X-1$ to $\log X-2.12$ with the
same exceptional term. For $q\ge3$, orthogonality at $-1$
counts the two parities equally. Conductor descent preserves each
value there. Interlacing the even and odd denominators in B's
digamma series through $m$ gives the denominators at $u$ through
$2m+1$. The difference of the log cutoffs tends to $-\log2$.
The full sum of reciprocals through $m$ dominates the integral
over $[0,m]$ plus half the two endpoints, by convexity on each
unit interval. Passing to the limit gives
$$
  \frac{\psi(u/2)+\psi((u+1)/2)}2
        =\psi(u)-\log2\le\log(u/2)-1/(2u),
        \qquad u=1/2+.65r .
$$
The derivative of $\log(u/r)-1/(2u)$ is $-1/(4ru^2)$.
Thus the largest permitted correction occurs at $r=1$,
where $\log(1.15/(2\pi))-10/23<-2.12$ by the cubic exponential
comparison in TG-L19. For $q=1,2$ there may be just one parity,
but $r\ge\sqrt T>100$ gives $(u+1)/r\le.665$.
The individual gamma bound suffices since $.665 e^{2.12}<2\pi$.
The prime-power sum sign at B 1823–1846 uses *all* inducing slots.
Applying that sign before estimating the gamma terms leaves it
unchanged. The exceptional pole remains in its original slot.

By B 1871–1888, 1931–1940 the resulting normalized error bound is
$$
 \left(.3202-.64\cdot1.12/L\right)P+.0016
 \quad(2\sqrt T\le X\le2.7\sqrt T).
$$
Indeed the coefficient before the new saving is at most
$.32+3.5(2.7)/350000+2.2(.000076)<.3202$.
For all $X$ the old bound $.321P+.0016$ is available.
At both untwisted frequencies retain the original estimates of B.
Thus the energy bound $.507TL$ still applies.

**Minor arcs and count.** For the ranges separated by
$.08\sqrt T,2\sqrt T$, the principal allowances $.4,.025,.0023$
in TG-L19 follow respectively from B 2040–2046 and
$2/(c^{3/4}\sqrt L)$ for $X\ge cL^2$ at $c=42,1000$.
For $L\le26.5$, use $L^4/\sqrt T\le1.18$ and the improved
slope at large $X$. At the largest endpoint the normalized
bound is at most $5588049/10600000<.528$.
For $L\ge26.5$, $L^4e^{-L/2}<.9$ by the exponential comparison
in TG-L19 and monotonicity, and the old slope suffices. The
last endpoint bound is $.0023+.321(1.56)+.0016=.50466$.
The other sample ranges obey the same two final bounds
$.528,.505$, respectively.

Given such a minor coefficient $b\ge4.5(.042)$, B 2181–2196
charges the full-period energy just once. The principal term
uses the new signed sum above, with the extension cost unchanged
from B 2223–2249. For proper prime powers the count of base
primes in B 2256–2270 is at most $\sqrt n/3+4\le .34\sqrt n$,
since all but $2,3$ are in two residue classes modulo six.
The allowance becomes $.34(.0043)<.0015$.
Hence the prime weight divided by $T^2$ exceeds
$$
 W(b)=\frac{2.60}{2.71829^2}-.0012-.507b
                       -2.5(.042)^3(4.2)-.0015 .
$$
Direct substitution gives $W(.528)>.0806$, $W(.505)>.092$.
For primes summing to $n$ one has
$\prod \log p_i\le(\log(n/3))^3$ by the arithmetic-geometric
mean inequality on the primes and then on their three positive
logarithms. For $L\le26.5$, $\log n<27.2$ and
$\log3>1.09>.04(27.2)$, so that $\log(n/3)<.96\log n$.
Use $\log n<.694\ell$ in both ranges. The rational comparisons
in TG-L19 lines 66–71 give $2R(n)\ell^3>n^2$, since
$T^2=n^2/4$ and the common exponential factor is $e^{-2}$.

## TG-LC11. Coefficient one above $2^{41}$

For odd $n\ge2^{41}$, $L\ge40\log2>27$ and $\ell\ge42$.
We keep the two error estimates and the function $W$ of TG-LC10.
First improve the elementary estimate for Euler's function to
$$
                   \varphi(q)>q^{9/10}/3 \qquad(q\ge1).
$$
In the quotient $\varphi(q)/q^{9/10}$ increasing a positive
exponent of a prime can only increase the quotient. Introducing
a prime $p\ge7$ contributes $(p-1)/p^{9/10}>1$, since this
function is increasing for $p\ge7$ and $6^{10}>7^9$.
For the primes $2,3,5$ check $(3\varphi(q))^{10}>q^9$
on the eight divisors of 30, including 1.
These checks suffice by multiplicativity.

Separate the minor samples into the following intervals, with a
shared endpoint usable on either side.
For $X\le .20\sqrt T$ and $q>Q$ the normalized principal term
is at most $L/\varphi(q)<3/L^{4/5}<.22$ by the last estimate
and $q>L^2$. If $q\le Q$ it is at most $1/(4\pi)<.22$
by the excluded arc condition in B 2042–2044.
For $.20\sqrt T\le X\le2\sqrt T$ we may use $X\ge100 L^2$.
For $X\ge2\sqrt T$ use $X\ge1000L^2$. Both follow directly
from B (7.8). The estimate $2/(c^{3/4}\sqrt L)$ of TG-LC10
thus gives $.013$ and $.0023$ in these respective ranges.

Put $D=L^4e^{-L/2}$. The following rows give upper bounds on
$D$, on $P$ in the three successive sample ranges, and on the
normalized minor coefficient $b$ valid throughout that row.

| $L$ range | $D$ | first $P$ | second $P$ | third $P$ | $b$ |
| --- | ---: | ---: | ---: | ---: | ---: |
| $L\le28$ | .57 | .338 | 1.068 | 1.241 | .37 |
| $28\le L\le30$ | .52 | .338 | 1.068 | 1.185 | .36 |
| $L\ge30$ | .25 | .224 | .708 | .822 | .30 |

Indeed $D$ decreases for $L>8$ and the endpoint comparisons are
$$
  (40\cdot.694)^4<.57\cdot 2^{20},\quad
  28^4<.52\cdot2.71828^{14},\quad
  30^4<.25\cdot2.71828^{15}.
$$
Now $P^2=D X/\sqrt T$, which gives the three columns by
squaring. Add the principal allowance above to $.321P+.0016$
in the first two columns and throughout the last row.
For the third column of the first two rows add the allowance
to $(.3202-.64\cdot1.12/B_0)P+.0016$, with $B_0=28,30$
respectively. Those two totals are below $.3695$ and $.3551$.
In particular each final coefficient is a common bound for
the whole row. It is also above the required $4.5(.042)$.
In row order we obtain
$$
                 W(.37)>.160,\quad W(.36)>.165,\quad W(.30)>.196 .
$$

For the same rows use
$\log(n/3)<v\ell$ with $v=.658,.67,.694$ respectively.
For the first row $\log(n/3)<28+.694-1.09<.658(42)$.
The oddness of $n$ ruled out $n=2^{41}$ when obtaining $\ell\ge42$.
For the second row $.035(30+.694)<1.09<\log3$
and $.965(.694)<.67$. The third row uses $\log n<.694\ell$.
The three rational lower bounds $w=.160,.165,.196$ satisfy
$w\cdot2.71828^2>4v^3$ in the corresponding rows.
Consequently
$$
 R(n)e^{-2}v^3\ell^3>w\, n^2/4,\qquad R(n)\ell^3>n^2 .
$$

All of these estimates compare explicit functions of the original
numerical and real inputs. The parity count is finite character
orthogonality, the digamma limit uses the same real derivative
and finite sums as in B §4.1, and the new comparisons of powers are
integer inequalities after taking tenth or smaller powers. Each row
uses a single closed bound on all rational minor samples of B.
The case distinction on $L$ may be made for the single fixed $n$.
This uses the original induction predicates. The implications with
the bounded numerical hypothesis are first order, so B Lemma 8.1
applies as in TG-LC07.

## TG-LC12. Reproduction and scope

For TG-LC10 I checked the formulas above and reran
[the two-row calculations](../local/checks/cutoff.py) and
[the signed-sum checks](../local/checks/scalars.py) against their
recorded outputs. For TG-LC09 and TG-LC11 I used the independent
[endpoint calculations](coefficient.py), with
[recorded output](coefficient.out). I ran the following with
CPython 3.9.6 from this directory.

```sh
python3 -I -B ../local/checks/cutoff.py | diff -u ../local/checks/cutoff.out -
python3 -I -B ../local/checks/scalars.py | diff -u ../local/checks/scalars.out -
python3 -I -B coefficient.py | diff -u coefficient.out -
```

| File | SHA-256 |
| --- | --- |
| `cutoff.py` | `f48dbebcd4059ecba3e014dfb692ed156f9cf332d8bac4a835db837cd72efe1a` |
| `cutoff.out` | `53830a07425705c947b858c0b036b031ad509ce8dc4a063cb88631eb7fa0d875` |
| `scalars.py` | `2e529b2aa43bea8608a7ec249c4fc10d5c462bed5c06fe4418826a2689cae03c` |
| `scalars.out` | `1d0cadc5fe585bc97e0161bc106e7961cbf40a4ba5e02ffde4c9d45baf76a151` |
| `coefficient.py` | `f334df4bc742a4fcd1a6f14a9543793683c5d78c0cc94b5e99981f9423da6e13` |
| `coefficient.out` | `f29bb76b55a017acff5ef09d686d7c4f34b6d2fa1383ff0c82858e66d5a78d80` |

These checks use exact rational arithmetic as a diagnostic.
The negative controls in `coefficient.py` check losses from omitting
the odd length gain, using uniform coarse bounds at the higher
endpoint, or losing the parity gain in the middle row.
They concern the displayed estimates only. The height restriction and
coefficient one are supplementary author calculations. The count
with coefficient two is checked here at the scope of TG-LC10,
including its dependencies on the Fourier proof and the local
replacement of the primitive estimates.
