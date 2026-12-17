# A single bound for both families of intervals

17 December 2026. These are optional simplifications to the
[shifted lattice proof](../../lattice/lattice.tex).
The proof in that file remains independent. I retain the names
B, W, P, V and Y and the exact input hashes in
[TG-FC01](../review.md). My local checks of Y, including both
scales of the primitive wave, are in TG-FC04–07 there.
[The independent finite replay](../../../v3/finite/second/README.md)
gives TG-FC09–10.
All decimals below denote rationals.

## TG-FC11. Two shorter gamma estimates

B Lemma 6.1 estimates a pair at the critical line. Use its notation
$\lambda=.65$, $\cos\theta=1/r$, $x=|t|/r$, $v=\theta r x$,
$a=r(\pi/2-\theta)$ and $b=r(\pi/2+\theta)$. Its ratio is
$$
 H=\frac{\sqrt\pi}{2\lambda}(\lambda^2+x^2)
       \frac{\cosh v}{\sqrt{\cosh(\pi r x)}}.
$$
Recall $a\ge1$ by $\sin y\le y$ for $y=\pi/2-\theta$.
For $0\le\theta\le c$ and $k\le1/2-c^2/24$, the alternating
cosine bounds give $1-\cos\theta\ge k\theta^2$, hence
$$
 a=(\pi/2-\theta)+a(1-\cos\theta)\ge1.57-\theta+k\theta^2 .
$$

A quadratic bound gives $H<.605$. Take $s=\min(\theta,.6)$.
For $0\le x\le .4$, $sx\le.24$ gives
$\tanh v\ge sx-(sx)^3/3\ge.98sx$.
Write $p=.98s$. The hyperbolic addition formula gives
$$
 \frac{\cosh(\pi r x)}{\cosh^2 v}=
 (1+\tanh^2v)\cosh(2ax)+2\tanh v\sinh(2ax)
 \ \ge\ 1+\big(2(a+p)^2-p^2\big)x^2.
$$
The coefficient exceeds $4.55$. For $\theta\ge.6$ insert $a\ge1$.
Otherwise $a+p\ge1.57-.012+.48\theta^2$ and
$4(1.57-.012)(.48)>.98^2$. The ratio
$(\lambda^2+u)/\sqrt{1+4.55u}$ increases for $u\ge0$ since
$2-4.55\lambda^2>0$. At $u=.4^2$ this ratio times
$\sqrt\pi/(2\lambda)$ is below $.605$.

A quartic bound gives $H<.595$ with enough slack for the
bounded numerical exclusion of Y. Now take
$s=\min(\theta,.8)$, $p=.93s$ and $h=a+p$. For $x\le.56$,
$sx\le.448$ gives $\tanh v\ge px$ by the same inequality.
Retain one more term in each of the two series to obtain
$$
 \frac{\cosh(\pi r x)}{\cosh^2v}\ge
 1+(2h^2-p^2)x^2+\tfrac23a^2h(a+3p)x^4
 \ \ge\ 1+4.75x^2+3.7x^4 .
$$
For $\theta\ge.8$, use $p=.744$, $a\ge1$ directly in both
coefficients. Otherwise $h\ge1.57-.07\theta+.47\theta^2$.
Dropping the square of $-.07\theta+.47\theta^2$ gives
$$
 h^2-1.5p^2
 \ \ge\ 1.57^2-2(1.57)(.07)\theta+
            (2(1.57)(.47)-1.5(.93)^2)\theta^2>2.39
$$
by completing the square. The factorization
$$
 a^2h(a+3p)=(h^2-1.5p^2)^2+p^3(2h-2.25p)
$$
now gives the assertion since $2h-2.25p=2a-.25p>0$.
The maximum of $(\lambda^2+u)/\sqrt{1+4.75u+3.7u^2}$
on $0\le u\le.56^2$ is at an endpoint. The derivative has the
sign of $2-4.75\lambda^2+(4.75-7.4\lambda^2)u$, increasing
there. At either endpoint the ratio times $\sqrt\pi/(2\lambda)$
is below $.595$.

For the remaining $x$ in both arguments use the secant bound
of B Lemma 6.1. Up to $x=5/4$ the ratio is bounded by
$$
 \frac{\sqrt{\pi/2}}{\lambda}(\lambda^2+x^2)e^{-j x}
$$
with $j=1.55$ or $1.5544$ respectively, since
$1+.8\log 2>1.5544$. It decreases by $j\lambda>1$.
Substitute $.4$ and $.56$ respectively. Beyond $5/4$
the bound is
$\frac{\sqrt{\pi/2}}{2\lambda}\max(\lambda^2,3.52e^{-1.75})$
as in B. Each comparison uses $\pi<3.1416$ and the positive
exponential series through degree six.

The distinction matters for a narrow strip of low zeros. V
Proposition 3.2 permits
$\lvert\Re\rho-1/2\rvert\le.21/\ell$, where
$\ell=\lceil\log_2 N\rceil$.
The stated loss in the central-line comparison there is at most
$1/(1-j_0)$ with
$j_0=(26/400+1.27^2/2)(.7)^2(.21)^2<.01884$.
We have $.595/(1-.01884)<.607$, while
$.605/(1-j_0)>.607$. Thus the quadratic calculation suffices
when the full exclusion places zeros on the line. For the
bounded hypothesis in Y use the quartic calculation. The strip,
tail and residue arguments of V then produce the same coefficient
$.607$, with the smaller height restriction of its Proposition 3.2.
This replaces only V §2.


## TG-FC12. A common estimate at all denominators

The typeset fragment [smooth.tex](smooth.tex) replaces the
eleven inner and eleven outer comparisons of P Lemma 3.2 and
the calculation of $G_i,G_o$ at the end of Y. Use the three
shorter rows of Y §4, so $2^{32}\le N\le 2^{38}$,
$T=N/2$, $L=\log T$, $\ell=\lceil\log_2 N\rceil$,
$U=21.7,22.5,26$, $D=.94,.91,.82$ and
$C=.493,.493,.494$ respectively. Under Y's hypothesis, V
Proposition 3.2 applies since every wave used in the retained
intervals is unshifted and has $X=q|1-2\pi iT\beta|<2.5\sqrt T$.
The full numerical exclusion at each relevant $d$ also suffices
by the argument of B Theorem 6.2 with the new gamma bound.
The rational arcs, common-offset lower bounds and model remain
unchanged. In particular every estimate is at the same
$\alpha$ used for the cubic inequality.

The retained locations for each type $u$ and the function $d(s)$
are in [the first display](smooth.tex). The argument uses the
normalized wave error of P Lemma 1.2 retaining $.607$ through
the character average as in Y. This gives
$$
 \frac LT\left|S(b/q+\beta)-
      \frac{\mu(q)T}{\varphi(q)(1-2\pi iT\beta)}\right|
 \le\left(\frac{.607}L(\log X-g)+.0013\right)P+.0093,
 \qquad P=L^2\sqrt{X/T}.
$$
When bounding the product by using $P\le.01\sqrt m\,s$, first
replace its coefficient by the **positive** upper bound at the
given log endpoint. This remains valid if the original logarithmic
part is negative. The change from $g=1$ to $2.12$ uses the true
denominator, and the cases $q=1,2$ only need $g=1$.
The endpoints used for $\log X$ are checked in the first four
calls to `testwave` in [credits.py](credits.py).

For a major sample in a retained interval the center is the given
$b/q$ by P §3, since $54(690)(16384)<2^{31}$.
The change to the periodic geometric model costs at most
$2L/T<.0001$. For a minor sample with $q\le Q$ use the excluded
radius at that center, giving the principal bound $1/(4\pi)<.08$.
Here $s\ge\sqrt{8K}>13$ and $s\le2\sqrt{690}<53$.
For $q>Q$, $q>L^2$ and $\varphi(q)\ge q/5$ since
$q\le16384$. The two upper bounds for the principal term at
larger $s$ are $130/s^2$ on the inner part and
$520/(1.86s^2)<280/s^2$ on the outer part. In particular the
interval $[27,42]$ in the text applies only to the inner part
when $q>Q$, since $2L>42$. On the interval starting at $90$,
the comparison divided by $s$ decreases to the limiting bound
$.0034$. The end charge on the longer retained part is $.78$,
strictly less than every $D$. No gain is claimed on the outer parts
for $10000<q\le16384$. All these choices respect the
nonnegative cubic remainder on the major intervals.

## TG-FC13. Summation, first-order details and count

The harmonic argument of P lines 340–370 uses
$F(x)=\sum_{k\le x}1/k$. At rational $x\ge4$ apply the
trapezoid inequality for $1/t$ from $1$ to $\lfloor x\rfloor+1$.
It gives
$$
 F(x)\ge\log(\lfloor x\rfloor+1)+\frac12-
                       \frac{1}{2(\lfloor x\rfloor+1)}
           \ge\log x+\frac12-\frac{1}{2x}.
$$
The two single corrections in P cost at most $2/x$ and
$1.5/x$, and the mixed term costs at most
$(18+36)/(12x)=4.5/x$. Thus the total error including the
nonintegral cutoff is $8.5/x$. The positive increment at each
subsequent prime is valid for all rational cutoffs, by scaling
multiples of that prime and its square. This proves the asserted
lower bound for $H_u(y)$ on rational $y\ge2u$.

The function $d$ is continuous and affine on each of its three
pieces, with nonnegative slope. The terminal factor $D-d(z)$
is positive at both cutoffs $z=128,200$. Accordingly both the
endpoint term and the integral term use lower bounds on
cumulative mass. In the integral, only finitely many coordinates
$u\sqrt q$ occur. Their ordering and any equalities with rational
breakpoints are determined by comparing squares. With these
endpoints, integrate on open components with a fixed rational
mass by taking interior rational samples. For the smooth
comparison use its elementary antiderivative $F_u$, with rational
samples and the endpoint limits. There is no induction over
cuts in a set of reals. The primitive recursive numerical ordering
and the uniform names of the finitely many integrals permit
the same induction on weak comparisons as B §7.1.

The savings from the two sets of intervals are
$(.3177G_1+.1277G_2)/U$ in units of $T^2$, by multiplying the
weight at each $q$ by the common-offset integral bound in V §4.
The replacement for the model, the proper powers and the new
square integral coefficients are those of TG-FC07. The three
strict margins after the stated substitutions are
$$
 \frac{50383}{1356250},\quad
 \frac{112487}{2812500},\quad
 \frac{248423}{5200000}.
$$
They exceed $.037,.0399,.047$ respectively. The second
fraction is **below** $.040$. This is a reason to re-evaluate
the count after smoothing. The logarithmic ratios $v$ of Y §4
are unchanged. The three new values of $a$ satisfy
$a(2.71828)^2>v^3$, sufficient for
$4R(N)\ell^3>N^2$ since $4T^2=N^2$.

## TG-FC14. A direct large-range alternative

For a uniform coefficient four alone one may replace the use
of W §§3–4 in Y by the following bounds. They do not give
the separate coefficient-one statement in Y. At $N\ge2^{38}$
one has $L>25$, $A=L^4/\sqrt T\le1.18$ and
$L^2/\sqrt T<.00189$ by monotonicity at $T=2^{37}$.
The mass estimate of P Lemma 1.2 gives
$S_t(0)\le t+19.84\sqrt t+7(\log t)^2\le1.001t$ at $t=T,T/2$.
Use the decreasing ratios with $t\ge2^{30}$. The tangent argument
in P Lemma 2.1 then gives $C=.501$ by dropping the negative
$\log(\log2)$ term.

At a shifted minor sample use Y's estimate with
$x=X/\sqrt T\le2.55$, $P^2=Ax$, and
$\log X\le L/2+1$. The pole and shift together cost less than
$.0093$. For $x\le.2$ the normalized upper bound is at most
$.26+.3048\sqrt{.2(1.18)}+.0093<.42$.
Otherwise $X>100L^2$, so
$$
 \frac L{\varphi(q)r}\le\frac{2L}{X^{3/4}}
       <\frac{2}{100^{3/4}\sqrt L}<.013 .
$$
The normalized bound for this case is therefore at most
$.013+.3048\sqrt{2.55(1.18)}+.0093<.56$. On a major sample
the geometric extent of B Lemma 7.8 is $X<7L^2$, so
$P<\sqrt7(1.18)/25<.125$. Thus the major error remains below
$.078$, including the periodic replacement. All waves in
this argument satisfy the bounds in TG-FC06.

The model gives $.3506$ because its singular estimate in P §4
uses only $Q\ge460$, and the extension tail uses
$Q/K^2\le1.02$ and $Q/T^2\le1.02(L/T)^2$.
The cubic remainder is below $.005$. With $C=.501$ the
proper-power cost is still below
$3(.501)\cdot2(1.415)(.000465)<.002$.
This leaves $.3506-.56(.501)-.005-.002>.063$.
Even $a=.06$ suffices as $a(2.71828)^2>.694^3$.
The count follows just using $\log N\le\ell\log 2$.

## TG-FC15. Reproduction and scope

Run `python3 -I -B credits.py` here. I used CPython 3.9.6.
The rational logarithm intervals use the odd powers through
degree 23 after taking out powers of two, with the remaining
geometric bound. The endpoint test at an upper integration limit
uses a lower logarithm, and that at a lower limit uses an upper
logarithm. The reported credit floors are rounded down at
eight decimal places to keep the fractions short. The comparisons
use the full rational intervals. The script tests the constants,
including the failed rounding to $.040$ and sensitivity to the
strip loss. The proofs above and the cited earlier arguments
give the variable inequalities. No finite enumeration over
denominators is needed to deduce these comparisons.

The [first check](drafts/01-credits.py) tested only the
endpoint of one angular branch of the quadratic comparison.
[The revision](drafts/02-credits.py) checks the constant and
the sign of the quadratic coefficient after bounding the linear
loss, as in TG-FC11. The [current check](credits.py) adds
the quartic version used at the bounded exclusion. I reran the
tests on the final input. The proof fragment was also checked
with the project preamble. The display defining $H_u,F_u$ was
long on one line and is split in the combined text.

| File | SHA-256 |
| --- | --- |
| [Fragment](smooth.tex) | `29bdaa26defe53295b27f7effff1990fa28aa22e40fd766815666a3d084bb77a` |
| [First check](drafts/01-credits.py) | `13e50cdce337846dda602b42ae00881e8bb5d7229083a3f094c86e6226b78518` |
| [Quadratic check](drafts/02-credits.py) | `9077c55725d62a865b65b83b9d8b8f7abbd66ddf17a0e37fbd010fa423f71a02` |
| [Its output](drafts/02-credits.txt) | `21c1f0340a0216c1bde7a7ff71925b549662de6ba67584b7586d6a72596bbf0d` |
| [Current check](credits.py) | `f4f71e28f88347457e8e392b2d6de4864396d9113fcbdadc7e6c690f21efd3eb` |
| [Its output](credits.txt) | `f33e8a38ef57a52569ac7b4a44ad6b53db18214e2421b6ffd101398b61c6fd4a` |

